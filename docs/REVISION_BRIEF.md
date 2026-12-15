# Brief: one documented revision of a game that failed a filter

Repo: C:\Users\Patrick\Documents\Patrick\gresearch (Windows). Python/OpenSpiel run inside WSL Ubuntu.
Read first: `docs/IMPLEMENTER_BRIEF.md` (all its technical requirements still apply), your game's
module `scbench/games/<game>.py`, its rules `scbench/games/rules/<game>.md`, its original design
`designs/candidates/<cand>.md`, and its filter report `results/filters/<game>.json`.

## The rule
Each failed game gets **exactly one revision**. The revision must:
1. **Address the diagnosed cause** of the failure (given in your task), not the symptom. Do not tune
   numbers until a check passes. Change the rules so the game itself is better.
2. **Keep the design's core idea** (its pitch). If the only fix is a different game, say so and stop.
3. **Be minimal and documented.** Add a section "Revision v2 (13 Dec 2026)" to the module docstring
   (what changed, why, which filter it targets) and update the rules file so it says exactly what the
   code does. Bump nothing else. The previous version stays in git history.
4. Keep all IMPLEMENTER_BRIEF requirements: chance only at chance nodes, perfect-recall `emit()` logs,
   `_fast_resample`, fast-clone attribute rules, a good `heuristic()`, NUM_DISTINCT_ACTIONS and
   MAX_GAME_LENGTH correct.

Only edit `scbench/games/<game>.py` and `scbench/games/rules/<game>.md`. Do not edit base.py, tests,
filters, configs, other games, or anything in results/.

## The filters the game must eventually pass (run by us afterwards)
(a) ismcts:1000:h beats ismcts:50:h ≥ 0.65. (b) random / first / greedy each score ≤ 0.35 vs
ismcts:1000:h. (c) seat-0 score 0.40–0.60 in ismcts:200:h self-play. (d) ≥ 20% of self-play positions
are "open": some move loses ≥ 0.2 (on the score-margin scale) AND ≥ 2 moves are within 0.05 of the best.
(e) a searcher that sees the hidden information scores ≥ 0.60 vs the same searcher without it.
(f) ladder Elo gap random → ismcts:1000:h ≥ 400.

## How to run checks (from the Windows bash tool; the machine is shared, keep processes=2)
```
wsl -d Ubuntu -- bash -lc "cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch && ./run.sh pytest -q tests/test_games.py -k <game> 2>&1 | tail -30" 2>&1 | tr -d '\0'
```
Quick checks with `scbench.play.run_matches(game, spec_a, spec_b, n, processes=2)`,
`score_for(results, spec_a)` and `seat_score(results)`:
- `ismcts:200:h` vs `ismcts:20:h`, 12 games; `greedy` vs `ismcts:200:h`, 12 games; seat-0 score in
  `ismcts:50:h` self-play, 20 games; `cheat:100:h` vs `ismcts:100:h`, 12 games.
- Room for creativity (filter d), small version:
  `./run.sh python -m scbench margin-scale --games <game>` gives the scale S, then
  ```python
  from scbench.novelty import room_for_creativity
  cfg = {"budgets": [64, 256], "eps": 0.05, "delta": 0.2, "margin_scale": {"<game>": S}}
  r = room_for_creativity("<game>", cfg, agent_spec="ismcts:100:h", n_games=2, every=3, processes=2)
  print(r["open_rate"], r["matters_rate"], r["positions"])
  ```
  Report the before (original rules: see `results/filters/<game>.json`) and after numbers.

## Final reply (concise)
Diagnosis in your own words; the rule change and why it targets the cause; the check numbers before and
after; the new margin scale S; test results; any remaining concerns.
