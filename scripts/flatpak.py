import argparse
import configparser
import glob
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

FLATHUB = "https://dl.flathub.org/repo/flathub.flatpakrepo"
APP_ID = re.compile(r"^[A-Za-z_][A-Za-z0-9_-]*(\.[A-Za-z_][A-Za-z0-9_-]*){2,}$")
ARCHES = {"x86_64": "x64", "aarch64": "arm64"}
TRAY_LIBRARIES = (
    "libayatana-appindicator3.so.1", "libayatana-indicator3.so.7", "libayatana-ido3-0.4.so.0",
    "libdbusmenu-glib.so.4", "libdbusmenu-gtk3.so.4",
)
TRAY_FINISH_ARG = "--filesystem=xdg-run/tray-icon:create"


def fail(message):
    sys.exit(f"::error::{message}")


def flatpak_id(identifier):
    parts = [re.sub(r"[^A-Za-z0-9_]", "_", p) if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_-]*", p) else p for p in identifier.split(".")]
    parts = [p if p[:1].isalpha() or p[:1] == "_" else f"_{p}" for p in parts if p]
    if len(parts) == 2:
        parts.append("app")
    name = ".".join(parts)
    if not APP_ID.match(name):
        fail(f"{identifier!r} cannot be made a Flatpak app id")
    return name


def unpack(deb, into):
    into.mkdir(parents=True, exist_ok=True)
    done = subprocess.run(["dpkg-deb", "-x", str(deb), str(into)], capture_output=True, text=True)
    if done.returncode:
        fail(f"dpkg-deb could not unpack {deb.name}: {done.stderr.strip()}")


def desktop_files(usr):
    return sorted((usr / "share" / "applications").glob("*.desktop"))


def command_of(usr, desktop):
    if desktop:
        parser = configparser.RawConfigParser(strict=False, interpolation=None)
        parser.optionxform = str
        parser.read(desktop, encoding="utf-8")
        line = parser.get("Desktop Entry", "Exec", fallback="").strip()
        first = line.split()[0].strip('"') if line else ""
        if first:
            return Path(first).name
    found = sorted(p.name for p in (usr / "bin").glob("*") if p.is_file() and os.access(p, os.X_OK))
    if len(found) == 1:
        return found[0]
    fail(f"the package names no program to start (Exec in its .desktop file, or one program in usr/bin); found {found}")


def rename_icons(usr, old, new):
    moved = 0
    for path in sorted(glob.glob(str(usr / "share" / "icons" / "hicolor" / "*" / "apps" / f"{old}.*"))):
        source = Path(path)
        size = source.parent.parent.name
        width = re.match(r"^(\d+)x\d+$", size)
        if "@" in size or (width and int(width.group(1)) > 512):
            source.unlink()
            continue
        source.rename(source.with_name(new + source.suffix))
        moved += 1
    pixmaps = usr / "share" / "pixmaps"
    for source in sorted(pixmaps.glob(f"{old}.*")) if pixmaps.is_dir() else []:
        source.unlink()
    return moved


def rewrite_desktop(usr, desktop, app_id, command):
    parser = configparser.RawConfigParser(strict=False, interpolation=None)
    parser.optionxform = str
    parser.read(desktop, encoding="utf-8")
    entry = parser["Desktop Entry"]
    icon = entry.get("Icon", "").strip()
    if icon and not icon.startswith("/"):
        rename_icons(usr, icon, app_id)
    entry["Icon"] = app_id
    exec_line = entry.get("Exec", command).strip()
    rest = exec_line.split(None, 1)[1] if len(exec_line.split(None, 1)) > 1 else ""
    entry["Exec"] = f"{command} {rest}".strip()
    entry.pop("TryExec", None)
    target = desktop.with_name(f"{app_id}.desktop")
    with open(target, "w", encoding="utf-8") as handle:
        parser.write(handle, space_around_delimiters=False)
    if target != desktop:
        desktop.unlink()
    for other in desktop_files(usr):
        if other != target:
            other.unlink()


def stage(deb, out, app_id):
    root = out / "deb"
    if out.exists():
        shutil.rmtree(out)
    unpack(deb, root)
    usr = root / "usr"
    if not usr.is_dir():
        fail(f"{deb.name} has no usr folder to put under /app")
    desktops = desktop_files(usr)
    command = command_of(usr, desktops[0] if desktops else None)
    if not (usr / "bin" / command).exists():
        fail(f"the package starts {command}, which is not in usr/bin")
    if desktops:
        rewrite_desktop(usr, desktops[0], app_id, command)
    return usr, command


def needs_tray(deb):
    done = subprocess.run(["dpkg-deb", "-f", str(deb), "Depends"], capture_output=True, text=True)
    if done.returncode:
        fail(f"dpkg-deb could not read {deb.name}: {done.stderr.strip()}")
    return "appindicator" in done.stdout


def add_tray_libraries(usr, arch):
    host = Path("/usr/lib") / f"{arch}-linux-gnu"
    (usr / "lib").mkdir(parents=True, exist_ok=True)
    for name in TRAY_LIBRARIES:
        source = host / name
        if not source.is_file():
            fail(f"the package shows a tray icon and {source} is not on this machine (libayatana-appindicator3-1)")
        shutil.copy2(source, usr / "lib" / name)


def manifest(app_id, command, runtime, version, finish_args, usr):
    sdk = runtime.rsplit(".", 1)[0] + ".Sdk" if runtime.endswith(".Platform") else runtime.replace("Platform", "Sdk")
    return {
        "app-id": app_id,
        "runtime": runtime,
        "runtime-version": version,
        "sdk": sdk,
        "command": command,
        "separate-locales": False,
        "finish-args": finish_args,
        "modules": [{
            "name": "app",
            "buildsystem": "simple",
            "build-options": {"no-debuginfo": True},
            "build-commands": ["cp -a . /app/"],
            "sources": [{"type": "dir", "path": str(usr)}],
        }],
    }


def run(argv, where):
    print("+ " + " ".join(argv), flush=True)
    done = subprocess.run(argv, cwd=where)
    if done.returncode:
        fail(f"{argv[0]} {argv[1] if len(argv) > 1 else ''} failed ({done.returncode})")


def build(args):
    deb = Path(args.deb).resolve()
    if not deb.is_file():
        fail(f"no package {args.deb}")
    work = Path(args.work).resolve()
    app_id = flatpak_id(args.identifier)
    finish = json.loads(args.finish_args) if args.finish_args else []
    if not all(isinstance(a, str) and a.startswith("--") for a in finish):
        fail("finish_args must be a list of --options")
    usr, command = stage(deb, work / "stage", app_id)
    if needs_tray(deb):
        add_tray_libraries(usr, args.arch)
        finish.append(TRAY_FINISH_ARG)
    spec = manifest(app_id, command, args.runtime, args.runtime_version, finish, usr)
    path = work / f"{app_id}.json"
    path.write_text(json.dumps(spec, indent=2) + "\n", encoding="utf-8")
    print(f"{deb.name}: {app_id} starts {command} on {args.runtime}//{args.runtime_version}")
    if args.stage_only:
        return
    out = Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    name = f"{args.app}-{args.version}-linux-{ARCHES.get(args.arch, args.arch)}.flatpak"
    run(["flatpak-builder", "--user", "--force-clean", "--disable-rofiles-fuse", f"--arch={args.arch}", "--install-deps-from=flathub",
         f"--default-branch={args.branch}", f"--repo={work / 'repo'}", str(work / "build"), str(path)], work)
    run(["flatpak", "build-bundle", f"--arch={args.arch}", f"--runtime-repo={FLATHUB}", str(work / "repo"), str(out / name), app_id, args.branch], work)
    print(f"bundle: {out / name} ({(out / name).stat().st_size} bytes)")


def main():
    parser = argparse.ArgumentParser(description="Repackage an app's .deb as a Flatpak bundle on a Flathub runtime.")
    parser.add_argument("--deb", required=True)
    parser.add_argument("--app", required=True)
    parser.add_argument("--version", required=True)
    parser.add_argument("--identifier", required=True, help="the registry's catalog.identifier; it becomes the Flatpak app id")
    parser.add_argument("--arch", default="x86_64", choices=sorted(ARCHES))
    parser.add_argument("--runtime", default="org.gnome.Platform")
    parser.add_argument("--runtime-version", default="50")
    parser.add_argument("--finish-args", default="")
    parser.add_argument("--branch", default="stable")
    parser.add_argument("--work", default="flatpak-work")
    parser.add_argument("--out", default="formcompiler-out")
    parser.add_argument("--stage-only", action="store_true")
    build(parser.parse_args())


if __name__ == "__main__":
    main()
