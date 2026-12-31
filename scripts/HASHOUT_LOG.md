# HASHOUT_LOG · pipeline · formcompiler

Living log of all comment content, explainers, rationale, TODOs and removed code for the pipeline (the scripts, the workflows and the caller template). The source files stay comment-free per dev-rules `sub-skills/hashout-log/SUB-SKILL.md`; everything they would have said lives here, indexed. Read this first, then edit code surgically.

Current build version: v0.39.2
Last updated: 2026-12-30 · v0.39.2 changes only the registry: FormCAD uses Tauri's updater from its 1.5.0 (#formcad-updater)
Last updated: 2026-12-30 · v0.39.1 changes only the registry: FormBench gets an experimental android extra that runs its own setup/build_android from formbench 0.16.0, and its state is live (#formbench-android)
Last updated: 2026-12-29 · v0.39.0: adaptor.yml also proposes the FormBench section of the apps' READMEs, and its target input is resolved in the first job (#adaptor-readmes); FormBench's entry describes FormBench 0.15.0 (#formbench-0-15)
Last updated: 2026-12-29 · v0.38.3: FormLingo's recipe builds FFmpeg from source and attaches its source archive. FormLingo 0.17.1's `install-desktop` runs `setup/build_lgpl_av`, which needs nasm and pkg-config on macOS and Linux; the three fields (`setup.macos`, `linux_packages`, `assets`) and `build_cache` are FormAT's. Merge this before FormLingo is released
Last updated: 2026-12-29 · v0.38.3: the Gradle mirror no longer leaves out `com.google.android:annotations`, which only Maven Central holds (#gradle-maven-mirror)
Last updated: 2026-12-25 · v0.38.2: fixes to the gate, the Flatpak bundle, the update feed after a yank, release notes and who gets the updater key (#gate-fixes)
Last updated: 2026-12-24 · v0.38.1: an optional extra tries again after a download fault, and a release without its file says how to build only that part (#extra-retry)
Last updated: 2026-12-24 · v0.38.0: the APK of a release is run on an emulated Android device, as a report (#android-check)
Last updated: 2026-12-23 · v0.37.2: the binaries workflow builds FormCAD's BIM worker too (#binaries-bim)
Last updated: 2026-12-22 · v0.37.1: the portable Windows zip carries an engine named only on an app's build line, is whole or not there, and is refused when it is well under the installer's size (#portable-engine)
Last updated: 2026-12-21 · v0.37.0 releases the three entries logged "after v0.36.1" (left as written; v0.36.2 came in between) and the one logged "after v0.36.2"
Last updated: 2026-12-21 · after v0.36.2: the Windows start check waits for the engine's address, so a splash over a stuck engine no longer passes (#start-engine-address)
Last updated: 2026-12-21 · after v0.36.2: the Python extension files in a Windows engine folder are signed, and a Windows release with no signing set up stops (#sign-pyd)
Last updated: 2026-12-21 · after v0.36.2: the MCP launch contract, 22 apps name their program, the catalogue carries the line, and every desktop build starts its MCP server (#mcp-contract)
Last updated: 2026-12-21 · after v0.36.2: Linux packages come from the fastest mirror measured on the runner, through one action every repository uses (#linux-packages)
Last updated: 2026-12-21 · v0.36.2: FormSlot's android extra attaches its Termux program (#formslot-android)
Last updated: 2026-12-20 · v0.36.1: FormCut's form-app.json names its MCP program, and an app can name its own (#mcp-launch-own)
Last updated: 2026-12-19 · v0.36.0: a stable channel's history is its four newest earlier releases and nothing older (#history-four)
Last updated: 2026-12-18 · v0.35.4: apt fetches over IPv4, retries, and tries the whole install three times (#apt-ipv4-retry)
Last updated: 2026-12-18 · v0.35.3: FormDeck's catalogue id is formdeck (#formdeck-id)
Last updated: 2026-12-16 · v0.35.2: an android extra's Gradle asks Google's Maven Central mirror first, so a 429 from Maven Central no longer stops the Chaquopy plugin lookup (#gradle-maven-mirror)
Last updated: 2026-12-16 · v0.35.1: every Mac build keeps one rustc on PATH, so an app's desktop check does not stop on the Intel image's second rustc (#one-rustc)
Last updated: 2026-12-15 · v0.35.0: the Android suite: every Form app but FormBench and FormSlot gets an experimental android extra (#android-extras), Android extras sign with the family's release key (#android-release-key), FormCut's phone extras are replaced by its Android build (#formcut-android), mcp_launch can name a program and nine apps use it (#mcp-binary, #mcp-launch-apps), and every skills pack is read from .claude/skills (#skills-claude)
Last updated: 2026-12-14 · v0.34.8 changes only the registry: FormMark is registered and live, from its own apps/formmark.json at 0.14.0; no pipeline file changed
Last updated: 2026-12-14 · v0.34.7 changes only the registry: FormAnything is registered and live, from its own apps/formanything.json at 0.11.0; no pipeline file changed
Last updated: 2026-12-14 · v0.34.6 changes only the registry: formpdf gains an experimental android extra that runs its own setup/build_android from formpdf 0.72.0; no pipeline file changed
Last updated: 2026-12-14 · v0.34.5 changes only the registry: FormLingo is registered and live, from its own apps/formlingo.json at 0.12.1; no pipeline file changed
Last updated: 2026-12-12 · v0.34.4: MacPorts compiles the ports it has no Intel package for, instead of stopping (#macports-build-missing)
Last updated: 2026-12-12 · v0.34.3: Intel Mac builds can take ready-built libraries from MacPorts, and FormWav does (#intel-macports)
Last updated: 2026-12-12 · v0.34.2: the notary step skips the DMG script's leftover working image (#dmg-work-image)
Last updated: 2026-12-11 · v0.34.1: a Windows build has 60 minutes for its Build step and 76 for the job, so FormEncoder's cold Windows build fits (#windows-60)
Last updated: 2026-12-10 · v0.34.0: every Linux package is checked for its menu entry and icon (#linux-menu-entry)
Last updated: 2026-12-10 · v0.33.3 changes only the registry: FormAvatar's notes is empty, because notes is a shell command and v0.33.1 had put a sentence there that bash could not run; no pipeline file changed, so no new entry below; 2026-12-10 · v0.33.2 changes only the registry: the six entries that build OpenCV from source on macOS write a scikit-build<1 build constraint in setup.macos (OpenCV's setup.py calls skbuild.cmaker.CMaker, gone in scikit-build 1.0.0), FormSocial gets windows-x64 from its 0.6.0, and FormAvatar, FormDepth and FormSocial set portable.windows on; no pipeline file changed, so no new entry below; 2026-12-09 · v0.33.1 changes only the registry: FormAvatar and FormSocial are registered and live, FormSocial in commands mode for macOS and Linux only because its desktop script refuses Windows, and FormDepth goes live; no pipeline file changed, so no new entry below
Last updated: 2026-12-09 · v0.33.0: the portable Windows zip is on by default for every entry with a Windows platform and no zip of its own, optional when left at the default (#portable-default)
Last updated: 2026-12-09 · v0.32.1 releases the entry headed "after v0.32.0" (heading left as written): the portable zip keeps portable in its release name (#portable-name)
Last updated: 2026-12-08 · v0.32.0: any Tauri app can release a portable Windows zip with `portable.windows` in its entry; FormMorpheus turns it on (#portable-windows)
Last updated: 2026-12-08 · v0.31.1: a Linux build with no .deb no longer fails its flatpak job, and FormCut's .deb is a release file so its Flatpak can be made (#flatpak-no-deb)
Last updated: 2026-12-08 · v0.31.0 releases the entry headed "after v0.30.0" (heading left as written): every Linux release also ships a Flatpak, made from its deb on Flathub's GNOME runtime, listed under the catalogue's `packages` (#flatpak)
Last updated: 2026-12-05 · v0.30.0 changes only the registry: `apps/formchem.json` lists `.fcdb` beside `.fchem` in `project_extensions`; no pipeline file changed, so no new entry below
Last updated: 2026-12-05 · v0.29.0 releases the entry headed "after v0.28.0" (heading left as written): FormChem and FormShot are registered in contract mode for all four platforms, live from their first entries, drafts on their public repositories (#formchem-formshot)
Last updated: 2026-12-05 · v0.28.0 releases the entry headed "after v0.27.0" (heading left as written): FormBlocks is registered in contract mode for all four platforms, live from its first entry, a draft on its public repository (#formblocks)
Last updated: 2026-12-05 · v0.27.0 releases the entry headed "after v0.26.0" (heading left as written): FormDepth is registered in contract mode for all four platforms, a draft on its private repository (#formdepth)
Last updated: 2026-12-01 · v0.26.0 releases the three entries headed "after v0.25.1" (headings left as written): FormLedger and FormCite are registered for the Group 8 launch, and FormREC's entry has its display name and its 0.10.0 build (#formledger, #formcite, #formrec-0-10)
Last updated: 2026-11-26 · formDAM's Linux AppImage is a release file (v0.25.1, #formdam-appimage)
Last updated: 2026-11-25 · FormSlot's Linux .zip is a release file (#formslot-linux-zip); adaptor.yml keeps a plan's hidden files in the artifact, so form.ext's `.claude/skills/HOSTS.md` reaches the propose job (#adaptor-hidden-files) (v0.25.0)
Last updated: 2026-11-25 · adaptor.yml's plan line has its space back between `plan` and `--target` (v0.24.2, #adaptor-plan-line)
Last updated: 2026-11-25 · adaptor.yml proposes with whichever release credential the environment holds, the App or the write token (v0.24.1, #adaptor-credential)
Last updated: 2026-11-26 · formadaptor's targets get their pull requests from here: adaptor.yml plans without a secret and proposes with the release App, which now also holds Pull requests, read and write (v0.24.0, #adaptor)
Last updated: 2026-11-25 · v0.23.0 releases the three entries headed "after v0.22.0" (headings left as written): FormSubstrate and FormSlot are registered and switched on, and FormNET's entry names its skills and MCP server (#formsubstrate, #formslot, #formnet-agents)
Last updated: 2026-11-23 · FormRig and FormCraft are registered in contract mode for all four platforms, drafts on their private repositories (v0.22.0, #formrig, #formcraft)
Last updated: 2026-11-21 · FormMorpheus is registered and FormPublisher is switched on, both in commands mode for all four platforms, drafts on their private repositories (v0.21.0, #formmorpheus, #formpublisher-on)
Last updated: 2026-11-20 · the catalogue's `notes` for a release is its What's new text when the release page has one, the page's address otherwise (v0.20.0, #notes-text)
Last updated: 2026-11-19 · the binaries workflow builds, signs and drafts FormCAD's kernel and mesher workers here, with the signing values formcompiler already holds (v0.19.0, #binaries)
Last updated: 2026-11-19 · v0.18.0 releases the two entries below headed "after v0.17.2" (headings left as written), and the Windows and Linux job limit is 56 minutes, was 49, so the 6-minute start check cannot run a full build out of time (#job-56)
Last updated: 2026-11-19 · every Windows build is installed, started, closed and started again on its runner, reported and not yet a gate (after v0.17.2)
Last updated: 2026-11-19 · the gate waits up to 45 minutes for the app's checks, and a run refused at the gate does not hold its commit (v0.17.2)
Last updated: 2026-11-19 · the watch keeps a record of every release run it has seen or started and builds a commit once (v0.17.1)
Last updated: 2026-11-19 · the registry entries match the app repositories (FormCel's and FormTxt's skills and MCP server, FormDeck's name, FormPortal's identifier, six owner notes), the gate keeps the x.yy.z version rule, a folder link that leaves a skills folder stops the release, the documents match the tree (v0.17.0; the seven entries above the v0.16.1 entry that say v0.16.0 were logged under the number this work was first prepared for and ship in v0.17.0); 2026-11-19 · FormCAD is registered in contract mode for all four platforms, a draft on its private repository (v0.16.1); 2026-11-18 · every app back on apple signing, Mac build time for Apple, the bounded disk image wait (v0.16.0); 2026-11-18 · FormTray back on apple signing, the first notarized build with the API key (v0.15.1); 2026-11-18 · notarization with an App Store Connect API key, and the build job in the signing environment (v0.15.0); 2026-11-17 · the three early releases are yanked so the pipeline publishes a catalogue without them (v0.14.5); 2026-11-17 · a private repository's releases stay out of the catalogue (v0.14.4); 2026-11-16 · the Notary check: a Mac build under apple falls back to the Developer ID signature for a run in which the notary refuses the account (v0.14.3); 2026-11-13 · the Intel wheel downloads retry a reset connection too (--retry-all-errors) (v0.14.2); 2026-11-13 · signing.macos developer-id: the Developer ID signature without notarization, used by FormCel, FormTxt and FormTools while Apple refuses notarization (v0.14.1); 2026-11-13 · FormTxt builds deb and AppImage on Linux, not rpm, whose packaging hung past the 40-minute limit (v0.14.0); 2026-11-13 · on Windows the py launcher picks the recipe's Python (PY_PYTHON, PY_PYTHON3), not the newest on the runner (v0.13.9); 2026-11-13 · FormTools is registered in contract mode after FormPath and FormDesign, for all four platforms (v0.13.8); 2026-11-12 · the Intel wheel manifest adds onnxruntime 1.31.0 for Python 3.14 and 1.30.0 for Python 3.12; an app's build venv is not formcompiler's Python, so a wheel must match the app's interpreter and pin (v0.13.7); Intel Mac builds also look for wheels at storage.googleapis.com/formai-dl/deps/macos-x64/ (dl.formai.studio routes only release prefixes to the bucket) (v0.13.6); 2026-11-11 · every app with a Mac build builds for Intel Macs, and the registry check refuses one that does not (v0.13.5); 2026-11-11 · FormWav builds for Intel Macs too (v0.13.4); 2026-11-11 · a malformed tick runs listing keeps the clock; the tick survival tests; the FormRec note names 0.9.0 (v0.13.3); 2026-11-11 · FormPublisher is registered, disabled until its repository has code (v0.13.2); 2026-11-10 · the FormRec entry's record and CHANGELOG match its merged registry file (v0.13.1); 2026-11-10 · a tick's data error costs one summary line, not the loop (v0.13.1); 2026-11-10 · FormRec is registered after FormCut's build shape (v0.13.0); 2026-11-10 · releases without hand starts: the tick (v0.12.3); 2026-11-09 · FormCut and Format cache their LGPL FFmpeg (v0.12.2); 2026-11-09 · Intel Mac builds get 70 minutes (v0.12.1); 2026-11-08 · form.ext is registered and built in commands mode (v0.12.0); 2026-11-06 · FormCut builds for Intel Macs too (v0.11.0); 2026-11-06 · FormCut builds on the default Apple Silicon runner (v0.10.0); 2026-11-05 · the Stage step's platform survives MSVC's environment (v0.9.9); 2026-11-05 · signed zips are moved before their temporary folder is deleted (v0.9.8); 2026-11-05 · windows signing check workflow (v0.9.7); 2026-11-05 · signtool /v /debug, so a failed Windows signing shows Azure's answer (v0.9.6); 2026-11-05 · README status and badge (v0.9.5); 2026-11-04 · Linux rpm and zsync (v0.9.4); 2026-11-04 · macOS setup ignores Homebrew for OpenCV (v0.9.3); 2026-11-03 · releases on the app repositories (v0.9.0); 2026-11-03 · the private publishing pipeline (v0.8.0); 2026-11-03 · release file names (v0.7.1); 2026-11-03 · build minutes: hourly watch, 49-minute jobs, per-app Rust cache, macOS pip wheel cache, notarization in parallel, FormPortal's installers (v0.7.0); 2026-11-02 · formnet is formNET (v0.6.9); 2026-11-02 · formnet registered (v0.6.8); 2026-11-02 · the watch sees drafts (v0.6.7); 2026-11-02 · Git Bash, the MSVC linker and staple retries (v0.6.6); 2026-11-02 · no globstar on macOS (v0.6.5); 2026-11-02 · the build step stops setting TAURI_CONFIG (v0.6.4); 2026-11-02 · command builds get the Tauri settings, beta MSI versions (v0.6.3); 2026-11-02 · FormPortal's notes name the store's update feed (v0.6.2); 2026-10-30 · the move to the nodemode-dev organisation (v0.6.1); 2026-10-30 · the build keychain, disk image signing and the family registry fixes (v0.6.0); 2026-10-28 · the download store, tag triggers, betas and yanks (unreleased); 2026-10-28 · the watch fails when the app token cannot read, feed.yml SC2012 (unreleased); 2026-10-26 · the test suite (tests/, v0.4.8); 2026-10-25 · FormPortal optional in the bundle README (v0.4.7); app-plus-FormPortal downloads (v0.4.6); catalogue history keeps every earlier major line (v0.4.2); form-app.json v2 and the skills archive (v0.4.0); copyright holder NodeAgentc, Inc. (v0.3.3, no script changed); formencoder's LAME source and delivery tools list (v0.3.2); macOS opencv without FFmpeg, LGPL PyAV for Format and formcut (v0.3.1)
Last updated: 2026-11-16 · every app signs with developer-id while Apple refuses notarization (v0.14.3); 2026-11-13 · the Intel wheel downloads retry a reset connection too (--retry-all-errors) (v0.14.2); 2026-11-13 · signing.macos developer-id: the Developer ID signature without notarization, used by FormCel, FormTxt and FormTools while Apple refuses notarization (v0.14.1); 2026-11-13 · FormTxt builds deb and AppImage on Linux, not rpm, whose packaging hung past the 40-minute limit (v0.14.0); 2026-11-13 · on Windows the py launcher picks the recipe's Python (PY_PYTHON, PY_PYTHON3), not the newest on the runner (v0.13.9); 2026-11-13 · FormTools is registered in contract mode after FormPath and FormDesign, for all four platforms (v0.13.8); 2026-11-12 · the Intel wheel manifest adds onnxruntime 1.31.0 for Python 3.14 and 1.30.0 for Python 3.12; an app's build venv is not formcompiler's Python, so a wheel must match the app's interpreter and pin (v0.13.7); Intel Mac builds also look for wheels at storage.googleapis.com/formai-dl/deps/macos-x64/ (dl.formai.studio routes only release prefixes to the bucket) (v0.13.6); 2026-11-11 · every app with a Mac build builds for Intel Macs, and the registry check refuses one that does not (v0.13.5); 2026-11-11 · FormWav builds for Intel Macs too (v0.13.4); 2026-11-11 · a malformed tick runs listing keeps the clock; the tick survival tests; the FormRec note names 0.9.0 (v0.13.3); 2026-11-11 · FormPublisher is registered, disabled until its repository has code (v0.13.2); 2026-11-10 · the FormRec entry's record and CHANGELOG match its merged registry file (v0.13.1); 2026-11-10 · a tick's data error costs one summary line, not the loop (v0.13.1); 2026-11-10 · FormRec is registered after FormCut's build shape (v0.13.0); 2026-11-10 · releases without hand starts: the tick (v0.12.3); 2026-11-09 · FormCut and Format cache their LGPL FFmpeg (v0.12.2); 2026-11-09 · Intel Mac builds get 70 minutes (v0.12.1); 2026-11-08 · form.ext is registered and built in commands mode (v0.12.0); 2026-11-06 · FormCut builds for Intel Macs too (v0.11.0); 2026-11-06 · FormCut builds on the default Apple Silicon runner (v0.10.0); 2026-11-05 · the Stage step's platform survives MSVC's environment (v0.9.9); 2026-11-05 · signed zips are moved before their temporary folder is deleted (v0.9.8); 2026-11-05 · windows signing check workflow (v0.9.7); 2026-11-05 · signtool /v /debug, so a failed Windows signing shows Azure's answer (v0.9.6); 2026-11-05 · README status and badge (v0.9.5); 2026-11-04 · Linux rpm and zsync (v0.9.4); 2026-11-04 · macOS setup ignores Homebrew for OpenCV (v0.9.3); 2026-11-03 · releases on the app repositories (v0.9.0); 2026-11-03 · the private publishing pipeline (v0.8.0); 2026-11-03 · release file names (v0.7.1); 2026-11-03 · build minutes: hourly watch, 49-minute jobs, per-app Rust cache, macOS pip wheel cache, notarization in parallel, FormPortal's installers (v0.7.0); 2026-11-02 · formnet is formNET (v0.6.9); 2026-11-02 · formnet registered (v0.6.8); 2026-11-02 · the watch sees drafts (v0.6.7); 2026-11-02 · Git Bash, the MSVC linker and staple retries (v0.6.6); 2026-11-02 · no globstar on macOS (v0.6.5); 2026-11-02 · the build step stops setting TAURI_CONFIG (v0.6.4); 2026-11-02 · command builds get the Tauri settings, beta MSI versions (v0.6.3); 2026-11-02 · FormPortal's notes name the store's update feed (v0.6.2); 2026-10-30 · the move to the nodemode-dev organisation (v0.6.1); 2026-10-30 · the build keychain, disk image signing and the family registry fixes (v0.6.0); 2026-10-28 · the download store, tag triggers, betas and yanks (unreleased); 2026-10-28 · the watch fails when the app token cannot read, feed.yml SC2012 (unreleased); 2026-10-26 · the test suite (tests/, v0.4.8); 2026-10-25 · FormPortal optional in the bundle README (v0.4.7); app-plus-FormPortal downloads (v0.4.6); catalogue history keeps every earlier major line (v0.4.2); form-app.json v2 and the skills archive (v0.4.0); copyright holder NodeAgentc, Inc. (v0.3.3, no script changed); formencoder's LAME source and delivery tools list (v0.3.2); macOS opencv without FFmpeg, LGPL PyAV for Format and formcut (v0.3.1)

### adaptor.yml · the apps' READMEs, and the target input in one place {#adaptor-readmes}
- refers-to: .github/workflows/adaptor.yml :: on.workflow_dispatch.inputs.target, jobs.targets (list), jobs.plan; docs/ACCOUNTS.md :: The adaptor workflow and formadaptor's targets; formadaptor scripts/propose.py :: chosen, next_readmes
- kind: feature
- logged: v0.39.0 · 2026-12-29

formadaptor now also writes the FormBench section of the 47 app READMEs. Which apps are next is known only after a look at GitHub and formai.tools, so `propose.py matrix` decides it and gets the run's read-only `GH_TOKEN`; the plan, changed and propose jobs take the rows as they take any target's.

The input used to be compared in every step of `plan` (`inputs.target == '' || inputs.target == matrix.name`), with one job started per target only to do nothing. `readme` names several rows, so that test cannot hold. The input goes to `matrix --target` and the matrix holds only what was asked for; the tests in the steps are gone. A name that does not exist now fails the first job instead of giving a green run that did nothing.

`matrix` is read into a variable before it is written to `GITHUB_OUTPUT`: a command that fails inside `echo "matrix=$(...)"` does not fail the step.

formadaptor's `main` must have `matrix --target` first, or this step stops at "unrecognized arguments". The other order is safe: formadaptor without the argument behaves as before.

Run on 2026-12-29: the `run:` texts of this file, read from the YAML, with bash, against local copies of the 47 repositories and a local stand-in for GitHub's API and formai.tools; six runs, 47 pull requests, a seventh run found all 47 in step. Not run: the `uses:` actions, the credential steps and the generator targets.

### apps/formCAD.json · FormCAD's updater {#formcad-updater}

- refers-to: apps/formCAD.json :: `updater.tauri` · scripts/tauri_config.py :: `updater_endpoint` · formCAD src-tauri/src/updates.rs
- kind: registry (formCAD issue #75: installed copies never heard of a new version)
- logged: v0.39.2 · 2026-12-30

FormCAD 1.5.0 has Tauri's updater plugin, with an empty `pubkey` and the endpoint `https://dl.formai.studio/formCAD/updates/latest.json`, which is what `updater_endpoint` makes from the base and the app's name. With `updater.tauri` true its builds get the key, the signed update files and `latest.json`. An app built while this was false offers its download page instead of Update, so this has to be on `main` before 1.5.0 is built. No earlier FormCAD has the plugin, and none of them reads the feed.

Seen: `registry.py check` and the tests. Not seen: a release run with the updater files.

### apps/formbench.json · FormBench's Android build, and its state {#formbench-android}
- refers-to: apps/formbench.json
- kind: feature
- logged: v0.39.1 · 2026-12-30

v0.35.0 gave every Form app but FormBench and FormSlot an android extra, because FormBench had no Android project. It has one from 0.16.0, after FormCel's: Chaquopy with Python 3.13, pydantic-core built with maturin by `setup/android_wheels.py`, no wasm target. The row is FormCel's without that target. A release of an older FormBench has no `setup/build_android`, so the job would fail and, being experimental, be left out.

`state` was `prelaunch` until the owner said FormBench is released (2026-12-30).

Not run: the job itself. The Android SDK's licence was not accepted outside GitHub, so no APK was built; the Kotlin was compiled against AOSP's classes, and the engine's Android start was run on Linux with a stand-in for the phone. formai-binaries' android-emulation-engine has no profile for FormBench yet, so `android check` skips it.

### apps/formbench.json · FormBench as it is at 0.15.0 {#formbench-0-15}
- refers-to: apps/formbench.json; tests/test_app_repo_releases.py :: test_the_manifest_names_its_release
- kind: fix
- logged: v0.39.0 · 2026-12-29

The entry was written for FormRanker 0.7.0 and never built. The identifier is the one in the app's `tauri.conf.json`, which the Flatpak id and FormPortal's search for an installed copy both use; `kind` and `summary` are FormPortal's product row, as docs/REGISTRY.md asks. `skills` and `mcp_launch` are new: the frozen engine answers `formbench-engine run mcp`, the family's form, and `mcp` and `--mcp` as well. `mcp_contract` stays out until a release has shown it on macOS and Windows too; until then a server that does not answer is a warning.

`build.mode` stays `commands`. `formbench.bat` has no `install` or `install-desktop`, so contract mode would open two command windows on Windows and build nothing. `linux_packages` and `artifacts` are empty for the defaults, which add patchelf; nothing in the app links OpenSSL.

`minimum_os` is macOS 14, though the app's own config says 12: the app pins cryptography 50.0.2, whose Intel wheel is the one in `deps-macos-x64.json`, built for macOS 14. cbor2, which webauthn needs, has no Intel Mac wheel in any version webauthn accepts, so pip builds it there with the runner's Rust; that build was run on Linux only.

Run on 2026-12-29, on Ubuntu 24.04 with Python 3.13, from a copy of the app at f4e8c71: `run_build.py` with this entry's Linux command made the deb and the AppImage; `mcp_smoke.py` got 64 tools from the engine in the deb, as many as `agents/manifest.json` names, with each of the three forms; `run mcp --check` printed its line; `stage.py`, `linux_desktop.py`, `agents.py build` and `check` and `notes.py` passed; the packaged app started under Xvfb, its engine answered and ended with it. `portable.py` laid out the zip from placeholder programs, with the app at b182fbe. Not run: macOS, Windows, signing, the Flatpak and GitHub. The test above now makes a skill folder, because the entry names one.

### release.yml, docs/REGISTRY.md, README.md · an optional extra tries again, and a missing file says how to get it {#extra-retry}
- refers-to: .github/workflows/release.yml :: jobs.extras Run, jobs.optional-files (new) · docs/REGISTRY.md :: extras · README.md :: Quick Start
- kind: fix (the owner, 2026-12-24: FormMorpheus's Android build failed and, being optional, there was no way to re-run only that step)
- logged: v0.38.1 · 2026-12-24

What happened. FormMorpheus 1.1.1's `setup/android_wheels.py` got 429 from Maven Central for some minutes. The extra is `continue-on-error`, so the run was green, GitHub offered no Re-run failed jobs, and the release went out without its APK. The Gradle mirror (#gradle-maven-mirror) does not reach a script's own downloads.

The retry. Only for `experimental` extras (`TRIES`), only when the last 200 lines match `FAULTS`, at most three tries, waits of 60 and 240 seconds. A compile error would end the same way three times, so it stops at once and says why. `FAULTS` is folded YAML: the space the fold leaves before each `|` is taken out in the script. The checkout is reset and cleaned between tries because the apps' `setup/build_android` clear only part of `android/staged`: they keep a `node_modules` or a `venv` that exists, also a half-installed one, and formMCP's clones FormSlot into a folder that would still be there. `.formcompiler` is kept, it holds the local action; Gradle's, Cargo's and npm's caches in the home folder stay. The signing key is in `RUNNER_TEMP`, outside the checkout, and is removed after the last try as before.

The time. A job that reaches `timeout-minutes` can end as cancelled, not failed, and `assemble` accepts only success or skipped, so a retry must never carry the job there. The first try has no new limit; later ones run under `timeout` and start only when ten minutes, and the length of the try before, still fit in the step's 36 minutes (2160 seconds), which leaves 13 of the job's 49 for the rest. The output goes to `tee` through a process substitution, not a pipe, so a daemon that keeps the output open cannot hold the step.

Why a plain re-run of one job is enough. GitHub runs that job and its dependents again and keeps the outputs of the other jobs. The artifacts of earlier attempts are there: GitHub's documentation says so, the pinned download-artifact takes the newest of each name in the run, and FormPath 0.76.0, whose run took three attempts for two Linux jobs (#linux-packages), was released with its macOS, Windows, Linux and Android files. `formcompiler-release-<app>` is uploaded with `overwrite`. `publish` refreshes a draft and refuses a published release, unchanged. So no second workflow and no way to add one file to an existing release, which would need its own signing of the checksums.

Why no red job at the end. A failing last job would bring the Re-run failed jobs button, but every release of an app whose APK does not build yet would look failed, against what `experimental` promises, the watch's record would hold the commit as failed (`ledger.state_of`), and it is not documented that the button takes a job that failed under `continue-on-error`. The report job is green, with a warning. It looks at the run's artifacts, not at job results, so it also sees a job that died before its Run step, and it reads with `actions: read` only.

Why not in the draft's notes: they are the release's public text, and the catalogue takes its What's new from them (#notes-text).

Not covered: a fault before the Run step (a checkout, the SDK setup) is not tried again by itself; the report names it all the same. A re-run of an old run whose draft has since been refreshed from a newer commit would take the draft back to the old one, as any re-run could before, so the summary says to do it only while the draft is the one the run made.

Checked: actionlint, the 550 tests, and both scripts taken from the YAML with stand-in commands (first try fails and the second works; all three fail; a compile error; no time left; a required extra; the file missing, missing after publishing, and there). Not run on GitHub.

### release.yml, docs/REGISTRY.md · the APK of a release is run on an emulated device {#android-check}
- refers-to: .github/workflows/release.yml :: jobs.android-check (new) · docs/REGISTRY.md :: extras · formai-binaries android-emulation-engine/
- kind: feature (the owner, 2026-12-24: an engine in formai-binaries that formcompiler uses to make sure the Android builds work)
- logged: v0.38.0 · 2026-12-24

An APK that built was the only thing known about it: no job installed or started one. The new job takes the `formcompiler-<app>-extra-android` artifact of the same run and hands it to the engine, which installs it unchanged on Android 14 and checks its start, window, exports, restart, background, keyboard and controls.

A report and not a gate, as the Windows start check began: `continue-on-error`, no job needs it, and a fault is a warning. The artifact is named `android-report-<app>` on purpose, because `assemble` downloads everything named `formcompiler-<app>-*` into the release.

The engine is checked out from formai-binaries' `main`, not from a pinned commit, since a new app profile should count at once. The job holds no secret and only `contents: read`, and it runs on its own runner, so nothing it runs can reach the signing jobs or the release files. An app without a profile there, or a release whose android extra failed, gets a notice.

actionlint and the 550 tests pass. Not run: the job on a GitHub runner.

### binaries.yml, docs/ACCOUNTS.md · the BIM worker is the third kind {#binaries-bim}
- refers-to: .github/workflows/binaries.yml :: inputs.kind, credential, build, assemble, publish; docs/ACCOUNTS.md :: The binaries workflow and formai-binaries
- kind: feature (extends #binaries)
- logged: v0.37.2 · 2026-12-23

FormCAD reads IFC with IfcOpenShell in a separate program under the GPL, which the app downloads as it does the kernel and the mesher. The kind `bim` differs in three values only: the tag `bim-<release>`, the archive name `bim-gpl-...` (the other two say `lgpl`, so the licence moved into the tag variable of the Stage step) and the record `bim-licence.json`. After the hello handshake the staged program runs `--selfcheck`, because its geometry plugins are loaded on first use: on macOS that proves the signed ones load. Assemble downloads about 700 MB of upstream sources for this kind.

Rehearsed on Linux with the workflow's own step texts: stage, hello, own check, notices, record, archive. macOS, Windows, signing and the release were not run.

### portable.py, registry.py, apps/formsubstrate.json, apps/formweb.json · the portable zip carries the engine, or there is no zip {#portable-engine}
- refers-to: scripts/portable.py :: `APPS`, `SMALLEST_SHARE`, `config_of`, `smallest_installer`, `write_zip`, `main` · scripts/registry.py :: `PORTABLE`, `PORTABLE_BUNDLE`, `validate` · apps/formsubstrate.json, apps/formweb.json :: `portable.bundle`, `notes_for_owner` · docs/REGISTRY.md :: `portable`
- kind: fix (nodemode-dev/formsubstrate#29: FormSubstrate 0.29.1 installed by FormPortal on Windows 11 closes with exit code 1; its folder holds Substrate.exe, LICENSE, NOTICE.md and THIRD-PARTY-NOTICES.txt and no engine)
- logged: v0.37.1 · 2026-12-22

FormPortal installs the portable zip on Windows. portable.py reads `tauri.conf.json` and `tauri.windows.conf.json`, but FormSubstrate and FormWeb name their engine only on the `tauri build --config` line in their `build_app.bat`, so that `cargo build` and `tauri dev` work with no frozen engine. The installers had it and the zips did not: FormSubstrate 0.29.1 is 2.3 MB against 25.7 MB, FormWeb 0.48.1 12.8 MB against 63.0 MB. `portable.bundle` in the registry repeats that line and is merged last. It is read from the registry file beside the script, not passed on the command line, so no JSON has to survive Git Bash's quoting. `portable_chosen` looks for `windows` only, so an entry with `bundle` alone stays optional.

FormEncoder 0.17.2's zip had another fault. Files of its FFmpeg archive are dated 1970, `zipfile` refuses a date before 1980, and `shutil.make_archive` raised after writing half the zip. The step ended in its warning, but the half zip kept its name and the artifacts glob released it: ffmpeg.exe and ffprobe.exe without their libraries, and no delivery tools. `write_zip` moves such dates to 1980 (`strict_timestamps=False`), writes under a name the glob does not match and gives the zip its name only when it is whole.

The size rule: over the 38 stable releases with a generated zip, a whole zip was 1.00 to 1.45 times its NSIS installer (LZMA packs tighter than deflate) and 0.96 to 1.04 times its .msi. The three bad ones were 0.09, 0.20 and 0.84 times the installer. So a zip under 0.9 of the smaller installer of the same build is refused, and FormPortal then takes the installer.

Every other published zip was listed and compared with its app's Tauri config at that release: all of them hold their sidecars and resources.

Checked with stand-in builds of the three apps (engine, installers, files dated 1970): the zips are whole; with FormSubstrate's `bundle` taken away, or FormWeb's engine folder missing, there is a warning and no zip; the v0.37.0 script on the same FormEncoder folder leaves the half zip. Not run on a Windows runner. No test was added.

### windows_start_check.py · a start counts only when the engine opens its address {#start-engine-address}
- refers-to: scripts/windows_start_check.py :: ENGINE_LIMIT, listening, Desktop.addresses, Session.engine, one_start · docs/REGISTRY.md :: `windows_start_check`
- kind: fix (a tester's PC, 2026-12-21: FormWav 2.48.5 stopped behind its splash)
- logged: after v0.36.2 · 2026-12-21

The check passed a start as soon as a window of the app showed and stayed 15 seconds. FormWav's splash is such a window, and it stands for 90 seconds while its engine is stuck, so a release that cannot open passes. After the window step the check now waits, up to 100 seconds (the shells give up after 90), for a process whose name ends in one of the engine endings to listen on a TCP address, read from `netstat -ano -p TCP` by process id. An engine that answers costs the check only its own start time. An app with no engine program in its folder skips the step.

The mode is unchanged: `report` for every app, so a red step warns and stops nothing. An app whose helper serves nothing on TCP will show a red step; set its entry to `off`, or change the step, when the first reports say so.

Checked: a real `netstat` layout, and `one_start` with a stand-in desktop for an engine that answers, one that hangs behind a splash (only the new step fails) and an app with none. Not run on Windows. No test was added.

### windows_signing.py, desktop-release.yml · Python extension files are signed, and an unsigned Windows release stops {#sign-pyd}
- refers-to: scripts/windows_signing.py :: `one`, `python_extensions`, `bundled_folders`, `prepare`, `SIGNABLE` · .github/workflows/desktop-release.yml :: Windows signing certificate
- kind: fix (FormWav_Windows_start_failure_and_Windows_risks_v2.48.5.md, 6.5 and 6.6: 21 of the 41 .pyd files in FormWav 2.48.4's engine folder were unsigned, its own audio core among them)
- logged: after v0.36.1 · 2026-12-21

A .pyd is a DLL, and Smart App Control and Windows Defender Application Control may refuse one that is unsigned, which stops the engine at import. Tauri signs the program, its sidecars and resources that end in .exe or .dll, and nothing else, and files inside an installer cannot be signed afterwards. So the sign command given to Tauri is now this script (`one`): the first time Tauri calls it, for the app's own program and before it packs the installer, it signs every unsigned .pyd under the Tauri folder and under resource folders outside it, 40 to a signtool call, and writes a marker so it happens once a job. `SIGNABLE` has .pyd too, so the portable zip's copies are signed with its other files. This matters more from now on, because the apps' engines change from one file to a folder.

A Windows release whose entry asks for signing and that finds none set up used to say so and carry on. SmartScreen warns about such a build and Smart App Control blocks it, so the job stops now and names the settings that are missing. An entry with `signing.windows` none is not affected.

Checked with a stand-in signtool: two Tauri calls sign the three .pyd files in one call, then each program, and skip `target`; `prepare` with nothing set stops with exit code 1. Not run: Azure signing, a Windows runner.

### mcp_smoke.py, catalog.py, agents.py, registry.py, apps/*.json · the MCP launch contract {#mcp-contract}
- refers-to: scripts/mcp_smoke.py (new) · .github/workflows/desktop-release.yml :: MCP server · scripts/catalog.py :: `build` (`agents.mcp_launch`) · scripts/agents.py :: `build` (`mcp_contract`) · scripts/registry.py :: `AGENTS`, the agents check · docs/REGISTRY.md :: The MCP launch contract · 22 files in apps/
- kind: feature (owner 2026-12-21: fix the missing MCP runs and use one run command across the repositories)
- logged: after v0.36.1 · 2026-12-21

One command, `<program> run mcp`, with `mcp` and `--mcp` accepted for ever, because released copies and people's agent settings use them.

The registry lines use the words the apps' published releases already read (`mcp`, `--mcp`, `--mcp-stdio`), not `run mcp`, because the catalogue hands them to FormPortal for copies that are installed today. New releases read all of them. Checked by running each program from its source with an empty home folder and no display, asking initialize and tools/list: form.ext 33 tools, formanything 60, formcraft 44, formref 47, formCAD 85, formavatar 238, formblocks 191, formdepth 54, formlingo 71, formmark 274, formNET 10. FormVis, FormPromo, FormWav, FormRig, form.md and FormSocial answer once their window or server is open; the line is still right for them, and their next releases answer alone. FormShot, FormREC, FormSlot, FormMCP and FormPortal were read in the code and not run. The apps whose packaged program has no MCP entry at all get no line, since nothing could start: FormAT, FormCel, FormChem, FormCite, FormDeck, FormLit, FormPDF, FormSculpt, FormTools, FormTxt and FormWeb. Their next releases name their own program in agents/manifest.json.

`mcp_smoke.py` finds the program the way FormPortal does (Contents/MacOS, usr/bin, the .exe, then any file of that name) inside the package the job just built: the .app, the unpacked .deb, or the Windows release folder. It warns unless the entry says `mcp_contract: true`; an app gets that once a release round has shown its step good. A fault in the check itself is a warning too, so it cannot stop a release in that state.

### actions/linux-packages, release.yml, desktop-release.yml · Linux packages from the fastest mirror {#linux-packages}
- refers-to: actions/linux-packages/action.yml, mirrors.sh, install.sh (new) · .github/workflows/desktop-release.yml :: build, Linux packages · .github/workflows/release.yml :: extras, Linux packages; flatpak, Flatpak's own tools, Bundle · replaces "Apt mirror fallback" and the three apt loops of #apt-ipv4-retry
- kind: fix (owner report 2026-12-20, FORMAI-CI-APT-MIRROR-ISSUE.md: Linux jobs across the organisation stall on package installs)
- logged: after v0.36.1 · 2026-12-21

What was wrong. The "Apt mirror fallback" step of 12 November deleted `azure.archive.ubuntu.com` from the runner's list and put `mirrors.edge.kernel.org` first for every package, so when kernel.org was slow every Linux job waited on it. What it cost here: FormPath 0.76.0 (run 50687389458) took three attempts, because desktop / linux-x64 ran 56 min 16 s into its job limit and then flatpak linux-x64 ran 1 h 0 min 16 s into its own; on the attempts that worked they took 13 min 19 s and 1 min 35 s.

Why not more retries. apt spends every retry on the same address before it asks the next mirror in the list; GitHub's own image script says so (actions/runner-images, configure-apt.sh) and sets one retry and 15 seconds for that reason. Measured on Ubuntu 24.04 with a mirror that accepts and never answers placed first, installing one package: 241 s with the old step's three retries, 242 s with five retries and a 20 second limit, 49 s with one retry and 12 seconds. With the ranking the silent mirror goes last and is not asked at all.

What it does. `mirrors.sh` asks every mirror for the first 3 MB of the release's own package index at the same time, at most 6 seconds, and writes `/etc/apt/apt-mirrors.txt` fastest first. It adds mirrors and never removes one: a mirror that did not answer stays as the last resort. Runner images that name `ports.ubuntu.com` directly (22.04 and 24.04 on Arm) get a list of their own with Azure's ports mirror beside it, where the old step gave Arm a mirror that has no Arm packages. It took 1.6 seconds in the trials. `install.sh` checks the names, skips what is installed, gives `update` 90 seconds and `install` 240, and after a failed try measures again with the mirror that failed last. By default it also keeps the fetched packages and package lists in the repository's Actions cache, keyed by runner image, architecture and names, so the next run installs without asking any mirror; `keep: "false"` turns that off, and the release workflows do, because 48 apps' packages would push the Rust caches out of this repository's 10 GB. `playwright: "<version>"` keeps the browsers of that version the same way.

Where it lives. One copy, here. This repository's workflows use it by path from their own checkout (`./.formcompiler/actions/linux-packages`, or `./actions/linux-packages` in the flatpak job), so a release job, which holds signing secrets, never runs a version other than the one the release was started from; the extras job gained that checkout. The app repositories use `nodemode-dev/formcompiler/actions/linux-packages@main`. The flatpak job installs its tools in a step of its own, only when there is a .deb, and still never fails the release.

Checked: the ranking against the live mirrors, x64 and Arm lists; an install, the same install again from the kept files with the lists and packages removed, and a refused package name, on Ubuntu 24.04; actionlint; the 550 tests. Not run: a GitHub runner.

### apps/formslot.json · FormSlot's android extra attaches its Termux program {#formslot-android}
- refers-to: apps/formslot.json :: extras, notes_for_owner · scripts/catalog.py :: `classify` (unchanged) · .github/workflows/release.yml :: extras, Collect (unchanged) · formslot setup/build_release :: --android
- kind: feat (the owner, 2026-12-21: FormSlot should have an Android build too); it changes the v0.35.0 line that every Form app but FormBench and FormSlot has an android extra
- logged: v0.36.2 · 2026-12-21

FormSlot is a command line program, so its Android build is for Termux and is a `.tar.gz`, not an APK, and its `run` is its own release script rather than `setup/build_android`. The extras job keeps the file's own name, `formslot-v0.21.0-android-arm64.tar.gz`. `classify` returns nothing for a `.tar.gz`, so the file is on the release and in the store with its line in SHA256SUMS.txt, and not in the catalogue: FormPortal on Android installs APKs and would have nothing to do with it. The entry is `experimental`, as every android extra is, so an older FormSlot without `--android` still releases.

### agents.py, registry.py, apps/formcut.json · FormCut's form-app.json names its MCP program, and an app can name its own {#mcp-launch-own}
- refers-to: apps/formcut.json :: agents.mcp_launch · scripts/agents.py :: `own_launch`, `build` · scripts/registry.py :: `mcp_launch_problems`, the agents check · docs/REGISTRY.md :: `mcp_launch`, the form-app.json paragraph · formportal core/src/agents.rs (the no_server sentence) · formcut issue #75
- kind: fix (nodemode-dev/formcut#75, 2026-12-20: FormCut 2.37.1 on a Mac with Apple silicon, FormMCP 0.17.1, Google Antigravity: "FormCut did not start through formportal: the app's server exited while answering initialize", and `agents.mcp` has no command or binary)
- logged: v0.36.1 · 2026-12-20

FormCut's registry entry said `"mcp": true` and nothing about how to start the server, so `agents.py build` wrote `agents.mcp: {"available": true}` alone into every FormCut release's form-app.json. FormPortal finds the program to start from `binary` or `command`, found none, and FormMCP reported the server as gone. FormCut's engine serves MCP itself: `backend/desktop_entry.py` hands `--mcp` to `app.agent_mcp`, and Tauri bundles the engine as `formcut-engine` (`externalBin`), so it sits in `Contents/MacOS`, `usr/bin` and beside the Windows app as FormPortal looks for it. The entry now says `{"binary": "formcut-engine", "args": ["--mcp"]}`. Checked: from FormCut's checkout, `python desktop_entry.py --mcp` answered `initialize` and listed 48 tools over stdio; `agents.py build --app formcut` wrote `{"available": true, "binary": "formcut-engine", "args": ["--mcp"]}` and `agents.py check` passed it.

The same gap is in 34 more enabled entries that say `mcp` true with no `mcp_launch` (form.ext, form.md, formCAD, formMCP, formNET, formanything, format, formavatar, formbench, formblocks, formcel, formchem, formcite, formcraft, formdeck, formdepth, formlingo, formlit, formmark, formpdf, formportal, formpromo, formrec, formref, formrig, formsculpt, formshot, formslot, formsocial, formtools, formtxt, formvis, formwav, formweb). Their programs and arguments are not all the same (`formdesign-engine mcp`, `formencoder-engine --mcp`, `formvfx mcp`), so they are not guessed here. Two things make each fixable where its code is: `agents.py build` takes the launch line from the app repository's own `agents/manifest.json` (`mcp.launch`) when the registry has none, checked by the same rules (`mcp_launch_problems`, moved out of the registry check so both use it), with the registry's line winning where both are set; and a release that still has neither gets a warning annotation naming the app, instead of going out silently with a server nobody can start. Checked with FormDeck's checkout: no launch, the warning and `{"available": true}`; a launch in its manifest, `{"available": true, "binary": "formdeck-engine", "args": ["mcp"]}`; a bad one (`../evil`, a number in `args`), the build stops with both problems named.

### catalog.py · a stable channel's history is its four newest earlier releases {#history-four}
- refers-to: scripts/catalog.py :: `HISTORY`, `kept_history`, `build` (the stable channel's history) · docs/REGISTRY.md :: the catalogue's channels · supersedes the v0.4.2 entry "catalog.py · kept_history and line_of"
- kind: change (owner decision 2026-12-19: the catalogue holds the current version and the four before it; anything older is downloaded from the app repository's release page, so publishing takes less time)
- logged: v0.36.0 · 2026-12-19

`HISTORY` is 4 and `kept_history` returns the four newest earlier stable releases, so the catalogue lists five versions of an app at most. The v0.4.2 rule that also kept the newest release of every older major line (`line_of`, for FormPortal's parity row #19) is gone, and `line_of` with it, since nothing else used it. Every listed release costs a `SHA256SUMS.txt` read in `build` and, in formpipe's feed, a download, a check and a copy when the store does not hold it yet; a release that leaves the list costs nothing from then on. The store is not pruned: a release already copied stays there, unlisted. FormPortal's Versions tab lists what the catalogue lists and points to the app's GitHub releases for anything older; going back to the version before is unchanged, since it is always the first history entry. Checked: for 0.45.1 with 0.45.0, 0.44.2, 0.43.0, 0.42.1, 0.30.0, 0.9.9, 0.9.8 and 0.1.0 behind it, history is 0.45.0, 0.44.2, 0.43.0 and 0.42.1; with no earlier release, no history; the 550 tests pass.

### release.yml, desktop-release.yml · apt fetches over IPv4, retries, and tries the whole install three times {#apt-ipv4-retry}
- refers-to: .github/workflows/desktop-release.yml :: Linux packages · .github/workflows/release.yml :: Linux packages, the Flatpak step's flatpak install
- kind: fix (owner report 2026-12-18: release run #754, formlit 0.63.0 at 7a01e23, desktop / linux-x64 failed in Linux packages with exit code 100)
- logged: v0.35.4 · 2026-12-18

The run's apt fetched 107 of 115 packages, then stopped on 8 (libpangoxft-1.0-0, gir1.2-pango-1.0, libgstreamer-plugins-base1.0-0, gstreamer1.0-plugins-base, pango1.0-tools, libpango1.0-dev, libgstreamer-gl1.0-0, xdg-dbus-proxy): the runner's mirror list sent them to mirrors.edge.kernel.org over IPv6, and the runner had no IPv6 route ("connect (101: Network is unreachable)"). Nothing in FormLit caused it, and the same step could fail any app's Linux build.

The three apt steps now run apt with `Acquire::ForceIPv4=true`, so a mirror is never tried over a missing IPv6 route, and `Acquire::Retries=5`, so a dropped download is fetched again. They also run update and install together up to three times, 30 s apart, with a warning annotation per failed try, and fail the step only when the third try fails. The package-name check still runs first. Checked the loop under `bash --noprofile --norc -eo pipefail` (GitHub's shell) with a stand-in apt that fails once then succeeds (the step goes on) and one that always fails (exit 1 after three tries), and both workflow files load as YAML.

### apps/formdeck.json · FormDeck's catalogue id is formdeck {#formdeck-id}
- refers-to: apps/formdeck.json :: catalog.id · scripts/agents.py :: the manifest's `id` · formportal core/HASHOUT_LOG.md#formdeck-id · supersedes the entry "the catalogue names FormDeck, under the id formslide" (v0.16.0)
- kind: fix (owner, 2026-12-18: the name should be formdeck, not the legacy formslide)
- logged: v0.35.3 · 2026-12-18

`catalog.id` was kept as `formslide` because installed copies of FormPortal knew the app by that id. FormPortal 0.86.0 calls the app `formdeck`. It reads a catalogue that still says `formslide` as `formdeck`, and at start it moves installs, settings and shortcuts kept under `formslide`, so the id can follow the app's name. It reaches two places: the product id in the catalogue (`catalog.py build`) and `id` in each new release's `form-app.json` (`agents.py`). Releases already published keep `"id": "formslide"` in their form-app.json; FormPortal matches a release by its repository and reads `app` and `name` for the program's name, so they still install and open. `releases.json` is not edited here: the publishing pipeline rewrites it from the registry on its next run.

Order: publish FormPortal 0.86.0 before this reaches the catalogue. A FormPortal at 0.85.1 or older that reads a catalogue saying `formdeck` lists FormDeck as not installed, because its install record says `formslide`; it updates itself to 0.86.0, which then moves that record over.

Run 2026-12-18: `registry.py check` and the test suite, below in the release entry; `catalog.py build --releases` on an empty object lists product `formdeck`, name FormDeck.

### release.yml · Android extras reach Maven Central through Google's mirror first {#gradle-maven-mirror}
- refers-to: .github/workflows/release.yml :: jobs.extras.steps[name=Maven Central mirror for Gradle]
- FormCite 0.19.1 and FormTools 0.17.2 failed their android extra in Gradle with "Plugin [id: 'com.chaquo.python', version: '17.2.0'] was not found": Maven Central answered the runner's request for the plugin with 429 Too Many Requests, and Gradle reports a refused request as a missing plugin. The apps' own Chaquopy runtime download already falls back to Google's copy of Maven Central (each app's `setup/android_wheels.py`, TARGET_URLS), but Gradle's own plugin and library lookups had no second source.
- The step runs for android extras only, before Run. It writes a Gradle init script to `~/.gradle/init.d/formcompiler-maven-mirror.gradle`, which every Gradle on the runner reads. The script adds `https://maven-central.storage-download.googleapis.com/maven2/` (Google's mirror of Maven Central, the same one the apps' runtime fallback uses) as the first repository of the settings' plugin repositories, the settings' dependency repositories, and each project's buildscript and project repositories, wherever the build already lists repositories. A list the build left empty stays empty, so the script never adds a source to a build that chose none, and a list that already holds it is not given a second copy.
- The mirror is excluded for `com.android`, `androidx` and `com.google.android` groups, which live in Google's Maven repository and are not on Maven Central; Gradle then asks the build's own repositories for them as before. When the mirror lacks an artifact, Gradle goes on to the build's own repositories in their order, so nothing that resolved before stops resolving.
- No app sets `GRADLE_USER_HOME`, so `~/.gradle` is the Gradle home in every android extra. The runner is thrown away after the job.
- Checked: Gradle 8.14.3 with a settings file shaped like the apps' (`google()`, `mavenCentral()`, `gradlePluginPortal()`) took the plugin from the mirror first; with a stand-in Maven Central that answers every request with 429 listed first, the plugin resolved with the init script and failed without it, with the same message as the CI logs. The step's shell, taken from the workflow by a YAML parser, writes the tested file byte for byte. actionlint 1.7.12. Not yet run on a GitHub runner.
- Corrected in v0.38.3. `com.google.android:annotations` 4.1.1.4, which Android's Gradle plugin 8.13.2 needs through grpc-core 1.69.1, lives on Maven Central only. The mirror was closed to its group, so this one file came from Maven Central itself, and FormEncoder 0.19.2's android extra stopped there in all three of its tries (429 each time, the same machine asks again from the same address). The exclusion now reads `com\.google\.android\..*`: the groups below it (`com.google.android.material` and the like) stay on Google's repository, the group itself may come from the mirror. Checked with FormEncoder's own Android build, an empty Gradle cache and a proxy that answers 429 for Maven Central: the old script stops, this one builds the APK and asks Maven Central for nothing. Not yet run on a GitHub runner.

### desktop-release.yml · every Mac build keeps one rustc on PATH {#one-rustc}
- refers-to: .github/workflows/desktop-release.yml :: steps[name=One rustc on PATH]
- FormDeck 0.51.0 and FormChem 0.17.0 failed on `macos-x64` (`macos-15-intel`) in their own `setup/desktop_check` with "more than one rustc on PATH: /usr/local/opt/rustup/bin/rustc /usr/local/bin/rustc". That image has Homebrew's rustup, keg-only at `/usr/local/opt/rustup/bin`, which `dtolnay/rust-toolchain` uses and which is first on PATH, and a second `rustc` in `/usr/local/bin`. The check stops on any second rustc because a Homebrew rustc or a mixed toolchain has broken Tauri builds (FormDeck's frontend HASHOUT, the E0463 entry).
- The step runs on macOS only, after the toolchain step. It keeps the first rustc. If Homebrew's `rust` formula is installed it is uninstalled (`--ignore-dependencies`, since the build never uses it). Any other rustc that is a link (Homebrew links its formulae into `/usr/local/bin`) is removed. A second rustc that is a plain file stops the build with an error that names it, so an unknown toolchain is never deleted. The step ends by printing the rustc left on PATH.
- The runner is thrown away after the job, so nothing outside the job changes. Apps without such a check build as before: the toolchain they use was already the first one.
- Checked: the step's shell, run against stub layouts (a second rustc as a link is removed, one as a plain file stops with the error, a single rustc is left alone); actionlint 1.7.12; the test suite, 547 passed and 1 skipped. Not run on a Mac runner here, and which of the two shapes the image's `/usr/local/bin/rustc` has was not seen; both are handled.

### apps/*.json, docs/REGISTRY.md · every Form app has an experimental android extra {#android-extras}
- refers-to: apps/*.json :: extras[name=android] · docs/REGISTRY.md :: extras
- The Android suite sprint gives 46 of the 48 entries a real Android build (plan section 2.1): groups A and B run their Python engine in Chaquopy, group C ships its Go server in jniLibs, group D its window with the Rust parts for Android. Every one has the same extra, FormPDF's from v0.34.6, so a fix to one applies to all. FormBench is out of the sprint and FormSlot has no APK of its own (it ships inside other apps' APKs).
- `rust` is on with `aarch64-linux-android` everywhere: most apps build a Rust engine or FormSlot for Android, and installing the target on an app that does not need it costs seconds. formNET, formledger and formsocial skip Rust; form.md keeps it because its APK carries FormSlot. The four apps whose desktop build already installs `wasm32-unknown-unknown` (FormCel, FormFabric, FormSurface, FormWav) get it here too, comma-separated, since their window's engine is WebAssembly. Go comes from `go.mod` or, for formledger, the version its desktop build pins.
- `python` is 3.13 for every app but the Go servers: Chaquopy 17's Python, and for group D the version their notices and wheel scripts expect.
- Each starts `experimental` true, so a failing APK cannot fail the desktop release; the owner sets it to `false` app by app once its APK builds well (formcompiler's README and the sprint's last steps say so). Until formai-binaries publishes its `aarch64-linux-android` FFmpeg, the media apps' Android builds stop with the message their `setup/build_android` gives.

### apps/*.json · every skills pack is read from .claude/skills {#skills-claude}
- refers-to: apps/formCAD.json, formanything.json, formavatar.json, formblocks.json, formdepth.json, formlingo.json, formmark.json, formmorpheus.json, formDAM.json, formskills.json :: agents.skills
- The family keeps one place for an app's skills, `.claude/skills` (the sprint's contract C10, and where every agent dock and formskills look). Seven entries still named `skills/`, the folder those apps mirror from. On 15 December 2026 each of the seven had the same packs, as real files and no links, in `.claude/skills` on `main` (FormCAD 2, FormAnything 3, FormAvatar 3, FormBlocks 3, FormDepth 3, FormLingo 2, FormMark 4), so the skills archive is unchanged in content and its `root` now says `.claude/skills`.
- FormMorpheus had `""` although `main` holds one pack in `.claude/skills`, so its releases shipped no skills archive. FormDAM and FormSkills had `""` because they had no pack; their sprint pull requests add `.claude/skills` (FormDAM's packs, FormSkills' `formskills-packs`). Those two must merge before formcompiler's, or a release of the older code stops at "names the skills folder ... which is not in the app at this commit". The push order puts formcompiler last.
- FormSlot keeps `plugin/formslot/skills`, its Claude Code plugin layout, which is where its skills really live.
- FormTray 0.21.0 adds its first pack, `.claude/skills/formtray-harness`, so its entry names `.claude/skills` too; `mcp` stays false, since FormTray has no MCP server. It also must merge before formcompiler.

### apps/*.json · nine apps name their MCP program {#mcp-launch-apps}
- refers-to: apps/formvfx.json, formpath.json, formpublisher.json, formencoder.json, formsurface.json, formmorpheus.json, formdesign.json, formfabric.json, formsubstrate.json :: agents.mcp_launch
- formVFX #57 showed `form-app.json` saying `mcp.available` true while FormPortal found nothing to start. With `binary` (#mcp-binary) each of these names the program that answers MCP on stdio in the installed app: `formvfx mcp`, `formpath-engine mcp`, `formpublisher-engine mcp`, `formencoder-engine --mcp`, `formsurface mcp`, `formmorpheus-engine mcp`, `formdesign-engine mcp`, `formfabric-engine mcp` and `formsubstrate-engine --mcp`. The names and arguments come from each app's sprint pull request text and, for FormSubstrate, from its own owner notes here; the sidecar names match each `tauri.conf.json` `externalBin` (Tauri drops the target triple when it bundles).
- The other apps keep `mcp_launch` unset until their installed program is confirmed; `mcp.available` still says a server exists. The owner notes that said `mcp_launch` would come later now say what it names.

### apps/formcut.json · FormCut's phone extras are replaced by its Android build {#formcut-android}
- refers-to: apps/formcut.json :: extras, notes_for_owner
- FormCut 2.37.0 removes `mobile/` (the phone shell that only opened a computer's FormCut) and `setup/build_phone`, iOS included, by the owner's decision (plan Q3). The `ios` extra goes; the `android` extra runs the app's `setup/build_android`, the real Android build modelled on FormPDF's (Chaquopy, Python 3.13, the app's window in a WebView, FFmpeg from formai-binaries in jniLibs).
- It is `experimental` like every new Android extra, so a failing APK cannot hold up the desktop release; it was `false` for the phone shell, which built reliably and did nothing.
- `setup/release_assets` from FormCut 2.37.0 no longer needs one file of each kind (it used to hash `*.ipa` and fail without one), so the notes say so.

### release.yml · Android extras sign with the family's release key {#android-release-key}
- refers-to: .github/workflows/release.yml :: jobs.extras, steps "Android release key", "Run", "Remove the Android release key"
- Every Form APK must carry the same signature, or an update cannot install over the earlier one and Android refuses a second app's engine provider (the C9 signature check). Each app's `setup/build_android` signs with a release key when `FORMAI_ANDROID_KEYSTORE` (a file path), `FORMAI_ANDROID_KEYSTORE_PASSWORD`, `FORMAI_ANDROID_KEY_ALIAS` and `FORMAI_ANDROID_KEY_PASSWORD` are set, and with the debug key otherwise.
- The repository secret `FORMAI_ANDROID_KEYSTORE` holds the keystore as base64. For an extra with `android` true the step writes it to `$RUNNER_TEMP` with mode 0600 and puts its path in the job's environment; the three passwords go only into the Run step's environment, and only for an Android extra, so a desktop extra never sees them. With no secret the step leaves a notice and the build signs with the debug key, as FormPDF's did before. The key file is deleted at the end of the job whatever happened.
- They are repository secrets of formcompiler, not an environment's, because the extras job has no environment; the owner adds them once (formcompiler's README names the four).

### scripts/registry.py, scripts/agents.py, docs/REGISTRY.md · mcp_launch can name a program by its name {#mcp-binary}
- refers-to: scripts/registry.py :: MCP_LAUNCH, validate (the agents.mcp_launch block) · scripts/agents.py :: build
- The v0.4.0 entry "mcp_launch waits for the apps" left `mcp_launch` unset because its `command` is one path relative to `form-app.json`, and the program sits in a different place in each bundle (`Contents/MacOS` in a macOS app, `usr/bin` in a deb or AppImage, beside the `.exe` on Windows). FormPortal's `agents.rs` already reads `agents.mcp.binary` from a format_version 2 `form-app.json`: a plain file name it looks for inside the installed app on every system (`resolve_binary`), refusing a name with a slash, a backslash, a leading dot or a control character, or longer than 128.
- So `mcp_launch` takes `binary` as well as `command`, exactly one of them, and `agents.py build` writes whichever is set with `args` into `form-app.json`. The registry's pattern for `binary` is narrower than FormPortal's refusal (letters, digits, `.`, `_`, `-`, not starting with `.` or `-`), so anything the registry accepts FormPortal reads.
- Entries that name a `command` keep working unchanged; none does today.

### scripts/registry.py, scripts/portable.py · the portable Windows zip is on by default {#portable-default}
- refers-to: scripts/registry.py :: portable_chosen, portable_windows, post_build_windows · scripts/portable.py :: OPTIONAL, fail, main (`--optional`)
- The owner asked for a portable Windows version of every app, now and for every app registered later. Setting `portable.windows` in 38 registry files would leave the next new entry without it, so the default moves into `portable_windows`: an entry that does not name `portable.windows` gets it when it has a `windows-*` platform and none of its own `artifacts` ends in `.zip`. That exception keeps FormVis's `portable/formvis-portable-windows-*.zip`, which the generated zip would collide with in stage.py's names, and the zips FormCut, FormREC and FormSlot build themselves; any of them can still say `"windows": true`.
- Default means optional. v0.32.0's `fail` stops the build, which is right for an entry that asked for the zip (FormMorpheus) and wrong for 38 apps that never did, several of which are not Tauri apps (portable.py needs a `tauri.conf.json`) or may leave a sidecar or resource elsewhere than their Tauri config says. `portable_chosen` tells the two apart: left at the default, the post-build line gets `--optional`, which turns every `fail` into a `::warning title=Windows portable::` and exit 0, and ends `|| echo` a warning, so an unexpected Python error in the copy cannot fail the post-build either. A run that made no zip stages as before: the extra `portable/*-portable-windows-*.zip` pattern simply matches nothing on Windows, and nothing at all on macOS and Linux, where the installers and bundles still match.
- `validate` is unchanged: `"windows": true` still needs a Windows platform, and the default never asks for one. No registry file changed.
- Checked here: `registry.py check` (43 valid), the 532 tests, actionlint, `portable_windows` for FormSculpt (on, optional), FormMorpheus (on, strict), FormVis, FormSlot and FormCut (off), and `portable.py` in a folder with no Tauri config: exit 0 with the warning under `--optional`, exit 1 with the error without it. Not run on a Windows runner; each app's next release is the test.

### scripts/stage.py · the portable zip keeps "portable" in its release name {#portable-name}
- refers-to: scripts/stage.py :: `release_name`
- kind: fix
- logged: after v0.32.0 · 2026-12-09 EST

FormMorpheus 0.45.1, the first release with a portable zip, shipped it as `formmorpheus-0.45.1-windows-x64.zip`, not `formmorpheus-portable-windows-x64.zip` as v0.32.0 (#portable-windows) and its CHANGELOG said. The zip was made and released, but nothing in its name said what it was, and the owner could not find it. FormVis's own portable keeps its name because FormVis stages with `names: app`; FormMorpheus stages with the formcompiler names, where `release_name` turns any `.zip` into `<app>-<version>-<platform>.zip` and drops everything else in the name. A second `.zip` from the same Windows build would also have collided with it there.

`release_name` now gives a `.zip` whose name has `-portable-` in it `<app>-<version>-<platform>-portable.zip` (`formmorpheus-0.45.2-windows-x64-portable.zip`), before the KINDS loop. `catalog.py classify` reads it as before (`windows`, `x86_64`, `zip`: the `-windows-` and `x64` are still in it). Every other name is unchanged.

Checked here: `release_name` on the portable name and on the other Windows files (setup.exe, msi, a plain zip, a `.sig`); `classify` on the new name; the test suite.

### scripts/portable.py, registry.py, apps/formmorpheus.json · a portable Windows zip for any app {#portable-windows}
- refers-to: scripts/portable.py (new) :: `merge`, `tauri_dir`, `config_of`, `cargo_names`, `find_program`, `up_path`, `copy_resources`, `copy_sidecars`, `main` · scripts/registry.py :: `TOP.portable`, `PORTABLE`, `PORTABLE_GLOB`, `validate`, `portable_windows`, `post_build_windows`, `artifacts`, `config` · apps/formmorpheus.json :: `portable`, `notes_for_owner` · docs/REGISTRY.md :: `portable`
- kind: feature
- logged: v0.32.0 · 2026-12-08 EST

The owner asked for a portable Windows FormMorpheus on its releases, and for the option to make one for any other app. FormVis already ships one from its own `setup/package_desktop.py portable-windows`; most apps have no such script, so the pipeline makes it.
- Switch: `"portable": {"windows": true}`. The registry check refuses it on an entry with no `windows-*` platform (a trailing `?` on an optional platform is ignored for that test).
- How it runs: no workflow changed. `config` appends `python -I .formcompiler/scripts/portable.py --app="<app>"` to the entry's Windows `post_build` (after the app's own command, or alone), and Post-build runs in Git Bash from the app's root with formcompiler checked out at `.formcompiler`, before "Sign the Windows files". The architecture comes from `FORMCOMPILER_PLATFORM` (`windows-x64`, `windows-arm64`, `windows-x86`), which Post-build already sets.
- `artifacts`: the glob `portable/*-portable-windows-*.zip` is added. An entry with no `artifacts` would lose the Tauri bundles if the glob were the only one (setting `artifacts` replaces stage.py's defaults), so it is added on top of `stage.DEFAULT_ARTIFACTS` then; an entry with its own list keeps it and gains the glob. registry.py imports `DEFAULT_ARTIFACTS` with the script folder put on `sys.path` first, as windows_start_check.py does, because every caller runs it with `python3 -I`, which leaves the script's folder off the path.
- What goes in the zip, read from the app's Tauri config, not guessed from the build folder: `tauri.conf.json` with `tauri.windows.conf.json` merged over it the way Tauri merges (RFC 7396: objects merge, anything else replaces, null removes), so FormMorpheus's `resources` gain its `engine/` and its `externalBin` becomes empty on Windows. The first `tauri.conf.json` found under the app (shallowest; `node_modules`, `target`, `dist`, `build`, venvs and dot folders skipped) is the app; `--tauri-dir` picks another. TOML and JSON5 configs are not read.
- The program: `<target>/<triple>/release/<name>.exe` or `<target>/release/<name>.exe`, `<target>` being `CARGO_TARGET_DIR` when set and `src-tauri/target` too, with `<name>` tried as `mainBinaryName`, each Cargo `[[bin]]` name, the Cargo package name, then `productName`. It is copied as `<mainBinaryName or productName>.exe`, the name the installers give it. Sidecars: each `externalBin` entry's `<entry>-<triple>.exe`, copied beside it as `<basename>.exe`, which is where Tauri's `Command::sidecar` looks. Resources: a map copies each source (a folder whole, a glob into the destination folder) to its destination; a list keeps each path, `..` written `_up_`, as the bundler does. A source that matches nothing stops the step with an error, as a missing program does.
- The zip: `portable/<app>-portable-windows-<arch>.zip`, one `<productName>` folder inside. The `-windows-` and `x64` in the name let catalog.py `classify` read it as `("windows", "x86_64", "zip")`, so the catalogue lists it and formai.studio already offers it (its release.py accepts `zip` for Windows after nsis and msi). windows_signing.py already signs unsigned `.exe` files inside a `.zip` the globs match.
- Settings and data: nothing is made portable beyond the program; an app keeps its settings and documents where the installed app keeps them. A WebView2 runtime is needed, as for the installed app (Windows 10 and 11 carry one).
- FormMorpheus: `portable.windows` true. Its zip holds FormMorpheus.exe, `engine/` (the PyInstaller folder build_app.bat freezes into `src-tauri/engine`, which the app's `packaged::engine_folder` finds beside the program) and LICENSE, NOTICE.md and THIRD-PARTY-NOTICES.txt.
- Checked here: `registry.py check` (43 valid) and `config` for formmorpheus (the post-build line and the nine globs) and formvis (unchanged); `portable.py` run on a copy of FormMorpheus's Tauri files with stand-in binaries (FormMorpheus.exe, engine folder, three licence files) and of FormWav's (five sidecars, its `binaries/dlls/*.dll` resource glob and four licence files, the program found under the target triple). pytest: 532 passed, 1 skipped. Not run: a Windows runner; the first FormMorpheus release run is the test there.

### release.yml, apps/formcut.json · a build with no .deb, and FormCut's .deb {#flatpak-no-deb}
- refers-to: .github/workflows/release.yml :: job `flatpak`, step "Say what happened" · apps/formcut.json :: `artifacts`
- FormCut 2.34.0's run 48164667477 marked "flatpak linux-x64" failed in 30 seconds. FormCut's Linux build made only its zipped AppImage, so Bundle found no .deb, wrote its notice and stopped with success, as meant. "Say what happened" then failed on its first line: Actions runs bash with `-eo pipefail`, `formcompiler-flatpak` did not exist because nothing was bundled, so `find` exited 1, `pipefail` made the pipeline 1 through `head`, and the assignment `made="$(...)"` carries the substitution's status, so `-e` stopped the step there. The same happened whenever Bundle failed before writing the folder, so the warning branch could never be reached either. The step failed although nothing had gone wrong, against the v0.31.0 rule that a missing Flatpak is never a failure. The search now ends `|| true`, and a fourth branch writes "No Flatpak for <platform>: the desktop build made no .deb to make it from" to the run summary. Checked by running the step's script under `bash --noprofile --norc -eo pipefail` with no folder for desktop success and Bundle success, desktop success and Bundle failure, desktop failure, and with a bundle present: all four end 0 with their line; the v0.31.0 script ends 1 in the first case. Any app with no Linux .deb (FormCut before 2.34.1, FormSlot) took the same path. The release was never blocked: `release files` accepts a failed flatpak job.
- FormCut's own build now makes its .deb beside the AppImage (formcut 2.34.1, `setup/build_release` and `setup/package_release.py`) as `formcut-<version>-linux-x86_64.deb`, so `artifacts` adds `release-dist/*.deb`: the deb becomes a release file and the flatpak job has its source. The catalogue reads its kind from `.deb` and its architecture from `x86_64`, as for every other deb.

### scripts/macports_intel.sh · MacPorts compiles what it has no package for {#macports-build-missing}
- refers-to: scripts/macports_intel.sh :: the `port install` line and its failure branch
- kind: fix
- logged: v0.34.4 · 2026-12-12 EST

v0.34.3 installed with `port -b`, ready-built packages only. FormWav's next Intel run stopped at mpg123, a libsndfile dependency. The ports tree asked for 1.34.1, but packages.macports.org had Intel packages only up to 1.33.7 (checked 2026-12-12): MacPorts' build servers had not caught up with the update yet. Any of the roughly 15 ports in the tree can be in that state on a given day, so ready-built-only would keep failing at random. The script now runs plain `port -N install`, which still uses a ready-built package wherever one exists and compiles only the ports that have none. Those are small C libraries that take about a minute each. Homebrew's problem was different: it had no Intel packages at all, so it compiled whole trees, cmake included. On failure the script prints the last 40 lines of each MacPorts build log, so the error is readable in the job log without a re-run.

### scripts/macports_intel.sh, apps/formwav.json · Intel Mac libraries from MacPorts {#intel-macports}
- refers-to: scripts/macports_intel.sh (whole file) · apps/formwav.json :: `setup.macos`, `notes_for_owner`
- kind: fix
- logged: v0.34.3 · 2026-12-12 EST

Homebrew moved Intel macOS to Tier 3 in September 2026 and no longer builds Intel bottles. When `brew install` meets an outdated dependency on the `macos-15-intel` runner, it upgrades it to a version that has no bottle and compiles it, together with everything under it. FormWav's `brew install pkgconf libsndfile portaudio lilv` compiled readline, sqlite, xz and a full cmake bootstrap in App set-up. It ran for about an hour and failed three times, while every other platform built. The script installs MacPorts, which still publishes ready-built Intel packages: the 2.12.5 Sequoia installer from macports-base's GitHub release, checked against a pinned SHA-256 (downloaded and hashed 2026-12-12). It then runs `port -N -b install`, where `-b` takes ready-built packages only, so a missing package fails within minutes with an error instead of compiling. It appends `/opt/local/bin` to `GITHUB_PATH`, so later steps find MacPorts' `pkg-config` and, through it, `/opt/local/lib`. The runner check pins macOS 15 because the installer is built per macOS version; a newer Intel runner needs its own installer and hash. Using the script in another entry: `if [ "$(uname -m)" = x86_64 ]; then bash .formcompiler/scripts/macports_intel.sh PORT...; else brew install ...; fi`. FormWav's `src-tauri/gather_macos_libs` follows absolute install names, so it copies `/opt/local/lib` libraries into `Contents/Frameworks` the same way it copied Homebrew's. Checked: bash -n, shellcheck, the registry check and the test suite. Not run on an Intel Mac runner here.

### desktop-release.yml · the notary step skips the DMG script's working image {#dmg-work-image}
- refers-to: .github/workflows/desktop-release.yml :: step `Notarize the macOS disk images`, the `case` on `rw.*.dmg` in the submit loop
- kind: fix
- logged: v0.34.2 · 2026-12-12 EST

Form.md 0.66.0's `macos-x64` build failed in this step with "src-tauri/target/release/bundle/macos/rw.19064.form.md_0.66.0_x64.dmg: resource fork, Finder information, or similar detritus not allowed". Tauri's `bundle_dmg` builds the disk image in a read-write working copy named `rw.<pid>.<dmg name>` in `bundle/macos`, converts it into `bundle/dmg/<dmg name>`, and removes the working copy only at the end. When Tauri retries a DMG that failed part way, the first try's working copy stays behind. This step's `find` takes every `.dmg` under `bundle/`, so it took the working copy too, and `codesign` refused a half-made image. The loop now skips any file named `rw.*.dmg` and says so, and the finished image in `bundle/dmg` is signed, notarized and stapled as before. `stage.py` only takes `bundle/dmg/*.dmg`, so the working copy was never released. Checked: actionlint 1.7.12, the test suite. Not run on a Mac runner here.

### desktop-release.yml, tests/test_build_timeouts.py · a Windows build has 60 minutes {#windows-60}
- refers-to: .github/workflows/desktop-release.yml :: job `build` `timeout-minutes`, step `Build` `timeout-minutes` · tests/test_build_timeouts.py :: `EXPECTED`, `minutes`
- kind: decision
- logged: v0.34.1 · 2026-12-11 EST

FormEncoder 0.15.0's `windows-x64` Build step stopped at its 40 minutes twice. Both times the log ended with the NSIS uninstaller signed and then cmd's "Terminate batch job (Y/N)?" from the timeout. FormEncoder 0.15.1, the same app built again, stopped the same way. On the third run, 16 minutes into the step, it was still compiling dependency crates such as reqwest, lopdf and zip from nothing, so the Rust cache held nothing for it. The macOS and Linux builds and every other app's Windows build of the same day finished. FormEncoder's Windows Build step does the most of any app: `setup\install_tools.py --stage` builds LAME with nmake (`windows_msvc`) and stages FFmpeg, then the Python engine with PyInstaller, two Cargo workspaces (`native` and `src-tauri`), the MSI and NSIS installers with FFmpeg and the tools inside, and Artifact Signing on each signed file. Cold, that no longer fits in 40 minutes. A warm cache does not stay reliable either: the Rust cache is keyed on the compiler version, and every app shares the repository's cache space, so a new stable Rust or eviction makes the next build cold again. As with FormCut's `macos-x64` ("Intel Mac builds get longer", below), the step's limit is raised for the runners that need it and the 16 minutes after the step stay: Windows runners (`matrix.os == 'windows'`, from plan.py) get 60 minutes for the step and 76 for the job. Linux keeps 40 and 56, and the Macs keep theirs. A Windows build that really hangs now holds its runner 20 minutes longer before it stops. tests/test_build_timeouts.py reads the new expression; it passes with this workflow and fails 3 of 4 checks on the old one. For the owner: 40 is your number; this raises it for Windows runners only.

### scripts/linux_desktop.py, desktop-release.yml · every Linux package is checked for its menu entry and icon {#linux-menu-entry}
- refers-to: scripts/linux_desktop.py (new) :: `fields`, `ar_members`, `deb_tree`, `appimage_tree`, `icon_found`, `problems`, `check`, `main` · .github/workflows/desktop-release.yml :: step `Linux menu entry` (after `Stage`)
- kind: feature
- logged: v0.34.0 · 2026-12-10 EST

The owner, for the FormAI suite sprint: every Linux user should get the app in the applications menu with its icon. The deb and rpm carry the entry Tauri writes (Tauri 2.9's template sets Name, Exec, Icon, Categories from `bundle.category`, Terminal, Type, and StartupWMClass equal to Exec, so the taskbar matches the window); the AppImage carries one at its root but installs nothing, so each app now adds its own entry on first start (the apps' `desktop_entry.rs`). This step makes sure what the apps rely on is in every package.

- **What fails a release.** A deb or AppImage with no `.desktop` file, an entry missing `Type`, `Name`, `Exec` or `Icon`, a `Type` other than Application, or an `Icon` the package does not carry (searched as an absolute path, at the AppImage root, and under `usr/share/icons/hicolor/*/apps/` as .png, .svg or .xpm).
- **What only warns.** A missing `Categories` (the menu files the app under Other) or `StartupWMClass`, so an app whose own fix has not merged yet still releases; and a package the step cannot open (a `data.tar.zst`, which the standard library cannot read, or an AppImage that does not extract).
- **How it reads.** The deb is an ar archive read in Python and its `data.tar` opened with `tarfile` (`filter="data"`); the AppImage is copied, made executable and run with `--appimage-extract`, which needs no FUSE. The rpm is not opened: Tauri writes the same entry into it as into the deb, from the same template.
- Tried on FormTray 0.19.0's released deb and AppImage: both pass.

### scripts/flatpak.py, release.yml, registry.py, catalog.py · every Linux build also makes a Flatpak (formportal#48) {#flatpak}
- refers-to: scripts/flatpak.py (new) :: `flatpak_id`, `unpack`, `command_of`, `rename_icons`, `rewrite_desktop`, `stage`, `manifest`, `build` · .github/workflows/release.yml :: gate output `flatpak`, job `flatpak`, `assemble` (`needs`, `if`) · scripts/registry.py :: `TOP.flatpak`, `FLATPAK`, `FLATPAK_RUNTIME`, `FLATPAK_RUNTIME_VERSION`, `FLATPAK_FINISH_ARGS`, `FLATPAK_RUNNERS`, `validate`, `config.has_flatpak`, `flatpak_matrix`, `main` · scripts/catalog.py :: `PACKAGE_KINDS`, `classify`, `release_entry` · apps/formportal.json :: `flatpak` · docs/REGISTRY.md :: `flatpak`
- kind: feature
- logged: after v0.30.0 · 2026-12-08 EST

The owner, for formportal#48 (older graphics cards on Linux): from now on every Linux release also ships a Flatpak beside the AppImage, deb and rpm. A Flatpak runs on its runtime's Mesa, which Flathub keeps current, so an older card gets today's OpenGL driver instead of the distribution's; it also installs the same way on every distribution.

- **Made from the deb, not rebuilt.** The app is already built, signed and staged by the desktop job; building it again inside the Flatpak SDK would double every Linux build and diverge from what the deb holds. `flatpak.py` unpacks the deb with `dpkg-deb`, moves its `usr` tree under `/app`, and uses the program the `.desktop` file starts (its `Exec`), else the only program in `usr/bin`. The `.desktop` file is renamed `<app id>.desktop` with `Icon=<app id>` and its `Exec` arguments kept, `TryExec` dropped, every other `.desktop` file removed; the icons named by it are renamed, `@2` folders and anything above 512 px are dropped because `flatpak build-export` refuses them (found on the first rehearsal: FormPortal ships a 1024 px icon), and `pixmaps` copies are removed. The manifest is one `simple` module, `cp -a . /app/`, from that folder.
- **The app id** is `catalog.identifier`, which already has the reverse-domain shape (`ai.nodemode.formwav`, `studio.formai.portal`); `flatpak_id` only repairs a part a Flatpak id cannot have and adds `.app` to a two-part identifier. FormPortal 0.78.0 reads the id back from the bundle's own metadata, so nothing else has to carry it.
- **Runtime.** `org.gnome.Platform//50` by default: it has WebKitGTK 4.1 and GTK 3, which every Tauri app links, and it is supported until GNOME 52 (April 2027). An entry can name another runtime and branch. The bundle is made with `--runtime-repo` pointing at Flathub, so `flatpak install --bundle` fetches the runtime.
- **Permissions.** IPC, network, X11 as fallback and Wayland, PulseAudio, `--device=dri` (the GPU), the home folder and `/media`, `/run/media` and `/mnt` (projects on other drives, which #48 also asks for), notifications and the tray watcher. An entry's `finish_args` are added. FormPortal's adds `--filesystem=host` (apps in any folder the person chooses) and `--talk-name=org.freedesktop.Flatpak` (so FormPortal inside its Flatpak can install other Flatpaks and start apps on the host through `flatpak-spawn --host`).
- **The job.** `flatpak` runs after `desktop`, one row per Linux platform (`ubuntu-24.04` for x86_64, `ubuntu-24.04-arm` for aarch64), downloads that platform's artifact, installs `flatpak` and `flatpak-builder`, adds Flathub for the user and runs the script. Downloading, bundling and uploading may each fail without failing the job, and `assemble` also accepts a failed `flatpak` job: the Flatpak is an extra, and a release must never wait on it. The summary says which Flatpak was made, or a warning says why none was. The artifact `formcompiler-<app>-flatpak-<platform>` matches `assemble`'s download pattern, so the bundle lands in `dist`, gets its line in `SHA256SUMS.txt` and goes on the release like every other file.
- **The catalogue.** `classify` knows `.flatpak` (kind `flatpak`), and `release_entry` puts it under the release's `packages`, not `artifacts`. A FormPortal before 0.78.0 stops reading the whole catalogue at an artifact kind it does not know, but ignores a field it does not know; FormPortal 0.78.0 folds `packages` into its artifacts. formai_dev's `catalog/schema/apps.schema.json` needs `packages` and the kind; until then the published catalogue carries a field the schema does not list, as `origin` already does.
- **Run:** `python3 scripts/registry.py check` (43 valid), `config --app formportal` (the matrix rows and the merged permissions), `python3 -m pytest tests -q` (532 passed, 1 skipped), `release_entry` on a release with a deb and a Flatpak (the deb in `artifacts`, the Flatpak in `packages`, both with store URLs). The script itself, on the real debs from the download store, on Ubuntu 24.04 with flatpak-builder 1.4 and GNOME 50: FormPortal 0.76.2 (29 MB bundle; the 1024 px icon stopped the first run, now dropped) and FormWav 2.40.0 (106 MB, six programs); both installed with `flatpak install --user --bundle`, and `ld.so --list` of every program against the runtime found every library. Not run: the workflow itself on GitHub, the arm64 runner, starting either app inside bubblewrap (not possible in the rehearsal sandbox), actionlint (not available there).

### apps/formchem.json, apps/formshot.json · FormChem and FormShot are registered, live {#formchem-formshot}
- refers-to: apps/formchem.json; apps/formshot.json; README.md (43 registered apps, all enabled; 533 tests)
- kind: decision
- logged: after v0.28.0 · 2026-12-05

FormChem (nodemode-dev/formchem, public) and FormShot (nodemode-dev/formshot, public) build here for the first time, from 0.10.0 and 0.12.0, and launch today with FormBlocks in FormPortal's Group 9 (the site moved FormBench to 9 December and put FormChem in its place). Neither repository keeps a proposed entry, so both are written here from the repositories at `main` of 5 December (f1edc1d and 9a0306a), and `catalog.state` is `live` from the first entry, as for FormBlocks.

- **FormChem.** Contract mode: `./formchem install` with no `--lite`, because its `--lite` leaves out the engine's optional packages; `install-desktop`; `desktop build --config`, which is `build_app`. `build_app` stops on any system but macOS and Linux and its own usage sends Windows to `formchem.bat`, so `windows_shell` is `cmd`: `formchem.bat desktop build` calls `setup\desktop_build.bat`, which builds the window, freezes the engine and passes its arguments, `--config` included, to `tauri build`. The engine is Python 3.12 with RDKit 2025.9.3, Indigo 1.49.0 and numpy 2.5.5; `pip download --only-binary` found a Python 3.12 wheel of each for macOS arm64, macOS x86_64 (rdkit macosx_10_15, indigo macosx_11_0, numpy macosx_10_13), manylinux x86_64 and win_amd64, so `setup` is empty and `deps-macos-x64.json` needs nothing. The sidecar is `binaries/formchem-engine` (`externalBin`); on macOS the engine is a folder inside the app.
- **FormShot.** Contract mode in Git Bash on Windows (`setup/lib.sh` reads MINGW, MSYS and CYGWIN): `./formshot install` (the backend, the engine toolchain and engine, the frontend; it has no `--lite`), `install-desktop`, `desktop build --config`, which builds the window, freezes the service and runs `tauri build`. The freeze builds the Rust engine's Python module with maturin when it cannot import it, on the Rust that `rust-toolchain.toml` pins (1.99.1, which rustup installs on first use), so `rust_cache` holds both `src-tauri` and `native`. The WebAssembly engine is optional and is not built. STEP and IGES (FormCAD's worker), Open Image Denoise and ffmpeg are fetched by the person and are not in the build. The sidecar is `binaries/formshot-engine-backend`.
- **Both.** Draft release, `apple` and `certificate` signing, `updater.tauri` false, `agents.skills` `.claude/skills` (FormChem's `formchem-harness` and `formchem-skillset`, FormShot's `formshot-harness` and `formshot-rendering`) and an MCP server with no `mcp_launch`, the rpm uncompressed through `tauri_config` as for FormBlocks, `minimum_os` macOS 12 (their `tauri.conf.json`) and glibc 2.35.
- **Seen** on 5 December 2026: `registry.py check` 43 valid; the tests 532 passed and 1 skipped (533, six more than 527 because several tests run once per registered app); `agents.py build` and `check` on each checkout, two skills each and a valid `form-app.json`; `catalog.py build` from no releases, 43 products. **Not run:** a build of either app here or anywhere by formcompiler; their `ci.yml` on GitHub. **For the owner, once:** the read token (`FORMCOMPILER_APP_TOKEN`) and the release App need access to both repositories, and formadaptor's `spec/ids.json` must pair them.

### apps/formblocks.json · FormBlocks is registered, live {#formblocks}
- refers-to: apps/formblocks.json; README.md (41 registered apps, all enabled; 527 tests)
- kind: decision
- logged: after v0.27.0 · 2026-12-05

FormBlocks (nodemode-dev/formblocks, public) builds here for the first time, from 0.7.0. The entry is the one the app repository keeps in its own `apps/formblocks.json` at 0.7.0 with one line changed: `catalog.state` is `live`, not `prelaunch`. The repository is public and FormBlocks is in FormPortal's Group 9 for 5 December (`catalog/schedule.json`), so it is listed as every other public app is, the same step FormLedger, FormCite and FormREC took on 1 December; formadaptor copies the state and decides nothing. Until the app repository's copy is edited to match, the two differ in that line only.

The build is `contract`, as for FormVis, FormCite and FormDepth: `./formblocks install --lite` (the launcher accepts `--lite` and installs the same), `install-desktop` (PyInstaller 6.22.3 and a check of the Rust and Tauri toolchain) and `desktop build --config`, in Git Bash on Windows, with `cmd` and `formblocks.bat` the fallback the notes name. The engine is a Python 3.12 FastAPI program frozen with PyInstaller into the Tauri resource `engine/`, FormCAD's way; on macOS the freeze signs its Mach-O files before `tauri build`. Its packages are FastAPI, uvicorn and numpy, with a terminal library per system for the agent dock, so `setup` is empty and there is no OpenCV to build. `tauri_config` writes the rpm uncompressed, the setting the app's Linux builds ran with. The LDraw parts library is never in the build: the app fetches it after the person's consent, so there is no extra and no asset. `updater.tauri` is false; `agents` names `skills` (two packs, `formblocks-driving` and `formblocks-harness`, mirrored by the app into `.claude/skills` and `.agents/skills`) and an MCP server, with no `mcp_launch`. `minimum_os` repeats FormDepth's. Seen: on 5 December 2026, `registry.py check` gave 41 valid entries and the tests 526 passed and 1 skipped (527, three more than 524 because several tests run once per registered app); `agents.py build` and `check` on the app's 0.7.0 checkout gave two skills and a valid `form-app.json`; the version file `src-tauri/tauri.conf.json` reads 0.7.0 and the repository has no `v*` tag yet. The app's own `src-tauri/HASHOUT_LOG.md` records the three contract calls run on Linux x64 from fresh clones with this `tauri_config` at 0.5.0, 0.6.0 and 0.7.0 (deb, rpm and AppImage, unsigned, started under Xvfb). Not run here: a build of any platform, and the app's `ci.yml` on GitHub. Not run anywhere: macOS, Intel or Apple silicon, and Windows. For the owner, once: the read token (`FORMCOMPILER_APP_TOKEN`) and the release App need access to `nodemode-dev/formblocks` before `formai-build` can build it, and formadaptor's `spec/ids.json` must pair it before the next spec run.

### apps/formdepth.json · FormDepth is registered {#formdepth}
- refers-to: apps/formdepth.json; README.md (40 registered apps, all enabled; 524 tests)
- kind: decision
- logged: after v0.26.0 · 2026-12-05

FormDepth (nodemode-dev/formdepth, private) builds here for the first time, from 0.8.0. The entry is the one the app repository keeps in its own `apps/formdepth.json`, byte for byte, so the two cannot drift until one of them is edited; it was drafted there at 0.1.0 from FormAnything's template and corrected at 0.8.0 against this registry's check.

The build is `contract`, as for FormVis and FormCite: `./formdepth install --lite` (the launcher accepts `--lite` and installs the same), `install-desktop` and `desktop build --config`, in Git Bash on Windows, with `cmd` and `formdepth.bat` the fallback the notes name. The engine is a Python 3.12 program frozen with PyInstaller; since 0.8.0 `install-desktop` installs its ONNX model runtime (numpy, Pillow, OpenCV, matplotlib, ONNX Runtime) before the freeze, and the frozen selfcheck fails without it. PyTorch is never in the build: the person installs it from the app into their own data folder. Because the build now carries OpenCV, `setup.macos` and `pip_cache_macos` are FormVis's: OpenCV is built from source without FFmpeg, GStreamer or OpenEXR, which FormDepth does not need (it writes EXR itself and runs FFmpeg as a separate program). ONNX Runtime is pinned at 1.31.0 in the app so the Intel Mac build finds it in `deps-macos-x64.json`; PyPI has no Intel macOS wheel of it. `updater.tauri` is false; `agents` names `skills` (FormDepth keeps its three packs there and mirrors them into `.claude/skills`) and an MCP server, with no `mcp_launch`. `minimum_os` repeats FormCAD's. Seen: on 5 December 2026, a fresh clone of the app's 0.8.0 branch built with the three contract commands on Ubuntu (deb, rpm and AppImage), and the AppImage, started under Xvfb on an empty data folder, made a Depth Anything V2 Small depth map after only that model's download, then installed PyTorch from its own window and made a Depth Anything 3 Small map; `agents.py build` and `check` on that checkout gave three skills and a valid `form-app.json`. Not run: macOS, Intel or Apple silicon, and Windows.

### apps/formledger.json · FormLedger is registered {#formledger}
- refers-to: apps/formledger.json; README.md (39 registered apps, all enabled)
- kind: decision
- logged: after v0.25.1 · 2026-12-01

FormLedger (nodemode-dev/formledger) builds here for the first time, from 0.15.0, for the Group 8 launch of 1 December. The version file, the check workflow, the identifier, the licence and the minimum macOS are the app repository's own.

The build is `commands`, not `contract`: `./formledger` has `install` and `desktop build` but no `install-desktop`, and `formledger.bat` has neither, so the contract would stop. The rows are `./build_app $FORMCOMPILER_CONFIG_ARG` on macOS and Linux and `call build_app.bat %FORMCOMPILER_CONFIG_ARG%` under cmd on Windows, after `npm ci` in `web/`. Each compiles the Go server with CGO off for the runner's own triple and hands it to Tauri as the sidecar, so every platform builds on its own runner. `toolchain.go` is `1.26.9`, the version in `go.mod`, written out rather than `go.mod` because that is what the build agent ran. `artifacts` is the default set written out. `updater.tauri` is false (no updater plugin, FormPortal updates it); `agents` names `.claude/skills` and no MCP server. `minimum_os.windows` is empty, as nothing here could read it. Seen: the Linux deb and AppImage built end to end on the app's release branch. Not run: macOS, Windows and the rpm.

### apps/formcite.json · FormCite is registered {#formcite}
- refers-to: apps/formcite.json; README.md (39 registered apps, all enabled)
- kind: decision
- logged: after v0.25.1 · 2026-12-01

FormCite (nodemode-dev/formcite) builds here for the first time, from 0.15.0, for the Group 8 launch of 1 December. Its entry was first proposed in the app repository under `packaging/formcompiler` and brought to 0.15.0 after the first full contract build; this file is that entry with two sentences of its older notes left out (that `linux_packages` and `minimum_os` were empty), because the newer head of the same notes says otherwise.

The build is `contract`, as for FormRig: install, install-desktop and desktop build with `--config`, `formcite.bat` under cmd. The engine is a Python 3.12 program frozen with PyInstaller, with a Rust style module that the build makes with maturin and gates on twelve regression cases, so formcompiler adds no maturin step. `linux_packages` adds `file` and the GStreamer base and good plugins, because the AppImage bundles the media framework. `minimum_os.macos` is 10.13, the `minimumSystemVersion` in `tauri.conf.json`; it was not read from a built engine and may be too low for the frozen Python. Seen: the deb, rpm and AppImage built on Linux and the AppImage opened, ran its engine and closed. Not run: macOS and Windows, where the windowed engine's port line on stderr is unproven.

### apps/formrec.json · FormREC's display name and the 0.10.0 build {#formrec-0-10}
- refers-to: apps/formrec.json :: title, catalog.name, toolchain.linux_packages, notes_for_owner
- kind: change
- logged: after v0.25.1 · 2026-12-01

The owner's display name is FormREC. `title` (release titles, the feed's output) and `catalog.name` (the catalogue, `form-app.json`, the with-FormPortal README) say it now. Nothing keys on either: file names, the store path, the update feed, the run names and the Windows start check's program aliases are taken from `app`, which stays `formrec`, and the repository stays `nodemode-dev/formREC`. `releases.json` keeps `FormRec` until the publishing pipeline writes it again from this entry. `catalog.name` should follow formportal's `catalog/products.json` where the app is listed there; that file was not read here.

FormREC 0.10.0 bundles the GStreamer plugins into its AppImage, so `linux_packages` adds `gstreamer1.0-plugins-base` and `gstreamer1.0-plugins-good`; without them the build passes and the AppImage cannot play a recording. The notes for the owner were written again from the Linux build run at formREC b08587a: github.com for linuxdeploy, the dock's prebuilt terminal addon and its signing, and `macos-x64` as required, which it has been since v0.13.5.

### apps/formDAM.json · the Linux AppImage is a release file {#formdam-appimage}
- refers-to: apps/formDAM.json :: artifacts, notes_for_owner; scripts/stage.py :: main (the "no files matched" rule), release_name; scripts/catalog.py :: classify
- kind: change
- logged: v0.25.1 · 2026-11-26

formDAM was the one app whose Linux release was a deb alone. formDAM 1.32.1 builds an AppImage after the deb (`setup/build_linux_app`, `APPIMAGE`, default `try`), and this entry now names `src-tauri/target/release/bundle/appimage/*.AppImage` so it is staged, as `formDAM-<version>-linux-x64.AppImage`. The build command is unchanged (`./build_app`).

The AppImage step in formDAM is allowed to fail without failing the build: it has not run anywhere yet, and formDAM is the first app that puts a one-folder frozen engine through Tauri's AppImage tool. When it fails the script prints `AppImage: NOT BUILT` and the Linux job goes on with the deb. `stage.py` stops only when nothing at all matched, so a release without the AppImage is a complete release with one file fewer; the line in the Linux job's log says why. An older formDAM tag builds no AppImage and stages as before.

Seen: `stage.py` run on stand-in files with this entry's list, once with the AppImage present (two files staged, the names above) and once without (the deb alone, exit 0); `registry.py check` 37 valid; the tests pass. Not seen: a real formDAM Linux build with the AppImage step in it.

### apps/formslot.json · the Linux .zip is a release file {#formslot-linux-zip}
- refers-to: apps/formslot.json :: artifacts, notes_for_owner; scripts/catalog.py :: classify, SKIP; scripts/stage.py :: release_name
- kind: change
- logged: v0.25.0 · 2026-11-25

On Linux FormPortal said FormSlot was "Not built for this computer yet". The Linux build was on the release, as `formslot-<version>-linux-x64.tar.gz`, and `catalog.py` leaves every `.tar.gz` out (`SKIP`), as FormPortal's own reader does: for an app with a window that ending is the updater's file, never the installer. Both already read a `.zip` whose name says `linux`. Teaching the catalogue a new kind was not done: a FormPortal already installed would meet a kind it does not know.

formslot 0.18.4's `setup/build_release` leaves `dist/formslot-v<version>-linux-<arch>.zip` beside the `.tar.gz`, and the entry lists it. `stage.py` names it `formslot-<version>-linux-x64.zip`, and `classify` gives it `linux`, `x86_64`, `zip`. The `.tar.gz` stays a release file, for a download by hand. A formslot older than 0.18.4 leaves no Linux zip; the stage step fails only when no pattern at all matches, so its build still passes.

Run here on Linux with the real files: formslot's release script built both files; `stage.py` with the entry's five patterns staged the two Linux files under their release names; `classify` returned the row above for the zip and nothing for the `.tar.gz`; FormPortal 0.72.0's engine installed the staged zip from a local server, kept the file modes, and chose `Install formslot.command` for Open.

### adaptor.yml · a plan's hidden files stay in the artifact {#adaptor-hidden-files}
- refers-to: .github/workflows/adaptor.yml :: plan (Keep the plan for the propose job)
- kind: fix
- logged: v0.25.0 · 2026-11-25

adaptor #3 and #4: every `plan` job passed and the other targets were proposed (or found their proposal open and started nothing). form.ext's `propose` stopped in formadaptor's `apply`: "formext: the plan lists '.claude/skills/HOSTS.md' but does not hold them". form.ext's plan holds three files and one is under a folder whose name starts with a dot. `actions/upload-artifact` leaves hidden files out unless told otherwise (its `include-hidden-files` input, default `false`; read from the pinned commit's own `action.yml`), so the artifact reached the `propose` job without that file. `apply` refused a plan that does not hold what it lists, and pushed nothing.

The upload step now sets `include-hidden-files: true`. The plan folder holds only `proposal.json` and the copied files, so nothing else rides along. This fix was first packed as v0.24.3 and never merged, because a catalogue pull request moved `main` before it was pushed; it is released here.

Checked here: form.ext's plan, made with formadaptor's `main` and the published spec, lists `.claude/skills/HOSTS.md`, `setup/family.spec.json` and `setup/hosts.json`; `apply` with that whole plan pushed the branch with the three files to a local copy of form.ext and asked a local stand-in for the pull request. The upload action itself cannot run here.

### adaptor.yml · the plan line's missing space {#adaptor-plan-line}
- refers-to: .github/workflows/adaptor.yml :: plan (Run the target's generator and plan the difference)
- kind: fix
- logged: v0.24.2 · 2026-11-25

adaptor #2 failed in every `plan` job in under ten seconds: `propose.py: error: argument command: invalid choice: 'plan--target'`. The v0.24.1 edit that added `GH_TOKEN` to this step's `env` ended at the word `plan` and lost the space after it, so the line read `propose.py plan--target "$TARGET"`. actionlint and the test suite both pass on that line, because neither runs it; v0.24.1 was checked with those two and nothing else.

The space is back. Before this went out, every `run:` text in the workflow was read out of the YAML and run as written, with bash and the step's own `env`, in a folder laid out like the runner's: formadaptor's `main` at `adaptor`, formskills at `target`, the published family spec in `RUNNER_TEMP`. `targets`, the reach step, `checkouts`, `plan` (2 files planned), `changed` (one row) and the three cases of the credential step (token, App, neither, which fails) ran with their real commands; `apply` ran against a local copy of formskills and a local stand-in for GitHub's API, pushed `bot/formadaptor-146f7b7d4e` and asked for the pull request. Not run there: `spec.py fetch`, which needs GitHub itself and passed in both real runs, and the four `uses:` actions.

The rule this leaves: a workflow change is not checked until the changed `run:` line has been run.

### adaptor.yml · the propose job takes the App or the write token {#adaptor-credential}
- refers-to: .github/workflows/adaptor.yml :: propose (Release credential, App token for this target only, the target checkout, Can the release credential reach the target, Push the planned files), plan (GH_TOKEN); docs/ACCOUNTS.md :: The adaptor workflow and formadaptor's targets
- kind: fix
- logged: v0.24.1 · 2026-11-25

The first run (adaptor #1, 25 November, evening): the three `propose` jobs ended green with "the release App cannot write to ...", and their annotations said the App step's `client-id` was empty. The `release` environment holds shape B, `FORMCOMPILER_WRITE_TOKEN`, not the App, and v0.24.0 had been written for the App only. The entry below says "App only" and why; that choice was wrong for this environment and is withdrawn here.

The job now decides the way release.yml does (`HAS_APP`, `HAS_TOKEN`, the same two lines of output as scripts/release_credential.sh, written inline because this job checks out formadaptor and the target and not formcompiler). App: a token for the one target, as before. Token: the checkout and formadaptor's `apply` get `FORMCOMPILER_WRITE_TOKEN`. Neither: the job fails with one error line that names the secrets; a missing credential is a setting to fix, not a target to skip, and a green run that did nothing hid it the first time. The reach step no longer blames the App for everything: for the token it says the token has expired or does not list the repository.

What the token needs is in docs/ACCOUNTS.md: the four targets among its repositories and Pull requests, read and write. A token without the second can still push, so the branch stays on the target and GitHub refuses the pull request; formadaptor 0.3.1 does not push a branch the target already has, so the next run after the permission is added opens the pull request.

The `plan` step now gets the run's own read-only `GH_TOKEN`. formadaptor 0.3.1's `plan` asks the target for its open pull requests with it and writes no plan when its branch is already proposed, so an unmerged proposal starts no `propose` job and the environment's reviewer is not asked every hour. The generator does not see the token: formadaptor starts it with a five-variable environment.

### adaptor.yml, docs/ACCOUNTS.md · formadaptor's targets get their pull requests from here {#adaptor}
- refers-to: .github/workflows/adaptor.yml :: targets, plan, changed, propose; docs/ACCOUNTS.md :: The adaptor workflow and formadaptor's targets; README.md (Under the hood); CONTRIBUTING.md (layout table)
- kind: decision
- logged: v0.24.0 · 2026-11-26

formadaptor publishes the family spec every hour at minute 33 and then proposes the generated files to its four targets (formMCP, formskills, form.ext, formai-templates) as pull requests. It was meant to sign in with a GitHub App of its own, whose secrets do not exist. The owner ruled that every secret lives in formcompiler, so formcompiler runs the proposing and checks formadaptor's scripts out at main into `adaptor/`. formadaptor keeps every step that knows what a target is; formcompiler keeps the schedule, the runners and the credential.

Minute 48: 15 minutes after formadaptor's hourly publish at minute 33, which leaves its run room to finish and push the spec branch before this one fetches it. A spec that is late is picked up the hour after; nothing is lost, because a plan is the difference between the target's main and the newest spec.

Three stages, because of the rule in docs/ACCOUNTS.md that a job in the `release` environment never runs another repository's code. The target's generator is the target's code, so it runs in `plan`, outside the environment, with no secret and the run's read-only token; it writes `proposal.json` and `files/` and keeps them as an artifact for one day. `changed` downloads every plan and lists the targets that have one. `propose` is the only job in the environment; it checks out formadaptor's scripts and the target, runs `propose.py apply`, which re-checks the plan, pushes a `bot/formadaptor-*` branch and opens the pull request, and runs nothing from the target. Only targets with a change start a `propose` job, so a required reviewer on `release` sees a request only in an hour that has something to propose.

The App only. The token for each target is minted for that one repository with Contents and Pull requests, read and write. `FORMCOMPILER_WRITE_TOKEN` is not a fallback here: it acts as a person on every repository it was given, and a pull request opened in a person's name is the thing the App exists to avoid. A target the App cannot reach (not installed, or the new permission not yet accepted) is skipped with one summary line; so is a target that does not exist yet or has no main, in `plan`.

`!cancelled()` on `changed` and `propose`: `plan` is a matrix with `fail-fast: false`, and a job that needs a matrix is skipped when any of its legs failed. Without it one broken generator would hold back the pull requests of every other target. `propose` also needs `changed` to have succeeded, so a failed `changed` does not hand it an empty matrix.

For the owner, once: accept the Pull requests permission on the organisation's installation of the release App, and add the four targets to its repositories.

Not run before the first use: the whole workflow. actionlint 1.7.12 with shellcheck passes and the guard tests pass; formadaptor's `plan`, `changed` and `apply` commands are its 0.3.0 contract and were not run here.

### apps/formsubstrate.json · FormSubstrate is registered {#formsubstrate}
- refers-to: apps/formsubstrate.json; README.md (37 registered apps, all enabled)
- kind: decision
- logged: after v0.22.0 · 2026-11-25

FormSubstrate (nodemode-dev/formsubstrate) builds here for the first time, from 0.25.3, for the launch of 25 November. The application is Substrate; its program is `formsubstrate` and its engine `formsubstrate-engine`. The version file, the check workflow, the identifier, the licence and the minimum macOS are the app repository's own.

The build is `commands`: `./build_app --no-install` on macOS, `FORMSUBSTRATE_BUNDLES=deb,appimage,rpm ./build_app` on Linux and `call build_app.bat` on Windows. Neither script takes `--config`, so formcompiler's Tauri settings reach the build through the `tauri.<os>.conf.json` it merges first; rpm compression is off, as for FormVis. Each build freezes the Python engine into one folder with PyInstaller. `updater.tauri` is false: the app is updated through FormPortal. `agents` names `.claude/skills` and an MCP server; `mcp_launch` is left out, because the server is the engine program (`formsubstrate-engine --mcp`) and `mcp_launch` cannot yet name a program other than the app's own launcher. Not run: no part of the build has run here; the first run is the test on all four platforms.

### apps/formslot.json · FormSlot is registered {#formslot}
- refers-to: apps/formslot.json; README.md (37 registered apps, all enabled)
- kind: decision
- logged: after v0.22.0 · 2026-11-25

FormSlot (nodemode-dev/formslot) builds here for the first time, from 0.18.3, for the launch of 25 November. It is a command line program: no window, no Tauri bundle. The version is the workspace version in `Cargo.toml`; the release files are what `setup/build_release` packs (a `.tar.gz` on macOS and Linux, a `.zip` on Windows, and a disk image on macOS with `--dmg`, which is what formcompiler notarizes), named in `artifacts`. Windows passes `--no-sums`, because formcompiler signs the `.exe` inside the zip after the build and publishes its own checksums.

`windows_start_check` is `off`: there is no window to wait for. `pkg-config` stays in `linux_packages`: the SQLite build crate asks for it although SQLite is compiled in. `minimum_os.macos` is empty until it is read from the first built program. Not run: no part of the build has run here.

### apps/formNET.json · FormNET offers its skills and MCP server to agents {#formnet-agents}
- refers-to: apps/formNET.json :: `agents`, `notes_for_owner`
- kind: change
- logged: after v0.22.0 · 2026-11-25

`agents` was absent, so a release carried no `form-app.json` and no skills zip although the app has an MCP server (`formnet mcp`) and the skill pack `formnet-inspector` in `.claude/skills`. It is now `{"skills": ".claude/skills", "mcp": true}`. `mcp_launch` is left out until the program's path inside each bundle is confirmed from a first build. The note for the owner drops the sentence that the shell had never been compiled and names the licence archive the server extra's `release/*` holds from formNET 0.10.3.

### apps/formrig.json · FormRig is registered {#formrig}
- refers-to: apps/formrig.json; README.md (35 registered apps, all enabled)
- kind: decision
- logged: v0.22.0 · 2026-11-23

FormRig (nodemode-dev/formrig, private) builds here for the first time, from 0.13.2, for the Group 6 launch of 25 November. The version file, the check workflow, the identifier, the licence, the two file extensions and the minimum macOS are the app repository's own; the name, kind and summary follow formai.studio's `catalog/products.json`.

The build is `contract`: `./formrig install` builds the Rust engine module `frg_engine` with maturin into the engine venv, `install-desktop` adds PyInstaller, and `desktop build` builds the frontend, freezes the engine and passes every further argument, `--config` included, to `tauri build`; `formrig.bat` does the same under cmd. The engine is native code, so no platform crosses. `rust-toolchain.toml` pins Rust 1.99.1 and rustup follows it on every runner; `rust_cache` names `src-tauri` and the engine workspace `native`. The Linux packages are the list the app's own `release-build.yml` installed, which formcompiler replaces. On macOS the frozen engine is a one-folder copied to `src-tauri/engine` and shipped as `Resources/engine`, signed by `setup/freeze_backend` with the build keychain's identity, as FormPromo's is.

`updater.tauri` is false: no updater plugin and `createUpdaterArtifacts` false. Not run: no part of the build has run here; the first run is the test on all four platforms.

### apps/formcraft.json · FormCraft is registered {#formcraft}
- refers-to: apps/formcraft.json; README.md (35 registered apps, all enabled)
- kind: decision
- logged: v0.22.0 · 2026-11-23

FormCraft (nodemode-dev/formcraft, private) builds here for the first time, from 0.8.3, for the Group 6 launch. Its source of facts is the same as FormRig's. The build is `contract`: `install`, `install-desktop` and `desktop build [--config FILE]` in bash and in `formcraft.bat`. The engine is pure Python, frozen like FormRig's; the Linux packages are `FORMCRAFT_APT_PACKAGES` from its `setup/lib.sh`.

`updater.tauri` is true: the app has the updater plugin and `createUpdaterArtifacts` true. Its `tauri.conf.json` still names the endpoint under the old `nodemode-ai/formcompiler` and has no public key; `tauri_config.py` merges both from formcompiler's settings into every build, so nothing in the app has to change for that.

The gate: FormCraft's `ci.yml` sets `FORMCRAFT_DATA_DIR` from `runner.temp` in a job-level `env`, where GitHub does not allow the `runner` context, so no run since 6 November has started a job. The fix belongs to the app repository, in a pull request there; until it merges and passes on main, the gate refuses every FormCraft commit. Not run: no part of the build has run here.

### apps/formmorpheus.json · FormMorpheus is registered {#formmorpheus}
- refers-to: apps/formmorpheus.json; README.md (33 registered apps, all enabled)
- kind: decision
- logged: v0.21.0 · 2026-11-21

FormMorpheus (nodemode-dev/formmorpheus, private) builds here for the first time, at 0.18.2, for the release of 22 November. The version file, the check workflow, the identifier, the licence, the file extension and the minimum macOS are the app repository's own. The kind and the name follow FormPortal's `catalog/products.json`; the summary there is 88 characters, so the entry's is a shorter one of 78.

The build is `commands`, not `contract`: the launcher has no `install-desktop` command and its desktop build refuses `--config`, which contract mode passes whenever formcompiler's config is not empty (this entry's `tauri_config` makes it non-empty). The commands run the app's own install and desktop build without that argument; `run_build.py` already merges the same settings into `src-tauri/tauri.<os>.conf.json` before the build. Linux names deb, AppImage and rpm, rpm compression off as FormVis does (v0.14.0), and installs GStreamer's base and good plugins for the AppImage. Windows runs `build_app.bat` under cmd, the app's own Windows build, and prints its `build_app.log` when it fails, because the script writes its output only there.

`updater.tauri` is false and `agents` declares no skills and no MCP server: the app has neither yet. Not run: no part of the build has run here; the first run of 0.18.2 is the test on all four platforms.

### apps/formpublisher.json · FormPublisher is switched on {#formpublisher-on}
- refers-to: apps/formpublisher.json; tests/test_release_matrix.py :: test_a_disabled_app_cannot_be_configured_for_a_build (no disabled entry is left, so its parameter set is empty and pytest reports it skipped; the `held_back` tests still cover a disabled entry, as the v0.13.2 note planned)
- kind: decision
- logged: v0.21.0 · 2026-11-21

The entry was drafted at v0.13.2 while the repository was blank, from FormDesign's Tauri defaults. It is now checked against the repository at 0.3.3 and enabled. What changed: `disabled_reason` is gone; the licence is GPL-3.0-only, as the repository's LICENSE says (FormPortal's `catalog/products.json` still says Apache-2.0); the summary says what the build does; `minimum_os.macos` is the app's own; `updater.tauri` is false, because the app has no updater yet; `rust_cache` names the two Rust workspaces the build compiles; `linux_packages` is empty, Tauri's defaults; `artifacts` is empty, the Tauri bundles. The version file, `ci.yml`, the four platforms, `.claude/skills` and `mcp` true were right and stay. The app's `ci.yml` runs on pushes to `main` and on pull requests, not on a compile branch, so the gate finds the run of the `main` push on the same commit (`checks_state` reads runs by `head_sha`).

The build is `commands`, for the same two reasons as FormMorpheus: no `install-desktop` command, and a desktop build that refuses `--config`. The commands also set `FORMPUBLISHER_CARGO_TARGET` to `src-tauri/target`, because the app's build otherwise keeps its Rust build folder in the user's cache, outside the folder the default artifact globs and the disk image notarization read; on macOS they pass `--no-install` so the build does not copy the app into Applications. Linux names deb, AppImage and rpm, rpm compression off. Windows runs `build_app.bat` under cmd and prints its `build_app.log` when it fails; the script calls `bash`, which under the Build step's Git Bash PATH is Git's, not the WSL launcher (v0.6.6).

The Intel Mac build takes cryptography from the wheels in `deps-macos-x64.json`, built for macOS 14, so an Intel Mac older than 14 may not run it although the app says macOS 13; the owner note says so. Not run: no part of the build has run here.

### catalog.py · a release's notes in the catalogue are its What's new text {#notes-text}
- refers-to: scripts/catalog.py :: WHATS_NEW, NOTES_LIMIT, whats_new, release_entry (`notes`); tests/test_app_repo_releases.py :: test_the_catalogue_carries_a_release_what_is_new_text_when_the_release_has_one
- kind: decision
- logged: v0.20.0 · 2026-11-20

The catalogue's `notes` for a release was always the address of its page on GitHub. FormPortal writes that field as plain text in two places, "What changed" on an Updates row and the What's new tab of an app's page (`white-space: pre-wrap`, never a link), so a person saw one line with an address and nothing about the update.

`notes` is now the release's own What's new text when the page has one, and the address as before when it does not. A page has one when it starts with the line `<!-- formai-notes -->` followed by a `## What's new` heading: that is what the owner's `fnotes` helper writes onto a release (FORMAI-RELEASE-NOTES-GUIDE.md, kept outside this repository). The text runs from under that heading to the next `## ` heading (the table of files) or to the `---` line before formcompiler's own last lines, whichever comes first.

It is made plain, because the reader shows it as text: a `###` heading keeps its words and loses its marks, backticks and `**` are dropped, bullets keep their `- `, three or more line ends become two. It is cut at 4000 characters, at a line end, with `...` on a line of its own; the notes written so far are between 300 and 1200 characters.

Why the mark and not "any text above the footer": a draft's text made by notes.py from a CHANGELOG section is written for people who build the app, and the one-line fallback says nothing; neither should reach a person's update list unread. Only a page somebody wrote for readers carries the mark.

Nothing else reads `notes` as an address: FormPortal's own update page is a constant, and the site makes its own from the GitHub API. The source line (`formcompiler-source`) is read from the whole page as before, so `commit` is unchanged.

No release is rebuilt for this. The next pass of the feed writes the text for every release whose page carries the mark, history included.

### binaries.yml, docs/ACCOUNTS.md · FormCAD's worker programs are built, signed and drafted here {#binaries}
- refers-to: .github/workflows/binaries.yml :: ready, credential, build, assemble, publish; docs/ACCOUNTS.md :: The binaries workflow and formai-binaries; scripts/windows_signing.py :: prepare, sign; scripts/release_credential.sh
- kind: decision
- logged: v0.19.0 · 2026-11-19

FormCAD does not ship its OpenCascade kernel or its Netgen mesher inside the app (LGPL: the user must be able to replace them). The app downloads each as a separate program from a release of `nodemode-dev/formai-binaries`. Those programs have to be frozen on four runners, signed, notarized, recorded and released, and until now the workflow that did it lived in FormCAD's own repository. Its first publishing run (2026-11-19, about 21:32 EST) stopped in seconds because that repository holds no signing value, and it must not: signing identities and keys are formcompiler secrets only. So the workflow is here.

What stays FormCAD's: every step that knows what a worker is. The workflow checks FormCAD out at the workspace root and runs its scripts (`setup/install_<kind>` with `FORMCAD_LOCKED=1`, `setup/freeze_<kind>`, `release/sign/macos_sign.sh`, the tools under `release/formCAD-binaries/tools`, `release/sbom/formcad_sbom.py`). What is formcompiler's: the runners, the values, the keychain and notary key steps (the same two as desktop-release.yml), Windows signing (`scripts/windows_signing.py`, unchanged) and the release.

Five jobs.

- `ready` (signing environment, Linux): names every missing signing value in one message and refuses a release number with anything but digits, letters, dots and dashes. It is the fork guard for the build.
- `credential` (release environment, Linux): only when `publish` is checked, it mints the release token for formai-binaries, checks the tag is free and creates and deletes a draft `probe-<run>-<attempt>` there. A token's reach is only proven by a write; the repository's `permissions.push` reports the owner's role, not the token's. Both of these run before any macOS or Windows runner is asked for.
- `build` (signing environment, four runners): the same platforms FormCAD's records name, `macos-15`, `macos-15-intel`, `ubuntu-22.04`, `windows-2025`. The Mac runners are pinned and not `macos-latest`, because the runner's system is the worker's recorded minimum. Windows is `windows-2025`, the image the signing check runs on; FormCAD's own workflow froze the kernel on `windows-2022`, so the freeze on 2025 is new.
- `assemble` (no environment, no secret but the read token): merges the four records, pins the upstream source, writes the release files, runs FormCAD's record check and keeps the result as an artifact for 30 days.
- `publish` (release environment, only with `publish`): checks out formcompiler only, downloads that artifact and creates the draft. It runs no FormCAD code, as release.yml's publish job runs none of the app's.

Windows: only the worker's own `.exe` is signed, which is what `windows_signing.py sign` does with a loose file and what the app builds get; the libraries beside it keep the signatures their makers gave them or none. A step after it fails the job when the program is `NotSigned` or `HashMismatch`, because `sign` returns quietly when the values are absent. macOS: every Mach-O in the folder is signed by FormCAD's script with the identity from the build keychain, and the folder is notarized as a zip; loose files cannot carry a stapled ticket, so Gatekeeper checks online.

The signed program is started once before it is recorded (the hello handshake FormCAD's freeze already does before signing).

`publish` unchecked is a full rehearsal: it builds, signs, notarizes and assembles, and stops before the release. Nothing here is started by the watch or the tick; a person starts it.

For the owner, once: the release GitHub App has to be installed on formai-binaries (docs/ACCOUNTS.md).

Not run before the first use: the whole workflow. actionlint with shellcheck passes and the guard tests pass; the freeze, record and pack commands of the build job ran in FormCAD's own workflow on 2026-11-19, and the merge and release files were run only on stand-in programs; signing, notarizing and the release step have never run for a worker anywhere.

### desktop-release.yml, tests/test_build_timeouts.py · the job has room for the start check {#job-56}
- refers-to: .github/workflows/desktop-release.yml :: build (`timeout-minutes`); tests/test_build_timeouts.py :: OTHER
- kind: fix
- logged: v0.18.0 · 2026-11-19

The build job's limit for Windows and Linux was 49 minutes: 40 for the Build step and 9 for everything after it. The start check adds a step of up to 6 minutes after the build, so a Windows build that used most of its 40 could be killed during the check, and a killed job is a failed release for a build that was fine. The limit is 56 (49 plus the 6 and one more). The expression keeps its shape, one number for everything that is not a Mac, so Linux gets the same 56; a limit costs nothing unless it is reached. `OTHER` in the test is `(40, 56)`, was `(40, 49)`: the test pins the numbers so that they change together, and this is that change. The cache-window test (at least 9 minutes after the Build step) still holds, with 16.

### desktop-release.yml, release.yml, registry.py, docs/REGISTRY.md · the Windows start check runs in every Windows build and does not fail it
- refers-to: .github/workflows/desktop-release.yml :: the `windows-start-check` input, Windows start check, Keep the Windows start check; .github/workflows/release.yml :: desktop (`windows-start-check`); scripts/registry.py :: TOP, WINDOWS_START_CHECK, validate, config; docs/REGISTRY.md :: Top level
- kind: decision
- logged: after v0.17.2 · 2026-11-19

The step sits after "Sign the Windows files" and the macOS notarization and before "Stage", so it installs the signed installer, the one people get, and reads it from where the build left it. It runs on every Windows platform of the matrix unless the app's entry says `off`.

`windows_start_check` in an app's entry is `report` (the default, so no entry changes), `gate` or `off`. `registry.py` refuses any other value, `config` hands it to release.yml, and release.yml passes it to the build as the `windows-start-check` input. No app is set to `gate`.

It does not fail the build: `continue-on-error` is true whenever the value is not `gate`, the script exits 0 in `report` mode whatever it found, and the upload of the report is `continue-on-error` too. Under `gate` the same step fails the Windows build when a step of the check fails or the step runs out of time. That is one expression, not a constant true, so that the documented value `gate` does what the document says the day an entry uses it; until then it is true for every app.

The report is kept as the artifact `start-check-<app>-<platform>`. The name must not begin with `formcompiler-<app>-`: the release files job downloads every artifact matching `formcompiler-<app>-*` into the folder it releases from, and a report must never become a release file.

The step has 6 minutes of its own. The job's limit is unchanged (49 minutes on Windows, 40 of them for the build), so a Windows build that used nearly all of its 40 minutes could now reach the job's limit during the check or the staging after it. Windows builds have finished well inside that so far; if one comes close, the job's limit is the number to raise, with `tests/test_build_timeouts.py`, which pins it.

`CHECK_PLATFORM` and `CHECK_MODE`, not `PLATFORM`: MSVC's environment sets `Platform`, and Windows merges the two names (the v0.9.9 entry).

Checked here: both workflows load as YAML and the step is between the notarization and Stage; `registry.py check` passes for the 32 entries; `validate` accepts the three values and refuses another string and a boolean; `config` gives `report` for an entry without the field; the 495 existing tests pass unchanged. actionlint is not on this machine and was not run. Not seen: the step on GitHub. No test was added.

### scripts/windows_start_check.py · every Windows build is installed, started, closed and started again on its runner
- refers-to: scripts/windows_start_check.py (new) :: the limits at the top, pe_subsystem, pe_head, choose_program, pick_installer, install_command, uninstall_command, tree, app_windows, console_windows, error_dialogs, Desktop, Session, one_start, engines_alone, check, markdown, write_report
- kind: decision
- logged: after v0.17.2 · 2026-11-19

Why: nobody who builds these apps has a Windows machine at hand, and a tester found apps that would not open. The Windows runner that builds an app can also start it, so each Windows build now says whether the app opens, stays open, closes cleanly and opens again. Standard library only (`ctypes`, `winreg`, `struct`), so it needs nothing installed.

What it does, in order. It takes the installer from the same globs the Stage step uses (`stage.DEFAULT_ARTIFACTS` or the entry's `artifacts`), the NSIS `-setup.exe` when there is one and the `.msi` otherwise. NSIS is run as `"<setup>" /S /D=<folder>` (the `/D=` must come last and unquoted, so the command is a string and the folder is under `RUNNER_TEMP`, which has no space); the MSI as `msiexec /i <file> /qn /norestart /l*v <log> INSTALLDIR=<folder>`. If the folder asked for holds no program afterwards, the uninstall keys in the registry are searched by the app's names and the folder found there is used and reported as such. Every `.exe` under the install folder is listed with the subsystem in its file header (2 window, 3 console).

The program to start is chosen by FormPortal's rule, written again here in Python: a name `form-app.json` declares under `launch.windows` wins when it is a window program; otherwise never an uninstaller (`unins...`), never a helper (a name ending `-engine`, `-core`, `-server`, `-backend`, `-host`, or starting `fw`), then the program named for the app (its registry name, its title, each also with `-desktop`), then the only candidate left; and the pick must be a window program by its header. The workflow passes the registry name and the title, not the catalogue id; the names made from them (`form.md` gives `formmd` and `form-md`) cover every app in the registry today.

A start is: run the program with no streams, then look twice a second until a visible top-level window with a size belongs to the app. "Belongs to the app" is the process tree under the started program (`CreateToolhelp32Snapshot`), plus every process seen in that tree earlier that is still alive under the same name, plus every process whose program file is inside the install folder (`QueryFullProcessImageNameW`). The second and third are what find an engine whose shell has already gone: its parent no longer exists, so the tree alone would call the folder clean. The `Popen` objects are kept to the end so Windows cannot give a started program's id to another process while the check still reads the tree under it. After the window shows it is watched for `STAY_OPEN` seconds, which is the case of a loading window that goes away. Then `WM_CLOSE` is posted to each of the app's windows, as the close button would, and the step passes when no process of the app is left within `EXIT_LIMIT`. Nothing is stopped between the first run and the second: what the first leaves running is what a person would have at their second start, and that is the failure the tester met. Leftovers are ended (`TerminateProcess`, only processes found by the rule above) after the second run, so the uninstall can work.

Consoles: a visible window of class `ConsoleWindowClass` (or Windows Terminal's `CASCADIA_HOSTING_WINDOW_CLASS`) that belongs to the app or was not there before the start is reported as a console window. A `conhost.exe` in the tree is reported apart and worded as showing nothing by itself, because a shell that hides its engine's console still gets one.

Error dialogs (added the same day, after a tester's screenshot of an engine built with no console that stopped at PyInstaller's dialog "Unhandled exception in script", with the app's window never coming): every look also searches for a visible dialog (class `#32770`) of the app's processes, and for a window with that exact title anywhere. One found fails the step it shows in; its title and the text of its controls are kept (`GetWindowTextW`, and `WM_GETTEXT` with a one-second limit when that gives nothing); and it is closed with `WM_CLOSE` so the run goes on. A dialog never counts as the app's window, and one that was on screen before the check started the app is not counted against it. `main` sets standard output to replace what the runner's code page cannot print, so a window title or dialog text in another script cannot end the check with an encoding error after the report is written.

The engine alone: after the two runs, each helper under the install folder whose name ends in one of the five endings (not the `fw` tools, not the uninstaller) is started alone with `DETACHED_PROCESS`, no standard streams and handles not inherited, for up to `ENGINE_WAIT` seconds. The step fails only for an error dialog. Anything else is written down and passes: it opened the app, it left with a code, or it is still running with no window. Today's engines are expected to be "still running"; that is recorded, not judged, until the apps change. Whatever it left is ended. The registry has no field to skip a helper, so all are tried.

Logs: when a step failed, the newest `.log` files changed since the check began are read from `%APPDATA%`, `%LOCALAPPDATA%` and `%USERPROFILE%` under each of the app's names and its Tauri identifier (read from `src-tauri/tauri.conf.json` in the checkout), and from the install folder; the last 40 lines of at most three files go into the report. A failed MSI install adds the end of msiexec's own log.

The report is `windows-start-check.json` and `.md` in `formcompiler-start-check/`, and the same Markdown is appended to the job summary: one row per step with passed, FAILED or not run, the seconds it took and what was seen, then the programs with their kind, the processes at each step, the dialogs and the log ends. A failed step also raises one warning on the run (an error under `gate`).

Time: the limits are constants at the top and are printed in every report, so the first real runs say what they should be. Everything before the uninstall shares one allowance (`BEFORE_UNINSTALL_LIMIT`, 255 s); a step that has less than 5 s left is written as not run. With the uninstall (60 s) the worst case stays under the workflow step's 6 minutes. A usual run should take about two minutes.

It only removes the folder it chose itself; an app that installed elsewhere is uninstalled by its own uninstaller and its folder is left alone. The app's data folder is read for logs and never written or removed. `report` mode never exits non-zero for a failed step, and an exception inside the check becomes a failed row "the check itself" instead of a traceback.

Seen working here (Linux, so nothing of Windows itself): the header reader on PyInstaller 6.22.3's eight Windows bootloaders (`run.exe` 3, `runw.exe` 2, 32 and 64 bit, agreeing with `file`), and `None` for an ELF file, a text file, a missing file and two cut-off headers; the choosing rule on the tester's folder (`formvis.exe`, where the name sorted first is `formvis-engine.exe`) and on stand-in folders for 23 apps; the installer pick and both command lines; the tree, window, console and dialog filters on made-up rows; and `Session` with `one_start` driven end to end by a stand-in desktop over real processes (opens and closes twice; leaves its engine so the second start quits; never shows a window; quits at once; shows an error dialog), then the report written from that run. Never run anywhere: the whole `Desktop` class (every `ctypes` call into user32 and kernel32), `registry_value`, `webview2_version`, `registered_folders`, `run_quiet` on a real installer, `check` from top to bottom, the `alone` branch of `Session.start`, `engines_alone`, `Session.stop_all` against Windows, and `main` past its Windows-only return. The first Windows build after the merge is their first run. No test was added.

### scripts/gate.py, ledger.py, watch.py, github_api.py, .github/workflows/release.yml · the gate waits for the app's checks, and a refusal at the gate is not a failed build
- refers-to: scripts/gate.py :: main (`--wait-minutes`, `--every`); .github/workflows/release.yml :: gate (`timeout-minutes`, the gate step); scripts/ledger.py :: REFUSED, at_gate, state_of, fold, started; scripts/watch.py :: Lazy.fold, Lazy.at_gate, Lazy.refused, watch_app; scripts/github_api.py :: gate_refused
- kind: fix
- logged: v0.17.2 · 2026-11-19

Fault (2026-11-19, FormCel 0.44.0): a release run started minutes after the merge stopped at the gate with "checks not finished at ec91813a2: ci.yml pending". FormCel's `ci.yml` runs on the push to `main` and again on the push of `compile_v0.44.0`, one after the other for the same commit, so the checks are pending for some time after the compile branch exists. The gate treated "not finished" like "failed" and ended the run. Since v0.17.1 the watch then held that commit as a failed build, so it would not have started it once the checks passed.

The gate now waits. `--wait-minutes 45` (set in release.yml; the script's default stays 0, so every existing caller and test behaves as before) asks `readiness.evaluate` again every 60 seconds while the answer is `wait`, and prints one line each time. Any other answer ends the loop at once: `ready` goes on to the build, `refuse` or `skip` stops the run with its reason, exactly as before. After 45 minutes of `wait` the run stops with the same sentence plus what to do (Re-run failed jobs once the checks pass). The releases, the active titles and the built titles are read once, before the loop; only the commit's own state is read again. The job's limit is 60 minutes, was 10. A waiting gate holds the app's `release-<app>` group, which is what a release of that app should do.

A run that ended at the gate is `refused` in the watch's record, not `failed`. `gh.gate_refused` reads the run's job list once (the job named `gate` concluded `failure`) and the answer is kept in the record under `gates`, keyed by run id and attempt, so each failed run costs one request ever. A `refused` commit is not held, by the record or by the older failed-or-cancelled title lookup: the watch asks `evaluate` as if no run had been made, starts the commit when the answer is `ready`, and writes the start down. The gate and the watch ask the same function, so a commit the gate refused for a lasting reason is refused by the watch too and nothing is started.

A start now keeps the number of the last run seen for that commit, and an older or equal run no longer replaces a `started` mark. Without that, the pass after a start (before the new run is listed) would have read the old refused run again, cleared the mark and started the commit a second time.

If the job list cannot be read, the error ends that app's part of the pass as "could not check the release runs" and nothing is started for it; the next pass asks again.

Seen working, against stand-ins: a commit refused at the gate while its checks ran is not started while `evaluate` says wait, is started once when it says ready, is not started again on the next pass before the new run is listed, nor after; a build failure beside it stays held; the job list is asked for once per failed run. `gate.main` with two `wait` answers and then `ready` passes after two waits; with no wait it stops at once. The six passes of the v0.17.1 entry behave as before. The 495 existing tests pass unchanged. Not seen: a run on GitHub. No test was added.

### scripts/ledger.py, watch.py, github_api.py, .github/workflows/watch.yml · the watch builds a commit once
- refers-to: scripts/ledger.py (new); scripts/watch.py :: held_reason, Lazy.fold, Lazy.known, Lazy.note_started, watch_app, main; scripts/github_api.py :: release_runs; .github/workflows/watch.yml :: the two cache steps, the `again` input
- kind: fix
- logged: v0.17.1 · 2026-11-19

Fault (2026-11-19): the watch started `formvis 2.3.6 at 0ce5eb8d` a second time (run 235) after the first run of that same commit had failed on Windows, and it built formsculpt 1.21.1 (run 230) after a person had already run it as `formsculpt 1.21.1 at compile_v1.21.1` (run 222). Each repeat is a full build on every platform that ends the way the first one did.

Cause: the watch had no memory of its own. It knew an earlier run only by finding the exact title `<app> <version> at <full sha>` in the Actions run list, in three lookups (active, failed or cancelled, succeeded). Two things defeat that. A failed run that someone deletes from Actions is gone from the list, and the next pass starts the commit again (the release list jumps from 233 to 230 to 228: failed runs are removed routinely). A run a person starts with a branch or tag name in `ref` is titled `... at compile_v1.21.1`, which no lookup matches.

Now the watch keeps a record, `.watch/record.json`: one entry per app and commit, `{"state", "number", "by"}`. Each pass reads the newest 300 release runs once (`gh.release_runs`, three pages at most), folds every one into the record by its run id (`ledger.fold`), and holds back a commit the record knows. A title that names a branch or tag is resolved to the commit that ref points at when the watch first sees the run, and the run id keeps that commit from then on, so a branch that later moves to a new commit is a new build. The newest run of a commit decides its state, so Re-run failed jobs on the old run shows as running and then as its result. A build the watch starts is written down at once as `started`, before any run is listed. A run that was running or waiting for approval and is no longer listed becomes `gone` (`ledger.settle`): how it ended is not known, and the reason says so instead of saying it still runs.

The key is app and commit, with no version in it: the gate refuses a commit whose version file does not name the ref's version, so one commit is one version. A new version or a new commit on the same compile branch has no entry and builds as before.

The three title lookups stay as they were and are asked first; the record is the fourth branch, reached only when `evaluate` says ready. `running` (which stops a lower version of the same app from starting) is also true for a record entry that is running, waiting or started; a failed or cancelled entry does not hold lower versions back, as the title lookup never did.

Where the record lives: the Actions cache, key `watch-record-<run id>-<attempt>`, restored by the prefix `watch-record-` (the newest wins). It is saved only when the pass changed it (`record=changed` step output, written before the outage exit so a pass that started something and then failed still saves). The cache survives the deletion of runs, needs no token beyond the job's own, and adds no commit to `main`. A cache unused for seven days is dropped by GitHub; the watch reads it every 15 minutes. If the record is ever lost the watch falls back to the three title lookups, which is the behaviour before this entry.

`--record` is passed only by watch.yml. Without it (`watch.py --dry-run` on a laptop, every existing test) no record is read, no run list is fetched and nothing changes. A dry run reads the record and never writes it.

`again` (watch.yml input, `--again <app>`): for that app, this pass ignores the record and the failed-or-cancelled lookup, so a commit can be started once more without anyone starting release.yml by hand. It does not override a succeeded run or anything `evaluate` refuses. The start is written to the record, so the next pass holds it again.

The time in a `started` entry is US Eastern (`zoneinfo`, with a fixed EST fallback if the runner has no zone data); it is shown only in the reason for a start whose run never appeared.

Seen working: `watch.main` run six times against stand-in run lists with a real record file (a failed run held and still held after the list is emptied; a run titled by branch name held as succeeded; a run waiting for approval held, then reported as gone once unlisted; a new app started once and not again; a dry run with Again writes nothing; Again starts the held commit; a new version at a new commit starts; Re-run failed jobs on the old run shows as running). The 495 existing tests pass unchanged. Not seen: a run on GitHub, so the two cache steps and the `record` step output are unproven until the first scheduled watch after the merge. No test was added; the behaviour is to be seen on GitHub first.

### README.md, CONTRIBUTING.md, docs/ACCOUNTS.md · the documents match the registry and the workflows
- refers-to: README.md :: Status, Flow, the hero caption; CONTRIBUTING.md :: Setting up, Releases; docs/ACCOUNTS.md :: Register it once; .github/workflows/watch.yml, tick.yml
- kind: fix
- logged: v0.17.0 · 2026-11-19

The README said the app builds "the 13 launch apps"; no registry entry has a launch flag and apps/ holds 31 entries, 30 enabled, so it now says it builds every enabled app in `apps/` and carries no number. The hero caption said the screenshot showed "the three apps the catalogue lists today"; releases.json lists far more now, and the picture cannot change here, so the caption says the listing is as it stood when the screenshot was taken. The test count in "Tested" (492 in 23 files) was confirmed by running the suite on this branch: 492 passed.

The watch runs every hour: watch.yml's own schedule is `17 * * * *` UTC, and it can also be started by hand. tick.yml also starts it every 15 minutes while it holds the clock (scripts/tick.py), so the README Flow line and CONTRIBUTING.md Releases now say both, in that order, instead of calling the hourly schedule a backup of the tick. CONTRIBUTING.md pointed at two README sections that do not exist ("Run the scripts by hand", "How a release flows"); it now names "Run it from source" and "Where releases come from". docs/ACCOUNTS.md named the `nodemode-ai` organisation twice; `nodemode-ai` is the owner's user name and the organisation is `nodemode-dev`.

Not changed: the version sites (VERSION, the README badge, the CHANGELOG newest heading and the "Current build version" line above), which the release commit sets; apps/*.json, whose `catalog.state` is held for the owner.

### README.md, CONTRIBUTING.md · the documents say what the tree holds
- refers-to: README.md :: version badge, "registered apps", "Tested"; CONTRIBUTING.md :: the folder table, Releases; tests/conftest.py :: VERSION_SITES
- kind: fix
- logged: v0.16.0 · 2026-11-18

The README badge still said v0.14.5 after v0.15.0 and v0.15.1, because nothing compared it with `VERSION`; it now says the current version and is the fourth entry of `VERSION_SITES`, so `tests/test_f4_versions.py` fails when it falls behind (the pattern reads `badge/version-v<x.y.z>-eef0f4`; on the previous README it reads 0.14.5). apps/ holds 31 files, 30 of them enabled (formpublisher is not), where the README said 28. The test count is the suite's own (489 in 22 files, after this release's tests).

CONTRIBUTING.md listed feed and yank workflows, which moved to the private publishing pipeline at v0.8.0, and left out tick and windows-signing-check; the six workflows are now named as they are in `.github/workflows`. The scripts row names all 21 Python scripts and `release_credential.sh` (feed.py and yank.py are run by the publishing pipeline, which checks this repository out). docs/ holds REGISTRY.md and ACCOUNTS.md and no going-public checklist, so the row no longer promises one. `releases.json` and `yanked.json` change through the publishing pipeline's pull requests (CLAUDE.md, Commits; the `chore(catalog): releases.json after ...` merges in the history), not through a workflow here.

Left as they are: the README's "13 launch apps" (its meaning is not defined in the tree) and the CHANGELOG's earlier test counts, which were right for their releases.

### agents.py · a folder link that leaves the skills folder stops the release
- refers-to: scripts/agents.py :: leaves, skill_files; docs/REGISTRY.md :: `agents` ("A symbolic link that leaves the skills folder stops the release"); tests/test_signing_and_skills.py
- kind: fix
- logged: v0.16.0 · 2026-11-18

REGISTRY.md promises that any symbolic link leaving the skills folder stops the release; `skill_files` checked only file links. A temporary skills folder showed two gaps: a folder link inside a skill pointing outside was passed over in silence (os.walk with `followlinks=False` does not descend it), and a skill folder that was itself a link to an outside folder was walked (os.walk lists the top folder it is given, link or not) and its outside files went into the archive. `leaves(path, root)` is the one test (a link whose resolved target is not under the skills folder); `skill_files` now applies it to the skill folder itself, to every subfolder it keeps (those in SKIP_DIRS are dropped first, as skipped files are, and nothing under them is archived) and to every file, and stops with `::error::<path> links outside the skills folder`.

Unchanged, because the rule does not cover it: a folder link that stays inside the skills folder is still not followed, so its files appear once, under their real path. No public app's skills folder holds a link: `agents.py build` and `check` pass for all 20 entries with a skills folder whose repository is cloned.

Run 2026-11-18 on a temporary app: before the change, a subfolder link to an outside folder gave rc 0 and an archive without it, and a skill folder linked to an outside folder gave rc 0 and an archive with its SKILL.md; after it, both stop with the error, a link inside the folder still gives rc 0 and the same two files, a link under a skipped node_modules is ignored, and an outside file link still stops the build. Tests were added after these runs and fail without the change.

### versions.py, readiness.py · the gate keeps the family's version rule
- refers-to: scripts/versions.py :: LIMITS, RULE, next_in_rule, rule_breach; scripts/readiness.py :: evaluate; docs/REGISTRY.md :: `version`; tests/test_versions.py; tests/test_triggers.py
- kind: feature
- logged: v0.16.0 · 2026-11-18

The owner's rule: x.yy.z with x 0 to 9, yy 0 to 99, z 0 to 9, no zero padding; a fix after z reaches 9 is the next yy with z 0, and after yy 99 the next x. The gate already refused zero padding (the `(0|[1-9]\d*)` groups of `SEMVER`, `COMPILE_BRANCH` and `VERSION_TAG`) and ordered versions by integers, so 0.15.9 < 0.16.0; it accepted 0.15.10, 0.100.0 and 10.0.0.

`rule_breach(version)` answers "" for a version inside the rule and otherwise a message that states the rule and names the version to use instead (`next_in_rule` carries z past 9 into yy and yy past 99 into x, keeping a prerelease part; past 9.99.9 there is none, and the message says to ask the owner). A leading `v` is dropped, as `gate.py` does with `--version`. It checks only the three numbers: a prerelease part is not limited. `readiness.evaluate`, which both `gate.py` and `watch.py` decide with, calls it as soon as the ref names a version and refuses before the release list, `on_main`, the tag, the version file or the checks are consulted. A refusal does not hold the app in the watch (only ready, waiting, running or built refs do), so a lower in-rule ref behind it still starts.

Left alone on purpose: `semver_key` and `channel` still read any semver, so release lists, drafts and the catalogue order exactly as before; `plan.py`, `agents.py`, `feed.py` and `yank.py` keep `SEMVER`. No published history is affected: the 101 `v<version>` tags in the local clones of the 23 public app repositories and the family's other public repositories, read on 2026-11-18, are all inside the rule.

Run 2026-11-18: `rule_breach` on 0.15.9, 0.16.0, 9.99.9, 1.2.3-beta.1 and v2.3.5 answers ""; on 0.15.10 it names 0.16.0, on 0.100.0 and 0.99.10 it names 1.0.0, on 1.2.10-beta.1 it names 1.3.0-beta.1, and on 10.0.0 it says 9.99.9 is the last; 0.05.1 is not a version. `gate.main` with GitHub faked: compile_v0.15.10 fails with the message as `::error::`, compile_v0.15.9 passes and writes its outputs. `watch.main` with both branches: 0.15.10 refused, 0.15.9 started. Tests were added after these runs.

### apps/*.json · notes_for_owner sentences that no longer match the app repositories
- refers-to: apps/formcut.json, apps/formDAM.json, apps/formtxt.json, apps/format.json, apps/formtray.json, apps/formweb.json :: notes_for_owner
- kind: fix
- logged: v0.16.0 · 2026-11-18

Each sentence was read against the app's clone and formportal's `catalog/products.json` (last changed in formportal 2b039b5) before it changed; only the wrong sentences changed.
- formcut: `setup/build_release` accepts four triples, `x86_64-apple-darwin` among them, and the entry builds macos-x64 (since v0.11.0); the note said three triples and no Intel Mac build.
- formDAM: products.json gives `ai.nodemode.dam` and Apache-2.0, and the repository's LICENSE is the Apache License 2.0; the note said `dev.formai.formdam` and GPL-3.0-only.
- formtxt: products.json lists it with the entry's own id, name, kind, summary, identifier and licence; the note said it was not listed. The macOS engine description (onedir under `src-tauri/engine`, shipped as resource `engine` by `tauri.macos.conf.json`, every Mach-O signed in `setup/freeze_backend`, `bundle.macOS.entitlements`) still holds at 0.33.0, so the version it names is 0.33.0, not 0.30.3.
- format and formtray: products.json lists both; the notes said neither was. The new sentence names the one field each still differs in (format's name FormAT against Format; formtray's summary "every FormAI app" against "every Form app"); the catalog fields themselves are not changed here.
- formweb: products.json gives `ai.nodemode.formweb`, as tauri.conf.json does; the note said `dev.formai.formweb`.

Run 2026-11-18: `registry.py check`, 31 valid; each file parses; the self-check's em dash and emoji scan is clean.

### apps/formportal.json · catalog.identifier is studio.formai.portal
- refers-to: apps/formportal.json :: catalog.identifier
- kind: fix
- logged: v0.16.0 · 2026-11-18

REGISTRY.md says `identifier` is the app's real bundle identifier from its `tauri.conf.json`. FormPortal's has been `studio.formai.portal` since its v0.58.0 (formportal commit f8237ce); the entry still said `dev.formai.portal`. `releases.json` on main repeats the old value until the publishing pipeline next writes it; it is not edited here.

Run 2026-11-18: `registry.py check`, 31 valid; `catalog.py build --releases` on an empty object gives product `formai` the identifier `studio.formai.portal`.

### apps/formdeck.json · the catalogue names FormDeck, under the id formslide
- refers-to: apps/formdeck.json :: catalog.name; docs/REGISTRY.md :: `catalog`
- kind: fix
- logged: v0.16.0 · 2026-11-18

`catalog.name` said FormSlide, the app's old name; the app is FormDeck, and formportal's `catalog/products.json` lists id `formslide` with name `FormDeck`. REGISTRY.md says `name` follows that file where the app is listed there; nothing in `registry.py`, `catalog.py` or the tests compares the two, so no check depended on the old name. `catalog.id` stays `formslide`, because installed copies of FormPortal know the app by that id. The name also reaches `form-app.json` (`agents.py` writes `name` from `catalog.name`).

Run 2026-11-18: `registry.py check`, 31 valid; `catalog.py build --releases` on an empty object lists product `formslide` with name `FormDeck`.

### apps/formcel.json, apps/formtxt.json · the skills folder and the MCP server are declared
- refers-to: apps/formcel.json :: agents; apps/formtxt.json :: agents; scripts/agents.py :: build, check
- kind: fix
- logged: v0.16.0 · 2026-11-18

Both entries said `{"skills": "", "mcp": false}`, so every release shipped a `form-app.json` with `mcp.available` false and no skills archive, although each repository tracks two skills under `.claude/skills` (`<app>-driving`, `<app>-harness`, each a SKILL.md and one sub-skill) and an MCP server (`backend/app/routers/mcp.py`, `setup/mcp_stdio.py`, `setup/mcpb.py`). Both now say `{"skills": ".claude/skills", "mcp": true}`. No `mcp_launch`: the manifest says only that a server exists, as for every other entry.

Run 2026-11-18, the two calls release.yml makes, against the app clones at their newest tags (formcel v0.43.0 at 33edd86, formtxt v0.33.0 at 66bedaf), into a temporary folder: `agents.py build` wrote `formcel-skills-v0.43.0.zip` (2 skills, 4 files, 7334 bytes) and `formtxt-skills-v0.33.0.zip` (2 skills, 4 files, 7685 bytes) and a manifest with mcp yes; `agents.py check` passed both. Neither skills folder holds a symbolic link.

### apps/formCAD.json · FormCAD is registered
- refers-to: apps/formCAD.json
- kind: decision
- logged: v0.16.1 · 2026-11-19

FormCAD (nodemode-dev/formCAD, private) builds here for the first time, at 0.18.0 (0.17.0 reaches `main` in the same pull request and is never built). The entry is the one the app repository keeps in its own `apps/formCAD.json`, corrected there against this registry before it was copied: `catalog.summary` was missing; `agents.skills` named `.claude/skills` where the app keeps its two packs in `skills/`; `mcp_launch` is left out until the bundle carries `form-app.json` beside the engine launcher; `macos-x64` is listed, which the check requires since v0.13.5 (mujoco, the one dependency with no Intel Mac wheel, is already excluded there by a marker in the app's requirements); and the build is `contract` like FormVis and FormDeck, not `commands` running `./build_app`, because `build_app` on macOS builds only the `.app` and packs its own unsigned disk image, while `./formCAD desktop build --config <file>` runs `tauri build` with formcompiler's settings on every system. Windows runs `./formCAD` in Git Bash, as FormVis does: the app's own `ci.yml` already runs `setup/install_backend`, `setup/install_frontend` and `setup/freeze_backend` that way on windows-latest for every commit, so three of the contract's five steps are proven before a build starts, while its `.bat` scripts run in no workflow. `cmd` is the fallback named in the entry's notes; from 0.17.0 `formCAD.bat desktop build` passes `--config` and `--target` on to `setup\desktop_build.bat` (before that they were dropped, and only the merged `tauri.windows.conf.json` carried the settings).

Found by building: on Linux the AppImage step failed in linuxdeploy, which could not resolve `libmujoco.so.3.17.0` for the four mujoco plugin libraries in the frozen engine (their run path names the upstream build machine). The app's `setup/desktop_build` now puts the engine's mujoco folder on `LD_LIBRARY_PATH` for `tauri build` on Linux, so the entry needs no `setup.linux` line for it.

`signing.macos` is `apple`, as v0.16.0 made every app and as `tests/test_every_app_notarizes.py` requires. The entry was first written with `developer-id` against v0.15.1 and opened as pull request 59 while v0.16.0 was being merged; that pull request is closed unmerged and this entry replaces it. The frozen engine is large (numpy, scipy, manifold3d, mujoco), so the first Mac builds are the test of whether the notary answers inside the Build step's 60 and 100 minutes. `build.tauri_config` turns rpm compression off as FormVis does, because FormTxt's rpm step hung on such a payload (v0.14.0). `updater.tauri` is false: the app has no updater plugin yet. `release` is `draft` and `catalog.state` is `prelaunch`; the repository is private, so the catalogue leaves the app out whatever is published (v0.14.4).

The app carries no OpenCascade or Netgen: its kernel and mesher workers are separate LGPL programs it downloads from the `formcad/` releases of nodemode-dev/formai-binaries (formcut-binaries, renamed). None is published yet, so a first build opens with 2D drafting and says that no kernel build is published.

Run 2026-11-18, Linux only: `scripts/run_build.py --os linux --cli formCAD --install true --install-args=--lite --install-desktop true --windows-shell=bash` on the app's 0.18.0 tree in an Ubuntu 24.04 container built the deb, the rpm and the AppImage. macOS and Windows have not been run: the first build of 0.18.0 is their test.

### desktop-release.yml · Mac time for the notary, and every app on apple
- refers-to: .github/workflows/desktop-release.yml :: build `timeout-minutes`, steps "Build" `timeout-minutes`, "Notarize the macOS disk images"; apps/*.json :: signing.macos; tests/test_build_timeouts.py; tests/test_every_app_notarizes.py
- kind: feature
- logged: v0.16.0 · 2026-11-18

Why more time. Under `apple` a Mac build waits on Apple twice: Tauri submits the app and polls inside the Build step, and "Notarize the macOS disk images" submits each disk image after it. FormTray 0.16.4's first run (2026-11-18) stopped at the Build step's 40 minutes while Apple was still answering the account's first submissions; both were Accepted later, and Re-run failed jobs finished in 6 and 10 minutes. Recent Intel builds already ran 20 to 30 minutes (FormCut 62), so the old 70 and 79 left no room. The limits are now an expression on `matrix.platform` and `matrix.os`, both from plan.py: Intel 100 for the step and 125 for the job; any other Mac 60 and 85; everything else the owner's 40 and 49, unchanged. A Mac job has 25 minutes after its Build step (the 9-minute cache window plus the disk image step's 15 and a margin); tests/test_build_timeouts.py checks every platform's pair, both windows and the disk image step's limit.

The bounded wait. `notarytool wait` had no limit, so a slow notary used up the job and the run ended killed, with no message. Each disk image now gets at most two waits of six minutes (`--timeout 6m`); after each, `notarytool info` reads the status, and a status other than "In Progress" ends the waiting and goes on to the existing Accepted check. Still "In Progress" after both: the step fails with a message that the build is fine and to use Re-run failed jobs, which submits again once Apple catches up. The step's own `timeout-minutes: 15` covers the two waits and the stapling.

Every app on apple. The v0.14.1 and v0.14.3 `developer-id` switch was for a notary refusing the old account; with the API key on Greg's account (v0.15.0) and FormTray's notarized build checked, every entry is back on `apple`, disabled entries included, and tests/test_every_app_notarizes.py keeps any entry with a Mac platform there. The Notary check step's fallback to `developer-id` for a refused account stays.

### desktop-release.yml · the notary API key and the signing environment
- refers-to: .github/workflows/desktop-release.yml :: build `environment: signing`, steps "Notary API key", "Notary check", "Build", "Post-build", "Notarize the macOS disk images", "Remove the Apple signing keychain"; scripts/run_build.py :: SECRET_GROUPS; tests/test_notary_api_key.py; docs/ACCOUNTS.md :: Mac signing and notarization
- kind: feature
- logged: v0.15.0 · 2026-11-18

Why a key. The Apple ID route needs an app-specific password, and making one needs the Apple ID's two-factor code, which reaches only the device of whoever holds that Apple ID. An App Store Connect API key (Team Keys, Developer role) needs neither, and `notarytool` and Tauri both accept it (`--key`, `--key-id`, `--issuer`; `APPLE_API_KEY`, `APPLE_API_ISSUER`, `APPLE_API_KEY_PATH`).

The key file. GitHub masks a secret only as its whole value per line, and a `.p8` is several lines, so the secret holds its base64 (one line) and the "Notary API key" step decodes it under `umask 077` into `$RUNNER_TEMP/formcompiler-notary/AuthKey_<id>.p8` (directory 700, file 600), masks every line of the decoded file (GitHub masks the base64 secret, not the PEM lines it decodes to, and the app's own build commands can see the path), checks it is a PEM private key and refuses anything else, and writes the path to `FORMCOMPILER_NOTARY_KEY`. The key ID is checked to be letters and digits before it becomes part of a path. The step runs only on macOS under `apple`, so `developer-id` never decodes the key. "Remove the Apple signing keychain" (always, macOS) deletes the whole `formcompiler-notary` folder, whether or not the step got as far as recording the path, so a decode that failed half-way leaves nothing.

One method per build. Each notary step builds a `notary` array: the key when `FORMCOMPILER_NOTARY_KEY` is set, otherwise the Apple ID, password and team, otherwise none (the step says so and exits 0, as before). Every `notarytool` call takes `"${notary[@]}"`. In Build and Post-build, `APPLE_ID` and `APPLE_PASSWORD` are empty while the key is in use and the three `APPLE_API_*` are empty while it is not, and all of them are empty under `developer-id` and while the notary refuses the account, so Tauri never sees two methods. `run_build.py` drops the `APPLE_API_*` group when `APPLE_API_KEY` is empty, as it does for the other groups.

The environment. The build job declares `environment: signing`. Create it with deployment branches "Selected branches", `main` only, and no required reviewer (a reviewer would hold every build). release.yml is started on `main` by the watch, so builds reach it; a workflow on another branch, or one started from another branch with Run workflow, is refused the environment. In a reusable workflow an environment secret is read by the job that names the environment and takes the place of an inherited secret of the same name. The gate holds only once no other copy exists: a workflow on any branch can still read an organisation or repository secret, so after the merge the repository's `APPLE_*` secrets are deleted and formcompiler is taken off the organisation's `APPLE_*` secrets. Create `signing` before the first run that uses it; a job that names a missing environment makes it, with no branch policy. This environment is not `release`: the build job runs the app's own code, as it always has with the signing secrets, and still never sees the release credential.

### yanked.json · the three early releases are yanked so the pipeline can publish a catalogue without them
- refers-to: yanked.json; scripts/catalog.py :: public_only; docs/REGISTRY.md :: `catalog`
- kind: fix
- logged: v0.14.5 · 2026-11-17

v0.14.4 was not enough on its own. The first feed after it (formpipe run 44157781891, started 2026-11-17 at 14:21 EST) built the catalogue without FormFabric, FormSculpt and FormSurface, printed the three notices, and then stopped in "Verify every release the catalogue will list": "the catalogue would drop every release of formsurface, which the store's catalogue lists today, and none of them is yanked or skipped in this run ... the catalogue is not published", once for each of the three. formpipe guards against a catalogue that loses an app the store already offers, and accepts only a yank or a skip of its own as the reason. So nothing was published, and every later feed would stop at the same step, for every app, while the three stayed published on private repositories.

The store's catalogue lists exactly one version of each (no history), so `yanked.json` now holds formfabric 0.25.1, formsculpt 1.21.0 and formsurface 0.62.1, in the shape and order `yank.py` writes. The rows were written by hand, not by the pipeline's yank workflow, so `yank.validate` did not run against GitHub; the three are published releases by the catalogue's own record. A yank is the documented way for a published version to leave the catalogue, and `build` drops a yanked version by itself, with or without `public_only`. FormPortal reads this file from main and refuses a yanked version it finds on GitHub; formai.studio does not read it.

Side effects to know. The reason text is public. A yanked version still counts for the version gate, so nothing below these three can be released. To release them on Thursday 2026-11-19 at 12:00 EST: remove the three rows, make the three repositories public and start a feed; adding releases back is not a drop, so the guard has nothing to refuse. If the rows stay while the repositories go public, formai.studio would show the apps from GitHub while FormPortal and the catalogue would not.

Still open, and only readable in formpipe: whether the guard reads this file from main (assumed, since `catalog.py` does), and what the run's last step, "Every planned release was fed", does when a release is published on a private repository that the catalogue then leaves out. The clean end state is for formpipe's guard to accept "the repository is private" as a reason, which would make a yank unnecessary next time.

### catalog.py · a private repository's releases stay out of the catalogue
- refers-to: scripts/catalog.py :: public_only, main; scripts/github_api.py :: repository_public; docs/REGISTRY.md :: `catalog`
- kind: fix
- logged: v0.14.4 · 2026-11-17

FormSculpt 1.21.0, FormSurface 0.62.1 and FormFabric 0.25.1 are Group 4, due Thursday 2026-11-19 at 12:00 EST, and their repositories are private until then. Their drafts were published on 2026-11-16 at 23:33 and 23:51 EST and on 2026-11-17 at 00:00 EST. `build` listed every enabled entry's published releases whatever the repository's visibility, so the catalogue built on 2026-11-17 at 10:02 EST offered all three from the download store, and both readers opened them two days early: formai.studio calls an app live as soon as the catalogue offers it a release (`Catalog.states`, where the catalogue comes before the site's own rule that a private repository is prelaunch), and FormPortal lists an app the catalogue offers a release for. The schedule holds nothing back in either reader; it only dates the countdown tiles.

`public_only` runs between `fetch_releases` and `build` on the real path: for every repository with at least one release it asks `repository_public` (one `GET /repos/<repository>`, with the app-side token) and empties the list of a private one, printing a `::notice::` that names it. `build` then lists the product with no channels, exactly as it lists an app with no release, which both readers already show as not released. A missing `private` field counts as private and an API error stops the build, as under `--asset-origin github`. `--releases FILE` (the dry runs, the tests, the self-check) is not filtered, so no existing caller of `build` or `fetch_releases` changes. Opening an app is then one act, making its repository public: the site's per-repository resolver and FormPortal's own read of the newest GitHub release both find a public release within their 10 and 15 minute rechecks, and the next catalogue lists it.

Not done here: `entry_origin` still asks `repository_public` again under `--asset-origin github` (one more call per public repository; a private one no longer reaches it on the real path). The files of the three releases are already in the download store and stay reachable by their address; removing them, and whether a private repository's release is copied there at all, is the publishing pipeline's side. No test was written for this; the cases are in the sidecar's TEST_PLAN.md.

Run 2026-11-17: `main()` on its real path with `gh.releases` answering the releases the live catalogue lists and `repository_public` answering private for the three: 30 products, 27 with channels identical to the live catalogue, the three with none, 26 repositories asked once each. The site's `Catalog.states` and `schedule.tiles`, fed that catalogue: 23 live instead of 26, the three prelaunch, "15 Form apps are still buffering." and the three back among the tiles for 2026-11-19.

### apps/*.json · developer-id for every app while Apple refuses notarization
- refers-to: apps/*.json :: signing.macos
- kind: decision
- logged: v0.14.3 · 2026-11-16

Twelve releases started between 17:32 and 17:37 UTC on 2026-11-16 failed on both Mac runners with the notary's 403 ('A required agreement is missing or has expired'), the same answer as on 2026-11-13. Only FormCel, FormTxt, FormTools, FormSculpt, FormSurface and FormFabric had moved to `developer-id`; the other 25 entries still said `apple`. All of them now say `developer-id`. The revert is one search and replace back to `apple` across apps/, once a notarization succeeds.

---

## v0.9.4 · Linux rpm and zsync {#v0.9.4-linux-rpm-zsync}

A linux-x64 run of the release steps for all 13 launch apps on an ubuntu-22.04 VM (2026-11-04) found two problems. Tauri's rpm bundler (default gzip through the `rpm` crate) spent one CPU thread on the 200 MB-plus PyInstaller engines of FormPDF and FormLit until the Build step's 40-minute limit; FormVis finished but spent about 25 minutes there. `{"bundle":{"linux":{"rpm":{"compression":{"type":"none"}}}}}` in `build.tauri_config` brought the whole build to 6.4 and 8.5 minutes with no app change. FormVis's AppImage embeds `gh-releases-zsync` update information, but linuxdeploy writes the `.AppImage.zsync` into its working directory and the runner image has no `zsyncmake`; the entry now installs `zsync` and its first post-build line moves the file into `bundle/appimage/`.

---

## v0.9.3 · macOS setup ignores Homebrew for OpenCV {#v0.9.3-opencv-setup}

A local run of the macOS release steps for all 13 launch apps (2026-11-04) found OpenCV, built from source because of `PIP_NO_BINARY`, linking Homebrew's OpenEXR and Imath; PyInstaller then bundled dylibs with `minos 26.0` into FormLit and FormVis, which declare macOS 12 and 14. A cached wheel also broke once Homebrew upgraded OpenEXR. The setup lines now pass `-DWITH_OPENEXR=OFF -DWITH_VTK=OFF -DWITH_QT=OFF -DWITH_GTK=OFF -DWITH_EIGEN=OFF` (FormCut's own `prepare_cv.py` set, without its module list) and `CMAKE_BUILD_PARALLEL_LEVEL=4` (OpenCV took 23 to 24 minutes serially on Apple silicon). FormVis reads EXR through its contained OpenEXR binding when OpenCV has no EXR codec. The pip cache key includes the setup line, so these entries start a fresh cache. `brew install` setups gain `HOMEBREW_NO_AUTO_UPDATE=1 HOMEBREW_NO_INSTALLED_DEPENDENTS_CHECK=1`.

---

## v0.9.0 · releases on the app repositories {#v0.9.0-app-repo-releases}

The owner decided on 2026-11-03 that each app's Releases page is the app repository's own: formcompiler builds, signs and gates, and creates the release where the app lives, tagged `vX.Y.Z` at the gated commit. Until now every release was `<app>-vX.Y.Z` on formcompiler, with `GH_REPO: ${{ github.repository }}` and the Actions token. The releases already made here are not migrated by anything: the owner recreates the ones the catalogue should keep (formportal 0.53.5 is the one `releases.json` lists today) on their app repositories, or deletes them; the catalogue no longer reads formcompiler's releases, so until then those apps have no channel.

### release.yml · assemble and publish: the release environment and the write credential
- refers-to: .github/workflows/release.yml :: assemble, publish :: Release credential, App token for the app repository, Create or refresh the draft on the app repository, Supersede older drafts, Publish; scripts/release_credential.sh
- kind: decision
- logged: v0.9.0 · 2026-11-03

`github.token` cannot write to another repository, so the release needs a credential of its own, and the job that holds it must run no app code: the registry's `assets` command (`bash -c "$ASSETS"` in the app's checkout) and the `notes` command (`scripts/notes.py --command`) are the app's, and a hostile app commit could put a fake `gh` on `GITHUB_PATH` or read the runner's memory in a later step of the same job. So `assemble` makes the release files (download the platform artifacts, the app's assets, `form-app.json`, the FormPortal bundles, `SHA256SUMS.txt`, `latest.json`, the notes file) with no environment and no token, and uploads `dist/*` plus `release-notes.md` as the artifact `formcompiler-release-<app>` (named so that `assemble`'s own `formcompiler-<app>-*` download pattern never matches it on a re-run; `overwrite: true` for the same reason). `publish` needs `assemble`, checks out formcompiler only, downloads that artifact to `release/` and does the draft, the supersede and the publish. It runs in the `release` environment (the one v0.8.0 left unused) and reads two shapes from it: a GitHub App (`FORMCOMPILER_APP_ID`, `FORMCOMPILER_APP_PRIVATE_KEY`), for which `actions/create-github-app-token` v3.3.0 (pinned by SHA) mints a one-hour token for the one repository being released (`owner: nodemode-dev`, `repositories: <name>`, `permission-contents: write`, so the token holds nothing else even if the App is given more later); or the fine-grained `FORMCOMPILER_WRITE_TOKEN`. `scripts/release_credential.sh` chooses by which secrets exist (`secrets.X != ''` in `env:`, never in `run:`), writes the repository's short name for the App input, and fails with `::error::` naming docs/ACCOUNTS.md when neither is set, before the artifact download, so a misconfigured job wastes nothing; the tests run the script under bash for the three cases. There is no fallback from a failed App mint to the token: the mint step fails the job, and the owner fixes the installation. Only the three steps that write carry `GH_TOKEN: steps.app-token.outputs.token || secrets.FORMCOMPILER_WRITE_TOKEN`; the asset, manifest, checksum and notes steps have no token at all, and the app checkout keeps the read-only `FORMCOMPILER_APP_TOKEN`. The job's own permission drops to `contents: read`. Environment secrets are not passed by `secrets: inherit` to desktop-release.yml, which is why they live in the environment and not at repository level: the build jobs run the app's scripts. v3 of the action deprecates `app-id` for `client-id`; the secret keeps the owner's name `FORMCOMPILER_APP_ID` and holds the client ID (the numeric ID is accepted there too).

### release.yml · assemble: GH_REPO, the tag and the target
- refers-to: .github/workflows/release.yml :: assemble; scripts/gate.py :: main; scripts/release_assets.py
- kind: decision
- logged: v0.9.0 · 2026-11-03

`GH_REPO` is the registry entry's `repository` in every step that touches a release; a test refuses `GH_REPO: ${{ github.repository }}` anywhere in release.yml. The tag is the gate's output `v<version>`, and `--target` is the gated commit `$SHA`: the v0.6.9 rule (target `main`, never `$GITHUB_SHA`) was about formcompiler's own workflows differing from main's under the Actions token; on the app repository the commit is on main (the gate checked) and the credential is not the Actions token. For an app with `tag_trigger` the tag already exists and GitHub ignores the target. The "already published" guard stays, now against the app repository, and `still_a_draft` reads `isDraft` again right before each asset deletion, the edit and the upload, stopping with `::error::` if a maintainer published the draft while the run was building: before, a refresh would have stripped a just-published release of its files. Older drafts are deleted by release id (`versions.py older-drafts --token-env GH_TOKEN` prints `id<TAB>tag`), after `gh api repos/<repo>/releases/<id>` says `draft` is still true, so a draft that was published between the listing and the deletion is left alone with a warning; `gh release delete <tag>` would have resolved the tag again and could delete the wrong thing. `readiness.evaluate` refuses a `v<version>` tag that already exists in the app repository at another commit (`gh.tag_target`, annotated tags followed), because GitHub creates a release for an existing tag at that tag's commit and ignores `--target`; a tag at the gated commit (the tag_trigger case) passes. `release_assets.py` is unchanged; the workflow passes it the app repository and the plain tag, so `latest.json` points at `https://github.com/<repository>/releases/download/v<version>/<file>`, which `public_urls.feed_url` then moves to the store by comparing that tag. The dispatch to formpipe carries `app`, `tag` and `repository`, since a tag alone no longer names the app.

### versions.py, readiness.py, gate.py, yank.py, plan.py · the tag is v<version>
- refers-to: scripts/versions.py :: TAG_PREFIX, tag_of, version_of, app_releases, older_drafts, main; scripts/readiness.py :: evaluate; scripts/gate.py :: main; scripts/yank.py :: validate, main; scripts/plan.py :: main
- kind: decision
- logged: v0.9.0 · 2026-11-03

One release list per app repository, so the app's name leaves the tag: `app_releases` keeps its `(app, releases)` signature for its callers and the messages, but matches `v<semver>` and ignores every other tag (`formvis-v9.0.0`, `catalog`, `nightly`). `older_drafts` returns `v<version>` tags for `gh release delete`. `versions.py older-drafts` and `yank.py` default `--repo` to the registry entry's repository. `plan.py` loses `--tag-prefix` (and desktop-release.yml its `tag-prefix` input): its tag is `v<version>`, and the self-check's sample plan drops the option. Consequence worth knowing: an app repository's own `v*` releases from before formcompiler are published versions now, so the version-must-go-up rule compares against them; that is what the rule is for.

### github_api.py · releases read with the app-side token; watch.py · a succeeded run stands in for the draft
- refers-to: scripts/github_api.py :: releases, succeeded_release_runs; scripts/watch.py :: Lazy.releases, Lazy.succeeded, watch_app; scripts/catalog.py :: fetch_releases
- kind: decision
- logged: v0.9.0 · 2026-11-03

`releases(repo)` is always an app repository now, so it reads with `app_side=True`: `FORMCOMPILER_APP_TOKEN` when set, else `GH_TOKEN`. In the assemble job's supersede step only `GH_TOKEN` (the write credential) is set, so drafts are listed there. The watch and the gate read with the read-only app token, and GitHub lists drafts only to a token with push access (the v0.6.7 lesson), so `readiness.evaluate`'s "already drafted" and "superseded by a newer draft" checks see nothing from them. Rather than widen the read token, the watch lists release.yml's successful runs created since `RELEASES_ON_APP_REPOS_SINCE` (the v0.9.0 commit's time; earlier successes drafted on formcompiler, not on the app repository, and must not count; the owner moves the constant forward to the merge time if anything ran in between) through the API's `created=>=` filter, the newest 100, and skips a ref whose run title, `<app> <version> at <sha>`, is among them; the success check comes before the failed-or-cancelled one, so a failed first run plus a later successful re-run counts as built. The 100-run cap is the API's page; an app that has had 100 successful releases since the cut-over without a new version is not a case worth a second page. Only runs with `head_branch` main, `event` workflow_dispatch and `conclusion` success count (asked of the API with `branch=main&event=workflow_dispatch` and filtered again client-side): a run dispatched from another formcompiler branch, where the workflow and its `run-name` can be anything, could otherwise succeed with a forged title and make a `v*` tag at another commit look like formcompiler's own to `readiness.evaluate`'s `built` allowance. So the record is exactly as strong as main's protection: main takes changes only through pull requests, and the watch and gate dispatch release.yml on main. No comment in the code, by the house rule; this entry is the comment: its draft is on the app repository, or someone deleted it, and either way the hourly watch must not rebuild it. That ref then counts as ahead, so an older ref of the same app is not started under it, which is what a visible newer draft did. The gate is unchanged, so Run workflow on release.yml rebuilds the same commit and refreshes the draft. `Lazy.releases` caches per app repository, one call per app per watch. `catalog.fetch_releases` reads every enabled entry's repository once and stops with `::error::` when one cannot be listed, since a catalogue missing an app would drop it from FormPortal.

### release.yml · publish: the tag is formcompiler's before the draft is
- refers-to: .github/workflows/release.yml :: publish :: Create or refresh the draft on the app repository, Supersede older drafts, Publish; scripts/versions.py :: tag-target; scripts/github_api.py :: tag_target, RELEASES_ON_APP_REPOS_SINCE; scripts/readiness.py :: evaluate (built); scripts/gate.py
- kind: decision
- logged: v0.9.0 · 2026-11-03

The gate's tag check left a window: between it and `gh release create` someone with write access could create `v<version>` at another commit, and GitHub makes a release at an existing tag at that tag's commit, ignoring `--target`. The publish job now creates the ref itself (`POST git/refs`, which fails if the ref exists, so the check is atomic) with the write credential, right before the draft. On failure it resolves the tag (`versions.py tag-target --token-env GH_TOKEN`, `gh.tag_target` following annotated tags): at the gated commit, fine; elsewhere with a draft at it, the tag is moved (`PATCH`, force), because that is the documented refresh, the same version pushed again from a newer commit, whose draft now exists with a tag of formcompiler's own making; elsewhere with no draft, the job stops. Before `gh release edit --draft=false` the tag is read once more and must still be the gated commit. A superseded draft's tag is deleted with the draft when it points at the draft's `target_commitish`, so a version that never shipped leaves no tag behind; otherwise the tag is left and the summary says where it points. Because the tag now exists from the draft on, `readiness.evaluate` would have refused every refresh ("tag exists at another commit"): it takes `built`, the titles of release.yml's successful runs since the cut-over, and accepts an existing tag whose commit formcompiler built for that app and version; the watch passes `state.succeeded()` and the gate fetches the same list. The constant moved to github_api.py so both read it. Consequence for the ruleset: the App or the token's user creates every tag now, so the bypass is needed for every app, not only for the betas it publishes, and the app repositories keep their `v*` tags under the ruleset so nothing else moves them.

### release.yml · publish: the provenance of SHA256SUMS.txt and form-app.json
- refers-to: .github/workflows/release.yml :: publish :: Attest the provenance of SHA256SUMS.txt, permissions; scripts/agents.py :: build, check
- kind: decision
- logged: v0.9.0 · 2026-11-03

With releases on the app repositories, formpipe can no longer tell a release this workflow made from one a person with write access drafted by hand, and it feeds whatever published `v*` release it finds. `actions/attest-build-provenance` v4.2.2 (pinned by SHA; the newest line, released 2026-08-06) signs a SLSA provenance statement for `release/dist/SHA256SUMS.txt` with the job's OIDC identity, before the draft is made, so the attestation exists for every draft and every refresh. One subject is enough: formpipe verifies that file (`gh attestation verify SHA256SUMS.txt --repo nodemode-dev/formcompiler --signer-workflow nodemode-dev/formcompiler/.github/workflows/release.yml`) and checks every other asset against its sums, so the subject name must stay `SHA256SUMS.txt` (the action takes the basename of `subject-path`). formpipe's review found that an attested sums file is not tied to its release: a person with write access could publish `v9.0.0` on an app repository carrying an older release's attested sums and files, and the verification would pass. So `form-app.json`, already a release asset written by `agents.py build` before the sums are computed (the assemble job's step order: assets, manifest, FormPortal bundles, then `release_assets.py`), now carries `repository` and `tag` beside `app`, `version` and `commit`, `agents.py check` refuses a manifest without them, and the step attests both files (`subject-path` as a two-line list). formpipe verifies both, reads `app`, `version` and `repository` from the manifest, requires them to match the release it is feeding, and only then checks the files against the sums. The job gains `id-token: write` and `attestations: write`; its checkout keeps `contents: read`. GitHub refuses attestations on a private repository without Enterprise, so the step is gated on the repository variable `FORMCOMPILER_ATTEST != 'off'`: unset attests, `off` skips while formcompiler is private, and docs/ACCOUNTS.md says to remove the variable once public. A test pins the step, its pin, the permissions, the gate and its place before the draft step.

### catalog.py, feed.py, public_urls.py · binaries from GitHub once an app is public
- refers-to: scripts/catalog.py :: GITHUB, STORE, asset_url, agent_assets, entry_origin, release_entry, build, main; scripts/feed.py :: point_at_store; scripts/public_urls.py :: parse_store_path, github_asset_url; scripts/github_api.py :: repository_public
- kind: decision
- logged: v0.9.0 · 2026-11-03

Once an app's repository is public its release assets are on GitHub's CDN at no cost, so only the small files (the catalogue, the update feeds) need the store. `catalog.py build --asset-origin github` asks `GET /repos/<repository>` once per entry that has releases (`private` false means public; a missing field counts as private, and an API error stops the build) and keeps each asset's `browser_download_url` for a public repository while a private one still gets `<base>/<app>/<version>/<file>`, so a mixed family works per app. `store`, the default, is the old behaviour; with no base every URL is GitHub's whatever the flag. Every release entry (current, history, beta) carries `origin`, `github` or `store`, which is where its URLs point, so formpipe copies only what the catalogue sends to the store and the site knows which host serves a file. `feed.py public --asset-origin github` leaves latest.json's URLs on the release: the feed itself is still published at `<base>/<app>/updates/latest.json`, the endpoint baked into the apps, which does not change. `public_urls.github_asset_url(repository, tag, "<app>/<version>/<file>")` maps a store path back to the release asset with the same quoting rules as `artifact_url`, so the edge redirect and formpipe use one shape; `parse_store_path` is its inverse of `artifact_url`'s path part.

### github_api.py · token_env
- refers-to: scripts/github_api.py :: token, request, paged, releases; scripts/versions.py :: main
- kind: decision
- logged: v0.9.0 · 2026-11-03

`releases()` prefers `FORMCOMPILER_APP_TOKEN` (read-only, lists no draft) whenever that variable is set. The publish job's supersede step must list drafts, so it passes `--token-env GH_TOKEN` and `token()` then reads that one variable and nothing else; the step's `env:` sets only `GH_TOKEN` as well, and a test pins both. Other callers are unchanged.

### registry · formvis assets, formdesign and formNET notes
- refers-to: apps/formvis.json :: assets; apps/formdesign.json, apps/formNET.json :: notes_for_owner; .github/workflows/release.yml :: assemble :: App release assets
- kind: fix
- logged: v0.9.0 · 2026-11-03

formvis's own feed was built with `--tag formvis-v$FORMCOMPILER_VERSION` and a base URL under formcompiler's releases, which would 404 after this change and which `public_urls.feed_url` would not move to the store (it compares the tag). The assets step now exports `FORMCOMPILER_TAG` and `FORMCOMPILER_REPOSITORY` beside `FORMCOMPILER_VERSION`, and formvis uses them; a test scans every registry entry for `-v$` and for a `releases/download/` URL that is not the app's own. formdesign's `setup/install_core` reads `formdesign-core-<triple>` from a `formdesign-v<version>` release on formcompiler: that is the app's code, flagged OWNER in its note, not fixed here. formNET's note no longer speaks of a tag prefix.

### catalog.py, feed.py · per-repository releases, --app
- refers-to: scripts/catalog.py :: app_releases, build, fetch_releases, read_releases, main; scripts/feed.py :: resolve, main
- kind: decision
- logged: v0.9.0 · 2026-11-03

`build(entries, releases_by_repo, base, yanked, origin)`: the releases are a mapping of repository to the GitHub API's list, so `--releases FILE` (formpipe's dry runs, the tests, the self-check) is a JSON object; a list is refused with a message that says so. `--repo` is gone; `--origin` names the catalogue's origin and defaults to formcompiler, which is what `origin` meant. `--sums-dir DIR` (formpipe's request): `sums_for` reads `DIR/<app>/<version>/SHA256SUMS.txt`, the copy formpipe verified against the attestation, for every release the catalogue lists, instead of `fetch_sums` downloading the asset; a missing or empty file is `::error::`, exit 1, never a fall back to the download, since a catalogue built from unverified sums would defeat the verification. Without the flag `fetch_sums` is used as before. `feed.py resolve --app <app> --tag <vX.Y.Z or X.Y.Z>` writes `app`, `title`, `version`, `tag`, `repository`, `prerelease`, `channel`, `updates` and `tag_json`; `files` and `public` take `--app` too. The old soft path ("not an app release tag; only the catalogue is rebuilt", exit 0) is gone: it existed because formcompiler's own `catalog` release reached the feed, and an unknown app or a tag that is not a version is now an error, so a typo in formpipe fails loudly instead of refreshing nothing. The contract with formpipe is in the README's "Run the scripts by hand" and the CHANGELOG.

---

## v0.8.0 · the private publishing pipeline {#v0.8.0-split}

The owners decided on 2026-11-03 that formcompiler goes public and that everything about the cloud side of the download store stays private. Publishing to the store, the `<app>-updates` feeds, the catalogue signature and yanks move to a private companion repository, nodemode-dev/formpipe; formcompiler keeps the build, the signing of the apps, the drafts, the registry and every script, which formpipe checks out from here at run time. This repository starts a fresh history at v0.8.0; the entries below are its log up to then, with the cloud identifiers replaced by neutral words.

### release.yml · publish mode tells formpipe
- refers-to: .github/workflows/release.yml :: assemble :: Publish
- kind: decision
- logged: v0.8.0 · 2026-11-03

`gh workflow run feed.yml` became `POST repos/nodemode-dev/formpipe/dispatches` with `event_type` `formcompiler-published` and `client_payload.tag`, using the secret `FORMPIPE_DISPATCH_TOKEN` (fine-grained, on formpipe only, Contents read and write: the permission GitHub lists for that endpoint). `github.token` cannot reach another repository, and the job no longer needs `actions: write`. The JSON body is built by Python from `$TAG` and piped to `gh api --input -`, so the tag is never spliced into JSON by the shell. With the secret empty the step writes a notice and succeeds; a failed dispatch is a warning, not a failure, because the release is already published and a rerun would fail at the draft step. formpipe's hourly run finds every release published since its last catalogue, so both cases are picked up within the hour. A stable release a person publishes by hand sends no dispatch either; the hourly run is its path.

### removed · feed.yml, yank.yml, docs/GO_PUBLIC.md
- refers-to: .github/workflows/; docs/
- kind: decision
- logged: v0.8.0 · 2026-11-03

Both workflows and the owner checklist named the store's cloud project, bucket, service account and federation path. They live in formpipe now. scripts/feed.py, scripts/yank.py, scripts/catalog.py and scripts/public_urls.py stay here: formpipe runs them from a checkout of this repository's main. `releases.json` and `yanked.json` stay on main and change only through pull requests formpipe opens. The `release` environment and the catalogue key are no longer used by any workflow here.

---

## v0.7.1 · release file names {#v0.7.1-file-names}

The owner chose one naming rule for every downloaded file on 2026-11-03: the app, the version, the operating system and the processor in the name. Before, one FormTray release used four words for the processor (`arm64`, `x86_64`, `x64`, `amd64`) and only the extension told the operating system.

### stage.py · release_name
- refers-to: scripts/stage.py :: release_name, KINDS
- kind: decision
- logged: v0.7.1 · 2026-11-03

`<app>-<version>-<platform><suffix>`. `<app>` is the registry app name, the same as the tag prefix (`formtray-v0.9.8` gives `formtray-0.9.8-...`), so the store path, the tag and the file agree. `<platform>` is the plan's platform name (`macos-arm64`, `linux-x64`, `windows-x64`), the same words the registry uses. KINDS is checked in order, longest suffix first where two overlap (`.app.tar.gz` before `.tar.gz`, `.AppImage.zsync` before `.AppImage`). A `.sig` takes the name of the file it signs plus `.sig`. A file of no listed kind, such as `delivery-tools-PLATFORM.txt` or `formdesign-core-*`, keeps its name. An NSIS installer keeps `-setup.exe` because catalog.py and the site read `setup` to tell it from other executables. One platform making two files of the same kind fails the stage step through the existing "two files would both be staged" check.

### stage.py · app_name
- refers-to: scripts/stage.py :: app_name
- kind: compatibility
- logged: v0.7.1 · 2026-11-03

The old rule, unchanged: on macOS a bare `<App>.app.tar.gz` gains `_<arch>`. Used when the registry sets `file_names: app`. formvis needs it: its assets step builds latest.json from `*_aarch64.app.tar.gz`, `*amd64.AppImage` and `*x64-setup.exe`, and its AppImage update information names `formvis_*_ARCH.AppImage.zsync`. FormPortal names its own files (`formportal-<version>-<os>-<arch>...`) and writes manifests that list them. Either can move to `formcompiler` names once its own scripts read the new names.

### consumers
- refers-to: scripts/catalog.py :: classify; formai.tools site/backend/app/release.py :: kind_of, arch_of, platform_of; formportal core/src/deploy.rs
- kind: check
- logged: v0.7.1 · 2026-11-03

catalog.py and the site read the processor from the `arm64` or `x64` token and the kind from the extension, so the new names classify the same as before (tests/test_file_names.py; the site's functions were run on the same names). FormPortal installs from the catalogue's platform, arch and kind fields and tells an installer by its extension. Tauri's updater reads the URL in latest.json, which release_assets.py writes from the staged names. Files already released keep their names: the catalogue, the store and installed copies point at them.

---

## v0.7.0 · build minutes {#v0.7.0-minutes}

The owner's usage page for 2026-11-02 showed 509 macOS, 737 Linux and 319 Windows minutes in one day ($39.72 gross at private-repository rates), part of it from the watch's restart loops fixed in v0.6.7 and v0.6.9 (form.md 0.47.7 and formcut 2.11.2 were rebuilt that way that day). formcompiler goes public on 2026-11-04, after which standard GitHub-hosted runners, macOS included, are not billed (docs.github.com, Actions billing). These changes keep the runs short anyway; the Intel macOS builds stay as they are, by the owner's choice of 2026-11-03.

### watch.yml · every hour
- refers-to: .github/workflows/watch.yml :: schedule
- kind: decision
- logged: v0.7.0 · 2026-11-03

`*/15 * * * *` became `17 * * * *`: 24 runs a day instead of 96, each at least one billed Linux minute on a private repository. Minute 17 keeps the run off the top of the hour, when GitHub's scheduler is busiest and scheduled runs start late. Run workflow still starts a watch at once. The owner may change the interval later; the README and the "every 15 minutes" entries below are history.

### release.yml, desktop-release.yml · 49-minute jobs
- refers-to: .github/workflows/desktop-release.yml :: build `timeout-minutes` · .github/workflows/release.yml :: extras, image `timeout-minutes`
- kind: decision
- logged: v0.7.0 · 2026-11-03

The desktop build and the extras had 150 minutes and the container image 60, so a hung step held a macOS runner for two and a half hours. All three are 49, the owner's number. The 10- and 30-minute jobs are unchanged. Risk: a cold macOS build that compiles opencv from source (formDAM, formlit, formvis, formpdf, formtxt) or LGPL FFmpeg (Format, formcut) may need longer the first time, before the caches below hold anything. So the Build step itself stops at 40 minutes: a step timeout fails the step without cancelling the job, the remaining 9 minutes let the caches save (rust-cache with `cache-on-failure: true`; the pip wheels through `actions/cache/save` under `if: always()`, since `actions/cache` saves only after a successful job), and Re-run failed jobs then starts from what was built. Found in review: with the job timeout alone, a cold build that timed out saved nothing and every re-run timed out the same way.

### desktop-release.yml · the Rust cache is per app
- refers-to: .github/workflows/desktop-release.yml :: Swatinem/rust-cache `key`
- kind: fix
- logged: v0.7.0 · 2026-11-03

The key was `formcompiler-<platform>`, the same for every app. rust-cache's exact key adds a hash of the Cargo.lock and Cargo.toml files, so it always misses on a new version (the app's own version is in its lock file), and its one fallback is the prefix without that hash, which was the same for all 26 apps: a formtray build could restore formportal's target directory, download gigabytes, clean them and save its own, pushing a third app's cache out of the repository's 10 GB (Swatinem/rust-cache `src/config.ts` and `src/restore.ts`; docs.github.com dependency caching). The key is now `formcompiler-<app>-<platform>`, so the fallback is the same app's previous release. Limits that remain: GitHub drops a cache not read for 7 days, so an app released less often than weekly still builds cold; the 10 GB can be raised on a paid plan (pay as you go, changelog 2025-11-20). A persistent alternative, sccache on the download store's Google Cloud bucket, is not built.

### desktop-release.yml, registry.py · pip's wheel cache on macOS
- refers-to: .github/workflows/desktop-release.yml :: input `pip-cache-macos`, steps "pip wheel cache key", "pip wheel cache" · scripts/registry.py :: TOOLCHAIN `pip_cache_macos`, config · apps/formDAM.json, formlit.json, formvis.json, formpdf.json, formtxt.json · docs/REGISTRY.md
- kind: decision
- logged: v0.7.0 · 2026-11-03

The five apps whose `setup.macos` sets `PIP_NO_BINARY=opencv-python,opencv-python-headless` (v0.3.1, for an opencv without FFmpeg) compile OpenCV on every macOS build. With `pip_cache_macos` the build sets `PIP_CACHE_DIR` under the runner's temp folder and caches its `wheels` folder, where pip keeps the wheels it builds. pip 23.1 stopped `--no-binary` from disabling that cache (pip changelog, #11453); run here with pip 26.2.2, a `PIP_NO_BINARY` package built from an sdist once and was "Using cached" on the second install into a fresh venv. The cache is restored with `actions/cache/restore` before the build and saved with `actions/cache/save` right after it, also when the build failed, unless the exact key was already restored. The key is app, platform, Python version, a hash of `setup.macos` (so a change to `CMAKE_ARGS` builds again: pip's cache does not see environment variables) and a hash of the app's `requirements*.txt`, `constraints*.txt` and `pyproject.toml`. The fallback restores only the same app, platform, Python and set-up, and pip reuses a cached wheel only for the same package version, so what the app uses has to be unchanged for the wheel to be reused, as the owner asked. Only the wheels folder is cached, not pip's download cache, to stay small. Untested in Actions: an app whose install passes `--no-cache-dir`, or installs with uv, gets nothing from it.

### desktop-release.yml · notarization in parallel, and the dmg the app copies
- refers-to: .github/workflows/desktop-release.yml :: "Notarize the macOS disk images"
- kind: decision
- logged: v0.7.0 · 2026-11-03

Each disk image was submitted with `notarytool submit --wait`, one after another, so a job with two disk images waited for Apple twice in a row. The step now signs and submits every disk image first (`--output-format json`, the id kept in `$RUNNER_TEMP/formcompiler-notarize.tsv`), then waits on each (`notarytool wait`), reads its status with `notarytool info`, prints `notarytool log` and stops when it is not `Accepted`, and staples it with the same five tries. Apple works on all of them at once while the job waits. The second loop reads the list on file descriptor 4, not stdin, so a tool inside it that reads stdin cannot swallow the remaining lines. The step also notarizes the disk images the registry's `artifacts` globs match: FormPortal's post-build copies its dmg into `release-dist` before this step runs, so the published copy was never stapled. Fix found while simulating the step with stubbed `xcrun` and `codesign`: under `bash -eo pipefail` the first `find` in the list exits 1 when one of its folders is missing (`target` usually is), errexit ends the process substitution there, and the second `find` (`src-tauri/target.nosync`) never ran; each command now ends with `|| true`. Not run on a macOS runner.

### watch.py · Re-run failed jobs
- refers-to: scripts/watch.py :: watch_app · README.md :: Quick Start
- kind: decision
- logged: v0.7.0 · 2026-11-03

The watch's message for a failed or cancelled run said "re-run it in Actions"; it now names Re-run failed jobs, and the README says why: Re-run all jobs builds every platform again, including the macOS ones that already succeeded.

### apps/formportal.json · FormPortal ships its installers
- refers-to: apps/formportal.json :: notes_for_owner
- kind: rationale
- logged: v0.7.0 · 2026-11-03

From formportal 0.54.0 `setup/package_release.py` copies the dmg, the NSIS setup, the AppImage, the deb and the rpm into `release-dist` instead of zipping them; on Linux and Windows latest.json points at the installer, which is the updater bundle, and only macOS keeps a `-update.app.tar.gz`. `catalog.py classify` already reads all of these names; no script changed for it. `artifacts` stays `release-dist/*`.

---

## v0.6.9 · formnet is formNET {#v0.6.9-formnet-name}

### registry · apps/formNET.json notes_for_owner
- refers-to: apps/formNET.json :: notes_for_owner
- kind: rationale
- logged: v0.6.9 · 2026-11-02

The owner chose the repository's spelling, formNET, over the app's lower-case name on 2026-11-02, so the registry app, title, tag prefix and store path became formNET before any release existed. The CLI binary stays `formnet` and the catalogue id stays `formnet`, the same split formMCP has (app formMCP, cli formmcp, id formmcp). Tags are therefore `formNET-vX.Y.Z` and the store path `formNET/<version>/`.
Last updated: 2026-11-02 · no retry loop, drafts target main (v0.6.9); 2026-11-02 · formnet registered (v0.6.8); 2026-11-02 · the watch sees drafts (v0.6.7); 2026-11-02 · Git Bash, the MSVC linker and staple retries (v0.6.6); 2026-11-02 · no globstar on macOS (v0.6.5); 2026-11-02 · the build step stops setting TAURI_CONFIG (v0.6.4); 2026-11-02 · command builds get the Tauri settings, beta MSI versions (v0.6.3); 2026-11-02 · FormPortal's notes name the store's update feed (v0.6.2); 2026-10-30 · the move to the nodemode-dev organisation (v0.6.1); 2026-10-30 · the build keychain, disk image signing and the family registry fixes (v0.6.0); 2026-10-28 · the download store, tag triggers, betas and yanks (unreleased); 2026-10-28 · the watch fails when the app token cannot read, feed.yml SC2012 (unreleased); 2026-10-26 · the test suite (tests/, v0.4.8); 2026-10-25 · FormPortal optional in the bundle README (v0.4.7); app-plus-FormPortal downloads (v0.4.6); catalogue history keeps every earlier major line (v0.4.2); form-app.json v2 and the skills archive (v0.4.0); copyright holder NodeAgentc, Inc. (v0.3.3, no script changed); formencoder's LAME source and delivery tools list (v0.3.2); macOS opencv without FFmpeg, LGPL PyAV for Format and formcut (v0.3.1)

---

## v0.6.9 · no retry loop, drafts target main {#v0.6.9-retry-and-target}

### scripts/watch.py · watch_app; scripts/github_api.py · stopped_release_runs
- refers-to: scripts/watch.py :: watch_app; scripts/github_api.py :: stopped_release_runs
- kind: rationale
- logged: v0.6.9 · 2026-11-02

A release run that fails or is cancelled leaves no draft, so `readiness.evaluate` found the ref ready again and the watch dispatched the same build on its next tick, every 15 minutes, until someone fixed the app or deleted the branch: formcut 2.11.2's Windows failure was rebuilt this way on 2026-11-02, about 40 runner minutes a round. The watch now lists release.yml runs that ended in failure or cancelled (the newest 100 of each) and skips a ref whose run title, `<app> <version> at <sha>`, is among them. A failure caused by formcompiler rather than the app is retried by re-running that run in Actions (a successful re-run changes its conclusion) or by dispatching release.yml by hand; gate.py is unchanged, so a manual dispatch is never refused for an earlier failure. A run still in progress was already skipped through `active_release_runs`.

### .github/workflows/release.yml · Create or refresh the draft
- refers-to: .github/workflows/release.yml :: assemble, Create or refresh the draft
- kind: rationale
- logged: v0.6.9 · 2026-11-02

The draft was created with `--target "$GITHUB_SHA"`, the formcompiler commit the release run started on. GitHub refuses the Actions token a release (and so the tag publishing makes) at a commit whose `.github/workflows` differ from the default branch, because that token can never hold the `workflows` permission; the API answers 403 "Resource not accessible by integration". formportal 0.53.5's draft was created at 19:41:53 and v0.6.7 (a watch.yml change) merged at 19:42:37; formencoder 0.5.1, started on the same commit as formportal, failed at 19:48 and again on a re-run. Drafts now target `main`, as feed.yml's feed and catalogue releases already did. Nothing reads a release's target; the app commit is in the body's `formcompiler-source` marker. A test fails if a workflow targets `$GITHUB_SHA` again.

---

## v0.6.8 · formnet registered {#v0.6.8-formnet}

### registry · apps/formnet.json notes_for_owner
- refers-to: apps/formnet.json :: notes_for_owner
- kind: rationale
- logged: v0.6.8 · 2026-11-02

formnet is registered the way form.md is: one Go binary with the web client embedded, a Tauri 2 window around it built by the app's own `build_app` and `build_app.bat`, and a `server` extra for the five static binaries from `make release`. The repository is `nodemode-dev/formNET` (capitals like formMCP and formDAM) while the app, its CLI, its tag prefix and its catalogue id are `formnet`, the name the app gives itself; GitHub resolves either spelling. The extra's `go` is `1.26` because formnet's go.mod names the minor only. No updater key: `tag_json` writes `formnet-updates/latest.json` for a later update check. The `src-tauri` shell has never been compiled; the first formcompiler build is its first compile, which the owner's notes say.

---

## v0.6.7 · the watch sees drafts {#v0.6.7-watch-drafts}

### .github/workflows/watch.yml · permissions
- refers-to: .github/workflows/watch.yml :: permissions.contents
- kind: rationale
- logged: v0.6.7 · 2026-11-02

`readiness.evaluate` skips a ref whose release is already drafted from the same commit, or superseded by a newer draft, by reading the release list. GitHub returns draft releases only to a token with push access, and the watch ran with `contents: read`, so it saw no drafts at all: on 2026-11-02 a dispatched watch restarted form.md 0.47.7 although its draft (marker `formcompiler-source: nodemode-dev/form.md@526dbd98b...`) was waiting for publish, and the 15-minute schedule would have rebuilt it every tick until someone published. The watch's token now has `contents: write`. It writes nothing: the job only reads the registry, the app repositories and the release list and dispatches release.yml, the checkout keeps no credentials, and the job runs only in nodemode-dev/formcompiler on a schedule or a maintainer's dispatch, never on a pull request. A test fails if the permission goes back to read.

---

## v0.6.6 · Git Bash, the MSVC linker and staple retries {#v0.6.6-wave-one}

### scripts/run_build.py · windows_bash, msvc_linkers
- refers-to: scripts/run_build.py :: windows_bash; scripts/run_build.py :: msvc_linkers
- kind: rationale
- logged: v0.6.6 · 2026-11-02

The first wave of family releases (formcut, form.md, formdeck, formencoder, formportal, 2026-11-02) showed two Windows faults in run_build.py. First, a bash build or post-build step ran `subprocess.run(["bash", ...])`; Windows looks in System32 before PATH, and `C:\Windows\System32\bash.exe` is the WSL launcher, so formcut's build and formportal's post-build packaging stopped with "Windows Subsystem for Linux has no installed distributions". `windows_bash` takes the first `bash.exe` on PATH outside System32 and the WindowsApps aliases, which on the runners is Git's, and the build fails plainly if there is none. Second, the Build step runs under Git Bash, whose PATH puts `C:\Program Files\Git\usr\bin` (with coreutils' `link.exe`) before Visual Studio's folders; with `VCINSTALLDIR` set, a Rust build looks for `link.exe` on PATH, and formencoder's pip build of pywinpty (no wheel for the Python it picked) linked with Git's and failed. Reordering PATH would break bash scripts that rely on Git's coreutils, so `msvc_linkers` reads the MSVC `bin\Host<arch>\<arch>` folder msvc-dev-cmd put on PATH and sets `CARGO_TARGET_<TRIPLE>_PC_WINDOWS_MSVC_LINKER` for each target whose `link.exe` exists there (x64, arm64, x86); a value the app sets itself is kept.

### .github/workflows/desktop-release.yml · Notarize the macOS disk images
- refers-to: .github/workflows/desktop-release.yml :: Notarize the macOS disk images
- kind: rationale
- logged: v0.6.6 · 2026-11-02

formdeck's and formportal's Intel builds were notarized, then `stapler staple` or `stapler validate` lost its connection to Apple's ticket service (NSURLErrorDomain -1005, exit 68) and the build failed. Staple and validate now run together up to five times, 20, 40, 60 and 80 seconds apart; notarization itself is not repeated.

### apps/formdeck.json · flatpak extra
- refers-to: apps/formdeck.json :: extras.flatpak.linux_packages
- kind: rationale
- logged: v0.6.6 · 2026-11-02

flatpak-builder strips the bundled binaries with `eu-strip` from the host, which the Ubuntu runner does not have until `elfutils` is installed.

---

## v0.6.5 · no globstar on macOS {#v0.6.5-macos-bash}

### .github/workflows/desktop-release.yml · Notarize the macOS disk images; release.yml · Collect
- refers-to: .github/workflows/desktop-release.yml :: Notarize the macOS disk images; .github/workflows/release.yml :: extra Collect
- kind: rationale
- logged: v0.6.5 · 2026-11-02

GitHub's macOS runners run steps in /bin/bash, which is 3.2 and has no `globstar` option, so `shopt -s nullglob globstar` stopped the notarize step with "invalid shell option name" on both macOS builds of formtray's run 41473779877, after the app had built and signed. The step now lists disk images with `find`: those under a `bundle` folder in `src-tauri/target` and `target`, and any under `src-tauri/target.nosync` (formDAM), the same set the globs matched, deduplicated by real path as before. The loop reads the list on descriptor 3 so `codesign` and `notarytool` cannot swallow it from stdin. The extras' Collect step matched each registry pattern with globstar and can run on a macOS runner too, so it now expands the pattern with Python's `glob(recursive=True)`, which gives `**` the meaning globstar did. A test fails if any workflow uses globstar again.

---

## v0.6.4 · the build step stops setting TAURI_CONFIG {#v0.6.4-tauri-config-env}

### .github/workflows/desktop-release.yml · Build env; scripts/run_build.py · without_empty_tauri_config
- refers-to: .github/workflows/desktop-release.yml :: FORMCOMPILER_EXTRA_CONFIG; scripts/run_build.py :: without_empty_tauri_config
- kind: rationale
- logged: v0.6.4 · 2026-11-02

The Build step passed the registry's extra Tauri settings to run_build.py through an environment variable named `TAURI_CONFIG`. tauri-build reads that same variable (`cargo:rerun-if-env-changed=TAURI_CONFIG`) and parses it as JSON, so an app with no extra settings got an empty string and its build script stopped with "EOF while parsing a value at line 1 column 0". Contract builds hid it, because the Tauri CLI overwrites `TAURI_CONFIG` from `--config`; a build run by the app's own script does not pass `--config`, so formtray's first release (run 41472022890) failed on macOS and Linux this way, and every command-mode app would have. The variable is now `FORMCOMPILER_EXTRA_CONFIG`, and run_build.py drops an empty `TAURI_CONFIG` before the build in case a runner or a caller sets one; a non-empty one is left for Tauri. A test fails if the workflow sets `TAURI_CONFIG` again.

---

## v0.6.3 · command builds get the Tauri settings, beta MSI versions {#v0.6.3-platform-config}

### scripts/tauri_config.py · write_platform_configs, msi_version
- refers-to: scripts/tauri_config.py :: write_platform_configs, msi_version; scripts/run_build.py :: main
- kind: rationale
- logged: v0.6.3 · 2026-11-02

formcompiler's Tauri settings (the updater's key and the store's update address, `createUpdaterArtifacts`, the ad hoc macOS identity, now the MSI version) went to a file passed as `--config`, and a build saw them only when its command used `$FORMCOMPILER_CONFIG_ARG`. Contract builds do; 16 apps build with their own scripts, and none of format, formencoder, formlit, formportal, formsurface or formvfx, the command-mode apps with `updater.tauri: true`, passed it, so their release builds would have shipped with no updater key and no update feed. `TAURI_CONFIG` in the environment is not a fix: the Tauri CLI sets that variable itself from `--config` for tauri-build, so the bundler never reads one set from outside. Tauri does read `tauri.<platform>.conf.json` beside `tauri.conf.json` for every build, so the build phase now merges the settings into that file in each Tauri app the checkout holds (found the way windows_signing.py finds them; the Windows signing step already writes `tauri.windows.conf.json` the same way, and the merge keeps its `signCommand`). An app keeping its platform config in TOML or JSON5 is left alone with a warning, as windows_signing.py does. Contract builds still get `--config` as well; the values are the same.

Windows Installer versions are numeric (`major.minor.build.revision`), and Tauri refuses an app version whose prerelease part is not numeric for the MSI target, so `0.9.8-beta.1` failed the MSI step. A prerelease now builds with `bundle.windows.wix.version` set to `X.Y.Z.N`, N being the prerelease's trailing number (0 without one, capped at 65535). Tauri's MSI allows downgrades, so the stable `X.Y.Z` (MSI `X.Y.Z.0`) still installs over a beta. Stable builds and other platforms are unchanged.

---

## v0.6.2 · FormPortal's notes name the store's update feed {#v0.6.2-formportal-notes}

### registry · apps/formportal.json notes_for_owner
- refers-to: apps/formportal.json :: notes_for_owner
- kind: rationale
- logged: v0.6.2 · 2026-11-02

formportal 0.53.5 reads its updates from `https://dl.formai.studio/formportal/updates/latest.json` and its `package_release.py --finish` writes platform URLs as `https://dl.formai.studio/formportal/<version>/<file>`, the store's layout, because this repository is private and its `formportal-updates` release never served an installed copy. The notes said the endpoint was that GitHub release; they now name the store's address, say that `feed.py public` leaves the store URLs unchanged (it rewrites GitHub release URLs only), and that the feed copies FormPortal's `latest.json` to the store as well as to `formportal-updates`. Notes only: no field the pipeline reads changed.

---

## v0.6.1 · the family moves to the nodemode-dev organisation {#v0.6.1-org-move}

- now: every `nodemode-ai/<repo>` in the workflows, scripts, tests, registry and docs is `nodemode-dev/<repo>`, and the images are `ghcr.io/nodemode-dev/<app>`. The four job guards (`watch`, `release`, `feed`, `yank`) compare `github.repository` with `nodemode-dev/formcompiler`, so this commit has to land right after the transfer: merged earlier, every job skips without an error; left out after it, the same happens the other way. GitHub's redirects from the old paths keep git and web links working, but the guards compare the exact string. CODEOWNERS and the commit identity (`nodemode-ai <mackin@nodemode.ai>`) name the owner's personal account, which stays, so they are unchanged. The cloud deploy condition in formai.tools pins the repository path and the owner id; the organisation's id is 350427207.
- not changed: CHANGELOG and this log's older entries, which record what was true then.
Last updated: 2026-10-31 · the media apps' Linux runners install GStreamer's base and good plugins (v0.6.1); 2026-10-30 · the build keychain, disk image signing and the family registry fixes (v0.6.0); 2026-10-28 · the download store, tag triggers, betas and yanks (unreleased); 2026-10-28 · the watch fails when the app token cannot read, feed.yml SC2012 (unreleased); 2026-10-26 · the test suite (tests/, v0.4.8); 2026-10-25 · FormPortal optional in the bundle README (v0.4.7); app-plus-FormPortal downloads (v0.4.6); catalogue history keeps every earlier major line (v0.4.2); form-app.json v2 and the skills archive (v0.4.0); copyright holder NodeAgentc, Inc. (v0.3.3, no script changed); formencoder's LAME source and delivery tools list (v0.3.2); macOS opencv without FFmpeg, LGPL PyAV for Format and formcut (v0.3.1)

---

## v0.6.1 · the media apps' Linux runners install GStreamer's base and good plugins {#v0.6.1-gstreamer}

### registry · linux_packages for nine apps
- refers-to: apps/format.json, form.md.json, formcut.json, formlit.json, formpromo.json, formwav.json, formvfx.json, formref.json, formtxt.json :: toolchain.linux_packages
- kind: rationale
- logged: v0.6.1 · 2026-10-31

These nine apps play audio or video in the window and now set `bundle.linux.appimage.bundleMediaFramework`, which copies GStreamer's plugins from the build machine into the AppImage, so their runners install `gstreamer1.0-plugins-base` and `gstreamer1.0-plugins-good`, as formdeck's entry already did. Only those two sets: libav would carry the runner's own FFmpeg into the bundle. Their deb packages recommend `gstreamer1.0-libav` instead, which the user's apt installs from the distribution. `python3 scripts/registry.py check`: 25 entries, 25 valid.

## v0.6.0 · macOS signs from a build keychain, every disk image signed and notarized, the family's builds fixed {#v0.6.0-build-keychain}

### desktop-release.yml · Apple signing keychain
- refers-to: build job steps "Apple signing keychain" (before the build), "Remove the Apple signing keychain" (last, `if: always()`); the Build step's `APPLE_CERTIFICATE`/`APPLE_CERTIFICATE_PASSWORD` gated on `env.FORMCOMPILER_KEYCHAIN == ''`; `APPLE_SIGNING_IDENTITY` in Build (when the certificate exists) and Post-build (when the keychain exists)
- why: five apps (formvis, formtxt, formpromo, formcel, formDAM) sign their PyInstaller engine w/ the Developer ID before `tauri build`, and Tauri only imports `APPLE_CERTIFICATE` inside its own build, so the identity was not in any keychain yet and those macOS builds failed once the Apple secrets were set. The step imports the .p12 into a temporary keychain (random password, masked), unlocks it for six hours, allows codesign through the partition list, puts it first on the user search list and checks the identity is there; it writes `FORMCOMPILER_KEYCHAIN` to GITHUB_ENV.
- one copy only: with the keychain in place the Build step gets no `APPLE_CERTIFICATE`, so Tauri signs from the keychain by name instead of importing a second copy; two copies of the same identity make codesign refuse it as ambiguous.
- run_build.py: `APPLE_SIGNING_IDENTITY` is its own secret group, so it survives `clean_secrets` w/o `APPLE_CERTIFICATE`. tauri_config.py: the ad hoc `signingIdentity "-"` is added only when neither the certificate nor the identity is set, so it can never compete w/ the Developer ID.
- APPLE_SIGNING_IDENTITY overrides `bundle.macOS.signingIdentity` in an app's tauri.conf.json (Tauri's environment variable reference), so apps that keep `"-"` there for local builds are still Developer ID signed here.

### desktop-release.yml · Notarize the macOS disk images
- refers-to: step "Notarize the macOS disk images"
- why: formtray, formskills, formMCP, formweb, formcel, formsurface and formDAM make their dmg w/ hdiutil, unsigned, and formDAM writes it to src-tauri/target.nosync. The step now finds every dmg under `src-tauri/target/**/bundle/**`, `target/**/bundle/**` and `src-tauri/target.nosync/**`, skips a path it has seen (the globs can overlap) or one already stapled, signs an unsigned one w/ the Developer ID and a timestamp, then notarizes and staples it. It runs only when the build keychain exists. The dedupe uses a string, not an associative array, because the macOS runner's /bin/bash is 3.2.

### registry · the family audit (2026-10-30)
- Every Windows build that ignored formcompiler's config now passes it (format, formvfx, formlit, formencoder, formranker, form.md and formportal w/ `call`), so Windows updater files exist for apps w/ `updater.tauri`.
- formdeck builds Windows under cmd (its bash build_app refuses Windows). format gets nasm and pkg-config (apt, and brew on macOS) for its FFmpeg source build. formMCP gets libdbus-1-dev. formweb builds deb, rpm and AppImage. formpdf and formsculpt use libayatana-appindicator3-dev.
- Owner notes that the app fixes made stale were rewritten; the versions they name are the ones those fixes shipped as.
- formref is enabled from FormRef 0.38.0 (the shell bundles its window and starts a frozen engine). formsurface builds windows-x64 through formsurface.bat w/ MSVC. formcut signs macOS w/ the Developer ID and releases its NSIS installer beside the zip, and gets nasm and pkg-config. formwav's MSYS2 setup refreshes the package database (`pacman -Sy`). formvis asks for macOS 14.

### tauri_config.py · updater settings only for apps with the updater
- refers-to: `build_config` :: `uses_updater`; desktop-release.yml input `updater-tauri` (default true) and Build env `FORMCOMPILER_UPDATER_TAURI`; release.yml passes `updater_tauri` from the registry
- why: with `TAURI_SIGNING_PRIVATE_KEY` set, every app got `plugins.updater` in its --config. Tauri's `generate_context!` then emits code that names `serde_json`, and formwav (no updater plugin, no serde_json dependency) failed to compile: `cannot find serde_json in the crate root`. Found by a local Linux build through run_build.py with a throwaway updater key (2026-10-30). Unset means true, so callers that pass nothing keep the old behaviour.

### registry · formvis platforms
- why: on PyPI at the pinned versions, numpy, onnxruntime, opencv-python-headless, Pillow, pillow-heif, rawpy and psd-tools have no universal2 wheel, five of them no win32 wheel, and opencv-python-headless no win_arm64 wheel, so PyInstaller cannot freeze the engine on macos-universal, windows-x86 or windows-arm64. Their platform_env entries went with them.

### tests/test_release_matrix.py · the disabled gate on a held-back copy
- why: every app is enabled now, so the registry has no disabled entry to test against. The `held_back` fixture copies scripts/ and apps/ into a temporary folder, disables the first enabled app there and checks it is neither listed nor configurable; the parametrized test on the real registry's disabled apps stays for when one is disabled again.

---

## v0.5.0 · signing names masked, Windows signed through Azure Artifact Signing {#v0.5.0-windows-signing}

### desktop-release.yml · Mask the signing names
- refers-to: build job, first step "Mask the signing names"
- why: GitHub masks a secret only as its whole value, so a line printing the name inside `APPLE_SIGNING_IDENTITY` (`Developer ID Application: <name> (<team>)`) without the rest would show it. The step derives the name and the Team ID and adds a mask for each, before any other step prints. It runs on every platform, since the Windows publisher name is the same legal name. Matters most once the repository and its logs are public (docs/GO_PUBLIC.md).

### desktop-release.yml · Windows Artifact Signing and Sign the Windows files
- refers-to: steps "Windows Artifact Signing" (before the build), "Sign the Windows files" (after Post-build, before Stage); the Build step's `AZURE_` env; secrets `AZURE_CLIENT_ID`, `AZURE_CLIENT_SECRET`, `AZURE_TENANT_ID`; variables `ARTIFACT_SIGNING_ENDPOINT`, `ARTIFACT_SIGNING_ACCOUNT`, `ARTIFACT_SIGNING_PROFILE`
- why: since June 2023 the CA/Browser Forum requires code-signing keys in hardware, so a new certificate cannot be the base64 .pfx the "Windows signing certificate" step imports. Azure Artifact Signing signs from CI with no token. The .pfx step stays for a pre-2023 certificate and is skipped while `ARTIFACT_SIGNING_ACCOUNT` is set, so the two never both reach Tauri.
- gating: all three run only on Windows runners and only for `windows-signing: certificate`; macOS and Linux steps are unchanged.
- why before and after: 18 of the 25 apps build with their own commands and ignore `--config`, so the signing command cannot reach them through tauri_config.py. Tauri merges `tauri.windows.conf.json` beside `tauri.conf.json` (JSON Merge Patch) whatever starts the build, so writing it there signs the app's own exe, its sidecars and its installers during the build, and Tauri's updater `.sig` is made after that signature. The step after the build is the safety net for anything still unsigned (non-Tauri files, a TOML or JSON5 Windows config, exes inside a portable `.zip`).
- secrets in the build: the `AZURE_` values reach the Build step's environment on Windows, as the Apple and updater secrets already do on their platforms, because Tauri runs signtool during the build. run_build.py drops the group when `AZURE_CLIENT_ID` is empty.

### windows_signing.py
- refers-to: scripts/windows_signing.py `prepare`, `sign`
- packages: Microsoft.ArtifactSigning.Client 1.0.146 (2026-10-08) for the dlib and Microsoft.Windows.SDK.BuildTools 10.0.28000.2705 (2026-08-26) for signtool, both downloaded from nuget.org and checked against a pinned sha256 before use; the dlib needs .NET 8 or later, which the GitHub Windows runners carry. Microsoft licences, used on the runner only and never shipped. The x64 tools run on the windows-arm64 runner under emulation.
- metadata.json: endpoint, account and profile, with every DefaultAzureCredential source but EnvironmentCredential excluded, so the dlib signs in with the three `AZURE_` values only (Microsoft Learn, Artifact Signing signing integrations).
- signCommand: the string form Tauri's Windows signing guide documents, `%1` for the file; the tools live under `$RUNNER_TEMP`, a path without spaces. Timestamp server `http://timestamp.acs.microsoft.com`, required because the certificates live three days.
- tauri_dirs: every folder holding `tauri.conf.json`, `tauri.conf.json5` or `Tauri.toml`, skipping `node_modules`, `target`, `dist`, `build` and dot folders (the `.formcompiler` checkout among them). An existing `tauri.windows.conf.json` is merged, not replaced, and its `certificateThumbprint` is dropped so it cannot compete with `signCommand`.
- sign: a file that `signtool verify /pa` accepts is left as is. A file signed here gets its updater `.sig` made again with `@tauri-apps/cli@2.12.3 signer sign` (Authenticode changes the file's bytes); without the updater key that stops the job rather than ship a `.sig` that no longer matches. A `.zip` is rewritten with the same entries and only its unsigned `.exe` and `.dll` replaced.
- half set: settings or credentials partly set warn and leave the build unsigned instead of failing it.

### registry · formcut
- refers-to: apps/formcut.json `signing.windows`
- why: was `none`; the owner wants every app installable and signed on Windows. formcut's `setup/build_release` runs `npx tauri build` itself, which still merges the `tauri.windows.conf.json`; its `release-dist/*.zip` is covered by the zip pass. macOS stays `adhoc`, as before.

---

## unreleased · release gate hardening {#unreleased-gate-hardening}

### readiness.py · compile branches held to main
- refers-to: scripts/readiness.py `evaluate`; tests/test_triggers.py `test_a_compile_branch_on_main_is_ready`, `test_a_compile_branch_off_main_is_refused_before_the_version_is_read`
- now: a `compile_vX.Y.Z` branch's commit must be on main too (compare status `identical` or `behind`), the same as a tag. A branch cut from main's head and left there passes even after main moves on.
- why: SECURITY.md promises that only commits already on main are built and signed, and the rulesets let anyone with write access push a fast-forward to a compile branch. Before, such a push, including one that edits the app's own check workflow so it passes, was signed with the family's identities. Reverses the earlier "a branch is cut on purpose" rule; the owner may keep the old rule by dropping this commit.

### versions.py, watch.py · the version must go up within its channel
- refers-to: scripts/versions.py `highest_stable`, `above_published`; scripts/watch.py `newest_tags`; tests/test_versions.py `test_version_must_go_up_within_its_channel`; tests/test_triggers.py `test_watch_finds_a_stable_fix_behind_a_published_beta`
- now: a stable version must be above the highest published stable; a beta must be above the highest published version of any channel. With 1.5.0 and 1.6.0-beta.1 published, 1.5.1 ships and 1.5.2-beta.1 is refused.
- watch: with `tag_trigger`, the newest tag of each channel is considered, each against its own ceiling, so a published beta tag no longer hides a newer stable tag. One release run per app at a time still holds; the newer ref goes first.
- why: the earlier rule's own note said a maintenance line would need it relaxed per channel. A stable fix could not ship while any beta was out. Behaviour change for the owner; drop this commit to keep the single ceiling.

### github_api.py, watch.py · a failed lookup of running releases fails closed
- refers-to: scripts/github_api.py `active_release_runs`; scripts/watch.py `main`; tests/test_watch.py
- now: an API error while listing queued or running release runs is raised instead of skipped. The watch refuses that app for this pass (a row, a warning) and moves on; gate.py fails its run.
- why: a skipped status read as "nothing running", so a transient 502 let the watch start a second build of a ref already building.

### feed.py, feed.yml · no rollback from an older tag
- refers-to: scripts/feed.py `main` (resolve), `--repo`; .github/workflows/feed.yml step `resolve` (GH_TOKEN)
- now: resolve leaves `<app>-updates` and the store's latest.json alone when the tag is below the app's newest published stable, with a notice; the catalogue is still rebuilt.
- why: the manual run's tag input invites re-running an old release, which rewrote every installed app's update feed back to it.

### with_portal.py · a missing catalogue
- refers-to: scripts/with_portal.py `main`
- now: a 404 for the catalogue gives a notice and no app-plus-FormPortal download, like a catalogue with no FormPortal release; any other HTTP error fails the step.
- why: the catalogue URL is a GitHub release download, which 404s while formcompiler is private and before the first catalog release.

### docs/GO_PUBLIC.md · FORMCOMPILER_PUBLIC_BASE at repository level
- now: set at repository level; the other store variables stay in the `release` environment.
- why: desktop-release.yml's build job reads it for the apps' updater endpoint and is not in that environment.

---

## unreleased · the download store, tag triggers, betas and yanks {#unreleased-distribution}

### feed.yml · the download store
- refers-to: .github/workflows/feed.yml steps "Download store settings", the cloud sign-in steps and the three "to the download store" steps (feed.yml moved to the private publishing pipeline in v0.8.0)
- why: formcompiler is private, so every GitHub download URL in the catalogue 404s for the public, which breaks FormPortal and formai.tools' `/get/<app>/<platform>` redirect. A store bucket served at https://dl.formai.tools is the public copy.
- layout: `<app>/<version>/<file>` (every release asset, SHA256SUMS.txt among them), `<app>/updates/<file>` (latest.json and the registry's `updater.files`), `catalog/apps.json` and `catalog/apps.json.sig`.
- caching: versioned files `public, max-age=31536000, immutable` and copied with `--no-clobber`, so an object a CDN may hold for a year is never rewritten; a rerun only fills in what is missing. Everything under `updates/` and the catalogue is `public, max-age=60`: the brief named latest.json and the catalogue, and the other update files (install.sh, `*.AppImage.zsync`) are replaced under the same name on every release, so they cannot be immutable either.
- integrity: each release is downloaded from GitHub and checked with `sha256sum --check --strict` against its own SHA256SUMS.txt before anything is copied, so the store holds exactly the bytes the catalogue's digests describe. SHA256SUMS.txt is copied last and is the marker that a release is complete in the store.
- self-healing: the catalogue is built first (not yet published), and `catalog.py listed` names every release it points at (stable, its history, beta). Every one of them whose `<app>/<version>/SHA256SUMS.txt` is not in the bucket is copied, plus the tag of this run. So the first run after the variables are set backfills older releases, and a feed run that GitHub cancelled while pending (one pending run per concurrency group) is made good by the next run. With nothing missing the step is one `gcloud storage ls`.
- order (changed after review): store settings, then the catalogue is built, then the releases it names are copied to the store, and only then does anything get published: `<app>-updates` on GitHub (latest.json already pointing at the store), releases.json on main, the catalog release, the store's update feed, the store's catalogue. A failure in the copy stops the run before any published file names the store. The brief said "after the existing GitHub steps"; this order keeps their content and moves the copy of the versioned files ahead of them, which is the only way a catalogue naming the store is never published ahead of its files. apps.json goes before apps.json.sig; a reader in the second between them sees a signature mismatch and FormPortal refuses that copy and retries, which is safer than the reverse.
- push: the releases.json commit rebases onto main before pushing (yank.yml or a person may have pushed meanwhile), as yank.yml does.
- auth: keyless federation from the workflow to the store's cloud account, through pinned actions; no key file. Overwriting apps.json and latest.json needs delete permission on objects, so the publishing identity has object read, write and delete on the store bucket.
- switch: the store is used only when the store's four settings (the federation provider, the publishing identity, the bucket and FORMCOMPILER_PUBLIC_BASE) are all set. None set: a notice. Some set: a warning naming the missing ones. Either way the run publishes to GitHub as before and the catalogue keeps GitHub URLs, so the catalogue never names a store that is not being filled. A bucket that looks like a URL, or a base that is not https, fails the run.
- environment: the whole feed job runs in the `release` environment, with `id-token: write` on that job only (the workflow default is `contents: read`). One job rather than a GitHub job and a store job, bc a required reviewer approves each job that names the environment, and the catalogue job must see FORMCOMPILER_PUBLIC_BASE to write the public URLs. The cost, raised in review: the same job holds the contents-write token and can mint the OIDC token, and it runs `pip install cryptography` unpinned. Splitting it would need two approvals per run or the variables at repository level; left for the owner (GO_PUBLIC's provider condition limits the OIDC token to this repository's `release` environment).

### catalog.py, feed.py, public_urls.py · public URLs
- refers-to: scripts/public_urls.py; scripts/catalog.py `asset_url`, `build(base=...)`; scripts/feed.py `point_at_store`
- now: with FORMCOMPILER_PUBLIC_BASE set, every artifact and agents URL in the catalogue is `<base>/<app>/<version>/<file>`, each part percent-encoded; file, bytes and sha256 are untouched (they come from the GitHub asset and SHA256SUMS.txt as before). latest.json copied to `<app>-updates` and to the store has each platform URL that pointed at this release's GitHub download moved to the versioned store path, bc the updater bundles live only in the versioned folder; the `updates/` folder carries latest.json and the update files, not the bundles. URLs pointing anywhere else are left as they are. Tauri's updater signatures cover the bundle, not latest.json, so rewriting the URLs keeps them valid. The release's own latest.json (in SHA256SUMS.txt) is never changed.
- module name: `public_urls`, not `public`, bc catalog.py already uses `public` as a local name for the key.

### readiness.py, watch.py, gate.py, github_api.py · tags as triggers
- refers-to: scripts/github_api.py `VERSION_TAG`, `version_tags`, `tag_commit`, `on_main`; scripts/readiness.py `ref_version`, `evaluate`; scripts/watch.py `newest_tag`, `candidate_refs`, `watch_app`, `Lazy`; scripts/gate.py `release_refs`; scripts/registry.py `tag_trigger`
- now: a `vX.Y.Z` tag (lightweight or annotated, annotated ones followed to their commit) in the app repository starts a release like a `compile_vX.Y.Z` branch. The tagged commit must be on main: the compare API's `main...<sha>` status is `identical` or `behind`. Compile branches were not checked against main until the gate hardening (see that section).
- opt-in: only for apps whose registry entry sets `tag_trigger: true`. Every app repository already has years of `v*` tags from before formcompiler, and formcompiler has no published release yet, so watching tags for every app at once would have started a build of each app's newest old tag in the first run. Each app switches when its owner is ready, which is the gradual move.
- cost: per app per run one call for compile branches and, with `tag_trigger`, one for tags. Only the newest tag is considered (a lower one could never be released once it is above nothing), and only it is dereferenced. A newest tag below the highest published version is ignored quietly instead of warning every 15 minutes. The release list and the running release runs are fetched lazily, once per run, and not at all when no app has a ref to evaluate.

### readiness.py, versions.py · the version must go up
- refers-to: scripts/versions.py `semver_key`, `above_published`, `newer_draft`, `older_drafts`; scripts/readiness.py `evaluate`
- now: a version not strictly above the app's highest published version (drafts excluded, yanked included) is refused with that version named. Ordering is semver 2.0 with prereleases: numeric identifiers numerically, numeric before alphanumeric, a release above its prereleases, build metadata ignored. catalog.py's `version_key` now uses the same ordering (beta.10 above beta.2; before it compared the prerelease as a string).
- consequence: once 1.4.0-beta.1 was published, a 1.3.x stable could no longer be released. Relaxed per channel by the gate hardening (see that section).

### release.yml, watch.py · one run per app, newer supersedes older
- refers-to: release.yml `concurrency.group`, assemble step "Supersede older drafts"; scripts/watch.py `watch_app`; scripts/readiness.py superseded skip
- now: release.yml's concurrency group is `release-<app>`, so one run per app runs at a time and a later one waits (GitHub keeps one pending run per group and cancels an older pending one, which is the supersession wanted). The watch evaluates an app's refs newest first and stops after the first one that is ready, waiting, or already running, so it starts at most one run per app per pass and never queues an older version behind a newer one. After a draft is created or refreshed, every draft of the same app with a lower version is deleted (drafts have no git tag yet, so nothing else is left), and readiness skips a ref when a newer draft exists, so the deleted draft's branch does not rebuild it. Exception: a beta never deletes a stable draft, so a stable release waiting for the owner survives a beta of the next version; the owner may still publish it (publishing is not gated), and the catalogue then shows that stable with the beta above it.

### release.yml · betas publish themselves
- refers-to: release.yml assemble step "Publish (a beta, or registry release is publish)"
- now: a version with a prerelease part (`-beta.N`, `-rc.N`, any) is the beta channel, as catalog.py already models it (`channels.beta`, a prerelease newer than stable). Once every job passed it is published as a GitHub prerelease and feed.yml is started for its tag by `gh workflow run`. A release published with GITHUB_TOKEN raises no `release: published` event, but a workflow_dispatch made with GITHUB_TOKEN does start a run, which is the documented exception and what the publish-mode path already used (v0.3.0). Dispatch rather than workflow_call keeps id-token out of release.yml and keeps feed.yml's own concurrency group. feed.py leaves `<app>-updates` untouched for a beta, as before, so the stable update feed never offers a beta; the beta's files and the catalogue go to the store.

### yank.yml, yank.py · yanking a version
- refers-to: .github/workflows/yank.yml; scripts/yank.py; yanked.json; scripts/catalog.py `build(yanked=...)`
- now: Run workflow with app, version and a one-line reason. yank.py checks the app is registered, the version is semver, the release is published (a draft is deleted, not yanked) and not already yanked, then adds `{app, version, reason, date}` to yanked.json, sorted. The workflow commits it to main as the feed's identity (rebasing first, since feed.yml also pushes to main) and starts feed.yml with no tag, which rebuilds, signs and publishes the catalogue to the catalog release and the store. catalog.py leaves a yanked version out of stable, its history and beta; the next version down takes its place. The release and its files stay on GitHub and in the store. The yanked version still counts as published for the go-up rule.
- not done: the update feed (`<app>-updates`, `<app>/updates/latest.json`) is not touched, so an app whose updater reads it is still offered a yanked version until a newer one is published. Pointing latest.json back at an older version would not downgrade anyone who already updated (Tauri only moves forward); the owner decides whether yank should do it.
- concurrency: yank has its own group; sharing feed's would let a later feed dispatch cancel a pending yank.

### watch.yml · every 15 minutes
- refers-to: watch.yml `schedule`, `timeout-minutes`
- now: `*/15 * * * *`, timeout 10 minutes so a stuck run ends before the next. With nothing new a pass is one or two API calls per app plus a registry check.

## unreleased · the watch fails when the app token cannot read {#unreleased}

### watch.py · outage
- refers-to: scripts/watch.py `UNREADABLE`, `outage`, `main`; tests/test_watch.py
- why: a scheduled watch reported "0 release run(s) started, 23 refused" and passed, every app refused with `404: nodemode-ai/<app> is not readable`. With FORMCOMPILER_APP_TOKEN missing or unable to read, nothing can ever release, and a green run with 23 warnings hid that.
- now: an app whose compile branches cannot be listed for 401, 403 or 404 is unreadable. The run still lists every app, still starts every ready app it could read, and then exits 1 with one `::error::` that names the FORMCOMPILER_APP_TOKEN secret and the unreadable apps: "is not set" when the secret is empty, "cannot read" when it is set (expired, revoked, or not granted the repository). The same sentence goes into the step summary. Unreadable apps get no per-app warning, so the error is the one message. Any other API status (a 5xx, say) stays a per-app refusal, as do failed checks, a version mismatch and no compile branch; those never fail the run.
- dry run: the same table with "dry run, not started", and the same exit 1 when an app is unreadable, bc a dry run that cannot read the apps reports nothing true. Locally `GH_TOKEN` with read access stands in for the secret (`github_api.token`), so a dry run from a maintainer's shell passes.
- tested: `tests/test_watch.py` stubs the GitHub calls and runs `watch.main` for no secret, a secret that gets 401, one of two apps unreadable (the other still dispatched), ordinary refusals and a 502 (exit 0), and dry run both ways. Four of the seven fail on the previous watch.py.

### feed.yml · the update feed summary
- refers-to: .github/workflows/feed.yml step "Refresh <app>-updates", last line
- why: actionlint's shellcheck flagged `ls -1 updates | sed 's/^/- /'` (SC2012, info), which failed the self-check lint job.
- now: a glob over `updates/*` prints `- <name>` per file. Same list (neither form shows dot files), and names with spaces or newlines no longer depend on `ls` output. Clean under actionlint 1.7.12 with shellcheck 0.9.0 and 0.10.0.

## v0.4.8 · the test suite {#v0-4-8}

- refers-to: tests/conftest.py, tests/test_registry.py, tests/test_release_matrix.py, tests/test_signing_and_skills.py, tests/test_f4_versions.py, tests/test_f9_release_profiles.py, tests/requirements.txt, .github/workflows/self-check.yml (job test)
- kind: decision
- logged: v0.4.8 · 2026-10-26

`FAMILY_TEST_PLAN.md` P1 for formcompiler. The scripts are driven the way the workflows drive them, as `python3 -I scripts/<name>.py ...` subprocesses, except where a module constant has to point elsewhere (`registry.APPS` at a temporary registry, so a broken or duplicated entry can be shown to fail `check` without touching `apps/`). The version-source test writes each entry's declared file into a temporary repo with the shape the app really uses: JSON and TOML files are built from the type, and the two pattern sources (form.md's Makefile line, formcut's `APP_VERSION`) carry their real line in `PATTERN_LINES`; a test fails when a pattern entry is added without one, so a new app cannot pass by being skipped. The signing test is a shared vector: seed 32 bytes of 0x0b, the body in the test, and the public key and signature that formportal-core's own verifier (ed25519-dalek) produced and accepted for them on 2026-10-26; `catalog.sign` must give those exact bytes (Ed25519 is deterministic), so a change on either side breaks it here. The disabled-app tests first assert the registry still holds a disabled entry (formref today), since with none they would pass on nothing. `test_f4_versions.py` and `test_f9_release_profiles.py` are the formai_dev sidecar's family templates, unchanged; this repo has no Cargo crate or frozen engine, so F9 guards against one arriving stripped. Proven on a copy of the tree: listing disabled apps for release, letting a disabled app configure, accepting a disabled entry with no reason, skipping the skills zip's digest check, signing the wrong bytes and a VERSION that drifts from the CHANGELOG each fail the suite.

## Org-navi-map

```
formcompiler/
├── .github/workflows/
│   ├── watch.yml             every 15 minutes and on Run workflow: starts release.yml for ready compile branches and tags
│   ├── release.yml           gate, desktop, extras, image, the draft release
│   ├── desktop-release.yml   reusable: plan and build per platform (called by release.yml)
│   ├── feed.yml              on publish: <app>-updates, releases.json, the catalog release, the download store
│   ├── yank.yml              Run workflow: a version into yanked.json, then feed.yml
│   └── self-check.yml        actionlint, py_compile, registry, plan and catalogue dry runs, text rules
├── apps/<app>.json           the registry, one file per app (docs/REGISTRY.md)
├── assets/                   the owner's icon (README) and its glyph
├── actions/linux-packages/   the action every repository installs Linux packages with
├── scripts/
│   ├── HASHOUT_LOG.md        this log
│   ├── registry.py           validation and the build config
│   ├── github_api.py         REST calls with urllib
│   ├── readiness.py          the per-branch decision
│   ├── watch.py, gate.py     the decision over every app, and for one run
│   ├── plan.py               version, tag, platform matrix
│   ├── run_build.py          build contract, own commands, post-build
│   ├── tauri_config.py       the --config JSON
│   ├── stage.py              collects one platform's files
│   ├── agents.py             form-app.json v2 and the skills archive of a release
│   ├── mcp_smoke.py          starts an app's MCP program from its package and lists its tools
│   ├── with_portal.py        app-plus-FormPortal downloads (registry with_portal)
│   ├── release_assets.py     SHA256SUMS.txt and latest.json
│   ├── notes.py              release notes
│   ├── feed.py               tag to app, update files, latest.json URLs in the store
│   ├── versions.py           semver ordering, channels, published and draft versions
│   ├── public_urls.py        download store URLs
│   ├── yank.py               yanked.json
│   └── catalog.py            FormPortal's catalogue, signing, key pair
├── docs/REGISTRY.md          the registry contract
├── docs/GO_PUBLIC.md         the owner's checklist: secrets, the release environment, rulesets, going public
├── releases.json             the catalogue (written by feed.yml)
├── yanked.json               versions left out of the catalogue (written by yank.yml)
├── README.md                 front door
├── LICENSE                   GPL-3.0-only
└── NOTICE                    copyright and third-party actions
```

---

## v0.4.7 · FormPortal stays optional in the bundle {#v0-4-7}

### with_portal.py · README
- refers-to: scripts/with_portal.py `README`; docs/REGISTRY.md `with_portal` row
- why: the owner, 2026-10-25: FormPortal must never install itself or be pressed on anyone who does not want it. The 0.4.6 README told people to install FormPortal first.
- now: the README says the app's installer is all the app needs, that FormPortal is optional and nothing installs it, what it does if they want it, and that the file can be deleted unopened. Nothing in the bundle runs anything; it is a zip of two installers and a text file. `with_portal` stays off by default, so an app's owner turns it on per app, and the app's own downloads are always there without FormPortal.

## v0.4.6 · an app-plus-FormPortal download beside each installer {#v0-4-6}

### with_portal.py · main, pick, allowed
- refers-to: scripts/with_portal.py; release.yml assemble step "App plus FormPortal"; scripts/registry.py `with_portal`, `PORTAL_ID`; scripts/catalog.py `SKIP`
- why: FormPortal's parity row 2 (Creative Cloud's desktop app arrives with the first app download). The family plan chose a second download per installer rather than changing any app's own installer, so the normal files, their sums and the catalogue entries are untouched and the bundle can be ignored by anyone who does not want FormPortal.
- how: runs only when the registry entry sets `with_portal` (refused for FormPortal's own entry, catalogue id `formai`, and for an entry with no desktop platforms). Reads the published catalogue (`DEFAULT_CATALOG`, or `--catalog` for a file or address), takes FormPortal's stable release, and for every desktop installer in `dist` (`catalog.classify`, so only what the catalogue itself would list) picks FormPortal's file for the same platform and chip, preferring the same kind, then nsis, msi on Windows, dmg on macOS, appimage, deb, rpm on Linux. A universal dmg gets one bundle per chip FormPortal builds for. Each FormPortal file is downloaded once (https or loopback only), checked against the catalogue's sha256 and size, and stored with the app's installer and a README in `<installer stem>-<kind>[-<chip>]-with-FormPortal.zip`, uncompressed since installers are compressed already.
- safety: a FormPortal file that does not match the catalogue fails the release step and removes every bundle made in that run, so no half set is released. No stable FormPortal release in the catalogue, or no FormPortal build for a platform, is a notice, not a failure: the app releases as before.
- order: after the app's assets and `agents.py`, before `release_assets.py`, so `SHA256SUMS.txt` covers the bundles. `catalog.py`'s `SKIP` ends in `-with-formportal.zip`, so the bundles never become artifacts of the app in the catalogue and FormPortal never installs one as the app.
- not done: the bundle is not signed beyond the sums (each installer inside keeps its own signature); FormPortal's catalogue signature is not checked here because the catalogue is read from formcompiler's own release over https and every file is checked against its digest.
- tested: against a stand-in catalogue served on loopback, with placeholder installers for every desktop kind (bundles byte-equal to the inputs, the catalogue skips them), a mismatch on the first and on the last file (no bundle left), a catalogue with no FormPortal release (notice, folder unchanged), the option off, and a plain-http address (refused). Not run in GitHub Actions.

## v0.4.2 · every earlier major line stays in the catalogue {#v0-4-2}

### catalog.py · kept_history and line_of
- refers-to: scripts/catalog.py :: `line_of`, `kept_history`, `build` (the stable channel's history)
- kind: rationale
- logged: v0.4.2 · 2026-10-24

FormPortal's parity row #19 (previous major versions with no stated cutoff) was Partial because history stopped at five earlier releases. History is now the five newest earlier stable releases plus the newest release of every older major line that those five do not already cover. A major line is the major number, or `0.minor` while the major is 0, since a 0.x app breaks on minor versions. Each kept release still costs one SHA256SUMS fetch, so the extra cost is one fetch per older line. Checked: for 0.45.1 with 0.30.0 and 0.9.x behind it, history is the five newest then 0.43.0, 0.42.1, 0.30.0 and 0.9.9; with no earlier release, no history; an empty releases list still builds a catalogue of 22 products.

## v0.4.0 · the app manifest and the skills archive {#v0-4-0}

### agents.py · a script of its own, not stage.py
- refers-to: scripts/agents.py, release.yml :: App manifest and skills
- kind: decision
- logged: v0.4.0 · 2026-10-24

The family plan (Phase 2) named `stage.py` for this. `stage.py` runs once per desktop platform and collects that runner's bundles; the manifest and the skills belong to the release as a whole and must exist once, for apps with no desktop build too. So they are written in the assemble job by `agents.py`, after the app's own `assets` (which may write files of their own) and before `release_assets.py`, so `SHA256SUMS.txt` covers both and `catalog.py` can carry their digests. `check` re-reads what `build` wrote: format, id, version, the archive's size and digest, and that the archive holds exactly the declared skill folders with their file counts and a `SKILL.md` each.

### agents.py · a reproducible archive
- refers-to: scripts/agents.py :: write_zip, skill_files
- kind: rationale
- logged: v0.4.0 · 2026-10-24

Files are walked in sorted order, every entry is dated 1980-01-01 with mode 644 (755 when executable), so two runs over one tree give the same bytes and the same digest; checked on formvis 1.97.1's `.claude/skills` (42 files, unzipped tree identical to the source). `os.walk` does not follow linked folders; a linked file inside the skills folder is stored by content, one pointing outside stops the release.

### agents.py · front matter without a YAML library
- refers-to: scripts/agents.py :: front_matter
- kind: rationale
- logged: v0.4.0 · 2026-10-24

The scripts use the standard library only. SKILL.md front matter in the family is flat `key: value` lines, sometimes with a folded `description: >` block; the parser reads those two shapes, which is all `name` and `description` need. Anything else is ignored rather than guessed.

### registry.py · agents is optional, mcp_launch waits for the apps
- refers-to: scripts/registry.py :: AGENTS, MCP_LAUNCH
- kind: decision
- logged: v0.4.0 · 2026-10-24

An entry without `agents` releases as before plus a manifest with `mcp.available` false. `mcp_launch` is accepted but set on no app: FormPortal looks for `form-app.json` inside the installed app and starts the command it names, and no app's bundle carries a stdio MCP launcher yet (the `./<app> mcp` launchers are source-checkout scripts). Until one does, `mcp.available` is what the catalogue and formMCP use.

### catalog.py · formcompiler's SHA256SUMS.txt first
- refers-to: scripts/catalog.py :: fetch_sums, agent_assets
- kind: rationale
- logged: v0.4.0 · 2026-10-24

Some apps attach their own `SHA256SUMS` from `assets` (formvis), written before formcompiler adds the manifest and the skills archive. `fetch_sums` took whichever of the two came first in the API's list; it now takes `SHA256SUMS.txt`, formcompiler's own, when present, so the new files always have a digest.

## v0.3.2 · formencoder's release contents {#v0-3-2}

- LAME (bundle audit, formencoder): LAME 3.100 is LGPL-2.0-or-later and runs as a separate program, so the unmodified release tarball is its source offer. `apps/formencoder.json` `assets` downloads `lame-3.100.tar.gz` from SourceForge and asserts the SHA-256 that formencoder's `setup/install_tools.py` pins (`ddfe36ca...`); when formencoder moves the pin, move this one with it.
- Delivery tools list: the build runs `install_tools.py --stage --keep-going`, which skips a tool that fails to build. `post_build` on every platform writes `delivery-tools-$FORMCOMPILER_PLATFORM.txt` (the names in `src-tauri/tools`, empty when none were staged) at the checkout root. Setting `artifacts` replaces stage.py's `DEFAULT_ARTIFACTS`, so the entry lists those eight globs again plus `delivery-tools-*.txt`; keep it in step if the defaults change. Post-build runs in bash on Windows too (`--windows-shell=bash`), so one command serves all three.

## v0.3.1 · bundle audit fixes in the registry {#v0-3-1}

- macOS opencv (bundle audit, should-fix): the macOS binary wheels of opencv-python and opencv-python-headless 5.0.0.93 carry Homebrew's FFmpeg with libx264, libx265, rubberband, vidstab and postproc (GPL). The Linux wheels carry LGPL FFmpeg and Qt; the Windows wheels opencv's own LGPL `opencv_videoio_ffmpeg`. `setup.macos` of formDAM, formlit, formvis, formpdf and formtxt now writes `PIP_NO_BINARY=opencv-python,opencv-python-headless` and `CMAKE_ARGS=-DWITH_FFMPEG=OFF -DWITH_GSTREAMER=OFF` to `$GITHUB_ENV`, so every later pip step builds opencv from its sdist without FFmpeg. None of these apps reads video through OpenCV (no VideoCapture or VideoWriter). The apps' macOS freezes stop if any of those libraries reach the engine (FormTxt from 0.29.5; the others with their next release). formcut rebuilds OpenCV itself (`backend/prepare_cv.py`) and is unchanged here.
- PyAV (B2 formcut, B3 Format): the owner chose an LGPL PyAV build. Each app now carries `setup/build_lgpl_av` (macOS and Linux) and `setup/build_lgpl_av.bat` (Windows, MSYS2 with `--toolchain=msvc`), which build the unmodified FFmpeg 8.0.3 release (`--disable-gpl --disable-nonfree --disable-version3 --disable-autodetect`, shared) and PyAV 18.1.0 from source against it, then run `setup/check_lgpl_av.py`. The apps' freezes refuse a PyAV linked to anything else. Both entries set `windows_msvc` so cl is on PATH for the Windows build. Format's `assets` attaches the FFmpeg source with `setup/ffmpeg_source`; formcut's `setup/release_assets` attaches it and the sidecar's 7.1.5 source. Measured here on Linux x86_64: the build took 9 minutes on 2 cores; the Windows script was not run.

## v0.3.0 · formcompiler builds the apps {#v0-3-0}

### the direction of the pipeline
- refers-to: watch.yml, release.yml, desktop-release.yml, feed.yml
- kind: decision
- logged: v0.3.0 · 2026-10-22

Until v0.2.1 each app called desktop-release.yml from its own repository with a tag. The owner's plan of 2026-10-22 (DEV_PLAN v0.3.0) reverses that: no app repository builds or releases anything, and formcompiler alone builds, signs and releases. The apps' build workflows were removed in Phase 1; each app now runs its checks on main and on `compile_v*` branches. Watching was chosen over a dispatch from each app because nodemode-ai is a personal account: a dispatch would need one token copied into 22 repositories, the watch needs at most one read token here, and none once the apps are public. The cost is up to 8 hours of delay, which the Run workflow button removes.

### templates/desktop.yml and docs/ADOPTION.md removed
- refers-to: templates/desktop.yml, docs/ADOPTION.md
- kind: removed-code
- logged: v0.3.0 · 2026-10-22

The caller template existed for apps to call formcompiler; no app does any more. ADOPTION.md's per-app inputs became the registry (`apps/*.json`, contract in docs/REGISTRY.md). Its runner notes still hold: `macos-x64` on `macos-15-intel`, `linux-x64` on `ubuntu-22.04` for the glibc 2.35 floor, Tauri 2's `libayatana-appindicator3-dev`.

### registry.py · strict fields
- refers-to: scripts/registry.py :: `TOP`, `validate`
- kind: rationale
- logged: v0.3.0 · 2026-10-22

An unknown field is an error rather than ignored, because a misspelt `post_buidl` would otherwise drop a packaging step silently and the release would just be missing files. Command strings are only ever passed to a shell through environment variables (workflow `env:` blocks), never interpolated into `run:` text.

### readiness.py · the five outcomes
- refers-to: scripts/readiness.py :: `evaluate`
- kind: explainer
- logged: v0.3.0 · 2026-10-22

skip: not a compile branch name; already published; already drafted from this exact commit (the draft's body carries `formcompiler-source: <repo>@<sha>`); a release run with the same title is queued or running. refuse: the version file at that commit disagrees with the branch name, or a required check concluded anything but success. wait: a required check is still running or has not started. ready: all checks succeeded. A branch moved to a new commit after a draft was made is ready again, so a second push refreshes the draft.

### release.yml · run-name and the duplicate guard
- refers-to: release.yml :: `run-name`; scripts/github_api.py :: `run_title`, `active_release_runs`
- kind: rationale
- logged: v0.3.0 · 2026-10-22

The runs API does not return a dispatch's inputs, so the run title `<app> <version> at <sha>` carries them; the watch compares titles of queued and running release runs to avoid starting the same build twice when a build outlasts the 8-hour interval. gate.py leaves its own run out of that comparison.

### release.yml · assemble on formcompiler's commit
- refers-to: release.yml :: assemble :: Create or refresh the draft
- kind: rationale
- logged: v0.3.0 · 2026-10-22

The tag `<app>-vX.Y.Z` lives in formcompiler, so it must point at a formcompiler commit (`GITHUB_SHA`), not at the app's. The app commit is recorded in the notes footer and the marker. Drafts are created with `--latest=false` so no app's release becomes the repository's "latest" over another's; the update feeds and the catalogue never use "latest".

### release.yml · publish mode starts feed.yml by dispatch
- refers-to: release.yml :: assemble :: Publish
- kind: warning-context
- logged: v0.3.0 · 2026-10-22

A release published with `GITHUB_TOKEN` creates no `release: published` event for other workflows, so publish-mode apps start feed.yml with `gh workflow run`, which `GITHUB_TOKEN` may do. Every app starts as draft (owner, 2026-10-22), so this path is unused until an app is switched.

### desktop-release.yml · the app checkout, post-build, signing
- refers-to: desktop-release.yml :: plan, build
- kind: explainer
- logged: v0.3.0 · 2026-10-22

The app is checked out from its repository at the compile commit with `FORMCOMPILER_APP_TOKEN` (read only) or the workflow token. `persist-credentials: false` keeps that token out of the app's build. Experimental platforms (`?` in the registry) run with `continue-on-error`. Apple secrets reach the build only for `macos-signing: apple`; the Windows certificate is imported only for `windows-signing: certificate` and only when the secret exists, and its thumbprint goes into `--config` (tauri_config.py). The disk-image notarization step skips an image that is already stapled, so an app whose post-build notarizes (formvis) is not submitted twice. The release job that used to live here moved to release.yml's assemble job, which also sees the extras.

### plan.py · cross builds
- refers-to: scripts/plan.py :: `PLATFORMS`, `plan_matrix`
- kind: explainer
- logged: v0.3.0 · 2026-10-22

`macos-universal` and `windows-x86` build with `--target` (`target_args`), install their Rust targets, and put their bundles under `src-tauri/target/<triple>/release`, given to post-build as `FORMCOMPILER_RELEASE_DIR`. `windows-x86` gets a 32-bit Python (`pyarch`), as formvis's matrix had. Registry `rust_targets` are added to every row.

### run_build.py · cmd placeholders substituted before cmd runs
- refers-to: scripts/run_build.py :: `run_cmd`, `default_lines`
- kind: warning-context
- logged: v0.3.0 · 2026-10-22

cmd leaves `%NAME%` as literal text when NAME is undefined, and an empty value may not survive into the child environment on Windows, so every `%FORMCOMPILER_*%` is replaced with its value before the script is written, and the contract's own build line carries the config path and target arguments directly instead of variables.

### stage.py · which update archives are renamed
- refers-to: scripts/stage.py :: `staged_name`
- kind: fix
- logged: v0.3.0 · 2026-10-22

Only Tauri's own `<product>.app.tar.gz` (no `-` or `_` in the name) gets the `_<arch>` suffix. Before, any `.app.tar.gz` without `_<arch>` was renamed, which would have renamed FormPortal's `-update.app.tar.gz` behind the back of the latest.json its own packager writes.

```text
            if name.endswith(suffix) and f"_{arch}" not in name:
```

### catalog.py · artifacts FormPortal can install
- refers-to: scripts/catalog.py :: `classify`, `build`
- kind: explainer
- logged: v0.3.0 · 2026-10-22

Only kinds in FormPortal's schema are listed (zip, dmg, appimage, msi, nsis, deb, rpm, apk, ipa) and only with an arch the schema has (arm64, x86_64); a universal disk image is listed under both arches. Hashes come from the release's SHA256SUMS.txt, never recomputed. stable is the newest published non-prerelease `<app>-v` release with up to five earlier ones as history (from v0.4.2 also the newest of each older major line, see v0.4.2 above); beta is a newer prerelease. The signature is Ed25519 over the exact bytes uploaded as apps.json, base64, as FormPortal's `core/src/signature.rs` verifies.

---

## Table of contents

- [.github/workflows/desktop-release.yml](#workflow-desktop-release)
- [.github/workflows/self-check.yml](#workflow-self-check)
- [scripts/plan.py](#scripts-plan)
- [scripts/run_build.py](#scripts-run-build)
- [scripts/tauri_config.py](#scripts-tauri-config)
- [scripts/stage.py](#scripts-stage)
- [scripts/release_assets.py](#scripts-release-assets)
- [templates/desktop.yml](#templates-desktop)

---

## .github/workflows/desktop-release.yml {#workflow-desktop-release}

### desktop-release.yml · pinned `uses:` lines
- refers-to: desktop-release.yml :: every `uses:` of a third-party action
- kind: rationale
- logged: v0.1.0 · 2026-10-18

Each action is pinned to the full commit SHA of its current tag, resolved with `git ls-remote` on 2026-10-18; the trailing `# vX.Y.Z` is the version marker Dependabot and Renovate read to propose updates, so it stays inline as a machine-read pragma. A moved tag would otherwise change every app's release at once. `dtolnay/rust-toolchain` is pinned at `v1` and given `toolchain: stable` explicitly, since a SHA pin loses the branch-name toolchain selection.

### desktop-release.yml · scripts checked out at formcompiler-ref
- refers-to: desktop-release.yml :: the second `actions/checkout` in plan, build and release
- kind: rationale
- logged: v0.1.0 · 2026-10-18

A reusable workflow's `./path` references resolve in the caller's checkout, not in formcompiler, so the scripts are checked out from `nodemode-ai/formcompiler` into `.formcompiler`. The ref is an input bc a workflow cannot read the ref it was itself called at; callers pinned to a tag set `formcompiler-ref` to the same tag so the scripts and the workflow match.

### desktop-release.yml · env-only inputs
- refers-to: desktop-release.yml :: every `run:` step
- kind: warning-context
- logged: v0.1.0 · 2026-10-18

No `${{ inputs.* }}` expression appears inside a `run:` script. Inputs are free text from the caller, so they reach the shell only as environment variables; `run_build.py` additionally restricts `cli` and `install-args` to safe characters, and the Linux packages step restricts package names. Keep it that way when adding inputs.

### desktop-release.yml · build · npm cache
- refers-to: desktop-release.yml :: build :: setup-node `cache`
- kind: explainer
- logged: v0.1.0 · 2026-10-18

The npm cache is enabled only when `frontend/package-lock.json` exists, bc setup-node fails a job whose cache dependency path is missing, and some form* apps keep their lockfile elsewhere.

### desktop-release.yml · build · APPIMAGE_EXTRACT_AND_RUN
- refers-to: desktop-release.yml :: build :: Build step env
- kind: explainer
- logged: v0.1.0 · 2026-10-18

Tauri's AppImage bundler runs linuxdeploy, itself an AppImage; GitHub's runners have no FUSE, so extracting and running it is required. formcut's release workflow sets the same variable.

### desktop-release.yml · release · published-tag refusal
- refers-to: desktop-release.yml :: release :: Create or update the draft
- kind: rationale
- logged: v0.1.0 · 2026-10-18

An existing draft has its assets deleted and re-uploaded, so a rerun never leaves files from two builds mixed. A published release is refused outright: replacing files people already downloaded would make their checksums lie.

### desktop-release.yml · release · not on pull requests
- refers-to: desktop-release.yml :: release :: `if:`
- kind: rationale
- logged: v0.1.0 · 2026-10-18

A pull request may build every platform (useful to check packaging changes) but never drafts a release, whatever `release` says.

### desktop-release.yml · build · rust-targets
- refers-to: desktop-release.yml :: inputs.rust-targets, build :: rust-toolchain `targets`
- kind: explainer
- logged: v0.2.0 · 2026-10-18

Passed straight to `dtolnay/rust-toolchain`'s `targets`, which takes a comma list and installs nothing for an empty string. The host target is always present. formwav needs `wasm32-unknown-unknown`.

### desktop-release.yml · build · MSVC environment
- refers-to: desktop-release.yml :: inputs.windows-msvc, build :: MSVC environment step
- kind: rationale
- logged: v0.2.0 · 2026-10-18

`ilammy/msvc-dev-cmd` (MIT) pinned to v1.13.0, commit `0b201ec74fa43914dc39ae48a89fd1d8cb592756` (the peeled tag, resolved with `git ls-remote`), exports the Visual Studio developer environment to later steps so `nmake` and `cl` work; formencoder's own workflow used the same action for LAME. `arch` maps the preset's `aarch64` to the action's `arm64` and anything else to `x64`. Off by default bc Tauri's own build finds MSVC without it.

### desktop-release.yml · build · FORMCOMPILER_OS, _ARCH, _TRIPLE
- refers-to: desktop-release.yml :: build :: Build step env
- kind: explainer
- logged: v0.2.0 · 2026-10-18

Exported so an app's own build commands can name the platform without formcompiler knowing each packer's vocabulary: formcut's `setup/package_release.py --target "$FORMCOMPILER_TRIPLE"`, formportal's `--platform "$FORMCOMPILER_OS" --arch` after mapping `aarch64` to `arm64` and `x64` to `x86_64` in its command. `run_build.py` copies the whole environment into the command, so no change was needed there.

---

## .github/workflows/self-check.yml {#workflow-self-check}

### self-check.yml · actionlint download
- refers-to: self-check.yml :: lint :: actionlint
- kind: rationale
- logged: v0.1.0 · 2026-10-18

actionlint 1.7.12 is downloaded and checked against the SHA-256 from its release checksums file (`8aca8db9...`), rather than through a third-party action. `--proto-redir '=https'` keeps redirects on HTTPS. The lint covers `templates/` too; it cannot check the template's inputs against a remote ref, so input names were checked by linting temporary callers that point at the local workflow inside a git project (actionlint resolves local reusable workflows only when it finds the project root).

---

## scripts/plan.py {#scripts-plan}

### plan.py · PLATFORMS
- refers-to: plan.py :: PLATFORMS
- kind: explainer
- logged: v0.1.0 · 2026-10-18

Runner labels are the ones the form* apps already use in their own workflows: `macos-latest` (arm64), `macos-15-intel` (format, formdeck, formportal), `ubuntu-22.04` (glibc 2.35 floor for the AppImage), `ubuntu-22.04-arm` (formdeck, formportal), `windows-latest`, `windows-11-arm` (formportal). The `updater` keys are Tauri's `latest.json` platform names. `arch` is the suffix `stage.py` adds to the macOS updater archive and matches formdeck's naming (`aarch64`, `x64`). `triple` (added v0.2.0) is the Rust target triple of the runner's host, the value formcut's release workflow passed to its packer per platform.

### plan.py · read_version
- refers-to: plan.py :: read_version
- kind: explainer
- logged: v0.1.0 · 2026-10-18

Order: a regex if `--version-pattern` is given; else `version` in a JSON file (tauri.conf.json, package.json); else `[package]` or `[workspace.package]` in a TOML file; else the first line of a plain file (a `VERSION` file, as formsurface and formweb keep). `tomllib` needs Python 3.11, which every runner's setup-python 3.12 provides.

### plan.py · tag check
- refers-to: plan.py :: main (the `refs/tags/` comparison)
- kind: rationale
- logged: v0.1.0 · 2026-10-18

In a reusable workflow `GITHUB_REF` is the caller's ref, so a tag push is checked against the app's version before any runner starts. A manual run is not checked, which is how a `version` override builds a test release.

---

## scripts/run_build.py {#scripts-run-build}

### run_build.py · clean_secrets
- refers-to: run_build.py :: SECRET_GROUPS, clean_secrets
- kind: rationale
- logged: v0.1.0 · 2026-10-18

GitHub passes an unset secret as an empty string. Tauri treats a present but empty `APPLE_CERTIFICATE` as a certificate to import and fails, so each group is removed when its first variable is empty, and any empty companion is removed on its own. This is the same guard formvis's and format's workflows apply in bash.

### run_build.py · default_lines and run_cmd
- refers-to: run_build.py :: default_lines, run_cmd
- kind: explainer
- logged: v0.1.0 · 2026-10-18

Under cmd every line is followed by `if errorlevel 1 exit /b 1`, bc cmd does not stop on a failing `call`; formdes, format, formvfx and formencoder use the same `|| exit /b 1` pattern. The script is written to a temporary `.cmd` in `RUNNER_TEMP` and run with `cmd /d /c`. Not run yet: there is no Windows host in the build environment.

### run_build.py · minimum_macos
- refers-to: run_build.py :: minimum_macos and its call in main
- kind: rationale
- logged: v0.1.0 · 2026-10-18

Sets `MACOSX_DEPLOYMENT_TARGET` from `bundle.macOS.minimumSystemVersion` so the Rust shell and any engine build link for the macOS the bundle declares, as formcut's release workflow does by hand. A value already in the environment wins.

---

## scripts/tauri_config.py {#scripts-tauri-config}

### tauri_config.py · build_config
- refers-to: tauri_config.py :: build_config
- kind: rationale
- logged: v0.1.0 · 2026-10-18

`createUpdaterArtifacts` only with a signing key, bc updater bundles are signed with it; formvis's and format's workflows make the same choice. The ad hoc signature (`signingIdentity: "-"`) applies on macOS when no Apple certificate is set: formcut's `release.yml` records that an unsealed bundle is reported damaged after a download with no way to open it. The app's own `tauri-config` is merged last so it can override either.

### tauri_config.py · write_config
- refers-to: tauri_config.py :: write_config
- kind: explainer
- logged: v0.1.0 · 2026-10-18

The config is written to an absolute path with forward slashes and passed as `--config <file>`, not as inline JSON, bc inline JSON does not survive cmd quoting and a relative path depends on where each app's launcher runs Tauri from.

---

## scripts/stage.py {#scripts-stage}

### stage.py · staged_name
- refers-to: stage.py :: staged_name
- kind: rationale
- logged: v0.1.0 · 2026-10-18

Tauri names the macOS updater archive `<Product>.app.tar.gz` with no architecture, so an arm64 and an Intel build would overwrite each other on the release. The archive and its `.sig` get `_<arch>` before the suffix, the naming formdeck and format already use. Every other bundle name already carries its architecture.

### stage.py · pick_updater
- refers-to: stage.py :: UPDATER_PATTERNS, pick_updater
- kind: explainer
- logged: v0.1.0 · 2026-10-18

The updater file for a platform is the first match that has a `.sig` beside it: the `.app.tar.gz` on macOS, the AppImage on Linux, the NSIS `-setup.exe` on Windows and then the MSI. Without signatures (no `TAURI_SIGNING_PRIVATE_KEY`) the manifest records no update and `latest.json` is skipped.

---

## scripts/release_assets.py {#scripts-release-assets}

### release_assets.py · main
- refers-to: release_assets.py :: main
- kind: explainer
- logged: v0.1.0 · 2026-10-18

Manifests are deleted after reading so they are not released. `latest.json` follows the format the form* apps already publish (`version`, `notes`, `pub_date`, `platforms` with `signature` and `url`). `SHA256SUMS.txt` covers every released file including `latest.json`, in the two-space format `sha256sum -c` reads.

---

## templates/desktop.yml {#templates-desktop}

### desktop.yml · triggers and pinning
- refers-to: templates/desktop.yml :: on, jobs.desktop.uses
- kind: rationale
- logged: v0.1.0 · 2026-10-18

Tag push plus manual dispatch is what most form* apps' `desktop.yml` already use. The template pins the workflow and `formcompiler-ref` to the current version's tag (`v0.2.1`), bumped with every release; an app that wants fixes to arrive without edits can use `@main` for both, trading reproducible releases for automatic fixes. `concurrency` never cancels a running release, so two pushes of the same tag queue rather than race. `APP_NAME` is a placeholder the adopter replaces.

### desktop-release.yml · Intel Mac builds get longer
- refers-to: .github/workflows/desktop-release.yml :: build `timeout-minutes`, Build step `timeout-minutes` · tests/test_build_timeouts.py
- kind: decision
- logged: v0.12.1 · 2026-11-09

FormCut 2.15.1's `macos-x64` build (GitHub's `macos-15-intel` runner, LGPL FFmpeg) stopped at the Build step's 40 minutes twice: first cold, then on Re-run failed jobs with its caches saved, so the cache-then-re-run design above did not get it through. Its arm64, Windows and Linux builds finished well inside the limit. Only `macos-x64` now has 70 minutes for the step and 79 for the job (an expression on `matrix.platform`, which comes from plan.py, never from outside input); every other platform keeps the owner's 40 and 49. The 9-minute window after the step, in which the caches save, is unchanged everywhere; tests/test_build_timeouts.py checks the window for every platform and the two pairs of numbers, and fails on the old workflow. For the owner: the 49 is his number; this raises it for one runner only.

### desktop-release.yml, registry.py, build_cache.py · the LGPL FFmpeg is cached
- refers-to: .github/workflows/desktop-release.yml :: inputs `build-cache-paths`, `build-cache-key-files`; steps "build cache key", "build cache", "Save the build cache", "pip wheel cache key" · .github/workflows/release.yml :: desktop `with` · scripts/build_cache.py · scripts/registry.py :: TOOLCHAIN `build_cache`, BUILD_CACHE, build_cache_problems, config · apps/formcut.json, apps/format.json · docs/REGISTRY.md · tests/test_build_cache.py
- kind: decision
- logged: v0.12.2 · 2026-11-09

FormCut 2.15.1's `macos-x64` Build step (formcompiler run 42623893888) spent 20:30 to 20:46 compiling FFmpeg 8.0.3 into `backend/.lgpl-ffmpeg`, 20:46 to 20:49 building PyAV against it, 20:51 to 20:58 rebuilding opencv-python-headless 4.12.0.88 from its sdist (`backend/prepare_cv.py`), then PyInstaller and the Tauri build. The owner asked for it to be faster. FormCut's and Format's `setup/build_lgpl_av` skip the FFmpeg build when `$prefix/lib/pkgconfig/libavcodec.pc` is there, and their `.bat` when `include/libavcodec/avcodec.h` is; all three platforms use `backend/.lgpl-ffmpeg`, and the libraries carry an rpath to it, which stays valid because the checkout is always `/Users/runner/work/formcompiler/formcompiler` (or its Linux and Windows counterparts).

So a registry entry may now name `toolchain.build_cache`: folders the build reuses and the files that decide their contents. scripts/build_cache.py hashes the key files (sorted, name and bytes) and writes `formcompiler-build-<app>-<platform>-<runner>-<hash>`; the folders are restored with `actions/cache/restore` on that exact key, with no `restore-keys`, because the scripts reuse any FFmpeg they find: a fallback would put an older FFmpeg in a build whose script names a newer one. The FFmpeg version, its checksum and the configure line all live in the key files, so changing any of them builds again. The runner label is in the key so an image change of label (macos-15-intel to a later one) starts afresh; runner image updates under the same label do not. Saved with `actions/cache/save` under `if: always()` like the pip wheels, so a timed-out build still keeps what it finished. A key file missing from the checkout stops the build, since a misnamed one would leave a cache that never rebuilds. Only FormCut and Format have the field, the key starts with the app's name, and their scripts still check `libavcodec license: LGPL` in what they reuse, so the cached FFmpeg cannot reach another app or licence; tests/test_build_cache.py keeps the list of apps.

Why FormCut's pip wheel cache was off: v0.7.0 turned it on only for the five apps whose `setup.macos` sets `PIP_NO_BINARY`; FormCut rebuilds OpenCV in `backend/prepare_cv.py` instead. It is on for FormCut now, but both of FormCut's source builds (`prepare_cv.py` for OpenCV, `setup/build_lgpl_av` for PyAV) pass `--no-cache-dir`, which wins over `PIP_CACHE_DIR`, so the wheels are cached only once FormCut drops that flag (pip then stores them under `$PIP_CACHE_DIR/wheels`, keyed on the sdist). Until then the wheels folder stays empty and nothing is saved. A cached PyAV wheel is linked to the FFmpeg it was built against, so for an app with a build cache the pip key also carries the build cache's hash; apps without one keep their exact keys. Expected per Intel Mac build with a warm cache: about 16 minutes (FFmpeg) now, about 10 more (PyAV and OpenCV) once FormCut drops `--no-cache-dir`. Size: an LGPL shared FFmpeg with headers is tens of megabytes per platform, eight caches for the two apps, inside the repository's 10 GB; GitHub drops a cache not read for 7 days. Untested in Actions: the first warm run, and a timeout during FFmpeg's `make install`, which could save a partial folder that the scripts would then reuse until the key changes (delete that cache to recover).

### tick.yml, tick.py · releases without hand starts
- refers-to: .github/workflows/tick.yml · scripts/tick.py :: owns, unfed, to_dispatch, attempt, check_feed, tick_once, command_owner, command_loop, command_chain · tests/test_tick.py
- kind: decision
- logged: v0.12.3 · 2026-11-10

The owner asked on 2026-11-10 for releases with no hand starts. On 2026-11-09 and 10 GitHub ran watch.yml's hourly schedule (minute 17) only every 4 to 10 hours, so every release was dispatched by hand; and a draft published by hand (every stable release) never told formpipe, whose own hourly schedule (minute 47) was just as late, so every feed was dispatched by hand too. Approval in the `release` environment and publishing the draft stay manual: they are the owner's gate.

The clock. A workflow may start workflow_dispatch and repository_dispatch runs with its own `GITHUB_TOKEN` (the one exception to "the Actions token starts no workflow"); watch.yml already starts release.yml that way, so the repository's default workflow permission (read) needs no change: `permissions: actions: write` in the file is enough. `tick` runs one Linux job that starts watch.yml every 15 minutes on a fixed clock (start plus k times 15 minutes, so the work does not drift it) for 330 minutes, 23 ticks, then dispatches tick.yml on main with `after` set to its own run id and ends; GitHub's job limit is 360 minutes, the loop step has 340 and the job 350. A loop was chosen over a short run that sleeps 14 minutes and dispatches itself: both hold a runner the whole time (GitHub has no delayed dispatch), the loop makes 4 runs a day instead of 96, and formcompiler is public, so standard runners cost nothing. It holds one of the organisation's concurrent job slots; that is the price. Runner time for an idle wait is allowed use: the job does nothing but release this repository's software. A tick changed on main takes effect at the next hand-over, within 5.5 hours.

The backup and who keeps the clock. tick.yml's own `*/15 * * * *` schedule restarts the clock when the chain breaks (a lost runner, a cancelled run, a failed hand-over). There is deliberately no `concurrency:` group: with `cancel-in-progress: false` every scheduled run would wait as pending behind the 5.5-hour loop and replace the successor waiting there. Instead the first step lists the workflow's runs (one call, newest 50) and decides with `owns`: runs not completed are active; a run named `tick after N` (the `run-name` carries the input) is a successor of N; the run this one follows, and any run an active successor follows, are finishing and do not count. A successor keeps the clock unless an older successor is active; any other run keeps it only when no successor and no older run is active. So a scheduled run yields to a running tick, the older of two scheduled runs wins, and a scheduled run that starts while a tick hands over yields to the predecessor or the successor, whichever it sees. Each later tick asks again and stops without a successor (`yielded`) if another run owns the clock; when the runs cannot be listed, the run keeps the clock and says so. The successor is started by a separate step that runs unless the job was cancelled or yielded, so a loop that crashed or timed out still hands over; cancelling a tick stops the chain until the schedule's next run. The job runs only on main (`github.ref`), so a tick dispatched from a branch cannot start a second clock.

The feed. Every tick reads `<FORMCOMPILER_PUBLIC_BASE>/catalog/feed-state.json` (public, `planned_at`: when formpipe planned the catalogue the store serves) and the 30 newest releases of every enabled app repository with `FORMCOMPILER_APP_TOKEN`; a published `vX.Y.Z` release newer than `planned_at` is unfed, exactly formpipe's own plan rule. Prereleases count too: formcompiler's publish step already tells formpipe about them, and a second dispatch costs nothing when that one failed. When the newest unfed release was published within the last 17 minutes (one tick plus 2 minutes' slack) the tick sends `formcompiler-published` with that release's `app`, `tag` and `repository`, the payload release.yml's publish step sends; formpipe's plan then feeds every unfed release, not only the one named. Otherwise an unfed release older than 60 minutes is asked for again at the hour's first tick (minute under 15). This keeps the tick stateless and stops it from dispatching a feed every 15 minutes while one is still running (a feed run can take up to an hour and only then moves `planned_at`), or while a release keeps failing verification; formpipe's minute-47 schedule still runs as well. `FORMPIPE_DISPATCH_TOKEN` unset, `FORMCOMPILER_PUBLIC_BASE` unset or no feed state yet: the feed check is skipped with a line in the summary.

Failure handling. Every GitHub or store call is retried twice (after 10 and 30 seconds) on a network error or 408, 429 and 5xx, and not retried on any other answer; what still fails becomes a `::warning::` and a summary line, and the tick goes on. Only the hand-over fails its step, with `::error::`, since then the schedule must restart the clock. Each tick writes one summary line: the time, whether the watch started, and what the feed check found.

A live read on 2026-11-10 (no dispatch) found formcut v2.15.2, published 10:36:45Z, newer than the store's `planned_at` 04:04:34Z: the case this closes.

### apps/formcut.json · prepare_cv.py keys the build cache
- refers-to: apps/formcut.json :: toolchain.build_cache.key_files · tests/test_tick.py :: test_formcut_keys_its_build_cache_on_the_opencv_build_too
- kind: decision
- logged: v0.12.3 · 2026-11-10

v0.12.2 put the build cache's hash into FormCut's pip wheel key so a PyAV built against an older FFmpeg is never restored, but OpenCV's wheel is built by `backend/prepare_cv.py`, whose flags were in no key: a change there would restore the old wheel. `backend/prepare_cv.py` is now a key file. Consequence: the build cache key moves with it, so the first FormCut build after this (and after any change to prepare_cv.py) builds FFmpeg again on every platform; the file is on formcut's main today, and a missing key file stops the build.

### apps/formrec.json · FormRec is registered after FormCut's build shape
- refers-to: apps/formrec.json
- kind: decision
- logged: v0.13.0 · 2026-11-10

FormRec (nodemode-dev/formREC), the Form family's recorder, is a Tauri 2 app whose sidecar is its Node 22 server, and its `src-tauri` and `setup/build_release` follow FormCut's, so the entry mirrors apps/formcut.json: commands mode, `setup/build_release --target $FORMCOMPILER_TRIPLE` on every desktop runner (bash, Git Bash on Windows), `release-dist/*.zip` and the Windows NSIS `release-dist/*-setup.exe` as artifacts, Apple signing on macOS and certificate signing on Windows, check `ci.yml`, catalogue id `formrec` in state prelaunch, no updater (FormPortal updates it), no extras and no assets script.

The first draft (56a41cd) was written before FormRec's desktop build existed: version from `package.json`, Python 3.12 on the runners because FormCut's packaging step is Python, `agents.skills` empty, and notes for the owner listing every field to confirm before the first compile branch. Once FormRec 0.3.0's build was on its main, 542b3e1 matched the entry to it. The version is read from `src-tauri/tauri.conf.json`, since FormRec's `setup/stage_desktop` refuses to build unless `package.json`, `tauri.conf.json` and `src-tauri/Cargo.toml` agree. `toolchain.python` is empty because `build_release` needs no Python. `zip` joins `linux_packages` because the Linux zip (which holds the AppImage) is made with it. `agents.skills` is `.claude/skills`, where FormRec ships the formrec-harness and formrec-skillset skills, so every FormRec release carries a skills archive and `agents.py build` fails if the folder has no SKILL.md. The notes for the owner now describe the real outputs (one zip per platform and the NSIS installer), the network the build needs (nodejs.org for Node 22.23.4, checked against `setup/node-runtime.sha256`, and the npm registry), macOS signing and notarization with `allow-jit` for the `formrec-node` sidecar, the script's staple retries and seal check of the unzipped app, Windows signing of both executables and the installer, and that the headless recorder's Chromium is downloaded on first use, not bundled. `macos-x64` stays experimental until a first release shows it builds on the Intel runner. This section was missing when v0.13.0 shipped (the index line above named it) and was written in v0.13.1 from the two commits.

### tick.py · a data error costs one summary line, not the loop
- refers-to: scripts/tick.py :: tick_once · .github/workflows/tick.yml :: Start the next tick
- kind: fix
- logged: v0.13.1 · 2026-11-10

`tick_once` caught only `Unreachable`, and `attempt` turns only GitHub, network, OS and `ValueError` failures into one. An error in the data repeated on every pass escaped: a non-string `planned_at` in the store's `catalog/feed-state.json` (`unfed` compares it with `>` and raises `TypeError`), a feed state whose top level is not an object (`AttributeError` from `.get`), or an `apps/*.json` that is not an object. The loop step then failed on its first pass without writing `yielded`, "Start the next tick" dispatched the successor at once, and the successor failed the same way: a tick run and a watch dispatch about every minute until someone cancelled a run, which the 15-minute schedule cannot stop. Both blocks of `tick_once` now catch any exception and report it the way they report `Unreachable` (a `::warning::` and `watch: not started (...)` or `feed: not checked (...)`), so the loop keeps its 15-minute clock and the chain hands over every 5.5 hours as designed. A crash outside `tick_once` (the summary write, `still_owner`'s parsing) would still hand over at once; no lower bound on the loop's run time was added. Checked with a scratch script that patched `check_feed` to raise `TypeError` and ran `command_loop` for 30 minutes: three passes, each with a `feed: not checked` line, ending with `yielded=false`; tests/test_tick.py passes.

### apps/formpublisher.json · FormPublisher is registered, disabled
- refers-to: apps/formpublisher.json
- kind: decision
- logged: v0.13.2 · 2026-11-11

FormPublisher (nodemode-dev/formpublisher) is private and has no code yet, but the owner wants it in every catalogue now. It is registered with `enabled: false` and a `disabled_reason`, so watch.py and catalog.py skip it and the feed's planner never queries a repository it may not be able to read. The build fields are the family's Tauri defaults, taken from apps/formdesign.json without its Rust core extra, and the catalogue block is a neutral in-development summary in `prelaunch`. Its notes for the owner list what to check against the real repository before enabling: the version file, the check workflow, the toolchain, the platforms, the artifacts, the agents and the summary, plus the read token's access to the repository. formai.studio lists its store folder on dl. from the start (formai.studio v0.66.6), so its first release is served the moment formpipe feeds it.

### tick.py · a malformed runs listing keeps the clock
- refers-to: scripts/tick.py :: still_owner · tests/test_tick_survival.py
- kind: fix
- logged: v0.13.3 · 2026-11-11

v0.13.1 left `still_owner` catching only `Unreachable`, and `attempt` does not wrap what `tick_runs` and `owns` do with the answer. A runs listing that is not an object (`AttributeError` from `.get`), runs that are not objects, or a successor run without an `id` (`KeyError` in `owns`) escaped `command_loop` on its second pass without writing `yielded`, so the successor started at once: the restart loop v0.13.1 closed for `tick_once`, by another door. It also failed the owner step. `still_owner` now catches any other exception too, prints `::warning::tick runs: <type>: <error>; this tick keeps the clock` and keeps the clock, the same answer it gives when GitHub cannot be reached: the loop keeps its 15-minute passes and writes `yielded=false` at the end, and the owner step writes `owner=true`. Two ticks may then both keep the clock until the listing reads again; each starts one watch per pass, which the watch's own concurrency absorbs, the same as for `Unreachable`.

### tests/test_tick_survival.py · the tick survives bad data
- refers-to: tests/test_tick_survival.py · tests/test_tick.py :: api, arguments, release
- kind: decision
- logged: v0.13.3 · 2026-11-11

QA's checks of v0.13.1, kept as regression tests. Three drive `command_loop` for 30 minutes (three passes) with a feed state that is not a string, a registry that raises `AttributeError` and a watch dispatch that raises `RuntimeError`, and expect a line per pass and `yielded=false`; all three fail on `tick.py` before 65bb2e5. Three more feed `still_owner` a runs listing that is a list, runs that are strings, and a successor run without an `id` (with `after` set, so `owns` indexes it), and one runs the owner step on a list; these fail on v0.13.2. The file reuses `test_tick.py`'s `api` fixture and `arguments` and `release` helpers by import rather than moving them into conftest.py.

### desktop-release.yml · Intel Mac wheels (v0.13.6)

onnxruntime stopped publishing Intel Mac wheels after 1.23.2 and cryptography after 48.0.1, so pip found nothing for FormWav, FormPDF and FormDAM on `macos-15-intel` and their Intel builds failed in two minutes (2026-11-12). Greg chose to build onnxruntime from source rather than pin an older one. The wheels were built on an Apple silicon Mac under Rosetta with an x86_64 Python 3.12 (onnxruntime 1.31.0 with its own build.py, `--osx_arch x86_64`; cryptography 50.0.1 and 50.0.2 against a static x86_64 OpenSSL 3.6.2), tagged `macosx_14_0_x86_64` (pip reads only the major version after macOS 11, and the official arm64 wheels already need 14), and tested with each app's backend suite on x86_64. They live in the formai-dl bucket at deps/macos-x64/ with an index.html for `--find-links`, SHA256SUMS and onnxruntime's licence and notices. The step downloads only the files `deps-macos-x64.json` names, checks each against the SHA256 committed there with `shasum -c`, and sets `PIP_FIND_LINKS` and `UV_FIND_LINKS` to that local folder for macos-x64 only, so no app repository changes. The security review on 2026-11-12 flagged the first version, which pointed pip straight at the bucket: anyone able to write the bucket could have placed a wheel in a signed build, and FormPDF takes cryptography unpinned through pyhanko, so a higher planted version would have won. A new wheel now needs a reviewed formcompiler change. The index holds only packages PyPI has no Intel Mac wheel for, so it never competes with a PyPI wheel. rawpy 0.27.1 has no Intel wheel either and is left to build from its sdist on the Intel runner; that is unproven until FormDAM's next Intel build.

### apps/formsculpt.json, apps/formsurface.json · developer-id while Apple refuses notarization
- refers-to: apps/formsculpt.json :: signing · apps/formsurface.json :: signing
- kind: decision
- logged: v0.14.2 · 2026-11-15

FormSculpt and FormSurface release with FormFabric on 2026-11-19, while the Apple account cannot notarize (the notary's 403 of 2026-11-13, and the Developer ID held up by the move to the organisation). Under `apple` their Mac builds would have gone to the notary as FormCel's, FormTxt's and FormTools' did before v0.14.1. They now use `developer-id`, as those three do: signed with formcompiler's Developer ID certificate when it is set, never sent to the notary, so macOS asks once before the first open. Switch all six back to `apple` once notarization works.

### apps/formfabric.json · FormFabric is registered
- refers-to: apps/formfabric.json
- kind: decision
- logged: v0.14.2 · 2026-11-15

FormFabric (nodemode-dev/formfabric) releases for the first time with FormSculpt and FormSurface. The entry is the one the app repository drafted in `docs/integration/apps-formfabric.json` from the registry contract, with three changes: `enabled` is true and `disabled_reason` is gone; `macos-x64` is listed, which the check requires of every app with a Mac build since v0.13.5 (its Python dependencies all have Intel wheels on PyPI, and the Rust engine builds on the Intel runner, as FormSculpt's does); and `signing.macos` is `developer-id` like the other two. Windows runs `formfabric.bat` under cmd, which has install, install-desktop and desktop build; the entry's notes say to switch to bash as FormSculpt does if that path fails on its first run.

### desktop-release.yml · Notary check: `apple` falls back to the Developer ID signature when the notary refuses the account
- refers-to: desktop-release.yml :: Notary check · Build :: env · Post-build :: env · Notarize the macOS disk images
- kind: decision
- logged: v0.14.3 · 2026-11-16

Eight release runs of 2026-11-16 failed on both Mac platforms for one reason: FormRef 0.39.2 (runs 43904733011 and 43919442794), FormWeb 0.21.2 (43904759556), Format 0.26.3 (43904699875 and 43919401643), form.ext 0.4.1 (43919386158), FormMCP 0.10.4 (43919684734) and FormPortal 0.64.1 (43919701266). Each Mac build compiled, signed every binary with the Developer ID, then stopped in `tauri build` at "Notarizing": the notary answered HTTP 403, a required agreement is missing or has expired, the answer it has given since 2026-11-13. The first answer to that was to move each releasing app to `developer-id` by hand (six entries so far); the owner asked on 2026-11-16 for a fallback instead of a permanent switch, so these six entries stay on `apple` and the workflow decides per run.

The Notary check step runs on a Mac runner under `apple`, after the keychain step and before the build. With the Apple ID, password, team id and build keychain all set, it runs `xcrun notarytool history` for the account. A success means notarization goes on as before. An answer that holds "agreement is missing or has expired" writes `FORMCOMPILER_NOTARY=refused` to the job environment and raises a warning on the run. Any other failure (a wrong password, no network) prints its last lines, raises a warning and changes nothing, so a real fault still stops the build where it did before. Under `refused` the run behaves exactly as `developer-id`: the three `APPLE_ID`, `APPLE_PASSWORD` and `APPLE_TEAM_ID` expressions of the Build and Post-build steps give an empty value, so Tauri signs and does not notarize, and the disk image step leaves at its top, so the disk images stay unsigned and are not notarized. Nothing is remembered between runs: the first run after the account holder accepts the agreement is notarized again with no change here.

Why a check before the build and not a second build after a failure: the app's own command runs the notarization inside `tauri build`, so a retry would repeat the whole build inside the step's 40-minute limit (70 on Intel). Why `history`: it sends no file and leaves nothing in the account. It is an assumption that the notary gives `history` the same 403 it gives a submission; it is unproven until a Mac run. If `history` succeeds while submissions are refused, the build fails at "Notarizing" as it does today, which is no worse. Why the disk image step keeps its `if:` and leaves from inside its script, and why the three expressions still begin with `inputs.macos-signing`: `tests/test_registry.py` pins both, and the fallback must not weaken what that test guards (`developer-id` never reaches the notary).

A fallback run ships a Mac build that is signed but not notarized, so macOS does not open it on a plain double-click the first time. The only sign of it is the warning on the run; the draft release and its notes do not say it. The six entries already on `developer-id` (FormCel, FormTxt, FormTools, FormSculpt, FormSurface, FormFabric) are untouched; once a Mac run has shown the check catches the refusal they can go back to `apple`, which then no longer fails while the notary refuses. FormWeb 0.21.2 also failed on Windows for a reason of its own (its `setup\install.bat` lost its folder after the first step), fixed in FormWeb 0.21.3. Checked: actionlint 1.7.12 with shellcheck 0.11.0 on every workflow; the test suite; both step scripts run in bash against a stand-in `xcrun` for an unset identity, a missing keychain, an accepting notary, the 403 text of the failed runs and a 401.

### flatpak.py · manifest; release.yml · flatpak packages
- refers-to: scripts/flatpak.py :: manifest; .github/workflows/release.yml :: flatpak
- kind: decision
- logged: v0.38.2 · 2026-12-25

No app had a Flatpak in the store. The likely cause is that `flatpak-builder` splits debug information with `eu-strip` from `elfutils`, which the job did not install. The job installs it now and the module sets `no-debuginfo`. No run log was read and `flatpak-builder` was not run, so check the next Linux release for both `.flatpak` files and install one. FormDeck keeps its own `flatpak` extra until then.

### github_api.py · checks_state, gate_passed; readiness.py · named_by_a_run
- refers-to: scripts/github_api.py :: checks_state, gate_passed; scripts/readiness.py :: named_by_a_run, evaluate
- kind: decision
- logged: v0.38.2 · 2026-12-25

The newest check is the run that started last (`run_started_at`), then the attempt. A tag at another commit is also accepted when a finished release run of the app, whose gate job succeeded, names the tag's commit or a branch or tag of the version. The publish job still stops when the tag is elsewhere and no draft is at it.

### feed.py · resolve; yanked.json
- refers-to: scripts/feed.py :: resolve; yanked.json
- kind: decision
- logged: v0.38.2 · 2026-12-25

A yanked version does not refresh the update feed and is left out of the newest stable choice; `versions.py` still counts it. The publishing pipeline must feed the version below after a yank, and copies that already updated stay where they are. Three rows that were due to be listed again were removed: formfabric 0.25.1, formsculpt 1.21.0 and formsurface 0.62.1, dated 2026-11-17, reason "Published before its release date of 2026-11-19; the build is sound and is listed again on that date."

### desktop-release.yml · updater key; stage.py · main; tick.py · watch_waiting
- refers-to: .github/workflows/desktop-release.yml :: Build env, Sign the Windows files, Stage; scripts/stage.py :: main; scripts/tick.py :: watch_waiting, tick_once
- kind: decision
- logged: v0.38.2 · 2026-12-25

Only a build with `updater-tauri` gets the updater key. An app that turns `createUpdaterArtifacts` on without it now fails for lack of a key; FormBench's config could not be read to confirm it does not. A platform of an updater app with no signed update file is a warning. A tick starts no watch while one is waiting to run; the hourly schedule can still cancel a waiting hand-started one.

### desktop-release.yml · Notarize the macOS disk images also staples zipped apps
- refers-to: .github/workflows/desktop-release.yml :: Notarize the macOS disk images
- kind: decision
- logged: v0.38.2 · 2026-12-25

Under `apple`, every `.zip` the artifact globs match that holds an `.app` is unpacked, must be Developer ID signed, is stapled when it is not, zipped again and checked with `codesign`, `stapler` and `spctl`. It stops rather than rewrite a zip whose `.sig` or `.sha256` was already taken. It covers FormCut, FormREC and FormVis's portable Mac zip. Not run on a Mac: confirm the `spctl` line on the next FormCut or FormREC release.

### apps/formchem.json, apps/formshot.json · the signed updater
- refers-to: apps/formchem.json, apps/formshot.json :: updater.tauri
- kind: decision
- logged: v0.38.2 · 2026-12-25

Both apps had the updater plugin, the store's feed address and an empty public key, and were built without a key. `updater.tauri` is true now, so they need `TAURI_SIGNING_PRIVATE_KEY`, its password and the `TAURI_UPDATER_PUBKEY` variable like the other updater apps. Without the key a release still goes out, with no update files and a warning. Copies installed earlier need one update by hand or through FormPortal.

### readiness.py · earlier_result; path_filter.py
- refers-to: scripts/readiness.py :: earlier_result, evaluate; scripts/path_filter.py; scripts/github_api.py :: commit_changes
- kind: decision
- logged: v0.38.2 · 2026-12-25

A check missing on a commit is looked up on earlier commits, first parent, at most 30, while each commit passed over changed only files the workflow's push path filter ignores. A filter it cannot read, a list of 300 files or more, or an API error leaves the check missing.

### release_assets.py · settle_own_flatpak, warn_missing_kinds
- refers-to: scripts/release_assets.py; .github/workflows/release.yml :: Checksums and updater feed
- kind: decision
- logged: v0.38.2 · 2026-12-25

An app's own `.flatpak` with no chip in its name (FormDeck's) is deleted when the family's x64 bundle is there and renamed to it when it is not. A package kind the last stable release in `releases.json` had and this one lacks is a warning, once, on the first release without it.

### flatpak.py · needs_tray, add_tray_libraries
- refers-to: scripts/flatpak.py :: needs_tray, add_tray_libraries; .github/workflows/release.yml :: Flatpak's own tools
- kind: decision
- logged: v0.38.2 · 2026-12-25

The GNOME runtime has no appindicator library and Tauri's tray stops without it. When the deb depends on one, five libraries are copied from the runner's Ubuntu packages to `/app/lib`. `flatpak-builder` was not run: see on a real release that a tray app installs, starts and shows its icon.

### registry.py · linux_packages
- refers-to: scripts/registry.py :: linux_packages
- kind: decision
- logged: v0.38.2 · 2026-12-25

A list naming no webkit2gtk package is added to the default list. An entry with `windows_start_check` `off` keeps its own list, because FormSlot is a command line program and needs no WebKitGTK.

### adaptor.yml · propose concurrency
- refers-to: .github/workflows/adaptor.yml :: jobs.propose, Keep the plan
- kind: decision
- logged: v0.38.2 · 2026-12-25

The concurrency group is per target on the propose job, so a proposal waiting for approval holds up no plan and no other target. A plan is kept 30 days, the longest an approval can wait. `propose.py apply` pushes nothing when the target's `main` moved since the plan.

### apps/formencoder.json · the Android extra's wheel tag
- refers-to: apps/formencoder.json :: extras android run
- kind: decision
- logged: v0.38.2 · 2026-12-25

FormEncoder's wheels were tagged `android_34`, which its own `pip install` refuses. The extra runs with `ANDROID_API_LEVEL=24`, which maturin takes for the tag. Gradle was not run here, so read the `extra android` job of the next release and look for the APK.

### Open after v0.38.2
- logged: v0.38.2 · 2026-12-25

FormPortal's `core/src/releases.rs` is said to name the old catalogue address. The publishing pipeline must feed the version below after a yank. FormBench's Tauri config could not be read. FormDeck's own Flatpak extra can go once a release shows both family Flatpaks. The Flatpak, the zipped Mac app step and FormEncoder's APK wait for a real release.
