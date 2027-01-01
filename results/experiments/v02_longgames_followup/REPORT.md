# v0.2 memory track: long games, follow-up runs (Firn Line long, Waggle Toll long)

Date: 2026-12-31 (runs 19:35–22:33) / 2027-01-01 (report). Branch `v02-longgames-followup`. Lead's decisions
of 2026-12-31. The plan, pooling rule, lossless-size definition, budgets, sample sizes and seeds were
committed in `docs/v0.2/logs/longgames-followup.md` (commit `f388a18`) **before any game was played**.
Nothing was changed after seeing results. First report: `results/experiments/v02_long_games/REPORT.md`.

Raw records (full action lists, replayable): `raw/*.jsonl`; plan: `plan.json`; tables: `tables.md`,
`summary.json` (`./run.sh python -m membench.longfollowup report`). 168 games, 8.7 process-hours, ~3 h
wall on 3 worker processes. All planned games finished; none failed; no extension games were needed.

## Results (score of player A, mirrored seats, Wilson 95% CI)

| filter | game (load 1) | A vs B | new result (decides) | rule | verdict | earlier n=8 | pooled n=32 (info only) |
|---|---|---|---|---|---|---|---|
| (a) skill matters | Firn | gmcts:100 vs gmcts:10 | **0.667** (0.47–0.82) n=24 | ≥ 0.65 and CI > 0.5 | **FAIL (near)**: point passes, CI lower bound 0.47 | 0.50 (0.22–0.78) | 0.625 (0.45–0.77) |
| (a) skill matters | Waggle | gmcts:100 vs gmcts:10 | **0.583** (0.39–0.76) n=24 | ≥ 0.65 and CI > 0.5 | **FAIL** | 0.625 (0.31–0.86) | 0.594 (0.42–0.74) |
| sampler control | Waggle | gmcts:20 vs lfmcts:20:all | **0.542** (0.35–0.72) n=24 | 0.40–0.60 | **pass** | 0.625 (0.31–0.86) | 0.562 (0.39–0.72) |

All `:w8:t0.08:rel` (the repaired settings used before). Seeds 600–611 (a) and 650–661 (control), disjoint
from the earlier runs. Pooling rule (pre-registered): the earlier plan allowed pooling only through the
near-miss doubling, so the n = 24 run alone decides and no further near-miss extension was run for (a) or
the control (the lead fixed n = 24). The pooled figures would not change any verdict.

### Hard to summarise, relative budget (full memory vs best summary at 25% of the lossless size)

Lossless size L = median over all end-of-game player records of the first run (152 / 56 / 56 records per
game at loads 1 / 2 / 3) of the in-game estimate of the complete fact summary (Qwen2.5 tokens, the units
the summary player's budget is counted in). Budget B = round(0.25 L). Player A = `lfmcts:20:all`, B =
`lfmcts:20:s<B>` (perfect streaming summary, Belady retention by the public schedule, as before). Pass:
score ≥ 0.60. n = 20 / 16 / 12 (the original pre-registered HS sizes; the first run used 14 / 10 / 10).

| game | load | L | budget | **25% summary (new)** | verdict | old: 1k summary (first report) |
|---|---|---|---|---|---|---|
| Firn | 1 | 1,208 | 302 | **1.00** (0.84–1.00) n=20 | pass | 0.79 (0.52–0.92) n=14 pass |
| Firn | 2 | 2,066 | 516 | **1.00** (0.81–1.00) n=16 | pass | 1.00 (0.72–1.00) n=10 pass |
| Firn | 3 | 3,938 | 984 | **1.00** (0.76–1.00) n=12 | pass | 1.00 (0.72–1.00) n=10 pass |
| Waggle | 1 | 1,248 | 312 | **1.00** (0.84–1.00) n=20 | pass | 0.57 (0.33–0.79) n=14 FAIL (near) |
| Waggle | 2 | 2,400 | 600 | **1.00** (0.81–1.00) n=16 | pass | 0.80 (0.49–0.94) n=10 pass |
| Waggle | 3 | 4,800 | 1,200 | **0.92** (0.65–0.99) n=12 | pass | 1.00 (0.72–1.00) n=10 pass |

No result was within 0.05 of 0.60, so the near-miss rule did not trigger. Seat balance over all 168 new
games: first player 0.51 (0.44–0.59), no draws. History lengths match the first run (median decisions
~1,000 / 2,000 / 3,800–4,000).

## What changed vs the first report

- **HS now passes at every load for both games** (it failed Waggle load 1 before). The reason is the budget,
  not luck: at load 1 the 25% budget (~300 tokens) is a third of the old 1k note, and the full-memory
  player won all 40 load-1 games. At load 3 the new budget is about the same as before (Firn 984) or larger
  (Waggle 1,200), and Waggle load 3 dropped one game (0.92). So the relative bar is roughly load-independent,
  as intended, and removes the old test's "easy at load 1" artefact.
- **(a) still fails for both games**, now with n = 24. Firn moved close: 0.667 clears the 0.65 point
  threshold, but the CI (0.47–0.82) does not clear 0.5. Waggle 0.583 is below the threshold. The pooled
  n = 32 figures (0.625 and 0.594) agree: gmcts:100 is probably somewhat better than gmcts:10 over these
  ~1,000-decision games, but the edge is around 0.6, not clearly ≥ 0.65.
- **Waggle sampler control now passes** (0.54 with n = 24; the n = 8 value of 0.625 was noise).
- Per the binding rule (all filters must pass), **neither game passes overall yet, only because of (a)**.
  Every memory-specific filter and the control now pass for both.

## Runtime

168 games, 8.7 process-hours, ~3 h wall on 3 processes (machine load 5–14 on 12 cores from other sessions).
Median minutes per game: (a) Firn 5.9, Waggle 3.3; control 1.4; HS Firn 1.4 / 3.0 / 6.8, Waggle 0.7 / 1.5 /
4.2 at loads 1 / 2 / 3. The driver finished at 22:33, before the network outage; nothing had to be re-run.

## Open questions for the lead

1. **(a) remains the only failing filter.** Options (each a new pre-registration): accept a weaker skill
   bar for 1,000+-decision games (e.g. ≥ 0.60 with CI > 0.5; Firn pooled 0.625 (0.45–0.77) would still
   need more games); test a wider gap (gmcts:200 vs gmcts:5); or run more games (Firn's 0.667 is a near
   miss; under the usual scbench near-miss rule another 24 games would be pooled, which was not done
   here because you fixed n = 24).
2. HS with a 25% budget is passed with a large margin by search players (they use every fact
   perfectly). Is 25% the intended strictness, or should the bar also be checked at e.g. 50%?
3. (f) and (d) are still not run; a third long-game family is still not ported.
