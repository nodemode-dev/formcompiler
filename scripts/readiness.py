import contextlib
import io
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import github_api as gh
import versions
from path_filter import ignores_all, push_filter
from plan import SEMVER, parse_version

READY, SKIP, WAIT, REFUSE = "ready", "skip", "wait", "refuse"
BRANCH, TAG = "branch", "tag"


def version_at(entry, sha):
    path = entry["version"]["file"]
    text = gh.file_at(entry["repository"], path, sha)
    sink = io.StringIO()
    try:
        with contextlib.redirect_stdout(sink):
            value = parse_version(text, path, entry["version"].get("pattern", ""))
    except SystemExit:
        raise gh.ApiError(0, sink.getvalue().strip().removeprefix("::error::")) from None
    return str(value).strip().removeprefix("v")


def ref_version(ref):
    for pattern, kind in ((gh.COMPILE_BRANCH, BRANCH), (gh.VERSION_TAG, TAG)):
        found = pattern.match(ref)
        if found:
            return found.group(1), kind
    return "", ""


def named_by_a_run(app, version, existing):
    repo = os.environ.get("GITHUB_REPOSITORY", "nodemode-dev/formcompiler")
    refs = {existing, f"compile_v{version}", f"v{version}"}
    try:
        for run in gh.release_runs(repo):
            words = run.get("display_title", "").split()
            if len(words) < 3 or words[0] != app or words[-2] != "at" or words[-1] not in refs:
                continue
            if words[-1] == existing and words[1:-2] not in ([], [version]):
                continue
            if run.get("status") == "completed" and gh.gate_passed(repo, run):
                return True
    except (gh.ApiError, OSError, ValueError):
        return False
    return False


def earlier_result(repo, sha, workflow, limit=30):
    at = sha
    try:
        for _ in range(limit):
            rule = push_filter(gh.file_at(repo, f".github/workflows/{workflow}", at))
            if not rule:
                break
            names, parent = gh.commit_changes(repo, at)
            if not ignores_all(rule, names):
                break
            at = parent
            state = gh.checks_state(repo, at, [workflow])[workflow]
            if state != "missing":
                return state, at
    except (gh.ApiError, OSError, ValueError, KeyError):
        pass
    return "missing", sha


def evaluate(entry, ref, sha, all_releases, active_titles, check_runs=True, built=frozenset()):
    version, kind = ref_version(ref)
    if not version:
        return SKIP, f"`{ref}` is not a release ref (a compile_vX.Y.Z branch or a vX.Y.Z tag, with an optional -beta.N)", ""
    breach = versions.rule_breach(version)
    if breach:
        return REFUSE, breach, version
    app = entry["app"]
    tag = versions.tag_of(version)
    release = gh.release_by_tag(all_releases, tag)
    if release and not release.get("draft"):
        return SKIP, f"{app} {tag} is already published; bump the version to release again", version
    newer = versions.newer_draft(app, version, all_releases)
    if newer:
        return SKIP, f"superseded: the draft {versions.tag_of(newer)} of {app} is newer", version
    if release and gh.source_of(release)[1] == sha:
        return SKIP, f"{app} {tag} is already drafted from {sha[:9]}", version
    above, why = versions.above_published(app, version, all_releases)
    if not above:
        return REFUSE, why, version
    if gh.run_title(app, version, sha) in active_titles:
        return SKIP, f"a release run for {app} {tag} at {sha[:9]} is already running", version
    try:
        on_main = gh.on_main(entry["repository"], sha)
    except gh.ApiError as error:
        return REFUSE, f"could not compare {sha[:9]} with {gh.MAIN}: {error}", version
    if not on_main:
        what = "tag" if kind == TAG else "branch"
        return REFUSE, f"the {what} `{ref}` points at {sha[:9]}, which is not on {gh.MAIN}; release a commit already on {gh.MAIN}", version
    try:
        existing = gh.tag_target(entry["repository"], tag)
    except gh.ApiError as error:
        return REFUSE, f"could not read the tag {tag} in {entry['repository']}: {error}", version
    if existing and existing != sha and gh.run_title(app, version, existing) not in built and not named_by_a_run(app, version, existing):
        return REFUSE, f"the tag {tag} already exists in {entry['repository']} at {existing[:9]}, not at {sha[:9]}, and formcompiler did not make it; a release at this tag would be made at that commit, so move or delete the tag, or bump the version", version
    try:
        actual = version_at(entry, sha)
    except gh.ApiError as error:
        return REFUSE, f"could not read the version at {sha[:9]}: {error}", version
    if not SEMVER.match(actual) or actual != version:
        return REFUSE, f"`{ref}` points at {sha[:9]}, where {entry['version']['file']} says {actual}", version
    if not check_runs:
        return READY, "checks not required for this run", version
    states = gh.checks_state(entry["repository"], sha, entry["checks"])
    carried = []
    for name, state in states.items():
        if state == "missing":
            states[name], at = earlier_result(entry["repository"], sha, name)
            if at != sha:
                carried.append(f"{name} ran at {at[:9]}; later commits changed only files it ignores")
    failed = [f"{name} {state}" for name, state in states.items() if state not in ("success", "pending", "missing")]
    note = "".join(f" ({line})" for line in carried)
    if failed:
        return REFUSE, f"checks did not pass at {sha[:9]}: {', '.join(failed)}{note}", version
    waiting = [f"{name} {state}" for name, state in states.items() if state in ("pending", "missing")]
    if waiting:
        return WAIT, f"checks not finished at {sha[:9]}: {', '.join(waiting)}{note}", version
    return READY, f"checks passed at {sha[:9]} ({', '.join(states)}){note}", version
