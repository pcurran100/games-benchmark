# Batch 3 additions to the implementer brief

Read `docs/IMPLEMENTER_BRIEF.md` first; everything there applies. These games are longer (40–120
decisions) and were designed for a **memory** benchmark, so a few things change.

1. **Long games.** MAX_GAME_LENGTH must cover the true maximum number of decisions. Performance target:
   a random playout under ~10 ms and a resample under ~1 ms (rollouts are the main cost of every filter).
   Keep state small and `_legal` / `_do` cheap.
2. **Branching.** Every decision should have at most ~25 legal options. If a design's action is a
   combination (e.g. tile + position + orientation), factor it into consecutive decisions by the same
   player (as Gaffer's Frontier does with "pick a tile" then "choose a cell and mode").
3. **History must stay in the log, not in the status.** The benchmark tests whether LLMs (and memory
   methods) remember history. `emit()` every observation as a readable sentence, including things seen
   once and later hidden. But `status_text(player)` must show only what is **currently visible** to that
   player plus their own current private items: do **not** summarise remembered facts (e.g. "cards the
   opponent has shown", "what you peeked at earlier", counts derived from history) in the status. The
   design's "What a player must remember" section lists what must stay history-only. The search agents
   are unaffected: they use the full information-state log.
4. **Rules file.** At most ~600 words (these games are bigger), saying exactly what the code does, with
   players named Player 0 (moves first) and Player 1.
5. **Checks to report** (processes=2, the machine is shared; keep game counts small if games are slow):
   - tests: `pytest -q tests/test_games.py -k <short_name>`
   - The reference search agent is now guided IS-MCTS (`gmcts:N`, see scbench/agents.py): PUCT with
     priors from your heuristic and leaf values on the score-margin scale, so a good heuristic() matters
     even more. Add your game's margin scale to the `scale` you pass when testing, or ask the coordinator
     to add it to configs/default.yaml (agents read it from there; default 5.0 if missing).
   - `gmcts:200` vs `random` (8 games); `greedy` vs `gmcts:200` (10); `gmcts:200` vs `gmcts:20` (10);
     if greedy is not clearly beaten, also `gmcts:1000` vs `greedy` (6)
   - seat-0 score in `gmcts:50` self-play (16)
   - `gcheat:100` vs `gmcts:100` (10): does seeing the hidden information help?
   - margin scale: `./run.sh python -m scbench margin-scale --games <short_name>`
   - mean number of decisions per game, time for one `ismcts:200:h` self-play game, random playout time.
6. Do not edit base.py, tests, filters, configs, `__init__.py` (your module is already registered) or other
   games. Do not commit to git. Do not run the full filters.
