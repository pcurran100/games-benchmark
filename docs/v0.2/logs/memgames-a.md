# v0.2 memory track: batch-4 memory games, set A (decision log)

Implementation of four batch-4 memory designs as long games on `membench/games/longbase.py` (branch
`v02-memgames-a`): Spurious Hands (cand4_24), Seedline (cand4_01), Turncoat Annals (cand4_14), Weighbridge
Night (cand4_05). "Claude" = proposed by the implementing agent, not yet approved by the lead. Newest last
within a day. Results: `results/experiments/v02_memgames_a/REPORT.md`.

| date | decision / finding | why | status |
|---|---|---|---|
| 2026-12-31 | **Shared conventions for all four games:** same base (`longbase.LongState`), same memory conditions (`all`, `kK`, `rT`, `sB`) through `memory_view` / `world`, same search players (`lfmcts`), same match driver (`membench.longrun`, output redirected with `LONGRUN_OUT`), one game name per load (`<game>_0` … `<game>_3`), load 0 = short screening form with the same rules. Lengths are measured in exact Qwen2.5 tokens (`membench/memgames_measure.py`); in-game budgets use chars/4 × a measured per-game ratio, as for Firn Line and Waggle Toll. | The long-games filter plan (g, h, HS, j, sampler control, a, b, c, f) must run unchanged on the new games. | Claude |
