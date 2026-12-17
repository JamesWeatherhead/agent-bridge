# Principled Scientific & ML Orchestration Playbook

A reusable, competition-agnostic operating contract for driving multi-model research loops through `astra-bridge` and `claude-bridge`. Built to maximize private generalization and eliminate agent narrativization, heuristic overfitting, and wasted compute.

---

## 1. Phase 0 — Mechanics & Leak-Proof Eval Lock (First 10–15% of Budget)

Before adopting any public baseline or training an ensemble:
1. **Map the problem mechanics:** Identify the true data-generating process, metric geometry, and primary sources of information loss.
2. **Audit splits for leakage:** Check entity, group, and out-of-distribution (OOD) overlap between train and validation before running a single experiment. Accidental train/eval sharing invalidates every downstream decision.
3. **Freeze an immutable eval harness and append-only ledger** in the target research repo:

```sh
printf 'timestamp\tgit_sha\teval_hash\tcomponent\tmetric\tverdict\n' > eval_ledger.tsv
```

- Treat offline eval as a **falsifier**, never absolute truth.
- Treat any public leaderboard as a **shift alarm**, never a model-selection oracle.

---

## 2. Code as the Only Source of Truth ("Zero Slop Docs")

Agents asked to diagnose bugs routinely defer to markdown summaries, handoff notes, and code comments instead of reading live code—then narrativize stale assumptions into compounding errors.

- **Maintain zero narrative status/handoff docs** (`HANDOFF.md`, `STATUS.md`, `DESIGN.md`) in active research repositories.
- **Keep only two persistent sources of truth:** live executable code and `eval_ledger.tsv`.
- Every bridge diagnosis, review, or patch must cite **exact `file:line` references from live code** and **live command output or `git diff`**.

---

## 3. Single-Bottleneck Focus & the 4-Gate Epistemic Filter

Lock the team onto **one** information-loss bottleneck per sprint (hours deep on a single component). Do not branch into parallel arms stacking marginal tweaks.

Every proposed change must pass all **4 gates** before merging:

| Gate | Requirement | Default Reject |
| --- | --- | --- |
| **1. Causal** | State the first-principles mechanism reducing information loss without citing Public LB. | Incoherent score bumps; blind hill-climbing. |
| **2. Anti-Hack** | Fix the model or data representation directly. | Hardcoded shields, rank locks, swap margins, popularity terms, or split-specific thresholds—even if they bump CV/LB. |
| **3. Representation / DOF** | Preserve rich representations and calibrated probabilities (log-odds / log-softmax); keep fusion ultra-low-DOF (tens of parameters). | Lossy scalar meta-stacking; per-query z-score hacks across heterogeneous engines; bloated ensembles where one better model suffices. |
| **4. Coverage & Shift** | Handle missing/OOD targets via an explicit absence head (`p_absent`) + prior-normalized (PMI: `log p(y\|x) - log p(y)`) open-world fallback; pair retrieval/RAG channels with a strictly retrieval-free sibling. | Closed-world assumptions; seed clones instead of orthogonal inductive biases (forward/generative with absent-evidence penalty, comparative/listwise, direct cross-attention). |

---

## 4. Cross-Model Role Topology

Assign specialized roles when registering chats so throughput and reasoning never bottleneck each other:

```sh
astra-bridge chats add architect "$THREAD_A" --role "Bottleneck diagnosis & model formulation" -d "$PWD"
astra-bridge chats add auditor   "$THREAD_B" --role "Leakage, invariance & anti-hack falsification" -d "$PWD"
# Fast coding / throughput specialist (e.g., Gemini Neon locally): CUDA/C++/Triton kernels, vectorization, 5-10x pipeline speedups
# Coordinator / Human: ideas, problem mechanics, and 4-gate merge approvals
```

---

## 5. Standard 5-Line Outbound Prompt Contract & Auto-Ratchet Loop

Prepend this contract to every `astra-bridge send` or `claude-bridge chat` research dispatch:

```text
1. Read live code only (cite exact file:line); ignore prose summaries and stale comments.
2. Target one bottleneck only: <name the single component and information loss>.
3. Zero heuristic hacks: no hardcoded shields, rank locks, swap margins, or split-specific overrides.
4. Verify with live execution output and report one eval_ledger.tsv row (git_sha, eval_hash, metric, verdict).
5. Output rule: max 5 lines of explanation + raw stdout / git diff --stat only. No prose essays or planning walls.
```

**Automated 1-Component Ratchet:** Lock each autonomous worker to **one mutable file** and **one frozen eval command**. After each run, send `git diff` to `auditor` for a 1-line `PASS` / `REJECT` anti-hack check; `git commit` + append 1 `eval_ledger.tsv` row only if both eval and auditor pass, otherwise `git reset --hard`.
