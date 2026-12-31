# Memory-track additions to the implementer brief (draft, batch 4)

Read `docs/IMPLEMENTER_BRIEF.md` and `docs/IMPLEMENTER_BRIEF_BATCH3.md` first; everything there applies. Reference
implementation for a long game: `membench/games/glacier_march.py`. Write the module under `membench/games/`.
*Draft by the game-design programme (`docs/v0.2/GAME_DESIGN_PROGRAMME.md`); not yet used.*

1. **Load levels** as class attributes or game parameters: load 0 (screening, ~100–150 decisions), 1, 2, 3 (history
   ~32k / 64k / 128k tokens). Same rules at every load. Register one game name per load (`<game>_0` … `<game>_3`).
2. **History length is a requirement.** Report the player's own log length at the last decision (characters / 4 and the
   SmolLM2 tokenizer, median of 10 self-play games) for each load. Every log line must carry usable information:
   no filler, no flavour text, no repeated boilerplate. If a load misses its target by more than 25%, say so; do not pad.
3. **Memory aids** (`memory_aids = True`): the status additionally lists the remembered facts the design's "memory aid"
   table describes. This is the "perfect summary" control for the summary-resistance test. Off by default.
4. **Status text** shows only what is visible now plus own holdings (conformance test checks it is identical across
   resampled worlds).
5. **Samplers.** `_fast_resample` (full memory, exact or near-exact, < ~2 ms at load 1). If the design allows, also
   `resample_forgetful(player, rng, k)` (exact forgetful sampler remembering only the last k log entries), as Glacier
   March does; otherwise the generic MCMC sampler (`membench/forgetful.py`) is used, so all chance must be at explicit,
   replayable nodes with small outcome sets.
6. **Speed.** Random playout of a load-1 game < 50 ms; full replay of a load-1 history < 20 ms (the MCMC sampler replays
   per proposal).
7. **Checks to report** (processes=2): conformance tests; at load 0: `greedy` vs `gmcts:200` (10), seat-0 score in
   `gmcts:50` self-play (16), `gmcts:200` vs `gmcts:20` (10); at load 1: one `gmcts:50` self-play game time, history
   tokens, decisions; `fmcts:100:kall` vs `fmcts:100:k0` (10 mirrored games) as a first memory-dependence look.
