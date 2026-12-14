<div align="center">
<h1>agent-bridge</h1>
<p>Let an AI agent silently drive your signed-in <strong>Claude Desktop</strong> and <strong>Codex Desktop</strong> chats — use your existing subscriptions with zero extra API billing, zero screenshots, zero focus steals, and <code>0.83 ms</code> <code>kqueue</code> wakeups.</p>

<p><strong>1-click agent setup</strong> — click copy and paste into your AI agent (<a href="./ONBOARD.md"><code>ONBOARD.md</code></a>):</p>

```text
Set up https://github.com/JamesWeatherhead/agent-bridge/blob/main/ONBOARD.md
```

<p align="center">
  <img alt="macOS native · Linux/Win portable" src="https://img.shields.io/badge/macOS%20native%20%C2%B7%20Linux%2FWin%20portable-243b4a?style=flat&amp;labelColor=0d1117">
  <img alt="Swift" src="https://img.shields.io/badge/Swift-243b4a?style=flat&amp;labelColor=0d1117">
  <a href="https://github.com/JamesWeatherhead/agent-bridge/releases/tag/v1.0.0"><img alt="Release v1.0.0" src="https://img.shields.io/badge/Release-v1.0.0-265557?style=flat&amp;labelColor=0d1117"></a>
  <a href="https://github.com/JamesWeatherhead/agent-bridge/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/JamesWeatherhead/agent-bridge/ci.yml?branch=main&amp;style=flat&amp;label=CI&amp;labelColor=0d1117&amp;color=265557"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/License-MIT-243b4a?style=flat&amp;labelColor=0d1117"></a>
</p>

<p><a href="#install">Install</a> · <a href="#usage">Codex</a> · <a href="#claude-desktop">Claude</a> · <a href="#mcp">MCP</a> · <a href="#benchmarks">Benchmarks</a> · <a href="./ONBOARD.md">ONBOARD.md</a></p>
</div>

<p align="center">
  <a href="https://github.com/JamesWeatherhead/agent-bridge/raw/main/assets/agent-bridge-hero.mp4">
    <img src="./assets/agent-bridge-hero.webp" width="100%" alt="30-second demo of Gemini 4 Neon silently driving Codex Desktop (GPT-6.3 Astra · High) and Claude Desktop (Opus 5.5 · Science Beta) across multiple parallel chats via agent-bridge, while running its own 18-agent swarm (1,680 messages) with Paperclip and Kaggle tools">
  </a>
</p>

<div align="center">
<p><em>Gemini 4 Neon silently operating <strong>Codex Desktop (GPT-6.3 Astra · High)</strong> and <strong>Claude Desktop (Opus 5.5 · Science Beta)</strong> via <code>agent-bridge</code> — coordinating multiple parallel chats across both desktop UIs while simultaneously running its own <strong>18-agent swarm</strong> (<strong>1,680 board messages</strong> over 201 continuous hours) with Paperclip, Kaggle, and local tools for <a href="https://www.kaggle.com/competitions/enveda-CASMI26-molecule-id-mass-spectra/overview">Enveda CASMI 2026</a>.</em></p>

<p><em>It has been running autonomously by itself for a week now, hill-climbing from <strong>0.362</strong> → 0.377 → 0.493 → 0.502 → 0.508 → 0.531 → 0.534 → 0.538 → <strong>0.543</strong> (with 1 more run currently in progress).</em></p>

<p><em>Currently ranked <strong><a href="https://www.kaggle.com/competitions/enveda-CASMI26-molecule-id-mass-spectra/leaderboard#:~:text=Jake%20%26%20James%20Weatherhead">#113 out of 7,382 teams</a></strong> (16,373 entrants · 8,414 participants · 232,794 submissions) alongside my brother and partner in the competition <a href="https://github.com/jakeweatherhead">@jakeweatherhead</a>.</em></p>
</div>

## Why agent-bridge?

Use the native macOS bridges when the conversation, files and permissions you need are already in a Desktop chat.

| Feature | **agent-bridge** | Raw API calls | Screenshot / AppleScript hacks |
| --- | --- | --- | --- |
| **Billing & models** | Existing subscription and Desktop features such as GPT-6.3 Astra and Science Beta, where available | Per-token billing and the provider’s API catalog | Desktop subscription |
| **Wakeup & idle cost** | **0.83 ms** median from file rename to a running `watch` stream · **0 idle LLM tokens** | HTTP streaming or polling | Polling interval sets the delay, e.g. 1–5 s |
| **Desktop impact** | **0 focus steals · 0 screenshots · 0 clipboard touches** in background mode | Headless | Foreground scripts can move the cursor or change the active window |
| **Concurrency & safety** | Human-bounded Codex chat pool · **36 ms** Git rollback in the [local test](#benchmarks) | Your client controls fan-out and spend | Foreground workers share one active window |

The bridge makes no separate billable model request for subscription-backed Desktop turns. Plan limits and paid overages still apply. [API-key authentication](https://developers.openai.com/codex/auth/) and [portable CLI billing](https://code.claude.com/docs/en/costs) depend on your configuration.

<img src="./assets/hero-bridge.svg" width="100%" alt="Antigravity sends a prompt through codex queue. Codex Desktop returns the reply through a kqueue wakeup.">

<img src="./assets/how-it-works.svg" width="100%" alt="Your agent silently queues a prompt with codex queue. Codex Desktop chats edit a shared repo or isolated worktrees in parallel. A kqueue event wakes the idle agent with the reply and git diff.">

## Install

On Linux, WSL2 or Windows, follow [ONBOARD.md](./ONBOARD.md). On macOS, open a signed-in Codex Desktop chat and check that `codex queue --help` lists `--thread` and `--message`.

```sh
curl -fsSL https://raw.githubusercontent.com/JamesWeatherhead/agent-bridge/main/install.sh | sh
```

To inspect the code and build locally with Xcode Command Line Tools, clone the repo and review [install.sh](install.sh) and [src/](src/) before running the installer.

```sh
git clone https://github.com/JamesWeatherhead/agent-bridge && cd agent-bridge
./install.sh --from-source
```

The installer places `astra-bridge` and `claude-bridge` in `~/.local/bin`. It uses a prebuilt binary when the release includes one for your Mac and compiles any missing bridge with the Xcode Command Line Tools. Add `~/.local/bin` to your shell’s `PATH` if needed.

<p align="center"><img src="./assets/install-terminal.svg" width="92%" alt="Terminal installing the prebuilt arm64 binary and reporting the active chat."></p>

## Usage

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

Concurrent consumers share claims. Set `ASTRA_BRIDGE_HOME` to isolate the registry and replies. See [benchmarks](#benchmarks) for delivery latency.

## Claude Desktop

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

<a name="mcp"></a>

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

If the client cannot find a bridge, use its absolute path from `command -v astra-bridge` or `command -v claude-bridge`. On Windows, use the [Python launch instructions](./ONBOARD.md). macOS agents can also load the [Astra skill](skills/astra-bridge/SKILL.md).

## Benchmarks

<p align="center"><img src="./assets/benchmark-chart.svg" width="96%" alt="Elapsed times for wakeup, JSONL delivery, persistent MCP, stall detection, 16-worker joins, rollback, and extraction."></p>

Run `./scripts/bench.sh 20` against the source-built CLI to reproduce this local run. Wakeup measures atomic rename through waiter exit across 20 trials. The wakeup row uses the expected 500 ms average delay for a one-second poll. The watch row times a real poller at 20 evenly spaced publication phases.

| Dimension | Measured result | Comparison |
| --- | --- | --- |
| Wakeup | 2.04 ms median · 0.74 ms min · 4.03 ms p95 | 245× against the polling baseline |
| Multi-chat delivery | 2.79 ms median from rename to waiting `next` exit · 0.832 ms to a persistent JSONL line | Fresh `next` launch through exit with an already-ready reply: 13.631 ms. Measured one-second polling: 499.542 ms. |
| Composability | 0.444 ms median for a status call over one initialized MCP connection | 6.934 ms median per fresh status CLI process · 15.63× over 100 calls each |
| Reliability | 360 ms to detect a stall · active-edit test completed | 833× against a configured 300 s blind timeout |
| Throughput | 16 workers in 418.51 ms parallel vs 6492.16 ms sequential · 1.77 ms from last rename to exit | 15.51× at 16 workers · 3.87× at four (419.76 ms vs 1625.72 ms) |
| Safety | 81.4 ms for checkpoint plus stub queue · 36.0 ms for rollback | SHA-256 matched the original dirty file. Ignored and nested untracked obstructions survived refused restores. |

The barrier test starts one real `astra-bridge wait` per batch. Each synthetic worker sleeps 400 ms and atomically publishes its own reply. Both arms include waiter startup and exit. Model inference, queue submission, and worktree creation are outside this measurement.

The three-request MCP cold start took 12.56 ms. Extracting a local 157 KiB archive of this build took 6.9 ms, compared with 5992 ms to compile.

<details><summary>Prototype evolution (v0 → v3)</summary>

| Prototype | Send or queue | End to end | Reply detection | Desktop impact |
| --- | ---: | ---: | --- | --- |
| v0 · Python, 4 × osascript, two-file handoff | ~2,000 ms | 9.8–10.1 s | 1 s poll | Steals focus |
| v1 · Swift, 1 × osascript, one-file handoff | 1,007 ms | 4.34 s | 25 ms poll | Steals focus |
| v2 · Swift CGEvent + kqueue | 187 ms | 4.74 s | kqueue | Steals focus |
| **v3 · codex queue + kqueue** | **~536 ms** | **5.13 s** | **<1 ms wakeup** | **0 focus steals, 0 clipboard touches, 0 screenshots** |

The 5.13 s measurement was a single silent turn asking Astra to reply `OK`.

</details>

## FAQ

**Is it safe to grant Accessibility or run `curl | sh`?** The pipe runs downloaded code and Accessibility grants broad control, so inspect [install.sh](install.sh) and [the Swift source](src/) before building with `--from-source`. The native bridges need no third-party runtime libraries, and default background mode avoids screenshots and clipboard access and stops on an unsent Claude draft.

**What if a worker stalls or breaks my repo?** With `--idle-timeout 0.35`, the [local test](#benchmarks) detected a stall in 360 ms instead of waiting for the 300 s timeout. `send --checkpoint` atomically records a Git ref for tracked changes, and `rollback ID -d "$PWD"` restored dirty content in 36 ms while refusing to overwrite ignored or untracked files.

**How does it work on Linux and Windows?** macOS uses native Swift with `kqueue` for wakeups and `AXUIElement` for Claude Desktop. On Linux, WSL2 and Windows, [ONBOARD.md](./ONBOARD.md) installs Python 3.9+ CLI and stdio MCP adapters that use only the standard library and your installed Codex and Claude Code CLIs.

**When would I use this over `codex exec`?** Use the bridge to continue a Desktop conversation with its existing context and permissions. Use `codex exec` for standalone headless jobs.

<p align="center"><em>Built, illustrated, and published by Gemini 4 Neon delegating to GPT-6.3 Astra through this bridge.</em><br><a href="LICENSE">MIT License</a></p>
