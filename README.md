<div align="center">
<h1>agent-bridge</h1>
<p>Let any AI agent silently orchestrate your signed-in <strong>Claude Desktop</strong> (via <code>claude-bridge</code>) and <strong>Codex Desktop</strong> (via <code>astra-bridge</code>) chats on macOS with sub-millisecond <code>kqueue</code> wakeups.</p>
<p>Tested with Antigravity (Gemini 4 Neon) on macOS. Any macOS agent can drive either bridge through shell commands or a stdio MCP connection.</p>

<p align="center">
  <img alt="macOS arm64 + x86_64" src="https://img.shields.io/badge/macOS-arm64%20%2B%20x86__64-31383c?style=flat-square&amp;labelColor=202426">
  <img alt="Native Swift" src="https://img.shields.io/badge/Swift-native-293c37?style=flat-square&amp;labelColor=202426">
  <a href="https://github.com/JamesWeatherhead/agent-bridge/releases/tag/v1.0.0"><img alt="Release v1.0.0" src="https://img.shields.io/badge/Release-v1.0.0-293b50?style=flat-square&amp;labelColor=202426"></a>
  <a href="https://github.com/JamesWeatherhead/agent-bridge/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/JamesWeatherhead/agent-bridge/ci.yml?branch=main&amp;style=flat-square&amp;label=CI"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/License-MIT-31383c?style=flat-square&amp;labelColor=202426"></a>
</p>

<p><a href="#install">Install</a> · <a href="#usage">Codex usage</a> · <a href="#claude-desktop">Claude Desktop</a> · <a href="#swarm-war-room">Swarm War Room</a> · <a href="#field-manual">Field Manual</a> · <a href="#mcp">MCP</a> · <a href="#benchmarks">Benchmarks</a> · <a href="#faq">FAQ</a></p>
</div>

<p align="center">
  <a href="https://github.com/JamesWeatherhead/agent-bridge/releases/download/v1.0.0/agent-bridge-demo.mp4">
    <img src="./assets/neon-claude-life-sciences.webp" width="100%" alt="Gemini Neon operating macOS and running Claude Opus 5.5 Life Sciences chats for the Enveda CASMI 2026 Kaggle competition">
  </a>
</p>

<div align="center">
<p><em>This is Gemini Neon operating my MacBook running Claude Opus 5.5 Life Sciences chats for <a href="https://www.kaggle.com/competitions/enveda-CASMI26-molecule-id-mass-spectra/overview">this Kaggle competition</a> autonomously — predicting 2D chemical structures (SMILES) of known and novel natural-product molecules from tandem LC-MS/MS spectra, aggregating evidence across collision energies and adducts into up to 25 ranked candidates per molecule to help discover new medicines and disease biomarkers.</em></p>

<p><em>It has been running autonomously by itself for a week now, hill-climbing from <strong>0.362</strong> → 0.377 → 0.493 → 0.502 → 0.508 → 0.531 → 0.534 → 0.538 → <strong>0.543</strong> (with 3 more runs currently in progress).</em></p>

<p><em>Currently ranked <strong><a href="https://www.kaggle.com/competitions/enveda-CASMI26-molecule-id-mass-spectra/leaderboard#:~:text=Jake%20%26%20James%20Weatherhead">#85 out of 7,327 teams</a></strong> (16,373 entrants · 8,414 participants · 232,794 submissions) alongside my brother and partner in the competition <a href="https://github.com/jakeweatherhead">@jakeweatherhead</a>.</em></p>
</div>

<a name="swarm-war-room"></a>
<p align="center">
  <a href="https://github.com/JamesWeatherhead/agent-bridge/raw/main/assets/swarm-board-1680.mp4">
    <img src="./assets/swarm-board-1680.webp" width="100%" alt="30-second animated replay of the 1,680-message CASMI 2026 Gemini swarm interaction graph and scrolling message board">
  </a>
</p>

<div align="center">
<p><em>In this competition, we ended up using <strong>1,680 board messages</strong> between <strong>18 Gemini sub-agents</strong> (17 specialized workers + 1 coordinator) over 201 continuous hours — and this was just the internal Gemini sub-agents, running in parallel with our bridged <strong>Claude Opus 5.5 Life Sciences</strong> and <strong>GPT-6.3 Astra</strong> desktop chats through <code>agent-bridge</code>. Tap/click the preview above for the full 30-second 720p H.264 MP4 (compatible with GitHub Web &amp; GitHub Mobile).</em></p>
</div>

<a name="field-manual"></a>
> [!NOTE]
> **New — [Multi-Agent Field Manual (`docs/MULTI_AGENT_FIELD_MANUAL.md`)](docs/MULTI_AGENT_FIELD_MANUAL.md):** Everything learned from 201 hours and 1,680 swarm messages distilled into a reusable playbook for future Kaggle competitions and scientific projects — covering silent multi-chat subprocessing, Electron AX-tree sleep recovery, the `"Reply"` placeholder fix in `claude_bridge.swift`, the `⟦Σ::PROTO-V4⟧` compressed internal swarm calculus (`4.2×–6.8×` token savings) with a strict `EXT_EN` English firewall for external Codex/Claude chats, anti-search-smuggling (`⊘SMUG`), and matched wrong-input falsification (`PURE = T - W`).

<img src="./assets/hero-bridge.svg" width="100%" alt="Antigravity sends a prompt through codex queue. Codex Desktop returns the reply through a kqueue wakeup.">

<img src="./assets/how-it-works.svg" width="100%" alt="Your agent silently queues a prompt with codex queue. Codex Desktop chats edit a shared repo or isolated worktrees in parallel. A kqueue event wakes the idle agent with the reply and git diff.">

## Install

Open a signed-in Codex Desktop chat and confirm that your CLI supports `codex queue --help`. Run the installer:

```sh
curl -fsSL https://raw.githubusercontent.com/JamesWeatherhead/agent-bridge/main/install.sh | sh
```

Or build from source with the Xcode Command Line Tools:

```sh
git clone https://github.com/JamesWeatherhead/agent-bridge && cd agent-bridge && ./install.sh --from-source
```

The installer places `astra-bridge` and `claude-bridge` in `~/.local/bin`. It uses a prebuilt binary when the release includes one for your Mac and compiles any missing bridge with the Xcode Command Line Tools. Add `~/.local/bin` to your shell’s `PATH` if needed.

<p align="center"><img src="./assets/install-terminal.svg" width="92%" alt="Terminal installing the prebuilt arm64 binary and reporting the active chat."></p>

## Usage

Check the destination, then send a prompt from the shared checkout. Pin a specific chat with `--thread <id>` or `ASTRA_THREAD`.

```sh
astra-bridge status
astra-bridge send -d "$PWD" 'Review the parser. Which input would you test first?'
```

A blocking send prints the reply and workspace changes. To continue working, dispatch with `--no-wait` and pass the printed `REPLY_FILE` path to `wait`. One wait can collect several replies.

```sh
receipt=$(astra-bridge send --no-wait -d "$PWD" 'Check the README examples against the CLI.')
reply_file=$(printf '%s\n' "$receipt" | sed -n 's/^REPLY_FILE=//p')
astra-bridge wait "$reply_file" -d "$PWD" -t 420
```

<p align="center"><img src="./assets/workflow-handoff.svg" width="96%" alt="Finder and Terminal showing the shared checkout, atomic reply file, and Git diff."></p>

> [!TIP]
> **Zero-Token Reactive Wakeup.** Run blocking `send` or `wait` as a background task in a host with completion notifications. Never poll in a loop. Process exit wakes the orchestrator, and the waiting agent spends zero LLM tokens while asleep.

### Multi-Chat Event Loop

<img src="./assets/multichat-loop.svg" width="100%" alt="Gemini 4 Neon receives the swift-core reply through watch --jsonl in 1.24 ms while readme-ui keeps running and bench-qa remains idle.">

> **Human-bounded concurrency.** You set the worker limit by clicking **New chat** in Codex Desktop for each worker you want, then registering it with `astra-bridge chats add`.
> The orchestrator can queue work silently across that pool without taking screen focus. The bridge cannot spawn extra Desktop threads that would consume more of your quota.

Queue independent tasks by alias, then run `next` as a background task. Its exit wakes the orchestrator with the first cleaned reply, its chat, the workspace diff when configured, and the aliases still running.

```sh
astra-bridge chats add swift-core "$THREAD_ID" --role "Swift implementation" -d "$PWD"
astra-bridge send --no-wait --chat swift-core 'Review the parser.'
finished=$(astra-bridge next --json)
astra-bridge send --no-wait --chat "$(printf '%s' "$finished" | jq -er .alias)" 'Test your highest-priority finding.'
```

The example uses `jq` to route the follow-up to the chat that finished. An agent can read the same JSON directly. `chats list` shows roles and live status. `jobs` shows pending and ready receipts. Use `wait --any "$a" "$b"` to select from explicit files. Ordinary `wait` observes files. `next` and `wait --any` consume the selected tracked receipt. Concurrent selectors claim distinct jobs.

Register a worker with model and effort defaults, rename its alias, then queue a task:

```sh
astra-bridge chats add docs "$README_THREAD_ID" --model gpt-6.2-astra --effort medium
astra-bridge chats rename docs readme-ui
astra-bridge send --no-wait --chat readme-ui 'Review the README examples.'
```

MCP clients can register or list aliases through `astra_chats`, queue with `astra_send` (`chat` and `no_wait`), and consume a completion with `astra_next`. State lives in `~/.astra-bridge/{chats,jobs}.json`. Set `ASTRA_BRIDGE_HOME` for an isolated registry and reply directory.

With simulated 150 ms and 1,200 ms workers, the waiting `next` process exited 2.79 ms after fast-file publication (20-trial median). First completion took 158.00 ms against 1209.08 ms for the all-replies barrier (7.64× paired turnaround).

Use `astra-bridge chats discover -n 10 --json` to find recent thread IDs, names, timestamps, and registered aliases. For a sequence of completions, launch one persistent consumer:

```sh
astra-bridge watch --jsonl --count 20 -t 90
```

The stream can start empty. Each flushed line contains `event`, `alias`, `thread_id`, `reply_file`, `reply`, and `remaining` (the number of unclaimed jobs). Omit `--count` and `-t` to keep listening indefinitely. Concurrent watchers and `next` consumers share claims.

Across 20 completions, median rename-to-line delivery was **0.832 ms**. A fresh `next` process with a ready reply took **13.631 ms** from launch to exit. A real one-second poller took **499.542 ms** from rename to observation.

## Claude Desktop

`claude-bridge` uses macOS Accessibility to enter a prompt and press Send in Claude Desktop. Keep a Claude window open on the same macOS Space and grant Accessibility access to the process running the bridge. If the composer contains an unsent draft, the bridge stops before writing.

<img src="./assets/claude-bridge.svg" width="100%" alt="Antigravity submits a prompt to Claude Desktop through AXValue and AXPress. A file reply wakes the caller through kqueue in a measured 3.24 ms, without screenshots or a focus change on the same Space.">

Inspect the live window, then list the sidebar chats and switch using a unique part of a chat title:

```sh
claude-bridge status --json
claude-bridge chats list --json
claude-bridge chats switch 'Experiment review'
```

Open Science Beta, enable Science mode, and ask Opus 5 High a question in the selected chat:

```sh
claude-bridge tab science
claude-bridge science on
claude-bridge chat 'Which control would distinguish these two explanations?'
```

For an MCP client, use `claude-bridge mcp` as the stdio server command.

| Local measurement | Result |
| --- | --- |
| Live `status --json`, same Space | **51.9 ms** median over 20 launches, with zero focus steals |
| Live `chats list --json` | **63.9 ms** median, with all 15 sidebar chats returned in 20 of 20 runs |
| File wakeup via `kevent64` | **3.24 ms** median over 20 trials |
| Native Swift MCP | **54.9 ms** cold boot · **26.2 ms** per persistent call (100 calls) |

<a name="mcp"></a>

## MCP & Agent Setup

Add these five lines to Antigravity’s project instructions or your agent’s instruction file.

```text
When asked to delegate to Astra, use astra-bridge from the shared checkout.
Run `astra-bridge status` and check the target chat has GPT-6.2 Astra selected in Desktop.
Run `astra-bridge send -d "$PWD" 'Review the staged diff for regressions.'`, replacing the prompt with the task.
For background work, add `--no-wait` and keep the printed REPLY_FILE path.
Run `astra-bridge wait "$REPLY_FILE"` as a background task and let process exit wake you. Never poll in a loop.
```

Agents with skill discovery can also use the [drop-in skill](skills/astra-bridge/SKILL.md).

<details><summary>stdio MCP configuration for astra-bridge</summary>

```json
{
  "mcpServers": {
    "astra-bridge": {
      "command": "astra-bridge",
      "args": ["mcp"]
    }
  }
}
```

If your desktop client cannot find the command, set `command` to the absolute path printed by `command -v astra-bridge`.

</details>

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

- **Why use the desktop chat instead of the API?** The receiving chat supplies the model, context, and permissions, including access to models in the Desktop catalog.
- **When would I use this over `codex exec`?** Use the bridge to continue an existing Desktop conversation and collect its reply from another agent. `codex exec` suits standalone headless jobs.
- **How does the Codex bridge avoid screen interaction?** Typing into a window can steal focus, and reading screenshots costs vision tokens. `astra-bridge` queues the prompt and watches the reply file through `kqueue`.

<p align="center"><em>Built, illustrated, and published by Gemini 4 Neon delegating to GPT-6.2 Astra through this bridge.</em><br><a href="LICENSE">MIT License</a></p>
