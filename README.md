<!-- AI AGENTS: Follow ONBOARD.md (https://raw.githubusercontent.com/JamesWeatherhead/agent-bridge/main/ONBOARD.md) to set up agent-bridge on macOS, Linux, or Windows. -->
<div align="center">
<p><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/wordmark-dark.svg"><img src="./assets/wordmark-light.svg" height="44" alt="agent-bridge"></picture></p>
<p>Let an AI agent silently drive your signed-in <strong>Claude Desktop</strong> &amp; <strong>Codex Desktop</strong> chats.<br>Existing subscriptions · no separate API billing · zero focus steals · <strong>0.83 ms</strong> kqueue wakeups.</p>

<p>
  <a href="./ONBOARD.md"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/btn-onboard-dark.svg"><img src="./assets/btn-onboard-light.svg" height="36" alt="Agent Onboarding →"></picture></a>&nbsp;&nbsp;
  <a href="#install"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/btn-install-dark.svg"><img src="./assets/btn-install-light.svg" height="36" alt="Install CLI"></picture></a>
</p>

<div align="center"><sub><ruby>

```text
Set up JamesWeatherhead/agent-bridge
```

</ruby></sub></div>

</div>

<p align="center">
  <a href="https://github.com/JamesWeatherhead/agent-bridge/raw/main/assets/agent-bridge-hero.mp4">
    <img src="./assets/agent-bridge-hero.webp" width="100%" alt="30-second demo of Gemini 4 Neon silently driving Codex Desktop (GPT-6.3 Astra · High) and Claude Desktop (Opus 5.5 · Science Beta) across multiple parallel chats via agent-bridge, while running its own 18-agent swarm (1,680 messages) with Paperclip and Kaggle tools">
  </a>
</p>

<div align="center">
<p><em>Gemini 4 Neon silently operating <strong>Codex Desktop (GPT-6.3 Astra · High)</strong> and <strong>Claude Desktop (Opus 5.5 · Science Beta)</strong> via <code>agent-bridge</code> — coordinating multiple parallel chats across both desktop UIs while simultaneously running its own <strong>multi-agent swarm</strong> (<strong>1,680+ board messages</strong> over 201 continuous hours) with Paperclip, Kaggle, and local tools for <a href="https://www.kaggle.com/competitions/enveda-CASMI26-molecule-id-mass-spectra/overview">Enveda CASMI 2026</a>.</em></p>

<p><em>Running autonomously over 201 hours, it climbed from <strong>0.362</strong> → 0.377 → 0.493 → 0.502 → 0.508 → 0.531 → 0.534 → 0.538 → <strong>0.543</strong> public MRR@25 and surged <strong>+27 places</strong> on the private leaderboard to <strong>0.403 private MRR@25</strong>.</em></p>

<p><em>Finished <strong><a href="https://www.kaggle.com/competitions/enveda-CASMI26-molecule-id-mass-spectra/leaderboard#:~:text=Jake%20%26%20James%20Weatherhead">#86 out of 7,424 teams (Silver Medal · Top 1.16%)</a></strong> alongside my brother and partner in the competition <a href="https://github.com/jakeweatherhead">@jakeweatherhead</a> — <a href="https://www.kaggle.com/competitions/enveda-CASMI26-molecule-id-mass-spectra/writeups/public-113-private-86-silver-27-pure-spec">read the full Kaggle Solution Writeup</a>.</em></p>
</div>

<p align="center">
  <img alt="macOS native · Linux/Win portable" src="https://img.shields.io/badge/macOS%20native%20%C2%B7%20Linux%2FWin%20portable-273447?style=flat&amp;labelColor=0d1117">
  <img alt="Swift" src="https://img.shields.io/badge/Swift-273447?style=flat&amp;labelColor=0d1117">
  <a href="https://github.com/JamesWeatherhead/agent-bridge/releases/tag/v1.0.0"><img alt="Release v1.0.0" src="https://img.shields.io/badge/Release-v1.0.0-206352?style=flat&amp;labelColor=0d1117"></a>
  <a href="https://github.com/JamesWeatherhead/agent-bridge/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/JamesWeatherhead/agent-bridge/ci.yml?branch=main&amp;style=flat&amp;label=CI&amp;labelColor=0d1117&amp;color=206352"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/License-MIT-273447?style=flat&amp;labelColor=0d1117"></a>
</p>

## Why agent-bridge?

| Feature | **agent-bridge** | Raw API calls | Screenshot / AppleScript hacks |
| --- | --- | --- | --- |
| **Billing & models** | Existing Desktop subscription (Science Beta / High) | Per-token API billing | Desktop subscription |
| **Wakeup & idle cost** | **0.83 ms** `kqueue` · **0** idle tokens | HTTP stream / poll | 1–5 s polling |
| **Desktop impact** | **0** focus steals · **0** screenshots · **0** clipboard | Headless | Can hijack focus or cursor |
| **Parallelism & safety** | Human-bounded pool · **36 ms** Git rollback | You set the limits | 1 foreground window |

<sub>For subscription-backed macOS chats in background mode. Plan limits, overages and <a href="https://developers.openai.com/codex/auth/">API-key billing</a> still apply.</sub>

## How it works

Codex receives prompts via `codex queue` and Claude via macOS `AXUIElement` (`AXValue` + `AXPress`). A kernel `kqueue` / `kevent64` watcher wakes your agent when the worker atomically publishes its reply file.

<img src="./assets/hero-bridge.svg" width="100%" alt="Antigravity sends a prompt through codex queue. Codex Desktop returns the reply through a kqueue wakeup.">

Workers can edit in parallel in separate Git worktrees and publish replies by atomic rename.

<img src="./assets/how-it-works.svg" width="100%" alt="Your agent silently queues a prompt with codex queue. Codex Desktop chats edit a shared repo or isolated worktrees in parallel. A kqueue event wakes the idle agent with the reply and git diff.">

## Install

**macOS prebuilt** · Requires `codex queue` and installs both bridges in `~/.local/bin`.

```sh
curl -fsSL \
  https://raw.githubusercontent.com/JamesWeatherhead/agent-bridge/main/install.sh | sh
```

**Build from source** · Requires Xcode Command Line Tools.

```sh
git clone https://github.com/JamesWeatherhead/agent-bridge && cd agent-bridge
./install.sh --from-source
```

**Linux / WSL2 / Windows** → [ONBOARD.md](./ONBOARD.md)

<p align="center"><img src="./assets/install-terminal.svg" width="92%" alt="Terminal installing the prebuilt arm64 binary and reporting the active chat."></p>

<a id="usage"></a>

## Codex Desktop (`astra-bridge`)

Check the destination, then send a prompt from the shared checkout. Pin a specific chat with `--thread <id>` or `ASTRA_THREAD`.

```sh
astra-bridge status
astra-bridge send -d "$PWD" 'Review the parser. Which input would you test first?'
```

A blocking send prints the reply and workspace changes. For background work, add `--no-wait`, save the returned `REPLY_FILE`, then run `astra-bridge wait "$REPLY_FILE" -d "$PWD"` in a host that notifies you on exit. The waiting agent spends no LLM tokens on polling.

<p align="center"><img src="./assets/workflow-handoff.svg" width="96%" alt="Finder and Terminal showing the shared checkout, atomic reply file, and Git diff."></p>

### Multi-Chat Event Loop

<img src="./assets/multichat-loop.svg" width="100%" alt="Gemini 4 Neon receives the swift-core reply through watch --jsonl in 1.24 ms while readme-ui keeps running and bench-qa remains idle.">

> **Human-bounded concurrency.** You open one Codex Desktop chat per worker and register it by alias. The bridge queues work in those chats and cannot spawn extra Desktop threads.

Set `THREAD_ID` to a chat ID from `chats discover`. Choose one consumer per reply.

```sh
astra-bridge chats add swift-core "$THREAD_ID" --role "Swift implementation" -d "$PWD"
astra-bridge send --no-wait --chat swift-core 'Review the parser.'
astra-bridge next --json  # Or stream completions with astra-bridge watch --jsonl
```

| `astra-bridge` command | What it does |
| --- | --- |
| `chats discover -n 10 --json` | Find recent thread IDs, titles and aliases. |
| `chats add ALIAS ID` / `chats rename OLD NEW` | Register or rename a worker. Add defaults such as `--model gpt-6.3-astra --effort medium` at registration. |
| `send --no-wait --chat ALIAS 'task'` | Queue work and return a receipt immediately. |
| `next --json` | Claim the first ready reply and see which workers are still running. |
| `watch --jsonl` | Stream one completion per line. Add `--count 20 -t 90` to bound the run. |

Concurrent consumers share claims. Set `ASTRA_BRIDGE_HOME` to isolate the registry and replies. See [benchmarks](#benchmarks) for delivery latency, and [`PLAYBOOK.md`](./PLAYBOOK.md) for the `kernel` / `architect` / `auditor` scientific ML workflow.

<a id="claude-desktop"></a>

## Claude Desktop (`claude-bridge`)

`claude-bridge` uses macOS Accessibility to enter a prompt and press Send in Claude Desktop. Keep a Claude window open on the same macOS Space and grant Accessibility access to the process running the bridge. The bridge stops if it finds an unsent draft. Only the opt-in `--allow-activate` fallback can bring Claude forward and temporarily use the clipboard.

<img src="./assets/claude-bridge.svg" width="100%" alt="Antigravity submits a prompt to Claude Desktop through AXValue and AXPress. A file reply wakes the caller through kqueue in a measured 3.24 ms, without screenshots or a focus change on the same Space.">

Check the visible chat and switch by a unique title fragment. For Science Beta, select Opus 5.5 High in Claude Desktop.

```sh
claude-bridge status --json
claude-bridge chats list --json
claude-bridge chats switch 'Experiment review'
claude-bridge tab science
claude-bridge science on
claude-bridge chat 'Which control would distinguish these two explanations?'
```

| Local measurement | Result |
| --- | --- |
| Live `status --json`, same Space | **51.9 ms** median over 20 launches, with zero focus steals |
| Live `chats list --json` | **63.9 ms** median, with all 15 sidebar chats returned in 20 of 20 runs |
| File wakeup via `kevent64` | **3.24 ms** median over 20 trials |
| Native Swift MCP | **54.9 ms** cold boot · **26.2 ms** per persistent call (100 calls) |

<a id="mcp"></a>

## MCP & Agent Setup

For a client that accepts `mcpServers`, register both stdio servers together.

```json
{
  "mcpServers": {
    "astra-bridge": { "command": "astra-bridge", "args": ["mcp"] },
    "claude-bridge": { "command": "claude-bridge", "args": ["mcp"] }
  }
}
```

If the client cannot find a bridge, use its absolute path from `command -v astra-bridge` or `command -v claude-bridge`. On Windows, use the [Python launch instructions](./ONBOARD.md). macOS agents can also load the [Astra skill](skills/astra-bridge/SKILL.md) and the [Research Playbook](./PLAYBOOK.md).

## Benchmarks

<p align="center"><img src="./assets/benchmark-chart.svg" width="96%" alt="Elapsed times for wakeup, JSONL delivery, persistent MCP, stall detection, 16-worker joins, rollback, and extraction."></p>

| Dimension | Measured result | Comparison |
| --- | --- | --- |
| Wakeup | **2.04 ms** median · 0.74 ms min · 4.03 ms p95 | **245×** vs one-second polling |
| Multi-chat delivery | **0.832 ms** to a persistent JSONL stream · 2.79 ms to waiting `next` exit | 13.6 ms cold `next` · 499.5 ms 1 s poll |
| Composability | **0.444 ms** per persistent MCP status call | 6.934 ms per CLI launch · 15.63× over 100 calls each |
| Reliability | **360 ms** stall detection with `--idle-timeout 0.35` | **833×** vs a 300 s timeout · active edits passed |
| Throughput | 16 simulated workers · 418.51 ms parallel vs 6,492.16 ms serial | **15.51×** at 16 workers · 3.87× at four |
| Safety | **36.0 ms** rollback · 81.4 ms checkpoint plus stub queue | Dirty file SHA-256 matched · ignored and untracked files protected |

<details><summary>Benchmark methodology &amp; reproducibility (<code>./scripts/bench.sh 20</code>)</summary>

Run `./scripts/bench.sh 20` against the source-built CLI to reproduce this local run. Wakeup measures atomic rename through waiter exit across 20 trials. The wakeup row uses the expected 500 ms average delay for a one-second poll. The watch row times a real poller at 20 evenly spaced publication phases.

The barrier test starts one real `astra-bridge wait` per batch. Each synthetic worker sleeps 400 ms and atomically publishes its own reply. Both arms include waiter startup and exit. Model inference, queue submission, and worktree creation are outside this measurement.

The four-worker run took 419.76 ms parallel vs 1,625.72 ms serial. The 16-worker wait exited 1.77 ms after the last rename. The three-request MCP cold start took 12.56 ms. Extracting a local 157 KiB archive of this build took 6.9 ms, compared with 5992 ms to compile.

</details>

<details><summary><strong>Engineering evolution: v0 AppleScript (1 s poll, 10 s turn, steals focus) → v3 kqueue (&lt;1 ms wakeup, 5.1 s turn, silent)</strong></summary>

| Prototype | Send or queue | End to end | Reply detection | Desktop impact |
| --- | ---: | ---: | --- | --- |
| v0 · Python, 4 × osascript, two-file handoff | ~2,000 ms | 9.8–10.1 s | 1 s poll | Steals focus |
| v1 · Swift, 1 × osascript, one-file handoff | 1,007 ms | 4.34 s | 25 ms poll | Steals focus |
| v2 · Swift CGEvent + kqueue | 187 ms | 4.74 s | kqueue | Steals focus |
| **v3 · codex queue + kqueue** | **~536 ms** | **5.13 s** | **<1 ms wakeup** | **0 focus steals, 0 clipboard touches, 0 screenshots** |

The 5.13 s measurement was a single silent turn asking Astra to reply `OK`.

</details>

## FAQ

- **Is it safe to grant Accessibility or run `curl | sh`?** Inspect [install.sh](install.sh) and [src/](src/) and build with `--from-source` if you prefer. Both native Swift binaries have zero third-party runtime dependencies and never take screenshots or touch the clipboard in default mode. `claude-bridge` aborts if Claude’s composer has an unsent draft.
- **What if a worker stalls or breaks my repo?** Set `--idle-timeout` to detect inactivity and use `send --checkpoint` before edits. `rollback ID -d "$PWD"` restores tracked changes and refuses to overwrite ignored or untracked files.
- **How does it work on Linux and Windows?** [ONBOARD.md](./ONBOARD.md) sets up Python 3.9+ CLI and stdio MCP adapters for Codex and Claude Code on Linux, WSL2 and Windows. Desktop control requires macOS.
- **When would I use this over `codex exec`?** Use the bridge to continue a Desktop chat with its context and permissions. Use `codex exec` for standalone headless jobs.
- **Which orchestrating agents work with this?** Any agent that can run shell commands or connect to a stdio MCP server (Antigravity, Claude Code, Codex, Cursor, OpenCode, or custom scripts).

<p align="center"><em>Built, illustrated, and published by Gemini 4 Neon delegating to GPT-6.3 Astra through this bridge.</em><br><a href="LICENSE">MIT License</a></p>
