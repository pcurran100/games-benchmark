# Superseded results: do not cite

Moved out of `results/` on 13 Dec 2026. They were produced with metrics or agents that turned out
to be broken or outdated. They are kept only so old numbers can be traced.

| item | why it is superseded |
|---|---|
| `experiments/exp0_baselines_v1/` | Novelty v1. "Surprise" = analysis-search visit share < 0.1. This was confounded with the number of legal moves, and value and surprise came from the same search. |
| `experiments/exp0_baselines/` | Novelty v1.5. Values from 16 win/loss rollouts per move (standard error about 0.25, so the 0.1 threshold sat inside the noise), and surprise still came from search visit counts. |
| `REPORT_TABLES.md` | Tables generated from the two runs above. |
| `filters_v1/`, `filters_v2_partial/` | Filters run with random-rollout IS-MCTS, which was too weak to be a meaningful reference (a one-step greedy player kept pace with it). |
| `filters_v3/` | Stale copy of the v3 filter results from before the near-miss confirmations. The live copy is `results/filters/`. |
| `logs/` | Logs of the runs above. |
| `filters_pre_revision/` | Filter results of games before their one documented revision (v2, 13–14 Dec 2026). The revised games are re-filtered from scratch. |

Replacement: novelty v2 (`scbench/novelty.py`) and the baseline re-run in `results/experiments/exp0_baselines_v2/`.
