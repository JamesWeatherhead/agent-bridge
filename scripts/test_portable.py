"""Run with python3 scripts/test_portable.py on Linux or macOS. No network or accounts."""
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

bridge = runpy.run_path(str(Path(__file__).with_name("agent-bridge.py")))
ID = "12345678-abcd-1234-abcd-123456789abc"
FAKE = '''#!/usr/bin/env python3
import sys
a = sys.argv[1:]
if a == ["exec", "--help"]: print("--sandbox read-only --skip-git-repo-check")
elif a == ["queue", "--help"]: print("--thread --message")
elif a == ["--help"]: print("--print --tools <list> --strict-mcp-config")
elif a in (["login", "status"], ["auth", "status"]): pass
elif a[0] == "queue": assert a[1] == "--thread" and a[3:] == ["--message", "hello"]
else:
    assert a in (["exec", "--sandbox", "read-only", "--skip-git-repo-check", "-"],
                 ["-p", "--tools", "", "--strict-mcp-config"])
    sys.stdout.buffer.write(sys.stdin.buffer.read())
'''


class Portable(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.bin = self.root / "local bin"
        bridge["install"](self.bin, False)
        self.env = dict(os.environ, PATH=os.pathsep.join((str(self.bin), str(Path(sys.executable).parent))),
                        CODEX_HOME=str(self.root))

    def fake(self, client):
        path = self.bin / client
        path.write_text(FAKE)
        path.chmod(0o755)

    def call(self, name, *args, data="", code=0):
        result = subprocess.run([sys.executable, str(self.bin / (name + "-bridge")), *args],
                                input=data, text=True, capture_output=True, env=self.env, timeout=12)
        self.assertEqual(result.returncode, code, result.stderr)
        return result.stdout.strip()

    def test_probes_and_send(self):
        prompt = 'a & "b" | $HOME %PATH% → 世界'
        for name, client in (("astra", "codex"), ("claude", "claude")):
            self.fake(client)
            self.assertIn("mcp", self.call(name, "--help"))
            info = json.loads(self.call(name, "status", "--json"))
            self.assertTrue(info["authenticated"] and info["send"])
            self.assertEqual(info["queue"], name == "astra")
            self.assertEqual(self.call(name, "send", prompt), prompt)
        self.assertIn("Queued", self.call("astra", "queue", "--thread", ID, "hello"))

    def test_missing_and_generic_help(self):
        self.env["PATH"] = str(self.bin)
        self.assertFalse(json.loads(self.call("astra", "status", code=1))["installed"])
        path = self.bin / "codex"
        path.write_text("#!/bin/sh\necho Usage: codex\n")
        path.chmod(0o755)
        info = json.loads(self.call("astra", "status", code=1))
        self.assertFalse(info["queue"] or info["send"])

    def test_wsl_path(self):
        self.fake("codex")
        (self.bin / "codex.cmd").touch()
        self.env["WSL_DISTRO_NAME"] = "Debian"
        self.assertIn("WSL PATH", json.loads(self.call("astra", "status", code=1))["error"])

    def test_metadata(self):
        index = self.root / "session_index.jsonl"
        index.write_text("junk\n" + (json.dumps(dict(id=ID, thread_name="secret")) + "\n") * 2)
        result = self.call("astra", "chats", "discover", "--json")
        self.assertNotIn("secret", result)
        self.assertEqual(json.loads(result)["chats"], [{"thread_id": ID}])
        path = self.root / "sessions/2026/12/14" / f"rollout-test-{ID}.jsonl"
        path.parent.mkdir(parents=True)
        path.touch()
        with patch.dict(os.environ, self.env), patch("time.sleep", lambda _: path.write_text("change")):
            os.utime(path, (1, 1))
            self.assertTrue(bridge["watch"](ID, 1)["changed"])
        self.call("astra", "watch", "--thread", ID, "--timeout", ".02", code=1)

    def test_mcp(self):
        for name, client in (("astra", "codex"), ("claude", "claude")):
            self.fake(client)
            requests = [dict(id=1, method="initialize", params={"protocolVersion": "2025-06-18"}),
                        dict(method="notifications/initialized"), dict(id=2, method="tools/list"),
                        dict(id=3, method="tools/call", params=dict(name="status")),
                        dict(id=4, method="tools/call", params=dict(name="send", arguments={"prompt": "ok"}))]
            data = "".join(json.dumps(dict(jsonrpc="2.0", **r)) + "\n" for r in requests)
            init, tools, state, reply = [json.loads(s)["result"] for s in
                                         self.call(name, "mcp", data=data).splitlines()]
            self.assertEqual(init["protocolVersion"], "2025-06-18")
            self.assertEqual([t["name"] for t in tools["tools"]], ["status", "send"])
            self.assertTrue(json.loads(state["content"][0]["text"])["authenticated"])
            self.assertEqual(reply["content"][0]["text"], "ok")

    def test_windows_layout_and_protection(self):
        bridge["install"](self.bin, True)
        self.assertIn("astra-bridge.py", (self.bin / "astra-bridge.ps1").read_text())
        js = self.bin / "node_modules/@openai/codex/bin/codex.js"
        js.parent.mkdir(parents=True)
        js.touch()
        for name in ("codex.cmd", "node.exe", "claude.exe"):
            (self.bin / name).touch()
        with patch.dict(os.environ, PATH=str(self.bin)):
            self.assertEqual(bridge["windows_command"]("codex"), [str(self.bin / "node.exe"), str(js)])
            self.assertEqual(bridge["windows_command"]("claude"), [str(self.bin / "claude.exe")])
        (self.bin / "astra-bridge").write_text("unmanaged")
        with self.assertRaises(ValueError):
            bridge["install"](self.bin, False)


if __name__ == "__main__":
    unittest.main()
