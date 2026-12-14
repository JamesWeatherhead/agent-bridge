# Set up agent-bridge for me

You are the setup agent. Do the work, run the checks, then report four lines.
Keep existing chats, drafts, config and credentials private. Do not send a test
prompt, enqueue work, activate an app, or change permissions during setup.

## Start here

1. Identify the host. Use `uname -s` in a Unix shell or `$env:OS` in PowerShell.
   Darwin → macOS. Linux (including WSL2) → Linux. Windows_NT → native Windows.
   In Git Bash on Windows, switch to PowerShell. Stop on other hosts.
2. Work in a trusted, current agent-bridge checkout. If you only have this file,
   run `git clone https://github.com/JamesWeatherhead/agent-bridge.git` in a fresh
   workspace, then `cd agent-bridge`. Never overwrite a checkout or local changes.
3. Check for [Codex CLI](https://developers.openai.com/codex/cli/). On macOS use
   [Claude Desktop](https://claude.ai/download). Elsewhere use
   [Claude Code](https://code.claude.com/docs/en/setup) and Python 3.9+.
   Install missing prerequisites from the linked vendor instructions within
   your permissions. Leave interactive login and OS permissions to the user.
   On portable hosts test each provider even if the other is missing.
4. Run only the matching section, then finish below. No sudo or pip needed.

## macOS · native Desktop bridges

Make sure Codex supports both queue flags and has a login.

```sh
export PATH="$HOME/.local/bin:$PATH"
codex queue --help
codex login status
```

Look for `--thread` and `--message`. If missing, update Codex first.
Reuse working bridges in ~/.local/bin. On a fresh install run `./install.sh`
(or `./install.sh --from-source` with Xcode Command Line Tools). It installs
both binaries together. Stop before replacing unknown files or symlinks.

```sh
astra-bridge status --json
astra-bridge chats discover -n 5 --json
claude-bridge status --json
```

Check Astra's `ok`, `thread_id` and chat count. An empty index needs a known
thread before queueing. Report only counts. Check Claude's `claude_running`,
`accessibility_trusted`, `windows_visible_without_activate`, `prompt_box_found`
and `send_button_found`. If needed, ask the user to approve the invoking app in
System Settings → Privacy & Security → Accessibility and leave a Claude chat
open on this Space. Recheck. Never use `--allow-activate`. Flag any draft,
generation or sleeping AX tree. Native chat commands are in README.md.

## Linux or WSL2 · CLI bridges

Use WSL2, never WSL1. In WSL use Linux tools, home and logins inside the distro. Keep them separate
from Windows. Stop on install failure, but check both providers even if signed out.

```sh
sh install.sh
export PATH="$HOME/.local/bin:$PATH"
astra-bridge status --json
astra-bridge chats discover -n 5 --json
claude-bridge status --json
```

Use absolute paths in future agent sessions.

## Native Windows · PowerShell CLI bridges

Use native Codex and Claude Code executables on PATH. Standard npm Codex
also works with Node. Claude Desktop alone does not supply this CLI route.

```powershell
if ($env:OS -ne 'Windows_NT') { throw 'Use native Windows PowerShell' }
$python = if (Get-Command py.exe -ErrorAction SilentlyContinue) { 'py.exe' } else { 'python.exe' }
& $python .\scripts\agent-bridge.py install
if ($LASTEXITCODE -ne 0) { throw 'Check Python 3.9+ and the install directory' }
$bin = Join-Path $HOME '.local\bin'
& $python "$bin\astra-bridge.py" status --json
& $python "$bin\astra-bridge.py" chats discover -n 5 --json
& $python "$bin\claude-bridge.py" status --json
```

Use the .py paths above or their sibling .ps1 launchers where permitted.
Never loosen execution policy. No Windows UI automation is required.

## Finish

On portable hosts, require `installed`, `send` and `authenticated` for each CLI.
Exit 1 on status means check the JSON. For missing login ask the user to run
`codex login` or `claude auth login`, then retry. These checks verify local
capabilities and login only. They do not prove remote access or available quota.

Portable `send "prompt"` runs a fresh Codex exec or Claude Code print request.
Only use it later on request in a trusted directory. No Desktop control.
If `queue` is true, Astra also supports `queue --thread UUID "prompt"` under
that thread's permissions. This only enqueues. Discovery reads optional
session_index.jsonl under CODEX_HOME (default ~/.codex). An empty list is OK.
`watch --thread UUID --timeout 30` polls a local rollout under sessions/
for modification only. File activity cannot confirm a completed response.

Optional, only if requested: register either bridge as a stdio MCP server
using its absolute executable and argument `mcp`. On Windows use the absolute
Python executable with the absolute .py path then `mcp`. Portable tools are
`status` and `send`. On macOS you can also load skills/astra-bridge/SKILL.md.

Reply with exactly these four lines, filling in actual results.

    Host — OS and native Desktop or CLI mode
    Codex — ready or blocked, queue support and chat count
    Claude — ready or blocked, Accessibility or CLI login
    Next — exact remaining user step or “Ready to use”
