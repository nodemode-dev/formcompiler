import argparse
import glob
import json
import os
import queue
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from agents import own_launch
from registry import load

PROTOCOL = "2025-11-25"
START_LIMIT = 10.0
WAIT = 90.0
PAGES = 50
DEEPEST = 6
NOT_PACKED = {"deps", "build", "incremental", ".fingerprint", "examples", "bundle"}
STDERR_LINES = 12


class Refused(Exception):
    pass


def packages(system, work):
    built = [Path(p) for p in glob.glob("src-tauri/target*") + ["target"] if Path(p).is_dir()]
    roots = []
    if system == "macos":
        for folder in built:
            roots += sorted(folder.glob("**/bundle/macos/*.app"))
    elif system == "linux":
        for index, deb in enumerate(sorted({d for folder in built for d in folder.glob("**/bundle/deb/*.deb")})):
            out = Path(work) / f"deb{index}"
            subprocess.run(["dpkg-deb", "-x", str(deb), str(out)], check=True)
            roots.append(out)
    else:
        for folder in built:
            roots += sorted(p for p in folder.glob("**/release") if (p / "bundle").is_dir())
    return roots


def rank_of(path, name):
    parent = path.parent.as_posix()
    if path.name == name and parent.endswith("Contents/MacOS"):
        return 0
    if path.name == name and parent.endswith("usr/bin"):
        return 1
    if path.name.lower() == f"{name}.exe".lower():
        return 2
    if path.name == name:
        return 3
    return None


def find_program(roots, name):
    found = []
    for order, root in enumerate(roots):
        for current, dirs, files in os.walk(root):
            depth = len(Path(current).relative_to(root).parts)
            dirs[:] = [] if depth > DEEPEST else [d for d in dirs if d not in NOT_PACKED]
            for file in files:
                rank = rank_of(Path(current) / file, name)
                if rank is not None:
                    found.append((order, rank, depth, str(Path(current) / file)))
    return Path(min(found)[3]) if found else None


class Session:
    def __init__(self, command, env):
        self.started = time.monotonic()
        self.child = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env, text=True, encoding="utf-8", errors="replace")
        self.lines, self.said, self.stray = queue.Queue(), [], []
        threading.Thread(target=self._out, daemon=True).start()
        threading.Thread(target=self._err, daemon=True).start()

    def _out(self):
        for line in self.child.stdout:
            self.lines.put(line)
        self.lines.put(None)

    def _err(self):
        for line in self.child.stderr:
            self.said.append(line.rstrip())
            del self.said[:-STDERR_LINES]

    def send(self, message):
        try:
            self.child.stdin.write(json.dumps(message) + "\n")
            self.child.stdin.flush()
        except OSError:
            raise Refused(f"the program closed its input before {message['method']}")

    def answer(self, number, method):
        limit = time.monotonic() + WAIT
        while True:
            try:
                line = self.lines.get(timeout=max(0.1, limit - time.monotonic()))
            except queue.Empty:
                raise Refused(f"no answer to {method} in {WAIT:g} seconds")
            if line is None:
                raise Refused(f"the program exited while answering {method} (code {self.child.poll()})")
            if not line.strip():
                continue
            try:
                message = json.loads(line)
            except ValueError:
                self.stray.append(line.strip()[:160])
                continue
            if message.get("id") != number:
                continue
            if "error" in message:
                raise Refused(f"{method} was refused: {json.dumps(message['error'])[:300]}")
            return message.get("result") or {}

    def ask(self, number, method, params=None):
        self.send({"jsonrpc": "2.0", "id": number, "method": method, "params": params or {}})
        return self.answer(number, method)

    def close(self):
        try:
            self.child.stdin.close()
            self.child.wait(timeout=8)
        except (OSError, subprocess.TimeoutExpired):
            self.child.kill()


def probe(command, env):
    session = Session(command, env)
    try:
        hello = session.ask(1, "initialize", {"protocolVersion": PROTOCOL, "capabilities": {}, "clientInfo": {"name": "formcompiler", "version": "1"}})
        first = time.monotonic() - session.started
        session.send({"jsonrpc": "2.0", "method": "notifications/initialized"})
        tools, cursor = [], None
        for page in range(PAGES):
            result = session.ask(2 + page, "tools/list", {"cursor": cursor} if cursor else {})
            tools += [t.get("name") for t in result.get("tools") or []]
            cursor = result.get("nextCursor")
            if not cursor:
                break
        return {"ok": True, "server": hello.get("serverInfo") or {}, "first_answer": round(first, 1), "tools": tools, "stray": session.stray}
    except Refused as refused:
        return {"ok": False, "why": str(refused), "said": session.said[-STDERR_LINES:], "stray": session.stray}
    finally:
        session.close()


def alone(work):
    env = {k: v for k, v in os.environ.items() if k not in ("DISPLAY", "WAYLAND_DISPLAY")}
    home = Path(work) / "home"
    for name in ("HOME", "USERPROFILE"):
        env[name] = str(home)
    for name, folder in (("APPDATA", "AppData/Roaming"), ("LOCALAPPDATA", "AppData/Local"), ("XDG_DATA_HOME", ".local/share"), ("XDG_CONFIG_HOME", ".config"), ("XDG_CACHE_HOME", ".cache")):
        env[name] = str(home / folder)
        Path(env[name]).mkdir(parents=True, exist_ok=True)
    return env


def expected_tools(app_dir):
    try:
        mcp = json.loads((Path(app_dir) / "agents" / "manifest.json").read_text(encoding="utf-8")).get("mcp") or {}
    except (OSError, ValueError):
        return None
    return len(mcp["tools"]) if isinstance(mcp.get("tools"), list) else None


def problems_of(report, expected):
    if not report["ok"]:
        return [report["why"]]
    problems = []
    if not report["tools"]:
        problems.append("it lists no tools")
    if expected is not None and len(report["tools"]) != expected:
        problems.append(f"it lists {len(report['tools'])} tools and agents/manifest.json names {expected}")
    if report["stray"]:
        problems.append(f"it printed text that is not the protocol on stdout: {report['stray'][0]!r}")
    if report["first_answer"] > START_LIMIT:
        problems.append(f"its first answer took {report['first_answer']} s, more than {START_LIMIT:g}")
    return problems


def mode_of(args):
    if args.mode != "auto":
        return args.mode
    return "gate" if args.app and (load(args.app).get("agents") or {}).get("mcp_contract") else "report"


def check(args):
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as work:
        env = alone(work)
        if args.command:
            command = args.command
        else:
            agents = load(args.app).get("agents") or {}
            if not agents.get("mcp"):
                print(f"{args.app} says it has no MCP server: nothing to check")
                return 0
            launch = agents.get("mcp_launch") or own_launch(Path(args.app_dir))
            if not launch:
                return say(args, [f"{args.app} says it has an MCP server and names no program to start it"], None)
            name = launch.get("binary") or Path(launch["command"]).name
            program = find_program(packages(args.os, work), name)
            if not program:
                return say(args, [f"the program {name} is not in the package this build made"], None)
            command = [str(program), *launch.get("args", [])]
        report = probe(command, env)
        return say(args, problems_of(report, expected_tools(args.app_dir)), report)


def say(args, problems, report):
    label = args.app or "the program"
    if report and report["ok"]:
        print(f"{label}: {report['server'].get('name', '?')} {report['server'].get('version', '?')} answered in {report['first_answer']} s and lists {len(report['tools'])} tools")
    if not problems:
        print(f"{label}: the MCP server is good")
        return 0
    kind = "error" if args.mode == "gate" else "warning"
    print(f"::{kind} title=MCP server::{label}: {'; '.join(problems)}")
    for line in (report or {}).get("said", []):
        print(f"  stderr: {line}")
    return 1 if args.mode == "gate" else 0


def main():
    parser = argparse.ArgumentParser(description="Start an app's MCP program from its package and list its tools")
    parser.add_argument("--app", default="")
    parser.add_argument("--app-dir", default=".")
    parser.add_argument("--os", choices=("macos", "linux", "windows"), default="linux")
    parser.add_argument("--mode", choices=("auto", "report", "gate"), default="auto")
    parser.add_argument("--command", nargs=argparse.REMAINDER, help="check this command line instead of a package")
    args = parser.parse_args()
    if not args.app and not args.command:
        parser.error("give --app or --command")
    args.mode = mode_of(args)
    try:
        sys.exit(check(args))
    except (OSError, subprocess.SubprocessError, ValueError) as error:
        sys.exit(say(args, [f"the check itself could not run: {error}"], None))


if __name__ == "__main__":
    main()
