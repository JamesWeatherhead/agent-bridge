#!/usr/bin/env python3
# agent-bridge portable v1
"""Standard-library CLI adapters for Linux, WSL and Windows. No Desktop automation."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time

NAME = Path(__file__).stem
CODEX = NAME == "astra-bridge"
CLIENT = "codex" if CODEX else "claude"
UUID = re.compile(r"[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}", re.I)
MARKER = b"# agent-bridge portable v1"


def owned(dst):
    if not dst.is_file():
        return False
    with dst.open("rb") as f:
        return MARKER in f.read(100)


def install(directory, windows):
    files = {}
    for name in ("astra-bridge", "claude-bridge"):
        files[name + (".py" if windows else "")] = Path(__file__).read_bytes()
        if windows:
            exe = sys.executable.replace("'", "''")
            files[name + ".ps1"] = b"\xef\xbb\xbf" + MARKER + (
                f"\n& '{exe}' (Join-Path $PSScriptRoot '{name}.py') @args\nexit $LASTEXITCODE\n"
            ).encode()
    directory.mkdir(parents=True, exist_ok=True)
    for name in files:
        dst = directory / name
        if dst.is_symlink() or (dst.exists() and not owned(dst)):
            raise ValueError(f"Refusing to replace {dst}")
    with tempfile.TemporaryDirectory(dir=directory) as tmp:
        for name, content in files.items():
            stage = Path(tmp) / name
            stage.write_bytes(content)
            stage.chmod(0o755)
            stage.replace(directory / name)
    print(f"Installed portable bridges in {directory}")


def command(name):
    if os.name != "nt":
        exe = shutil.which(name)
        # WSL can inherit a Windows npm directory containing shell wrappers.
        if exe and os.environ.get("WSL_DISTRO_NAME") and Path(exe + ".cmd").is_file():
            raise ValueError(f"Put Linux {name} ahead of Windows npm in WSL PATH")
        return [exe] if exe else []
    return windows_command(name)


def windows_command(name):
    # Never pass prompts through cmd.exe or a .cmd shim. Support npm's Node entry point.
    for folder in os.get_exec_path():
        root = Path(folder.strip('"'))
        if not root.is_absolute():
            continue
        exe = root / (name + ".exe")
        if exe.is_file():
            return [str(exe)]
        if name == "codex":
            js = root / "node_modules/@openai/codex/bin/codex.js"
            if js.is_file() and (root / "codex.cmd").is_file():
                node = windows_command("node")
                if node:
                    return node + [str(js)]
    return []


def run(cmd, args, data="", timeout=15):
    return subprocess.run(cmd + args, input=data.encode(), capture_output=True, timeout=timeout)


def status():
    cmd = command(CLIENT)
    info = dict(client=CLIENT, installed=bool(cmd), desktop=False, send=False,
                authenticated=False, queue=False)
    if cmd:
        help_text = run(cmd, ["exec", "--help"] if CODEX else ["--help"])
        flags = (b"--sandbox", b"read-only", b"--skip-git-repo-check") if CODEX else (
            b"--print", b"--tools ", b"--strict-mcp-config")
        info["send"] = help_text.returncode == 0 and all(f in help_text.stdout for f in flags)
        if CODEX:
            q = run(cmd, ["queue", "--help"])
            info["queue"] = q.returncode == 0 and all(f in q.stdout for f in (b"--thread", b"--message"))
        info["authenticated"] = run(cmd, ["login" if CODEX else "auth", "status"]).returncode == 0
    return info


def ask(prompt, thread=None):
    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("Provide a nonempty prompt")
    info = status()
    if not info["queue" if thread else "send"] or not info["authenticated"]:
        raise ValueError(f"Check {CLIENT} installation, flags and login with status --json")
    if thread:
        if not UUID.fullmatch(thread):
            raise ValueError("Use an explicit Codex thread UUID")
        args = ["queue", "--thread", thread, "--message", prompt]
    elif CODEX:
        args = ["exec", "--sandbox", "read-only", "--skip-git-repo-check", "-"]
    else:
        args = ["-p", "--tools", "", "--strict-mcp-config"]
    result = run(command(CLIENT), args, "" if thread else prompt, 300)
    if result.returncode:
        raise ValueError(f"{CLIENT} exited {result.returncode}. Check the CLI directly.")
    return "Queued (no reply requested)" if thread else result.stdout.decode("utf-8").strip()


def home():
    return Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")


def discover(n):
    index = home() / "session_index.jsonl"
    ids = {}
    if index.is_file():
        with index.open(encoding="utf-8", errors="replace") as lines:
            for line in lines:
                try:
                    item = json.loads(line)
                except ValueError:
                    continue
                key = item.get("id") if isinstance(item, dict) else None
                if isinstance(key, str) and UUID.fullmatch(key):
                    ids.pop(key, None)
                    ids[key] = None
    return dict(source="session_index.jsonl", index_present=index.is_file(),
                chats=[{"thread_id": i} for i in list(reversed(ids))[:n]])


def watch(thread, timeout):
    if not UUID.fullmatch(thread) or not 0 < timeout <= 3600:
        raise ValueError("Specify a thread UUID and 0 < timeout <= 3600 seconds")
    path = next((home() / "sessions").rglob(f"rollout-*-{thread}.jsonl"), None)
    if not path:
        raise ValueError("No local rollout for this UUID. File watching unavailable.")
    start = path.stat().st_mtime_ns
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        time.sleep(min(0.2, max(0, end - time.monotonic())))
        if path.stat().st_mtime_ns != start:
            return {"changed": True}
    return {"changed": False}


ERRORS = (OSError, ValueError, subprocess.TimeoutExpired)


def mcp():
    """Line-delimited MCP. Only fresh prompts, never queue into an existing thread."""
    tools = [
        dict(name="status", description=f"Check {CLIENT} CLI and login",
             inputSchema=dict(type="object", properties={}, additionalProperties=False)),
        dict(name="send", description=f"Send a new independent prompt to {CLIENT}",
             inputSchema=dict(type="object", properties=dict(prompt=dict(type="string")),
                              required=["prompt"], additionalProperties=False)),
    ]
    for line in sys.stdin.buffer:
        response = {"jsonrpc": "2.0", "id": None}
        try:
            msg = json.loads(line)
            if not isinstance(msg, dict) or msg.get("jsonrpc") != "2.0":
                raise ValueError("Invalid request")
            if "id" not in msg:
                continue
            response["id"] = msg["id"]
            method = msg.get("method")
            if method == "initialize":
                response["result"] = dict(protocolVersion="2025-06-18", capabilities={"tools": {}},
                                          serverInfo=dict(name=NAME, version="1.0"))
            elif method == "ping":
                response["result"] = {}
            elif method == "tools/list":
                response["result"] = dict(tools=tools)
            elif method == "tools/call":
                params = msg.get("params")
                if not isinstance(params, dict) or params.get("name") not in ("status", "send"):
                    raise ValueError("Unknown tool")
                args = params.get("arguments", {})
                send = params["name"] == "send"
                if not isinstance(args, dict) or set(args) != ({"prompt"} if send else set()):
                    raise ValueError("Invalid tool arguments")
                try:
                    value = ask(args["prompt"]) if send else json.dumps(status())
                    failed = False
                except ERRORS as exc:
                    value, failed = str(exc), True
                response["result"] = dict(content=[dict(type="text", text=value)], isError=failed)
            else:
                response["error"] = dict(code=-32601, message="Method not found")
        except json.JSONDecodeError:
            response["error"] = dict(code=-32700, message="Parse error")
        except ValueError as exc:
            response["error"] = dict(code=-32602, message=str(exc))
        print(json.dumps(response), flush=True)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="op", required=True)
    if NAME == "agent-bridge":
        sub.add_parser("install")
        parser.parse_args()
        if sys.platform not in ("linux", "win32") or sys.version_info < (3, 9):
            parser.error("Use Python 3.9+ on Linux/Windows or install.sh on macOS")
        return install(Path.home() / ".local/bin", os.name == "nt")
    sub.add_parser("status").add_argument("--json", action="store_true", help="JSON (default)")
    sub.add_parser("mcp", help="Serve status and send over stdio")
    sub.add_parser("send", help="Fresh CLI query").add_argument("prompt")
    if CODEX:
        queue = sub.add_parser("queue", help="Enqueue only, using thread permissions")
        queue.add_argument("--thread", required=True)
        queue.add_argument("prompt")
        chats = sub.add_parser("chats")
        chats.add_argument("discover", choices=["discover"])
        chats.add_argument("-n", type=int, default=5)
        chats.add_argument("--json", action="store_true")
        watcher = sub.add_parser("watch", help="Observe rollout modification, not reply completion")
        watcher.add_argument("--thread", required=True)
        watcher.add_argument("--timeout", type=float, default=30)
    args = parser.parse_args()
    if args.op == "mcp":
        return mcp()
    if args.op in ("send", "queue"):
        print(ask(args.prompt, getattr(args, "thread", None)))
    elif args.op == "status":
        try:
            info = status()
        except ERRORS as exc:
            print(json.dumps(dict(client=CLIENT, error=str(exc))))
            return 1
        print(json.dumps(info))
        return 0 if info["send"] and info["authenticated"] else 1
    elif args.op == "chats":
        if args.n < 1:
            parser.error("-n must be positive")
        print(json.dumps(discover(args.n)))
    else:
        result = watch(args.thread, args.timeout)
        print(json.dumps(result))
        return 0 if result["changed"] else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except ERRORS as error:
        sys.exit(str(error))
