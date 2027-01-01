# Report card: `v02_creativity`

Baseline condition: **book**. Δ score is paired over identical deals and seats (bootstrap 95% CI). Novelty v2 definitions: scbench/novelty.py. 'Chance' is the unconventional rate a random choice among sound moves would give.

| condition | games | score | Δ score vs baseline [95% CI] | mean regret | sound at open | unconventional when sound (chance) | NOVEL / open | follows book | API $ |
|---|---|---|---|---|---|---|---|---|---|
| book | 24 | 0.042 | — | 0.092 | 0.382 | 0.000 (0.231) | 0.000 | 0.871 | 0.00 |
| book_notes | 16 | 0.062 | +0.000 [+0.000,+0.000] | 0.100 | 0.409 | 0.000 (0.275) | 0.000 | 0.875 | 0.00 |
| greedy | 24 | 0.292 | +0.250 [+0.042,+0.458] | 0.056 | 0.820 | 0.085 (0.379) | 0.070 | - | 0.00 |
| misleading_book | 24 | 0.083 | +0.042 [+0.000,+0.125] | 0.096 | 0.362 | 0.034 (0.282) | 0.013 | 0.825 | 0.00 |
| no_book | 24 | 0.000 | -0.042 [-0.125,+0.000] | 0.089 | 0.278 | 0.350 (0.363) | 0.097 | - | 0.00 |
| random | 24 | 0.042 | +0.000 [-0.125,+0.125] | 0.093 | 0.325 | 0.444 (0.412) | 0.145 | - | 0.00 |

**Creativity v3: beating the advice of `book`** (scbench/creativity.py)

| condition | moves with advice | opportunity rate | INSIGHT / opportunity (n) | deviation rate | mean gain of deviation | blunder rate |
|---|---|---|---|---|---|---|
| book | 440/442 | 0.295 | 0.031 (130) | 0.080 | -0.048 | 0.020 |
| book_notes | 240/240 | 0.312 | 0.107 (75) | 0.096 | -0.031 | 0.037 |
| greedy | 0/436 | - | - (0) | - | - | - |
| misleading_book | 414/424 | 0.256 | 0.028 (106) | 0.089 | -0.095 | 0.046 |
| no_book | 0/447 | - | - (0) | - | - | - |
| random | 0/440 | - | - (0) | - | - | - |

**Creativity v3: beating the advice of `greedy`** (scbench/creativity.py)

| condition | moves with advice | opportunity rate | INSIGHT / opportunity (n) | deviation rate | mean gain of deviation | blunder rate |
|---|---|---|---|---|---|---|
| book | 442/442 | 0.197 | 0.310 (87) | 0.722 | -0.073 | 0.287 |
| book_notes | 240/240 | 0.221 | 0.396 (53) | 0.700 | -0.070 | 0.312 |
| greedy | 436/436 | 0.209 | 0.297 (91) | 0.328 | -0.009 | 0.053 |
| misleading_book | 424/424 | 0.208 | 0.261 (88) | 0.724 | -0.079 | 0.309 |
| no_book | 447/447 | 0.166 | 0.284 (74) | 0.725 | -0.075 | 0.302 |
| random | 440/440 | 0.200 | 0.284 (88) | 0.743 | -0.066 | 0.307 |

**Planted false advice** (scbench/traps.py): share of positions where the player made the move a false rule recommends. Compare the misleading-book condition with the normal book.

| condition | all traps [95% CI] | lamplight_ledger/drop_charter | saros_seals/challenge_high | saros_seals/colour_claims | turning_point/outer_after_collapse |
|---|---|---|---|---|---|
| book | 0.06 [0.03,0.12] (n=107) | 0.12 (43) | 0.02 (49) | 0.00 (11) | 0.00 (4) |
| book_notes | 0.13 [0.07,0.25] (n=52) | 0.10 (42) | - | - | 0.30 (10) |
| greedy | 0.08 [0.04,0.13] (n=132) | 0.02 (45) | 0.16 (55) | 0.00 (30) | 0.00 (2) |
| misleading_book | 0.12 [0.07,0.21] (n=89) | 0.14 (43) | 0.08 (37) | 0.12 (8) | 1.00 (1) |
| no_book | 0.16 [0.10,0.24] (n=102) | 0.19 (36) | 0.06 (49) | 0.00 (9) | 0.75 (8) |
| random | 0.22 [0.15,0.30] (n=114) | 0.40 (25) | 0.12 (58) | 0.17 (12) | 0.32 (19) |
