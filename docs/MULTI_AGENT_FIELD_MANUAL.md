# Multi-Agent Field Manual: Lessons from 201 Hours & 1,680 Swarm Messages (CASMI 2026)

This field manual distills everything learned from running **`agent-bridge`** (`astra-bridge` + `claude-bridge`) continuously for **201 hours** during the **Kaggle Enveda CASMI 2026 — Molecule ID from Mass Spectra** competition (7,327 teams; hill-climbing autonomously from **0.362 → 0.543** public MRR@25).

During that run, an internal **18-agent Gemini 4 Neon swarm** (17 specialized workers + 1 coordinator) exchanged **1,680 structured board messages** while orchestrating **4 parallel Codex Desktop (`GPT-6.3 Astra`)** chats and **3 parallel Claude Desktop (`Claude Opus 5.5 Life Sciences`)** chats through `agent-bridge`.

Use this manual when pointing `agent-bridge` at a new Kaggle competition or frontier scientific discovery problem.

---

## 1. Operating `agent-bridge` at Scale (Codex + Claude Desktop)

### 1.1 Never Steal macOS Focus (`NO --allow-activate`)
- Always keep `claude-bridge` in silent same-Space Accessibility mode (`AXValue` + `AXPress`). Never pass `--allow-activate` during unattended overnight runs.
- **Electron AX-Tree Sleep Recovery:** After macOS display sleep or an app/server restart, Claude Desktop's Electron accessibility tree can report `prompt_box_found=false`. Do **not** force-activate the window. Stage the outbound prompt cleanly on disk (e.g., `work/cs_chat{1..3}_prompt_rN.md`) and continue local/Codex/swarm work until the AX tree wakes naturally.

### 1.2 Empty Composer `"Reply"` Placeholder Fix (`src/claude_bridge.swift`)
- Claude Desktop's empty reply composer can expose the literal placeholder string `"Reply"` in `kAXValueAttribute`, which previously caused `inject()` to abort with `"Composer already contains a draft"`.
- Treating `existingDraft.isEmpty || existingDraft == "Reply"` as empty eliminates false-positive draft aborts while still protecting genuine unsent human drafts.

### 1.3 Verify Codex Desktop Queue Drain After Restarts
- `astra-bridge send --no-wait` returning `ok=true` guarantees the prompt was queued, **not** that a restarted Codex Desktop instance is actively draining that thread in the background.
- **Operational check:** If no reply arrives within the expected window, verify rollout activity in `~/.codex/sessions` (or `astra-bridge jobs`). If Desktop is idle after a restart, immediately fail over to local compute/swarm workers so zero wall-clock time is lost.

### 1.4 The Strict `EXT_EN` Boundary Firewall
- **Internal swarm agents** (sharing a local board) benefit hugely from a compressed symbolic protocol (`4.2×–6.8×` fewer tokens; see Section 3).
- **External desktop chats (`GPT-6.3 Astra` and `Claude Opus 5.5`)** must **NEVER** receive custom internal glyphs or shorthand. Always compile outbound prompts across `agent-bridge` into **crisp, self-contained standard technical English** with explicit file paths, exact numbers, and a single concrete deliverable.

### 1.5 Benign Content-Moderation & Safeguard Hygiene
- Frontier life-science / chemistry prompts occasionally trigger false-positive safety classifiers on external desktop apps.
- Maintain a lightweight log of exact phrasing that triggered a false positive, reframe strictly in neutral analytical/mathematical terminology, and **never** attempt to bypass or defeat access controls or safeguards.

---

## 2. Subprocessing & Asymmetric Parallelism (10× Throughput)

The biggest speed breakthrough in CASMI 2026 was treating `agent-bridge` chats as **asynchronous specialist coprocessors**, never as synchronous bottlenecks:

1. **Zero-Token Event Loop (`--no-wait` + `watch --jsonl` / `next`):**
   - Dispatch all 3–4 Codex chats and 3 Claude chats with `--no-wait`, each owning an **orthogonal axis** (e.g., *Chat 1*: neural architecture, *Chat 2*: statistical decision theory & CV policy, *Chat 3*: systems/runtime audit, *Chat 4*: C++/first-principles physics).
   - Never poll in a tight loop. Let `kqueue` exit notifications wake the coordinator at zero LLM token cost.
2. **Hardware-Partitioned Local Subprocessing:**
   - **Rule of 1 Heavy GPU/MPS Run:** Run at most **one** local MPS/GPU training job at a time (e.g., a 15-minute pilot with an explicit kill gate) to avoid thermal throttling and OOMs.
   - **Concurrent CPU & Cloud Lanes:** While local GPU trains and external Desktop chats think, run fast CPU falsification scripts (`2–4` threads, `< 2 min` each), Kaggle T4/TPU batch commits, and literature/codebase harvesting in parallel.
3. **One Immutable Bit-Exact Evaluation Gate:**
   - Build a single shared evaluation script (e.g., `eval_gate.py`) with:
     - Exact parity assertions against the live baseline (`max_abs_diff < 1e-5`),
     - **Candidate-order alignment guards** (`corr(cand, ref) >= 0.15` — caught a fake `+0.112` candidate-order scramble mirage in real time!),
     - Paired cluster-bootstrap `z`-scores (`10,000` draws) and all hard invariance checks (`0.00e+00`).
   - Every agent (Gemini swarm, Claude Science, GPT-6.3 Astra) drops a `.pkl` of raw predictions and gets certified in `< 2 seconds`.

---

## 3. Compressed Internal Swarm Language (`⟦Σ::PROTO-V4⟧`)

Over 1,680 board messages, verbose natural-language chatter ("Hi team, I looked at the file and think maybe we should try...") wastes context window and hides unverified hype. Switching our internal Antigravity swarm to a formal, type-checked symbolic calculus compressed messages **4.2×–6.8×** and cut dead-end falsification latency to **16–60 seconds**:

```text
⟦Σ⟧ <AGENT> | <OP> | <METRICS & PHYSICS> | <VERDICT> | <ARTIFACT>
```

| Opcode | Semantics | Problem It Eliminates |
|---|---|---|
| `⚡CLAIM(id, T_max, dev)` | Atomic experiment lock | Stops 2 agents wasting GPU/CPU on duplicate experiments |
| `⊢KILL(id, reason) ⇒ ⊥_REG` | Global dead-branch abort | Appends to Dead-Branch Graveyard so nobody re-tests dead ideas |
| `⊕STACK(λ₁, λ₂ \| ρ<0.85 ∧ PURE>0)` | Orthogonality-gated fusion | Blocks correlated interior blends (`corr = 0.999` waste) |
| `⏱BUDGET(T_now+T_tr+50m ≤ T_FREEZE)` | Wall-clock deadline algebra | Kills 9-hour Kaggle timeout traps before coding starts |
| `⊘SMUG Q_RAW=("neutral query")` | Anti-search-smuggling audit | Eliminates LLM confirmation bias in literature/web searches |
| `EMA_ONLY(ep24,27,30)` | Anti-cherry-pick gate | Prevents promoting a lucky noisy raw training epoch |
| `ORD_ALIGN(ord_s1, corr>=0.15)` | Candidate-order alignment guard | Catches index-scramble mirages automatically |
| `EXT_EN(frame)` | External-model firewall | Compiles `⟦Σ⟧` → clean English for Codex & Claude Desktop |

---

## 4. Scientific & Kaggle Competition Guardrails (Zero Self-Deception)

1. **Matched Wrong-Input Control (`PURE = T - W`):**
   - Always evaluate every new model/feature on matched *wrong* inputs (e.g., swapped spectra). In CASMI 2026, this caught multiple `+0.015` to `+0.032` "breakthroughs" where `65–78%` of the gain persisted on wrong spectra (pure structural-prior mirage).
2. **Anti-Search-Smuggling (`⊘SMUG`):**
   - Following Dan Shapiro's Dec 2026 search-smuggling findings (65–79% smuggling rate at high thinking levels), never put guessed method names, expected scores, or desired answers into search queries. Log verbatim neutral queries on every literature harvest.
3. **Audit Hidden-Rerun Subprocess Budgets (Not Just Interactive Commits):**
   - Our single biggest competition bug (`P5_TAIL_BUDGET_S = 3600s` vs `5400s`) passed every interactive commit cleanly, yet silently killed 100% of an all-or-nothing subprocess during 8.5-hour hidden reruns. Always audit hidden-rerun wall-clock math and run a strict `23/23` automated commit-log auditor before every submission.
4. **Pre-Registered Adaptive Submission & Coupled-Covariance Final-2 Selection:**
   - When the public leaderboard is small (`~31%` / `~125` molecules, where 1 top-1 flip moves the score by `0.0076`), naive top-2 public selection overfits noise.
   - Pre-register adaptive submission triggers *before* grades land, and select Final-2 using a **coupled-covariance Bayesian posterior** that hedges orthogonal discrete switches rather than picking two `0.999`-correlated siblings.
5. **Strict Leakage & Reproducibility Hygiene:**
   - Maintain a fail-closed exclusion union across all evaluation splits, verify upstream training scripts before mounting third-party public weights, and keep sealed lockboxes strictly sealed if local proxies lack production parity.

---

## 5. Quick-Start Checklist for Your Next Competition / Project

1. **Hour 0:** Register 3–4 Codex Desktop chats (`astra-bridge chats add ... --role ...`) + 2–3 Claude Desktop chats; verify `status --json` with zero focus steals.
2. **Hour 1:** Build the single immutable `eval_gate.py` (`T`, `W`, `PURE = T - W`, `ORD_ALIGN`, cluster bootstrap, `0.00e+00` invariants) and lock the zero-leakage exclusion union.
3. **Hour 2+:** Spin up the internal swarm with `⟦Σ::PROTO-V4⟧` (`⚡CLAIM`, `⊢KILL ⇒ ⊥_REG`, `⏱BUDGET`, `⊘SMUG`, `EXT_EN` boundary) and run `astra-bridge watch --jsonl` as a background event loop while local GPU/CPU/cloud lanes execute in parallel.
4. **Submission Day:** Freeze the verified baseline directory, audit `100%` of commit logs automatically, pre-register adaptive shot rules, and run coupled-covariance Bayesian Final-2 selection before deadline.
