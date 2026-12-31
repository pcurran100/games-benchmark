# Batch-4 creativity games: build and cheap screen (31 Dec 2026)

Branch `v02-crealearn-games`. Log: `docs/v0.2/logs/crealearn-games.md`. Raw screen results: `screen_*.jsonl` here
(script `screen.py`, one process, small n). **This is a screen, not the filters**: n is small and the reference is
the repaired `gmcts:50:w8:t0.08`, not `gmcts:1000`.

## What was built

| game | design | code / rules | decisions per game | random playout / resample | revision or tuning |
|---|---|---|---|---|---|
| Night Dial | cand4_25 (ACCEPT) | `scbench/games/night_dial.py`, `rules/night_dial.md` | exactly 90 | 1.2 ms / 0.36 ms | none; komi 2 (design) |
| Heartnote | cand4_28 (ACCEPT) | `scbench/games/heartnote.py`, `rules/heartnote.md` | 82–84 | 1.4 ms / 0.35 ms | seat lever: Player 1's extra blind vial 1 → 0 |
| Crevasse & Splay | cand4_26 (REVISE) | `scbench/games/crevasse_splay.py`, `rules/crevasse_splay.md` | 66–73 | 1.3 ms / 0.44 ms | **judge's revision** (3 actions per round, crest +4); seat lever: komi 1 → 0 |

All three pass the conformance tests and the status-leak test (`tests/test_games.py`, `tests/test_status_leak.py`;
full suite 312 passed before the seat changes, re-run after). Samplers follow the designs (exact for Crevasse;
near-exact for Night Dial with local swaps and retries; near-exact for Heartnote, which falls back to resampling
only the accords in about 1 of 3,300 states). The seat levers are the ones each design names for tuning; they
are not rule revisions. Margin scales in `configs/default.yaml` are implementer estimates (Night Dial 15,
Heartnote 4, Crevasse 8) until `margin-scale` is run.

## Screen results

Score of the first-named player, 95% Wilson interval. Ref = `gmcts:50:w8:t0.08`. Seats alternate.

| check | target (filter) | Night Dial | Heartnote | Crevasse & Splay |
|---|---|---|---|---|
| ref vs random (n=8) | high | 1.00 [0.68, 1.00] | 1.00 [0.68, 1.00] | 1.00 [0.68, 1.00] |
| random vs ref (n=6) | ≤ 0.35 (b) | 0.00 [0.00, 0.39] | 0.00 [0.00, 0.39] | 0.00 [0.00, 0.39] |
| **greedy vs ref (n=16)** | ≤ 0.35 (b) | **0.50 [0.28, 0.72]** | 0.13 [0.03, 0.36] | 0.00 [0.00, 0.19] |
| seat 0 in gmcts:50 self-play, design setting (n=30) | 0.40–0.60 (c) | 0.43 [0.27, 0.61] | 0.27 [0.14, 0.44] | 0.33 [0.19, 0.51] |
| seat 0 after the seat lever (n=30) | 0.40–0.60 (c) | – | 0.50 [0.33, 0.67] | 0.57 [0.39, 0.73] |
| gcheat:100 vs gmcts:100 (n=12) | ≥ 0.60 (e) | 0.58 [0.32, 0.81] | 0.67 [0.39, 0.86] | 0.50 [0.25, 0.75] |
| ref at 200 simulations vs greedy (n=8) | high | 0.38 [0.14, 0.69] | – | – |

Reading:
- **Heartnote** looks the most promising: search clearly beats greedy, seat balance is fine after the lever, and
  seeing hidden information helps (point estimate 0.67, interval too wide to call).
- **Crevasse & Splay** after the judge's revision: greedy loses every game, seat balance is fine after komi 0. The
  risk is (e): seeing the hidden levees gave no measurable edge at n = 12 (0.50). Hidden walls only matter when
  water reaches them; the full (e) run (n = 40, 200 simulations) decides.
- **Night Dial**: greedy kept pace with the 50-simulation reference (0.50). Four times more search did not help: `gmcts:200:w8:t0.08` scored 0.38 [0.14, 0.69] against greedy (n = 8). So this is not only a weak 50-simulation reference: either one-move greedy play is close to right in this game, or the guided search's heuristic misleads it in the same way greedy is led. As built it would likely fail (b). The implementer
  also saw that logs dominate and patrons are rarely claimed, the design's own listed risk (route balance). Not
  a fatal flaw yet; the hidden-information concern the judge flagged (e) is also unresolved (0.58).

## Estimated cost of the full filters (a)–(f)

Per-simulation cost measured in this screen on the shared machine: Crevasse ~3.7 ms, Night Dial ~6–9 ms,
Heartnote ~2.5 ms. Simulations per filter, with D decisions per game: (a) 40 games × D/2 × 1,010; (b) 90 × D/2 ×
1,000; (c) 80 × D × 200; (e) 40 × D × 200; (d) roughly 6 games × D/3 positions × 5,000; (f) a ladder of roughly
150 games × D × 300. In total about 144,000 × D simulations per game.

| game | D | simulations | CPU-hours (1 process, this machine) |
|---|---|---|---|
| Crevasse & Splay | 71 | 10.2 M | ~10 |
| Night Dial | 90 | 13.0 M | ~23 |
| Heartnote | 83 | 12.0 M | ~8 |
| **total** | | | **~40 CPU-hours** (about 2 days on one process; (d) and (f) are the roughest terms) |

Early stopping (stop a game's filters at its first clear failure) would cut this, especially for Night Dial if (b)
fails at 1,000 simulations.

## Next steps

1. Full filters, Heartnote and Crevasse first. Night Dial: run (b) at `gmcts:1000` first as an early stop; if greedy still keeps pace, record (b) as a failure of the design, and spend its one revision on route balance (stronger patrons or a smaller clear bonus, the levers the design names), not on the search.
2. `margin-scale` for all three (replaces the estimates).
3. Strategy books for those that pass (creativity track).
