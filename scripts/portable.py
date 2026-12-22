import argparse
import glob
import json
import os
import re
import shutil
import sys
import zipfile
from pathlib import Path

APPS = Path(__file__).resolve().parent.parent / "apps"
SMALLEST_SHARE = 0.9
SKIP_DIRS = {"node_modules", "target", "dist", "build", ".git", "venv", ".venv"}
ARCHES = {"x64": "x86_64-pc-windows-msvc", "arm64": "aarch64-pc-windows-msvc", "x86": "i686-pc-windows-msvc"}
OPTIONAL = []


def fail(message):
    if OPTIONAL:
        print(f"::warning title=Windows portable::portable: {message}; the release goes out without a portable zip")
        sys.exit(0)
    print(f"::error::portable: {message}")
    sys.exit(1)


def merge(base, patch):
    if not isinstance(base, dict) or not isinstance(patch, dict):
        return patch
    out = dict(base)
    for key, value in patch.items():
        out[key] = None if value is None else merge(base.get(key), value)
    return {k: v for k, v in out.items() if v is not None}


def tauri_dir(app_dir, given):
    if given:
        path = (app_dir / given).resolve()
        if not (path / "tauri.conf.json").is_file():
            fail(f"{given} holds no tauri.conf.json")
        return path
    found = []
    for root, dirs, files in os.walk(app_dir):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not d.startswith("."))
        if "tauri.conf.json" in files:
            found.append(Path(root))
    if not found:
        fail("no tauri.conf.json in the app; a portable zip is made from a Tauri build (Tauri.toml and JSON5 configs are not read)")
    return sorted(found, key=lambda p: (len(p.parts), str(p)))[0]


def config_of(directory, app):
    config = json.loads((directory / "tauri.conf.json").read_text(encoding="utf-8"))
    windows = directory / "tauri.windows.conf.json"
    if windows.is_file():
        config = merge(config, json.loads(windows.read_text(encoding="utf-8")))
    entry = APPS / f"{app}.json"
    if entry.is_file():
        config = merge(config, {"bundle": json.loads(entry.read_text(encoding="utf-8")).get("portable", {}).get("bundle", {})})
    return config


def cargo_names(directory):
    cargo = directory / "Cargo.toml"
    if not cargo.is_file():
        return []
    text = cargo.read_text(encoding="utf-8")
    names = re.findall(r'^\[\[bin\]\][^\[]*?^name\s*=\s*"([^"]+)"', text, re.M | re.S)
    package = re.search(r'^\[package\][^\[]*?^name\s*=\s*"([^"]+)"', text, re.M | re.S)
    if package:
        names.append(package.group(1))
    return names


def find_program(directory, config, triple):
    names = [n for n in (config.get("mainBinaryName"), *cargo_names(directory), config.get("productName")) if n]
    roots = [Path(os.environ["CARGO_TARGET_DIR"])] if os.environ.get("CARGO_TARGET_DIR") else []
    roots.append(directory / "target")
    for root in roots:
        for sub in (root / triple / "release", root / "release"):
            for name in names:
                program = sub / f"{name}.exe"
                if program.is_file():
                    return program
    fail(f"no release program named {', '.join(n + '.exe' for n in names)} under {', '.join(str(r) for r in roots)}")


def up_path(relative):
    return Path(*["_up_" if part == ".." else part for part in Path(relative).parts])


def copy_item(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    if source.is_dir():
        shutil.copytree(source, target, dirs_exist_ok=True)
    else:
        shutil.copy2(source, target)


def copy_resources(directory, resources, folder):
    count = 0
    if isinstance(resources, dict):
        for source, dest in resources.items():
            matches = sorted(glob.glob(str(directory / source), recursive=True))
            if not matches:
                fail(f"resource {source} matches nothing in {directory}")
            for match in matches:
                path = Path(match)
                if len(matches) == 1 and not any(c in source for c in "*?["):
                    copy_item(path, folder / dest)
                else:
                    copy_item(path, folder / dest / path.name)
                count += 1
    else:
        for source in resources or []:
            matches = sorted(glob.glob(str(directory / source), recursive=True))
            if not matches:
                fail(f"resource {source} matches nothing in {directory}")
            for match in matches:
                path = Path(match)
                relative = os.path.relpath(path, directory)
                copy_item(path, folder / up_path(relative))
                count += 1
    return count


def copy_sidecars(directory, external, triple, folder):
    for entry in external or []:
        source = directory / f"{entry}-{triple}.exe"
        if not source.is_file():
            fail(f"externalBin {entry} has no {source.name} in {source.parent}")
        shutil.copy2(source, folder / f"{Path(entry).name}.exe")
    return len(external or [])


def smallest_installer(release):
    kinds = [list(release.glob(pattern)) for pattern in ("bundle/nsis/*.exe", "bundle/msi/*.msi")]
    newest = [max(files, key=lambda p: p.stat().st_mtime) for files in kinds if files]
    return min(newest, key=lambda p: p.stat().st_size, default=None)


def write_zip(archive, stage, installer, app):
    partial = archive.with_name(f"{archive.name}.partial")
    with zipfile.ZipFile(partial, "w", zipfile.ZIP_DEFLATED, strict_timestamps=False) as bundle:
        for path in sorted(stage.rglob("*")):
            bundle.write(path, path.relative_to(stage))
    size = partial.stat().st_size
    if installer and size < installer.stat().st_size * SMALLEST_SHARE:
        fail(f"the zip has {size} bytes and {installer.name} has {installer.stat().st_size}, so it lacks something the installer carries; name what the app hands to tauri build --config under portable.bundle in apps/{app}.json")
    os.replace(partial, archive)
    return size


def main():
    parser = argparse.ArgumentParser(description="Makes a portable Windows zip from a Tauri release build: the program, its sidecars and its resources in one folder, laid out as the installer lays them out.")
    parser.add_argument("--app", required=True)
    parser.add_argument("--arch", default="", help="x64, arm64 or x86; read from FORMCOMPILER_PLATFORM when not given")
    parser.add_argument("--app-dir", default=".")
    parser.add_argument("--tauri-dir", default="")
    parser.add_argument("--out", default="portable")
    parser.add_argument("--optional", action="store_true", help="a zip that cannot be made is a warning, not a failed build")
    args = parser.parse_args()
    if args.optional:
        OPTIONAL.append(True)
    arch = args.arch or os.environ.get("FORMCOMPILER_PLATFORM", "windows-x64").removeprefix("windows-")
    if arch not in ARCHES:
        fail(f"unknown Windows architecture {arch}")
    triple = ARCHES[arch]
    app_dir = Path(args.app_dir).resolve()
    directory = tauri_dir(app_dir, args.tauri_dir)
    config = config_of(directory, args.app)
    title = config.get("productName") or args.app
    program = find_program(directory, config, triple)
    out = Path(args.out)
    stage = out / "stage"
    if stage.exists():
        shutil.rmtree(stage)
    folder = stage / title
    folder.mkdir(parents=True)
    name = config.get("mainBinaryName") or title
    shutil.copy2(program, folder / f"{name}.exe")
    bundle = config.get("bundle", {})
    sidecars = copy_sidecars(directory, bundle.get("externalBin"), triple, folder)
    resources = copy_resources(directory, bundle.get("resources"), folder)
    archive = out / f"{args.app}-portable-windows-{arch}.zip"
    size = write_zip(archive, stage, smallest_installer(program.parent), args.app)
    shutil.rmtree(stage)
    print(f"portable: {archive} ({size} bytes): {name}.exe from {program}, {sidecars} sidecar(s), {resources} resource item(s)")


if __name__ == "__main__":
    main()
