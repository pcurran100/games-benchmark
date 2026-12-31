# scbench v0.2: overview

One suite, one codebase (`scbench/`, with the memory track's extra code in `membench/`), three tracks.
Earlier documents call the memory track "membench" and the creativity track "scbench"; both are now
tracks of this suite. ideabench (research-idea search over Kaggle corpora) is separate, on branch
`worktree-ideabench-design`, and awaits a redesign.

| | creativity | learning | memory |
|---|---|---|---|
| question | uses a strategy book well, notices bad advice, finds better moves than the book | improves over repeated games against one opponent | keeps what it needs from a long history |
| games | v0.1 set (11); 3 with measured false rules in the first config | Turning Point, Slag Ledger (opponent worth learning about) | Glacier March (first step, up to 13.8k tokens); 3–4 ported long games next |
| memory pressure | the model's own notes kept across moves (B); a library of complete annotated games in context, ~32k tokens (D; [log](logs/creativity-setups.md)) | game records carried between games | real history of 32k / 64k / 128k tokens |
| main measures | score; creativity v3 (finds a clearly better move); trust in a misleading book | gain over a no-memory control on the same deals | retention relative to full history; forgetting errors by recall distance |
| config | `configs/v02_creativity.yaml` | `configs/v02_learning.yaml` | `configs/v02_memory.yaml` |
| spec / log | [PLAN.md](PLAN.md) | [PLAN.md](PLAN.md) | [../membench/SPEC.md](../membench/SPEC.md), [../membench/DECISIONS.md](../membench/DECISIONS.md) |

**Scoring:** each track normalised between random (0) and the search reference (1); memory methods reported
relative to full context at a stated compression level; aggregate = unweighted mean of the tracks with a
bootstrap CI, always shown with the per-track scores.

**Opponents:** the repaired search `gmcts:50:w8:t0.08` is the default; the ladder is revisited once the v0.2
games are fixed.

**Not covered yet:** see [PLAN.md](PLAN.md), "Not covered yet". **All decisions:** [../DECISIONS.md](../DECISIONS.md).
