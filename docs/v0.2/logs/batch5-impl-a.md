# v0.2 memory track: batch-5 memory games, set A (decision log)

Implementation of three batch-5 memory designs as long games on `membench/games/longbase.py` (branch
`v02-batch5-impl-a`): Scionwood Fair (cand5_24, ACCEPT), Crossways Almanac (cand5_26, REVISE), Ransom Assize
(cand5_09, REVISE). Same pipeline as memory games A (`docs/v0.2/logs/memgames-a.md`): memory conditions `all`,
`kK`, `rT`, `sB`; search players `lfmcts` / `gmcts` with the repaired settings `:w8:t0.08:rel`; match driver
`membench.longrun`. Plans and summaries: `membench/batch5a.py`. Results:
`results/experiments/v02_batch5_impl_a/REPORT.md`. "Claude" = chosen by the implementing agent, not yet approved
by the lead. Newest last. At most 2 processes on the shared CPU.

Note: another branch (`v02-info-search`) is changing how the reference search values information-gathering
moves. Everything here uses the current repaired search; results that involve paid information (levies in
Scionwood Fair, consults in Crossways Almanac) may change with that fix.

## Design-stage decisions (before any game was played)

| date | decision | why | status |
|---|---|---|---|
| 2027-01-01 | **Ransom Assize: the judge's revision applied as the design-stage change** (not the post-filter revision): rows capped at N/2+6 (a hostage that would enter a full row enters the other row instead, at a random gap; the design names the cap, not what happens at it) and writs cite only crossings with at least MINR members in each row at issue time. MINR = ceil(B/3): 3 at B = 9 (the judge's number); at load 0 (B = 5) two rows cannot both hold 3 of 5, so 2. | Judge (batch 5). The cap also guarantees every send has ≥ 2 choices (no forced decisions). | Claude (interpretation) |
| 2027-01-01 | **Ransom Assize loads** (T turns, A min age, D delay; N, B as designed): load 0 N32 B5 T40 A6 D5; load 1 N48 B9 T190 A18 D12; load 2 N56 B9 T366 A36 D16; load 3 N64 B9 T730 A70 D20. Exact Qwen2.5 (greedy self-play): ~5.6k / 32.0k (T184; T190 ≈ 33k) / 64.8k / 132k. The design's T (250/500/1000) gives 44k at load 1 (Qwen counts these digit lists at 2.03 × chars/4). A and D scaled with T (A ≈ T/10 as designed). Lossless ledger (aids text) = 21% of the history (6.8k / 13.7k / 27.5k Qwen). | Token targets 32k / 64k / 128k. | Claude |
| 2027-01-01 | **Ransom Assize sampler and summary:** full memory exact (unshown opponent-born rolls uniform 1-4; all else public; opponent's private lines and chance outcomes rewritten). Forgotten crossing = uniform B-subset (its remembered witness kept); rulings not used as constraints (approximation, as the design's partial view). Summary: streaming, no foresight (citations are random): a crossing is one unit, lightest unpinned dropped first (ties oldest), pinned while cited by a pending writ if still held; valid shown ranks kept last. Heuristic for the search: score + pending writs (soft majority, witness doubling, discounted by due time) + a linear custody value of every unhooded crossing (per-hostage weight sums). | Design's sampler; a summary without foresight (Belady would need the random citations in advance). | Claude |
| 2027-01-01 | **Scionwood Fair: rules as designed** (ACCEPT, no revision). Choices: no plot → automatic rest; no Fair target → automatic stop; a tile or Fair row with a single legal plot applies it at once (no one-option decisions). Loads (rows R × 8 plots, N seasons, maturity 12, Fairs every 10 from 40): load 0 as designed (4 × 6, N 30, M 6, Fairs 12/18/24/30); load 1 R12 N110 (8 Fairs); load 2 R18 N150 (12 Fairs); load 3 R20 N250 (22 Fairs). Exact Qwen2.5: 32.7k / 66.5k / 128k (design sizes 14 × 110 give 37k: Qwen 2.1 × chars/4). Lossless ledger = 46% of the history (14.9k / 30.5k / 59.9k). | Token targets; even Fair counts keep the Fair lead balanced at loads 1 and 3 (load 2 also even). | Claude |
| 2027-01-01 | **Scionwood Fair sampler:** the unknowns are the opponent's current unrevealed scions (every ended epoch was shown). Full memory exact: per row, all assignments consistent with every flight total are enumerated (numpy forward filtering by plot, cached and extended as flights arrive; cap 200k rows by uniform subsampling, counted); saplings and hand uniform. Forgetful worlds: true occupancy from the first fully remembered season SC, synthetic before (trees mature at SC with uniform planting seasons, their epoch at SC throughout); forgotten flights get uniform geometry drawn lazily when a Fair needs them; inference only from remembered flights and reveals. Summary: orchard events and reveals first, flights dropped oldest first. Heuristic: score + per-tree expected crop value from current neighbours' compatibility × flight probability, × min(1, 0.35 × Fairs left); saplings 0.6; levy exposure 0.3. | Design's sampler (exact row sets) plus a cheap lazy history for forgetful views. | Claude |

## Pre-registration: cheap screen (written and committed before any screen game)

| date | decision | why | status |
|---|---|---|---|
| 2027-01-01 | **Screen, per game (memory games A's screen unchanged):** load 0: greedy vs gmcts:50 (n = 8), lfmcts:20 all vs k0 (12), random vs gmcts:50 (4), gmcts:100 vs gmcts:10 (8); load 1: lfmcts:20 all vs k0 (4); all specs `:w8:t0.08:rel`; mirrored pairs, seeds 0.. . First-player score pooled per load. The screen is informational: no game passes or fails on it; it decides which filters to run first and catches broken games. | Same as memory games A; cheap. | Claude |
| 2027-01-01 | **Full filter programme: pre-registered separately after the screen and before any filter game** (with a CPU-hour estimate from measured costs). | Costs are needed first. | Claude |
