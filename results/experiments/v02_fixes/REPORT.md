# v0.2 fixes: Slag Ledger seat balance, Night Dial, filter (e) with the repaired search (31 Dec 2026 – 1 Jan 2027)

Branch `v02-fixes`. Log: `docs/v0.2/logs/fixes.md`. Driver `run_fixes.py` (every game cached in `cache/`),
diagnosis scripts `slag_diag.py` / `slag_diag_summary.py`, tables `summarize.py`. Scores are the first-named
player's score with a 95% Wilson interval. "Repaired" = `:w8:t0.08` at the same simulation count.
Machinery, seeds and thresholds are those of the v0.1 pipeline and the reference re-run (see the log); nothing
was tuned after seeing a result.

## 1. Slag Ledger: seat balance

**Problem.** Reference re-run: `gmcts:200:w8:t0.08` self-play gave Player 0 0.36 [0.29, 0.44] over 160 games
(pass range 0.40–0.60).

**Diagnosis** (`slag/`, 40 + 40 instrumented self-play games, fresh seeds 70000–70039):

| setting | seat 0 | mean margin P0 − P1 (points) |
|---|---|---|
| current rules (P0 dealt 4, P1 dealt 5) | 0.56 [0.41, 0.70] | −0.3 (sd 9.4, se 1.5) |
| diagnostic variant: P1 dealt 4 | 0.64 [0.48, 0.77] | +4.0 (sd 9.5, se 1.5) |

- Last move is not the edge: both seats cast on their final turn in ≥ 95% of games; Player 1 scores ~4 points
  on turn 44, an ordinary turn. Furnaces (3.0 / 3.0) and open debts (0.20 / 0.20) are equal by seat.
- The one seat asymmetry with a measured effect is the design's compensation for moving first: Player 1's
  fifth card, worth ~4 points. Moving first is worth less than that under the repaired search, so the card
  over-compensates.
- Caveat: the fresh games (0.56) do not reproduce the filter's 0.36 (same code; z ≈ 2.3). Pooled (n = 200):
  0.40, i.e. Player 0 about 2 points short.

**Revision v2 (the game's one revision): Player 0 starts with 2 points (komi).** Player 1 keeps the fifth card.
Same form as Saros Seals v2. Rejected: removing the fifth card (0.64, overshoots); changing the turn order.
Reviser's check (seeds 72000–72059): 0.60 [0.47, 0.71], n = 60 (komi not re-tuned).

**Re-evaluation from scratch (repaired search, v0.1 seeds):**

| filter | result | verdict |
|---|---|---|
| (c) seat balance, `gmcts:200r` self-play | **0.52 [0.41, 0.62]**, n = 80, 3 draws (same seeds that gave 0.36 before the komi) | PASS |
| (b) greedy / random / first vs `gmcts:1000r` | 0.00 / 0.00 / 0.00 [0.00, 0.28], n = 10 each | PASS |
| (a) `gmcts:1000r` vs `gmcts:10r` | 1.00 [0.72, 1.00], n = 10 | PASS |
| (f) ladder Elo gap (random → `gmcts:1000r`) | **778** (≥ 400); was 924 before the revision (reference re-run), 918 old search | PASS |
| (e) seer vs normal player at 200 (task 3) | 0.61 [0.497, 0.71], n = 80 after a near miss (first 40: 0.64) | **FAIL, by a hair** (needs lower bound > 0.5) |

Ladder pairs: 10 vs 50: 0.25, 50 vs 200: 0.30, **200 vs 1000: 0.57** (the 200 rung scored 0.57 against
1000, n = 20, not significant), random vs 10 and vs 1000: 0.00.

Notes:
- The strategy book (`books/slag_ledger/default.md`) was not rewritten; it says nothing about the komi and
  Slag Ledger is the learning-track game (`configs/v02_learning.yaml`). Flagged for the lead.
- The (e) near-fail is measured on v2 rules. A 2-point komi should not change how much seeing the hidden hand
  is worth, so this is most likely the repaired search (old (e), old rules and old search: 0.69), not the
  revision. (e) was not in the required re-evaluation list for this game; it is reported, not acted on.

## 2. Night Dial

**Filter (b) with `gmcts:1000:w8:t0.08`: passes, so no revision was spent.**

| filter | result | verdict |
|---|---|---|
| (b) greedy vs `gmcts:1000r` | **0.20 [0.10, 0.37]**, n = 30 (6 of 30) | PASS |
| (b) random / first vs `gmcts:1000r` | 0.00 [0.00, 0.28], n = 10 each | PASS |
| (c) seat balance, `gmcts:200r` self-play | 0.47 [0.37, 0.58], n = 80 | PASS |
| (a) `gmcts:1000r` vs `gmcts:10r` | 1.00 [0.72, 1.00], n = 10 | PASS |

In the screen greedy kept pace with search at 50–200 simulations. That turned out to come from the low
simulation counts, not from the game. Not run: (d), (e), (f) and `margin-scale` (Night Dial still uses the
implementer's estimate of 15 points).

## 3. Filter (e) with the repaired search

`gcheat:200:w8:t0.08` (sees hidden information) vs `gmcts:200:w8:t0.08`, same seeds (41500) and early stopping
as the original run, near-miss confirmation pooled (+40 games, seed 53000). Need ≥ 0.60 with the interval
above 0.5.

| game | (e) old (`gcheat:200` vs `gmcts:200`) | (e) repaired | verdict |
|---|---|---|---|
| turning_point | 0.97 [0.87, 1.00] n=40 | 0.83 [0.66, 0.93] n=30 | PASS |
| mirror_locks | 0.72 [0.57, 0.84] n=40 | 0.70 [0.55, 0.82] n=40 | PASS |
| lamplight_ledger | 0.79 [0.64, 0.89] n=40 | 0.82 [0.61, 0.93] n=20 | PASS |
| gaffers_frontier | 0.66 [0.51, 0.79] n=40 | 0.70 [0.55, 0.82] n=40 | PASS |
| silt_stargazers | 0.84 [0.69, 0.92] n=40 | 0.90 [0.70, 0.97] n=20 | PASS |
| slag_ledger (v2 rules) | 0.69 [0.53, 0.81] n=40 (v1 rules) | 0.61 [0.50, 0.71] n=80 (near miss, pooled; first 40: 0.64) | FAIL (lower bound 0.497) |
| ferrymans_assay | 1.00 [0.72, 1.00] n=10 | 1.00 [0.72, 1.00] n=10 | PASS |
| meridian_ledger | 0.70 [0.55, 0.82] n=40 | 0.68 [0.57, 0.77] n=80 (near miss, pooled; first 40: 0.62) | PASS |
| monsoon_ropewalk | 0.95 [0.76, 0.99] n=20 | 0.85 [0.68, 0.94] n=30 | PASS |
| saros_seals | 1.00 [0.72, 1.00] n=10 | 1.00 [0.72, 1.00] n=10 | PASS |
| tidepress | 0.78 [0.62, 0.88] n=40 | 0.85 [0.64, 0.95] n=20 | PASS |
| heartnote | 0.67 [0.39, 0.86] n=12 (screen, 100 sims) | **0.47 [0.33, 0.63]** n=40 | FAIL |
| crevasse_splay | 0.50 [0.25, 0.75] n=12 (screen, 100 sims) | **0.59 [0.48, 0.69]** n=80 (near miss, pooled; first 40: 0.57) | FAIL |

Reading: 10 of the 11 v0.1 games still pass, with similar values (Turning Point and Monsoon Ropewalk drop
but stay well above the bar). Slag Ledger fails by 0.003 on the interval's lower bound. Heartnote shows no
hidden-information effect. Crevasse & Splay's effect is small (0.59) and fails.

## Open questions for the lead

1. Slag Ledger (e) at 0.61 [0.497, 0.71]: the point estimate passes and only the interval condition fails,
   by 0.003. It is a fail under the fixed rule. Accept it as a fail, or keep the game with a flag? (It is
   the learning-track game.)
2. The unexplained gap between the filter's 0.36 (160 games) and 0.56 on fresh seeds (40 games, pre-revision
   rules): same code, so most likely chance. It does not change the v2 verdict ((c) 0.52 on the original
   seeds).
3. Heartnote and Crevasse & Splay fail (e). Each still has its one revision available, if (e) is judged worth
   one.
4. Night Dial now passes (a)–(c). Next: (d), (e), (f) and `margin-scale` (~10–15 CPU-hours).
5. The Slag Ledger book needs a komi note (flagged only, not rewritten).
