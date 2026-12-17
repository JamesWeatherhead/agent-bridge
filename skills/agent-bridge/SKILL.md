---
name: agent-bridge
description: Orchestrate multi-model coding, scientific discovery, and Kaggle ML workflows across Codex Desktop (astra-bridge) and Claude Desktop (claude-bridge) with zero focus steals, kqueue wakeups, and the Principled Scientific & ML Orchestration Playbook. Triggered by /agent-bridge or when running multi-model research loops.
---

# `/agent-bridge` — Multi-Model Orchestration & Principled ML Playbook

Combines **`astra-bridge`** (Codex Desktop), **`claude-bridge`** (Claude Desktop), and the **Principled Scientific & ML Orchestration Playbook** into one unified workflow.

## 1. Phase 0 — Mechanics & Leak-Proof Eval Lock (First 10–15% of Budget)

Before adopting any public baseline or training an ensemble:
1. **Map the problem mechanics:** Understand the true data-generating process, exact evaluation metric geometry, and primary sources of information loss.
2. **Audit splits for leakage:** Check entity, group, author/prompt, and out-of-distribution (OOD) overlap between train and validation before running a single experiment.
3. **Freeze an immutable eval harness and append-only ledger** in the target research repo:

```sh
printf 'timestamp\tgit_sha\teval_hash\tcomponent\tmetric\tverdict\n' > eval_ledger.tsv
```

- Treat offline eval as a **falsifier**, never absolute truth.
- Treat any public leaderboard as a **shift alarm**, never a model-selection oracle.

## 2. Code as the Only Source of Truth ("Zero Slop Docs")

- **Maintain zero narrative status/handoff docs** (`HANDOFF.md`, `STATUS.md`, `DESIGN.md`) in active research repos—agents defer to stale prose and narrativize delusions.
- **Keep only two persistent sources of truth:** live executable code and `eval_ledger.tsv`.
- Every diagnosis, review, or patch must cite **exact `file:line` from live code** and **live command output or `git diff`**.

## 3. Single-Bottleneck Focus & 4-Gate Epistemic Filter

Attack **one** information-loss bottleneck per sprint (hours deep on a single component). Every proposed change must clear all **4 gates** before merging:

| Gate | Requirement | Default Reject |
| --- | --- | --- |
| **1. Causal** | State the first-principles mechanism reducing information loss without citing Public LB. | Incoherent score bumps; blind hill-climbing. |
| **2. Anti-Hack** | Fix the model or data representation directly. | Hardcoded shields, rank locks, swap margins, popularity terms, or split-specific thresholds—even if they bump CV/LB. |
| **3. Representation / DOF** | Preserve rich representations and calibrated probabilities (log-odds / log-softmax); keep fusion ultra-low-DOF (tens of parameters). | Lossy scalar meta-stacking; per-query z-score hacks across heterogeneous engines; bloated ensembles where one better model suffices. |
| **4. Coverage & Shift** | Handle missing/OOD targets via an explicit absence/uncertainty head + prior-normalized (PMI: `log p(y\|x) - log p(y)`) fallback; pair retrieval/RAG channels with a strictly retrieval-free sibling. | Closed-world assumptions; seed clones instead of orthogonal inductive biases. |

## 4. Cross-Model Role Topology & Bridge Commands

Register specialized chats once per project so throughput and reasoning never bottleneck each other:

```sh
# Discover open Codex Desktop threads and register specialized roles
astra-bridge chats discover -n 10 --json
astra-bridge chats add architect "$THREAD_A" --role "Bottleneck diagnosis & model formulation" -d "$PWD"
astra-bridge chats add auditor   "$THREAD_B" --role "Leakage, invariance & anti-hack falsification" -d "$PWD"

# Dispatch non-blocking work & stream completions via kqueue (zero polling tokens)
astra-bridge send --no-wait --chat architect -f prompt.txt -o reply_a.txt
astra-bridge watch --jsonl --count 10 -t 300   # or: astra-bridge next --json

# Check for Desktop queue stalls
astra-bridge jobs --json

# Claude Desktop (zero focus steals — never pass --allow-activate unattended)
claude-bridge status --json
claude-bridge chats switch 'Science review'
claude-bridge chat 'Which control would distinguish these two hypotheses?'
```

- **Fast coding / throughput specialist (local Gemini Neon):** CUDA/C++/Triton kernels, vectorization, dataloader & inference `5–10×` speedups.
- **Architect (`astra-bridge` / `claude-bridge`):** Bottleneck diagnosis, information-loss audits, model formulation.
- **Auditor (`astra-bridge` / `claude-bridge`):** Day-1 split/leakage checks, invariance tests, anti-hack rejection.
- **Plain-English boundary:** Always compile outbound prompts into clean, self-contained technical English with explicit file paths and completion criteria.

## 5. Standard 5-Line Outbound Prompt Contract & Auto-Ratchet Loop

Prepend this contract to every `astra-bridge send` or `claude-bridge chat` research dispatch:

```text
1. Read live code only (cite exact file:line); ignore prose summaries and stale comments.
2. Target one bottleneck only: <name the single component and information loss>.
3. Zero heuristic hacks: no hardcoded shields, rank locks, swap margins, or split-specific overrides.
4. Verify with live execution output and report one eval_ledger.tsv row (git_sha, eval_hash, metric, verdict).
5. Output rule: max 5 lines of explanation + raw stdout / git diff --stat only. No prose essays or planning walls.
```

**Automated 1-Component Ratchet (Overnight / Autonomous Mode):**
Lock each worker onto **one mutable file** and **one frozen eval command**:
1. Propose 1 principled change (no hardcoded hacks) and run the frozen eval.
2. Send `git diff` to the `auditor` chat (`astra-bridge send --chat auditor`) for a 1-line `PASS` / `REJECT` anti-hack check.
3. If both eval and auditor pass → `git commit` + append 1 row to `eval_ledger.tsv`; otherwise `git reset --hard` and iterate on the next deeper hypothesis.
