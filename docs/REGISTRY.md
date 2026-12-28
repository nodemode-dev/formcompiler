# The app registry

Every app formcompiler releases has one file, `apps/<app>.json`. The watch reads them to know which repositories to look at, `release.yml` turns one into the build, and the publishing pipeline (`scripts/feed.py`) and the catalogue read them after a release is published. `python3 scripts/registry.py check` validates every file; the self-check runs it on every push.

A field that is not listed here is refused. Strings that hold commands are bash unless the field says otherwise, one command per line, run from the root of the app's checkout.

## Top level

| Field | Type | Required | Meaning |
| --- | --- | --- | --- |
| `app` | string | yes | The registry name: the file name, the download store path `<app>/<version>/`, the update feed `<app>-updates` and the release file names. Must equal the file name. |
| `repository` | string | yes | `nodemode-dev/<repo>` on GitHub: the app's source, and where its releases are created. A release is the tag `v<version>` at the released commit, titled `<title> <version>`, with its installers, `SHA256SUMS.txt`, `form-app.json`, the skills archive, `latest.json` for a Tauri-updater app and the extras' files; GitHub allows 2 GB per file. formcompiler keeps no app release of its own. |
| `title` | string | yes | The display name in release titles, for example `formvis`. |
| `enabled` | boolean | yes | `false` keeps the entry but the watch skips it and `release.yml` refuses it. |
| `disabled_reason` | string | when `enabled` is false | Why, in one sentence. |
| `release` | `"draft"` or `"publish"` | yes | `draft` leaves a stable release as a draft on the app's repository, with its `v<version>` tag already at the gated commit, for a maintainer to publish, which is the approval; `publish` publishes it when every job passed. Every app starts as `draft`. A prerelease version (`X.Y.Z-beta.N`, `-rc.N`, any prerelease part) is the beta channel and is always published when every job passed, as a GitHub prerelease, whatever this says. |
| `tag_trigger` | boolean | no | Default false. True makes a `vX.Y.Z` tag in the app repository (lightweight or annotated) start a release like a `compile_vX.Y.Z` branch. The tagged commit must be on `main` (`main...<sha>` is identical or behind), and only the app's newest version tag is considered. Off by default because every app repository has older `v*` tags that would otherwise all look new. |
| `version` | object | yes | `{"file": "<path>", "pattern": "<regex>"}`. The file is read at the compile branch's or tag's commit, and must give the version the ref names. That version must be strictly above the app's highest published version in its channel: a stable above the highest stable, a beta above every published version (semver with prereleases; yanked versions still count, and so does any `v<version>` release the app repository published before formcompiler). The version must also keep the family's rule, x.yy.z with x 0 to 9, yy 0 to 99 and z 0 to 9 and no zero padding: a fix after z reaches 9 is the next yy with z 0 (0.15.9 is followed by 0.16.0, never 0.15.10), and after yy 99 comes the next x with yy 0. A prerelease part (`-beta.N`, `-rc.N`) is allowed on a version that keeps the rule. The gate and the watch refuse a ref whose version breaks it before they read its commit, version file or checks, and the refusal names the version to use instead. JSON files use their `version` field, `Cargo.toml` its `[package]` or `[workspace.package]` version, any other file needs `pattern` (first group is the version). A leading `v` is dropped. |
| `checks` | array of strings | yes | The app's check workflow file names (for example `["ci.yml"]`). Every one must have concluded `success` on the compile branch's commit before a build starts. When that commit changed only files the workflow's push path filter ignores, so the check never ran on it, the result of the newest earlier commit that has one counts. |
| `platforms` | array of strings | yes | Desktop targets, from `macos-arm64`, `macos-x64`, `macos-universal`, `linux-x64`, `linux-arm64`, `windows-x64`, `windows-x86`, `windows-arm64`. `name=runner` overrides the runner. A trailing `?` marks a platform experimental: it may fail without failing the release. An empty list means the app has no desktop build (only `extras`). |
| `toolchain` | object | yes | See below. |
| `build` | object | yes | See below. |
| `setup` | object | no | `{"macos": "", "linux": "", "windows": ""}`: bash run before the build on that OS, after the Linux packages. Windows set-up runs in Git Bash. |
| `post_build` | object | no | Same shape: bash run after the build and before the files are collected, for packaging the app's build does not do (portable zips, renames, checks). |
| `artifacts` | array of strings | no | Globs, relative to the app root, of the files to release from each desktop runner. Empty means the Tauri bundles (dmg, the macOS updater `.app.tar.gz`, AppImage, deb, rpm, msi, nsis `-setup.exe` and every `.sig` under `src-tauri/target/**/bundle/`). |
| `extras` | array of objects | no | Jobs beside the desktop matrix: the Android APK, a riscv64 tarball, a Flatpak, a server. See below. |
| `image` | object | no | A container image pushed to GitHub's registry. See below. |
| `assets` | string | no | Bash run in the release files job after every file is downloaded, with the app's checkout at `app/` as the working directory, `$DIST` the folder of release files, `$FORMCOMPILER_VERSION`, `$FORMCOMPILER_TAG` (`v<version>`) and `$FORMCOMPILER_REPOSITORY` (`nodemode-dev/<repo>`); a URL to a release file is `https://github.com/$FORMCOMPILER_REPOSITORY/releases/download/$FORMCOMPILER_TAG/<file>`. The job holds no credential. For files made from all platforms together (a manifest, a checksum list in the app's own format, an MCP bundle, a licence source archive). Runs before formcompiler writes `SHA256SUMS.txt`. |
| `file_names` | string | no | Default `formcompiler`: each release file is named `<app>-<version>-<platform>` plus its kind's suffix (`.dmg`, `.app.tar.gz`, `.AppImage`, `.AppImage.zsync`, `.deb`, `.rpm`, `.msi`, `-setup.exe`, `.zip`, `.tar.gz`), and its `.sig` follows it. `app` keeps the names the build gives them, for an app whose own scripts or update information depend on those names. |
| `windows_start_check` | string | no | Default `report`. After a Windows build is signed and before its files are staged, `scripts/windows_start_check.py` installs the installer the build made (the NSIS `-setup.exe` when there is one, else the `.msi`) into a folder of its own on the runner, picks the program to start by FormPortal's rule (never a helper whose name ends in `-engine`, `-core`, `-server`, `-backend` or `-host`, never an uninstaller, and only a window program by its file header), starts it, waits for one of its windows, waits until its engine listens on an address of this computer (a splash window can show while the engine is stuck; an app with no engine program skips this), keeps it open a few seconds, closes the window as a person would, checks that no process of the app is left, and does all of that a second time. An error dialog from the app or from one of its helpers fails the step it shows in, and its title and text are kept. Each helper is then started alone, with no console and no standard streams, and what it did is written down. The app is uninstalled at the end. `report` shows the result in the job summary and keeps it as the artifact `start-check-<app>-<platform>` (`windows-start-check.json` and `.md`); the build goes on whatever it says. `gate` fails the Windows build when a step fails. `off` skips the check, for an app with no window to wait for or one that stays in the tray by design. |
| `flatpak` | object | no | Default: on for every entry with a `linux-x64` or `linux-arm64` platform. After the desktop build, `scripts/flatpak.py` takes that platform's `.deb`, puts its `usr` folder under `/app` (the program, its resources and its helpers keep their places, so a Tauri app finds `/app/lib/<Name>`), renames the `.desktop` file and the icons to the Flatpak app id (`catalog.identifier`), drops icons above 512 px, builds it with `flatpak-builder` on a Flathub runtime and writes `<app>-<version>-linux-<x64 or arm64>.flatpak` with Flathub as its runtime repository, so installing it fetches the runtime. Keys: `enabled` (false: no Flatpak), `runtime` (default `org.gnome.Platform`, whose WebKitGTK 4.1 every Tauri app needs) and `runtime_version` (default `50`, supported until GNOME 52), and `finish_args`, added to the defaults: IPC, network, X11 fallback, Wayland, PulseAudio, the GPU, the home folder, `/media`, `/run/media` and `/mnt` (other drives), notifications and the tray. When the `.deb` depends on an appindicator library (the app has a tray icon), the runner's `libayatana-appindicator` and the libraries it needs go to `/app/lib`, since the GNOME runtime has none, and `--filesystem=xdg-run/tray-icon:create` is added. A platform with no `.deb` gets no Flatpak; a failed bundle is a warning and the release goes out without it. The catalogue lists the bundle under the release's `packages`, not `artifacts`, so a FormPortal before 0.78.0 never sees a kind it does not know. A `.flatpak` an app's own extra makes without a chip in its name (FormDeck's) is left out when this x64 bundle is there, and takes its name when it is not. |
| `portable` | object | no | `{"windows": true}` adds a portable Windows zip to every Windows platform's release, for any Tauri app, with no script in the app. After the app's own `post_build`, `scripts/portable.py` reads the app's `tauri.conf.json` with its `tauri.windows.conf.json` merged over it (as Tauri merges them), takes the release program from the Cargo target folder (`mainBinaryName`, the Cargo `[[bin]]` or package name, then `productName`), and lays it out as the installer would in one `<productName>` folder: the program as `<mainBinaryName or productName>.exe`, each `externalBin` sidecar beside it without its target triple, and every `resources` entry at its destination (a list entry keeps its path, with `..` written `_up_` as Tauri does). It writes `portable/<app>-portable-windows-<x64, arm64 or x86>.zip`, and `artifacts` gains `portable/*-portable-windows-*.zip` (on top of the Tauri bundles when `artifacts` is empty), so the zip is released and the signing step signs the `.exe` files inside it. The catalogue lists it as a `zip` for Windows. Default: on for every entry with a `windows-*` platform whose own `artifacts` name no `.zip` (FormVis, FormCut, FormREC and FormSlot release zips of their own and are left as they are); `{"windows": false}` turns it off, and `{"windows": true}` needs a `windows-*` platform. Left at the default, the step is optional: an app that is not a Tauri app, or whose zip cannot be made, gets a `Windows portable` warning and its release goes out without the zip. Set to `true`, a zip that cannot be made fails the Windows build, as it did before v0.33.0. `bundle` holds the `externalBin` and `resources` an app hands to `tauri build --config` on its own command line, where no config file names them (FormSubstrate and FormWeb name their engine that way); it is merged over the two config files. A zip under nine tenths of the size of the installer from the same build lacks something the installer carries, so it counts as a zip that cannot be made. An app whose program needs anything else (a folder written by its own build) keeps its own `post_build` for that. |
| `with_portal` | boolean | no | Default false. True adds, beside each desktop installer, `<installer>-<kind>[-<chip>]-with-FormPortal.zip`: that installer, FormPortal's matching installer from the catalogue's stable release (checked against its SHA-256) and a README saying the app is all that is needed and FormPortal is optional. Nothing in the bundle installs FormPortal; the person decides. The app's own files are unchanged and the catalogue does not list the bundles. Portable zips and Flatpaks get no bundle, so an app whose Mac build ships only as a zip gets no Mac bundle. Not allowed in FormPortal's own entry. |
| `notes` | string | no | Bash that prints the release notes in Markdown to standard output, in the app's checkout. Empty means: the section of `CHANGELOG.md` whose heading names the version, else a line naming the commit. |
| `updater` | object | yes | See below. |
| `signing` | object | yes | `{"macos": "apple" or "developer-id" or "adhoc" or "none", "windows": "certificate" or "none"}`. `apple` uses formcompiler's Apple secrets when they are set and an ad hoc signature until then; before each Mac build it asks the notary for the account's history, and when the notary answers that a required agreement is missing or has expired, that run builds as `developer-id` does and says so in a warning, so a refused account costs the notarization and not the release; a notarized run also staples an app that ships inside a `.zip` the `artifacts` globs match, zips it again, and checks it with Gatekeeper; `developer-id` signs with the same Developer ID certificate but never sends the build to Apple's notary service (no Apple ID, password or team id reach the build, and the disk images are not notarized), for when notarization is refused, so macOS asks once before the first open; `adhoc` always signs ad hoc; `certificate` signs Windows files through formcompiler's Azure Artifact Signing when it is set (or a pre-2023 .pfx certificate when only that is set): every Tauri app in the checkout gets a `tauri.windows.conf.json` with the signing command before the build, whatever command builds it, and every `.exe`, `.msi` and `.exe` inside a `.zip` the `artifacts` globs match that is still unsigned is signed after the post-build. |
| `catalog` | object | yes | The app's entry in the family catalogue FormPortal reads. See below. |
| `agents` | object | no | What the app offers agents: its skills folder and whether it has an MCP server. Every release then carries `form-app.json` and, with skills, `<app>-skills-v<version>.zip`. See below. Absent means no skills and no MCP server. |
| `notes_for_owner` | string | no | Anything a person must know before releasing this app, shown in the release summary. |

## `toolchain`

| Field | Type | Meaning |
| --- | --- | --- |
| `node` | string | Node.js version, for example `"22"`. Empty skips Node. |
| `python` | string | Python version, for example `"3.12"`. Empty skips Python. |
| `rust` | boolean | Install stable Rust with the platform's target. |
| `rust_targets` | string | Extra Rust targets, comma separated, for example `wasm32-unknown-unknown`. |
| `rust_cache` | array of strings | Cargo workspaces to cache, for example `["src-tauri"]`. |
| `go` | string | `"go.mod"` to take Go's version from the app's go.mod, a version, or empty. |
| `linux_packages` | string | apt packages for the Linux build, space separated. Empty means Tauri 2's prerequisites: `libwebkit2gtk-4.1-dev libayatana-appindicator3-dev librsvg2-dev libxdo-dev patchelf`. A list that names no webkit2gtk package is added to these; a list that names one is taken as it is. An app with no window (`windows_start_check` `off`) keeps its own list as written. |
| `windows_msvc` | boolean | Put the MSVC developer environment on PATH for the Windows build. |
| `pip_cache_macos` | boolean | Default false. True keeps pip's locally built wheels (`$PIP_CACHE_DIR/wheels`) between macOS builds, for apps whose `setup.macos` makes pip build a package from source (opencv with `PIP_NO_BINARY`). The cache key is the app, the platform, the Python version, a hash of `setup.macos` and a hash of the app's `requirements*.txt`, `constraints*.txt` and `pyproject.toml` files; a change to any of them builds again. pip itself reuses a cached wheel only for the same package version, so an older cache restored as a fallback never puts a different opencv in a build. The app's own install must not pass `--no-cache-dir`. With `build_cache` set, the key also holds the build cache's hash. |
| `build_cache` | object | Optional. `paths`: folders in the app checkout that the build makes and reuses when they are there, for example `["backend/.lgpl-ffmpeg"]`; `key_files`: the files in the app checkout whose contents decide what is in them, for example the script that builds the folder. Both are required, non-empty, and plain relative paths (no `..`, globs or variables). On every platform the folders are restored before the build only on the exact key (`formcompiler-build-<app>-<platform>-<runner>-<hash of key_files>`) and saved after it, also when it failed or timed out. A key file missing from the checkout stops the build. |

## `build`

| Field | Type | Meaning |
| --- | --- | --- |
| `mode` | `"contract"` or `"commands"` | `contract` runs the app's launcher: `./<cli> install <install_args>`, `./<cli> install-desktop`, `./<cli> desktop build --config <file>` (or `call <cli>.bat ...` under cmd). `commands` runs `macos`, `linux` and `windows` instead. |
| `cli` | string | The launcher name for `contract`. |
| `install` | boolean | Run `<cli> install` (`contract` only). |
| `install_args` | string | Arguments for install, for example `--lite`. |
| `install_desktop` | boolean | Run `<cli> install-desktop` (`contract` only). |
| `windows_shell` | `"cmd"` or `"bash"` | How Windows runs the build: cmd runs `<cli>.bat` or the `windows` commands as a cmd script; bash runs them in Git Bash. |
| `macos`, `linux`, `windows` | string | The build commands for `commands` mode. They may use `$FORMCOMPILER_CONFIG_ARG` (`--config <file>` or empty), `$FORMCOMPILER_TAURI_CONFIG`, `$FORMCOMPILER_VERSION`, `$FORMCOMPILER_PLATFORM`, `$FORMCOMPILER_OS` (`macos`, `linux`, `windows`), `$FORMCOMPILER_ARCH` (`aarch64`, `x64`, `x86`) and `$FORMCOMPILER_TRIPLE` (the Rust target triple); under cmd as `%NAME%`. |
| `tauri_config` | string | Extra Tauri config merged into `--config`: inline JSON or a path in the app repo. |

## `extras`

Each extra is a job on its own runner with the app checked out at the compile commit.

Every app with an Android build has one extra named `android`: `ubuntu-24.04`, `experimental` true, Node 22, Java 17, the Android SDK, Rust with `aarch64-linux-android`, Python 3.13 for a Python engine or `go` for a Go server, `run` `setup/build_android "$FORMCOMPILER_VERSION"` and `artifacts` `release-dist/*.apk`. The app's own script installs the NDK it pins, builds `<app>-<version>-android-arm64.apk` with `minSdk` 34, and fetches FFmpeg and the other formai-binaries programs for `aarch64-linux-android` at build time. An extra stays `experimental` until its APK builds well, then the entry sets it to `false`.

After the extras, the `android check` job runs that APK on an emulated Android 14 tablet with formai-binaries' [`android-emulation-engine`](https://github.com/nodemode-dev/formai-binaries/tree/main/android-emulation-engine) when the engine has a profile for the app (`apps/<app>.json` there, named as the entry here). The report is in the job summary and in the artifact `android-report-<app>`. A fault is a warning: no release waits for this job or fails on it.

When the `run` of an `experimental` extra fails and its last 200 lines name a download or network fault, the job runs it again, up to three tries in all, after 1 and then 4 minutes. Every try starts from a clean checkout: tracked files are reset and everything else in the app folder is deleted. Another try starts only when it can end within 36 minutes of the first one's start.

When an `experimental` extra still fails, the release is made without its files and the run stays green, so GitHub shows no **Re-run failed jobs**. The last job, `optional files`, then puts a warning on the run and the steps in its summary: once the run has ended, press the re-run icon on that one job, or run `gh run rerun --job <job id> --repo nodemode-dev/formcompiler`. GitHub runs that job again and every job that needs it: `android check`, `release files` and `draft release`. The other builds come from the first attempt's artifacts, and the draft gets all files, `SHA256SUMS.txt`, the attestation and its notes anew. It works for 30 days and only while the release is a draft; for a published one the `draft release` job stops and changes nothing. The re-run builds the same commit, so a fault in the app's own scripts needs a new commit or version.

| Field | Type | Meaning |
| --- | --- | --- |
| `name` | string | Short name, `[a-z0-9-]+`, unique in the app. |
| `runner` | string | For example `ubuntu-24.04` or `macos-latest`. |
| `experimental` | boolean | May fail without failing the release; tried again after a download or network fault. |
| `node`, `python`, `java`, `go` | string | Versions; empty skips. `java` installs Temurin. |
| `android` | boolean | Install the Android SDK, and sign with the family's release key when the `FORMAI_ANDROID_*` secrets are set (`FORMAI_ANDROID_KEYSTORE` is then a path to the keystore for the run; the debug key otherwise). |
| `rust_targets` | string | Rust targets to install, comma-separated (for example `aarch64-linux-android,wasm32-unknown-unknown`); empty with `rust: false` skips Rust. |
| `rust` | boolean | Install stable Rust. |
| `linux_packages` | string | apt packages. |
| `run` | string | Bash. `$FORMCOMPILER_VERSION` holds the version. |
| `artifacts` | array of strings | Globs of the files it releases. |

## `image`

| Field | Type | Meaning |
| --- | --- | --- |
| `name` | string | The image, for example `ghcr.io/nodemode-dev/form.md`. |
| `context` | string | Build context in the app repo, usually `.`. |
| `file` | string | Dockerfile path, usually `Dockerfile`. |
| `platforms` | string | For example `linux/amd64,linux/arm64`. |
| `build_args` | object | Build arguments; `{version}` in a value becomes the version and `{tag}` the release tag `v<version>`. |
| `tags` | array of strings | Tags pushed; same placeholders, for example `["{tag}", "latest"]`. |

## `updater`

| Field | Type | Meaning |
| --- | --- | --- |
| `tauri` | boolean | The app has Tauri's updater: formcompiler writes `latest.json` from the signed bundles (only when the updater key is set) and the publishing pipeline copies it to `<app>-updates` on publish, and to `<app>/updates/latest.json` in the download store. With `FORMCOMPILER_PUBLIC_BASE` set, its platform URLs are moved from the GitHub release to `<base>/<app>/<version>/<file>`. Betas never touch the update feed. |
| `tag_json` | boolean | Also write `latest.json` as `{"tag_name": "v<version>"}` on `<app>-updates`, for apps whose own update check reads that shape (form.md). Cannot be combined with `tauri`. |
| `files` | array of strings | Globs of release file names the publishing pipeline also copies to `<app>-updates` (for example `install.sh`, `*.AppImage.zsync`). |

## `catalog`

The fields of the app's product entry in FormPortal's catalogue (`catalog/schema/apps.schema.json` in formportal): `id`, `name`, `kind`, `summary`, `identifier`, `licence`, `state` (`prelaunch`, `public` or `live`) and optional `project_extensions`; plus `minimum_os` (`{"macos": "", "windows": "", "linux": ""}`) written into every artifact of that platform. `repository` is taken from the top level. `id`, `name`, `kind` and `summary` follow formportal's `catalog/products.json` where the app is listed there; `identifier` is the app's real bundle identifier from its `tauri.conf.json`. Artifact and skills URLs are the app repository's release download URLs (`https://github.com/<repository>/releases/download/v<version>/<file>`), or `<FORMCOMPILER_PUBLIC_BASE>/<app>/<version>/<file>` when that variable and the rest of the download store's variables are set; with `catalog.py build --asset-origin github` a public repository keeps the release URLs and a private one uses the store, and each release entry records which in `origin` (`github` or `store`); `file`, `bytes` and `sha256` are the same either way. The catalogue reads every enabled entry's `repository` and takes its releases tagged `v<version>`; each listed release's `SHA256SUMS.txt` is downloaded from the release, or, with `catalog.py build --sums-dir DIR`, read from `DIR/<app>/<version>/SHA256SUMS.txt` (the copy the publishing pipeline verified), where a missing or empty file stops the build; a stable channel is the newest published release with no prerelease part, a beta channel the newest prerelease above it. A stable channel's history is its four newest earlier stable releases and nothing older, so the catalogue lists five versions of an app at most; an older release is no longer listed, so the publishing pipeline neither checks nor copies it, and it is downloaded from the app repository's own release page. A version listed in `yanked.json` (written by the yank workflow) is left out of every channel and history. A private repository's releases are left out as well: `catalog.py build` asks `GET /repos/<repository>` once for every repository that has a release and lists a release only when its repository is public (`private` false; a missing field counts as private, and an API error stops the build), so a release published before an app's launch stays out of FormPortal and formai.tools until the repository is made public. The product is still listed, with no channels, as an app with no release is, and the run prints a notice naming the repository. A dry run with `--releases FILE` asks nothing and lists what the file holds. The publishing pipeline refuses to publish a catalogue that loses every release of an app the store's catalogue lists today unless those versions are yanked, so a release that was already listed before its repository was found private must be yanked to leave, and its row removed from `yanked.json` when the app is released. The catalogue also gives each product `agents` (`{"mcp": bool, "skills": bool}`, from the registry's `agents`) and each release whose files include them `agents.manifest` and `agents.skills` (`file`, `url`, `bytes`, `sha256` from `SHA256SUMS.txt`).

## `agents`

| Field | Type | Required | Meaning |
| --- | --- | --- | --- |
| `skills` | string | yes | The app's skills folder, relative to its repository root, usually `.claude/skills`; empty when it has none. Each folder in it with a `SKILL.md` is one skill. |
| `mcp` | boolean | yes | The app has an MCP server agents can use. |
| `mcp_launch` | object | no | How an installed copy starts its stdio MCP server. Either `{"binary": "<program name>", "args": []}`, a plain program name such as `formvfx-engine` that FormPortal looks for inside the installed app on every system (`Contents/MacOS` on macOS, `usr/bin` in a Linux package, `<name>.exe` on Windows), or `{"command": "<path>", "args": []}`, a path relative to the folder holding `form-app.json`. Exactly one of the two. Only with `mcp` true. `form-app.json` carries it as `agents.mcp.binary` or `agents.mcp.command`, with `args`. When the registry leaves it out, `agents.py build` takes the same object from the app repository's own `agents/manifest.json` (`mcp.launch`), checked by the same rules, so an app can say how to start its server in its own repository; the registry's wins where both are set. With neither, the release still goes out, with a warning annotation, and its `form-app.json` says `available` alone, which FormPortal and FormMCP cannot start. The catalogue carries the registry's object too (`products[].agents.mcp_launch`), so FormPortal can start an app that was installed before its `form-app.json` named a program; the registry's line must therefore work with releases that are already out. |
| `mcp_contract` | boolean | no | `true` once the app's releases keep the MCP launch contract below: a release with no launch line, or whose program does not answer, then stops. Left out, the same findings are warnings. |

### The MCP launch contract

One command starts any Form app's MCP server on standard input and output: `<program> run mcp`. `<program> mcp` and `<program> --mcp` do the same and always will.

1. One program inside every desktop package serves MCP: the bundled engine where the app has one, else the app's own program.
2. `run mcp`, `mcp` and `--mcp` start it, before anything opens a window, a port or the network.
3. Standard output carries only the protocol. Logs go to standard error or a file.
4. `initialize` and `tools/list` answer with no window open and no network, within 10 seconds. A tool that needs the window opens the app or returns an error result that says so.
5. `<program> run mcp --check` prints one JSON line, `{"app", "version", "tools", "transports"}`, and exits 0.
6. The app names the program in its own `agents/manifest.json`, `mcp.launch`, `{"binary": "<program>", "args": ["run", "mcp"]}`, written by its agents sync from the code.
7. The release proves it: `scripts/mcp_smoke.py` finds the program in the package the desktop job just built, starts it with an empty home folder and no display, asks `initialize` and `tools/list`, and compares the number of tools with `agents/manifest.json`. It warns, or stops the release where `mcp_contract` is true. `python3 scripts/mcp_smoke.py --app-dir APP --command PROGRAM run mcp` checks any command line by hand.

In the release job, after the app's own `assets` and before `SHA256SUMS.txt`, `scripts/agents.py build` writes two files from the app's checkout at the compile commit, and `scripts/agents.py check` refuses the release if either is wrong:

- `<app>-skills-v<version>.zip`: every skill folder under `skills`, at the top of the archive (`<skill>/SKILL.md`, `<skill>/references/...`), with `__pycache__`, `node_modules`, `.git`, `.DS_Store` and `.pyc` left out. Entries are sorted and dated 1980-01-01, so the same tree always gives the same bytes. A symbolic link that leaves the skills folder stops the release.
- `form-app.json`, format_version 2:

```json
{
  "format": "form-app",
  "format_version": 2,
  "id": "formvis",
  "app": "formvis",
  "name": "FormVis",
  "version": "1.97.2",
  "repository": "nodemode-dev/formvis",
  "tag": "v1.97.2",
  "commit": "<the compile commit>",
  "agents": {
    "mcp": {"available": true},
    "skills": {
      "file": "formvis-skills-v1.97.2.zip", "bytes": 173571, "sha256": "<hex>", "root": ".claude/skills",
      "skills": [{"folder": "formvis-harness", "name": "formvis-harness", "description": "<from SKILL.md>", "files": 21}]
    }
  }
}
```

`agents.mcp` gains `binary` or `command`, and `args`, when the registry sets `mcp_launch` or the app's `agents/manifest.json` sets `mcp.launch`; `agents.skills` is left out when `skills` is empty. `repository`, `tag` and `commit` name the release the file belongs to: the publish job attests this file beside `SHA256SUMS.txt`, and the publishing pipeline reads `app`, `version` and `repository` from it and requires them to match the release it is feeding, so an attested manifest cannot be reused under another version. Version 1 of this file (`agents.mcp.command` required) is still read by FormPortal.
