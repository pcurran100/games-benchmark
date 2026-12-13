# Brief: implementing a benchmark game in OpenSpiel (Python)

Repo: C:\Users\Patrick\Documents\Patrick\gresearch (Windows). Python/OpenSpiel run inside WSL Ubuntu.

Read first: `scbench/games/base.py` (SCGame/SCState API), `scbench/games/lamplight_ledger.py`
(reference implementation; follow its structure), `tests/test_games.py` (conformance tests you
must pass), and the design doc you were given. Write ONLY your two files:
`scbench/games/<short_name>.py` and `scbench/games/rules/<short_name>.md`. The rules file was
extracted from the design. Edit it so it says exactly what the code does, numbers players "Player 0"
(moves first) and "Player 1", and stays at most ~500 words. The module is already registered in
`scbench/games/__init__.py`. Do not modify base.py, the tests, `__init__.py` or other games.

## Requirements
1. **Faithful to the design.** Where the design is ambiguous or infeasible, pick the simplest sound
   interpretation, document it in the module docstring, and make the rules file match. Avoid
   ping-pong loops and unbounded games (cap the length if necessary, and document it).
2. **Chance only at explicit chance nodes.** Keep MAX_CHANCE_OUTCOMES small: deal item by item.
   MAX_GAME_LENGTH must be at least the maximum number of player decisions.
   NUM_DISTINCT_ACTIONS must be correct. Returns are in {-1,0,1} and zero-sum.
3. **Information.** Every observation goes through `self.emit(viewer_or_None, readable_text)`.
   The info-state string is that log, so it must hold exactly what that player knows
   (perfect recall) and nothing private to the opponent. `_visible(actor, action)` says which
   players see the action itself.
4. **Determinization.** Implement `_fast_resample(player, rng)`: substitute the chance outcomes
   the player never observed and any hidden opponent actions, consistently with everything the
   player observed (opponent actions must remain legal), then call `self.replay(actions)`.
   Resampled worlds must give an identical `information_state_string(player)` and identical
   `legal_actions()` (the tests check this) and must actually vary the hidden information.
5. **Fast-clone constraint** (base.py clones structurally). Every state attribute must be an
   immutable (int, str, None, tuple of immutables, frozenset) or a list/set/dict container of those.
   Lists must be homogeneous: all containers or all immutables, so never `[None, [..]]`. No custom
   objects.
6. **Presentation for LLM players.** `status_text(player)` is a compact, clear description of the
   current situation from that player's view: board or ASCII grid with coordinates, own private
   info, what is known about the opponent, scores so far, and turn/phase. `_action_str(player, a)`
   must be self-explanatory to someone who has read the rules. Emitted text should be readable
   sentences.
7. **`heuristic(player)`: IMPORTANT.** The search agent's rollouts use this heuristic (an
   epsilon-greedy one-ply policy on it), so its quality drives search strength. It should be a good
   cheap estimate of the final score difference from `player`'s perspective, roughly on the scale
   of points. It may use the full state, because it is evaluated on determinized worlds. Include
   positional terms where points alone mislead (threats, exposure, tempo, resources left).
8. **Performance.** Keep `_legal` and `_do` cheap and the state small. Target: a random playout
   under 3 ms and a resample under 0.3 ms.

## How to run (from the Windows bash tool)
```
wsl -d Ubuntu -- bash -lc "cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch && ./run.sh pytest -q tests/test_games.py -k <short_name> 2>&1 | tail -30" 2>&1 | tr -d '\0'
```
The machine is shared with other heavy jobs. Keep checks small and use `processes=2` in
`scbench.play.run_matches(game, spec_a, spec_b, n_games, processes=2)` with
`scbench.play.score_for(results, spec_a)` and `scbench.play.seat_score(results)`.
Agent specs: `random`, `greedy`, `ismcts:N` (random rollouts), `ismcts:N:h` (heuristic rollouts).
Do these quick checks and report the numbers:
- `ismcts:200:h` vs `random`, 10 games
- `greedy` vs `ismcts:200:h`, 12 games (greedy should lose clearly)
- `ismcts:200:h` vs `ismcts:20:h`, 12 games (more search should win clearly)
- seat-0 score in `ismcts:50:h` self-play, 20 games (should be roughly 0.4-0.6)
- time for one `ismcts:200:h` self-play game

If a check looks bad, first make sure the implementation and heuristic are right. Do not change the
design's rules to game the checks. But if the design has an obvious balance flaw (a last-mover
advantage, a degenerate dominant line), you may make ONE minimal, clearly documented rule
adjustment (komi, tie-break or start player) and say so.

Final reply, concise: interpretation choices, action-id layout, test results, the check numbers,
timing, any rule adjustment, and design concerns.
