# Superseded 14 Dec 2026: results produced with the old reference search agent

The reference search agent changed from plain IS-MCTS with heuristic rollouts (`ismcts:N:h`) to
guided IS-MCTS (`gmcts:N`: PUCT with heuristic priors, score-margin values, rollouts cut after 20
decisions). Reason: in 6 of 9 new long games a one-ply greedy player kept pace with `ismcts:200:h`,
because plain IS-MCTS expands every child uniformly (factored decisions get averaged) and backs up
only win/loss (once one side leads, every move looks equal). Every game is re-filtered and
re-laddered with the new agent (`python -m scbench pipeline`).

| item | content |
|---|---|
| `filters_v3_ismcts/` | Filter reports (a)-(e) for all games with the old agent, incl. near-miss confirmations and analysed positions |
| `ladder_ismcts/` | Ladders (Elo) with the old agent |
| `experiments/exp0_baselines_v2/` | Baseline novelty v2 run with old-agent opponents and reference moves (re-run as exp0_baselines_v3) |

Strategy books (`books/`) and annotated games (`results/annotated/`) were written from old-agent self-play.
They are kept: they describe sensible conventional play, which is what a book is for.
