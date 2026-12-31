# v0.2 memory track: batch-4 memory games B (decision log)

Harbour Cant (cand4_22), Canker & Comb (cand4_08), Bonded Relay (cand4_10), Hearsay Hustings (cand4_17), built as
long games on `membench/games/longbase.py` (branch `v02-memgames-b`). "Claude" = proposed by the implementing agent,
not yet approved by the lead. Results: `results/experiments/v02_memgames_b/REPORT.md`.

| date | decision / finding | why | status |
|---|---|---|---|
| 2026-12-31 | **One framework rule for all four games:** a memory condition is a set of held *facts about hidden values*; a world is a clone of the true state in which every hidden value the player does not hold is redrawn. Anything else in the cloned state is kept under every condition, k0 included. So each long form must put the memory into facts about hidden values (or make public-but-unshown state irrelevant, or drop it in forgetful worlds), and each implementation states what a k0 world still knows. | This is how Firn Line / Waggle Toll long forms work (`longbase.py`), and it lets the long-games filter plan (g, h, HS, j, sampler control, a, b, c, f) run unchanged. A design whose memory is public state that worlds keep would show no memory dependence by construction. | Claude |
| 2026-12-31 | **Registry:** the four modules are imported by `membench/games/__init__.py` with a guard (a module that fails to import is recorded in `BATCH4_FAILED` and skipped, so parallel work on one game cannot break the others); a test asserts all four register. Names `<module>_0` … `<module>_3`. | Four games were implemented in parallel in one worktree. | Claude |
