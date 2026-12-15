# Auto-generated tables

## Filters

| game | (a) strong vs weak | (b) heuristics vs ismcts | (c) P0 score | draws | mean decisions | verdict |
|---|---|---|---|---|---|---|
| calving_season | 0.61 [0.46,0.75] ✗ | random 0.03, first 0.00, greedy 0.15 ✓ | 0.53 [0.42,0.63] ✓ | 0.00 | 20 | FAIL |
| cinder_stacks | 0.75 [0.60,0.86] ✓ | random 0.00, first 0.00, greedy 0.20 ✓ | 0.68 [0.57,0.77] ✗ | 0.00 | 17 | FAIL |
| index_fossil | 0.94 [0.82,0.98] ✓ | random 0.03, first 0.00, greedy 0.40 ✗ | 0.49 [0.39,0.60] ✓ | 0.11 | 39 | FAIL |
| lamplight_ledger | 0.91 [0.79,0.97] ✓ | random 0.00, first 0.00, greedy 0.08 ✓ | 0.46 [0.35,0.56] ✓ | 0.06 | 40 | PASS |
| mirror_locks | 0.96 [0.85,0.99] ✓ | random 0.05, first 0.02, greedy 0.38 ✗ | 0.51 [0.40,0.62] ✓ | 0.25 | 24 | PASS |
| rumour_rose | 0.57 [0.42,0.71] ✗ | random 0.23, first 0.27, greedy 0.27 ✓ | 0.50 [0.39,0.61] ✓ | 0.00 | 19 | FAIL |
| silt_stargazers | 0.72 [0.57,0.84] ✓ | random 0.00, first 0.00, greedy 0.32 ✓ | 0.57 [0.47,0.68] ✓ | 0.07 | 28 | PASS |
| tidepress | 0.78 [0.62,0.88] ✓ | random 0.22, first 0.03, greedy 0.20 ✓ | 0.49 [0.39,0.60] ✓ | 0.24 | 20 | PASS |
| turning_point | 0.78 [0.62,0.88] ✓ | random 0.07, first 0.00, greedy 0.27 ✓ | 0.54 [0.43,0.64] ✓ | 0.00 | 24 | PASS |

## Ladder Elo (anchor: random = 0)

| game | random | ismcts:10:h | ismcts:50:h | ismcts:200:h | ismcts:1000:h | monotone |
|---|---|---|---|---|---|---|
| lamplight_ledger | 0 | 212 | 539 | 699 | 951 | yes |
| tidepress | 0 | 17 | 121 | 244 | 351 | yes |

## Experiment

### Experiment `exp0_baselines`

**Score (win=1, draw=.5) with 95% Wilson CI, pooled over games**

| condition | vs ismcts:50:h | vs ismcts:200:h | API $ |
|---|---|---|---|
| greedy_heuristic | 0.28 [0.12,0.51] (n=18) | 0.28 [0.12,0.51] (n=18) | 0.00 |
| ismcts_200h_subject | 0.58 [0.36,0.78] (n=18) | 0.64 [0.41,0.82] (n=18) | 0.00 |
| random | 0.08 [0.02,0.29] (n=18) | 0.17 [0.06,0.39] (n=18) | 0.00 |

**Per game**

| game | condition | vs ismcts:50:h | vs ismcts:200:h |
|---|---|---|---|
| lamplight_ledger | greedy_heuristic | 0.17 (6) | 0.50 (6) |
| lamplight_ledger | ismcts_200h_subject | 0.50 (6) | 0.50 (6) |
| lamplight_ledger | random | 0.00 (6) | 0.00 (6) |
| tidepress | greedy_heuristic | 0.50 (6) | 0.17 (6) |
| tidepress | ismcts_200h_subject | 0.58 (6) | 0.58 (6) |
| tidepress | random | 0.25 (6) | 0.33 (6) |
| turning_point | greedy_heuristic | 0.17 (6) | 0.17 (6) |
| turning_point | ismcts_200h_subject | 0.67 (6) | 0.83 (6) |
| turning_point | random | 0.00 (6) | 0.17 (6) |

**Move quality and novelty** (eps=0.1 value units on [-1,1], tau=0.1 policy prob)

| condition | moves | mean regret | value-preserving | surprising (p<tau) | VP & surprising | labelled | follows book | off-book | NOVEL (VP & surpr. & off-book) | fallbacks |
|---|---|---|---|---|---|---|---|---|---|---|
| greedy_heuristic | 500 | 0.159 | 0.578 | 0.240 | 0.040 | 0 | - | - | - | 0 |
| ismcts_200h_subject | 485 | 0.092 | 0.709 | 0.146 | 0.039 | 0 | - | - | - | 0 |
| random | 484 | 0.223 | 0.461 | 0.287 | 0.017 | 0 | - | - | - | 0 |
