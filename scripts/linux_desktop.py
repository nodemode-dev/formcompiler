import argparse
import io
import os
import shutil
import stat
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

REQUIRED = ("Type", "Name", "Exec", "Icon")
WANTED = ("Categories", "StartupWMClass")
ICON_ENDINGS = (".png", ".svg", ".xpm")


def fields(text):
    out, inside = {}, False
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("["):
            inside = line == "[Desktop Entry]"
            continue
        if inside and "=" in line and not line.startswith("#"):
            key, _, value = line.partition("=")
            if "[" not in key:
                out[key.strip()] = value.strip()
    return out


def ar_members(data):
    if not data.startswith(b"!<arch>\n"):
        raise ValueError("not an ar archive")
    at, out = 8, {}
    while at + 60 <= len(data):
        head = data[at:at + 60]
        name = head[:16].decode("ascii", "replace").strip().rstrip("/")
        size = int(head[48:58].decode("ascii").strip())
        out[name] = data[at + 60:at + 60 + size]
        at += 60 + size + (size % 2)
    return out


def deb_tree(path, work):
    members = ar_members(path.read_bytes())
    name = next((n for n in members if n.startswith("data.tar")), None)
    if name is None:
        raise ValueError("no data.tar in the package")
    if name.endswith(".zst"):
        raise ValueError("data.tar.zst needs zstd, which this check does not read")
    with tarfile.open(fileobj=io.BytesIO(members[name]), mode="r:*") as tar:
        tar.extractall(work, filter="data")
    return work, work / "usr" / "share" / "applications"


def appimage_tree(path, work):
    copy = work / "check.AppImage"
    shutil.copyfile(path, copy)
    copy.chmod(copy.stat().st_mode | stat.S_IXUSR)
    env = {**os.environ, "APPIMAGE_EXTRACT_AND_RUN": "1"}
    subprocess.run([str(copy), "--appimage-extract"], cwd=work, env=env, check=True, timeout=300,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    root = work / "squashfs-root"
    return root, root


def icon_found(root, name):
    if os.path.isabs(name):
        return (root / name.lstrip("/")).is_file()
    hicolor = root / "usr" / "share" / "icons" / "hicolor"
    for ending in ICON_ENDINGS:
        if (root / f"{name}{ending}").is_file() or any(hicolor.glob(f"*/apps/{name}{ending}")):
            return True
    return False


def problems(root, folder):
    entries = sorted(folder.glob("*.desktop")) if folder.is_dir() else []
    if not entries:
        return [f"no .desktop file in {'the AppImage root' if folder == root else 'usr/share/applications'}"], []
    errors, warnings = [], []
    for entry in entries:
        have = fields(entry.read_text(encoding="utf-8", errors="replace"))
        errors += [f"{entry.name} has no {key}=" for key in REQUIRED if not have.get(key)]
        warnings += [f"{entry.name} has no {key}=" for key in WANTED if not have.get(key)]
        if have.get("Type") and have["Type"] != "Application":
            errors.append(f"{entry.name} has Type={have['Type']}, not Application")
        if have.get("Icon") and not icon_found(root, have["Icon"]):
            errors.append(f"{entry.name} names the icon {have['Icon']}, which the package does not carry")
    return errors, warnings


def check(path):
    with tempfile.TemporaryDirectory(prefix="formcompiler-desktop-") as tmp:
        work = Path(tmp)
        if path.name.endswith(".deb"):
            root, folder = deb_tree(path, work)
        else:
            root, folder = appimage_tree(path, work)
        return problems(root, folder)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check the menu entry and icon of every Linux package in a folder.")
    parser.add_argument("folder")
    args = parser.parse_args(argv)
    packages = sorted(p for p in Path(args.folder).rglob("*") if p.is_file() and p.name.endswith((".deb", ".AppImage")))
    if not packages:
        print("linux_desktop: no .deb or .AppImage to check")
        return 0
    failed = False
    for package in packages:
        try:
            errors, warnings = check(package)
        except (OSError, ValueError, subprocess.SubprocessError, tarfile.TarError) as error:
            print(f"::warning::{package.name}: its menu entry was not checked ({error})")
            continue
        for warning in warnings:
            print(f"::warning::{package.name}: {warning}")
        for error in errors:
            print(f"::error::{package.name}: {error}")
        failed = failed or bool(errors)
        if not errors:
            print(f"linux_desktop: {package.name} has a complete menu entry and its icon")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
