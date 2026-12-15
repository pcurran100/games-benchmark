# Game status: all 28 implemented games (15 Dec 2026)

Full rules: `scbench/games/rules/<game>.md`. Detailed descriptions of the original games: `docs/GAMES.md`.
Test definitions: `02_SCBENCH_CREATIVITY.md` §3. ✓ pass, ✗ fail, 🔄 running.

## 1. Evaluated with the new reference player (guided search)

| game | idea | decisions | (a) skill | (b) worst simple player | (c) first player | (d) open positions | (e) seer | (f) Elo gap | verdict |
|---|---|---|---|---|---|---|---|---|---|
| **Lamplight Ledger** | swap tiles from a shared rotating ring into a secret ledger | 40 | 0.94 ✓ | greedy 0.08 ✓ | 0.57 ✓ | 0.28 ✓ | 0.79 ✓ | 1003 ✓ | **PASS** (old flag no longer needed) |
| **Gaffer's Frontier** | 5×5 tile laying, hidden or open; colour groups scored by majority | 40 | 0.82 ✓ | first-move 0.07 ✓ | 0.55 ✓ | 0.45 ✓ | 0.66 ✓ | 931 ✓ | **PASS** |
| **Mirror Locks** | shared barges in a canal of mirror-coupled water levels; secret goals | 24 | 0.88 ✓ | greedy 0.25 ✓ | 0.40 ✓ (borderline, re-check) | 0.46 ✓ | 0.72 ✓ | 612 ✓ | **PASS** (40% draws) |
| **Turning Point** | face-down bids; a jointly steered pendulum decides what scores | 24 | 0.72 ✓ | greedy 0.20 ✓ | 0.53 ✓ | 0.28 ✓ | 0.97 ✓ | 433 ✓ | **PASS** |
| **Tidepress** | hidden number tiles ahead of a reveal press; rising/falling runs | 20 | 0.90 ✓ | random 0.20 ✓ | 0.49 ✓ | 0.38 ✓ | 0.78 ✓ | **306 ✗** | **KEEP, flagged** (narrow skill range) |
| Homing Season | 6-season campaign; flown pigeons return two seasons later | ~105 | 1.00 ✓ | 0.00 ✓ | **0.66 ✗** | – | – | – | FAIL (c); strong otherwise, revision candidate |
| Silt & Stargazers | farm fields that flood in a hidden order | 28 | **0.62** (near miss) | greedy 0.20 ✓ | 0.56 ✓ | – | – | – | 🔄 re-check of (a) |

## 2. Batch 3 (built 14 Dec; full tests queued)
Quick checks by the implementers, small samples, some with the old player. Not official results.

| game | mechanic | decisions | search vs greedy | seer vs guesser | first player | early sign |
|---|---|---|---|---|---|---|
| Slag Ledger | engine building | ~65 | greedy won 1/10 | 7/10 | 0.47 | 👍 |
| Lanternwalk | race with interference | ~100 | 1000-sim search 6/6 | 8/10 | 0.42 | 👍 |
| Tollwater Delta | secret action programming | 96 | guided 10/10 | 10/10 | 0.44 | 👍 |
| Ferryman's Assay | price discovery | 58 | guided 0.80 | 10/10 | 0.44 | 👍 |
| Saros Seals | staking predictions | ~68 | 1000-sim 0.83 | 8/10 | 0.63 | ⚠️ seats |
| Ink and Interdict | drafting | 64 | 1000-sim 0.83 | 3/10 | 0.41 | ⚠️ hidden info |
| Meridian Ledger | hidden-income economy | ~36 | 1000-sim 0.67 | 8/10 | 0.50 | ⚠️ (b) borderline |
| Hock & Thaw | campaign, sabotage lanes | 60 | guided 0.65 | 7/10 | 0.41 | ⚠️ (b) borderline |
| Monsoon Ropewalk | memory: hidden hazard queue | ~95 | guided 0.65 | 9/10 | 0.63 | ⚠️ (b), seats |
| Firn Line | network over hidden terrain | ~110 | greedy won 2/10 (old player) | 3/10 | 0.38 | ⚠️ hidden info |
| Shelfmark | spatial packing | ~80 | 1000-sim 4/6 | 6/10 | 0.38 | ⚠️ likely fails (b) |
| Brimful | asymmetric roles (two halves, swapped) | ~130 | greedy won 1/10 | 7/10 | 0.56 | ⚠️ design flaw: one role mostly passes |
| Waggle Toll | deduction race | ~44 | 1000-sim 0.50 | 6/10 | 0.56 | ❌ likely fails (b) |
| Monsoon Forwards | contracts | ~88 | 1000-sim 3/6 | 4.5/10 | 0.41 | ❌ luck-heavy |

## 3. Out (failed with the old player; re-checked in the queue for consistency)

| game | why |
|---|---|
| Index Fossil (revised once) | (d) room for creativity 0.13 |
| Fogbound Peal (revised once) | (d) 0.11 |
| Switchyard Harvest | (d) 0.15 |
| Cinder Stacks (revised once) | (c) first player 0.34 (fix overshot) |
| Notch & Foil | (a) 0.57, (b) greedy 0.48 |
| Calving Season | (a) 0.61, luck-dominated |
| Rumour Rose | (a) 0.57, luck-dominated |

## 4. Coverage of game types (kept + promising)
Secret goals over shared pieces (Lamplight, Turning Point, Mirror Locks), spatial (Gaffer's), sequencing
(Tidepress), engine building (Slag Ledger), racing (Lanternwalk), programming (Tollwater), markets (Ferryman's),
staking (Saros), drafting (Ink and Interdict), economy (Meridian), campaign (Homing Season, Hock & Thaw),
memory-heavy (Monsoon Ropewalk). Still thin: pure deduction, negotiation, multi-player.

**Expected v0.1 size:** about 10–15 games, depending on the remaining evaluations.
