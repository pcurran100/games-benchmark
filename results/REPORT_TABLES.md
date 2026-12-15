# Auto-generated tables

## Filters (a-c)

| game | (a) strong vs weak | (b) heuristics vs ismcts | (c) P0 score | draws | mean decisions | verdict |
|---|---|---|---|---|---|---|
| calving_season | 0.61 [0.46,0.75] ✗ | random 0.03, first 0.00, greedy 0.15 ✓ | 0.53 [0.42,0.63] ✓ | 0.00 | 20 | FAIL |
| cinder_stacks | 0.78 [0.62,0.88] ✓ | random 0.00, first 0.00, greedy 0.33 ✓ | 0.34 [0.24,0.45] ✗ | 0.00 | 17 | FAIL |
| fogbound_peal | 0.76 [0.61,0.87] ✓ | random 0.00, first 0.03, greedy 0.37 ✗ | 0.50 [0.39,0.61] ✓ | 0.05 | 36 | FAIL |
| gaffers_frontier | 0.86 [0.72,0.94] ✓ | random 0.00, first 0.00, greedy 0.23 ✓ | 0.53 [0.42,0.64] ✓ | 0.06 | 40 | PASS |
| index_fossil | 0.89 [0.75,0.95] ✓ | random 0.00, first 0.00, greedy 0.17 ✓ | 0.53 [0.42,0.63] ✓ | 0.15 | 39 | PASS |
| lamplight_ledger | 0.91 [0.79,0.97] ✓ | random 0.00, first 0.00, greedy 0.08 ✓ | 0.46 [0.35,0.56] ✓ | 0.06 | 40 | PASS |
| mirror_locks | 0.96 [0.85,0.99] ✓ | random 0.03, first 0.03, greedy 0.35 (confirmed, n=60) ✓ | 0.51 [0.40,0.62] ✓ | 0.25 | 24 | PASS |
| notch_foil | 0.57 [0.42,0.71] ✗ | random 0.07, first 0.35, greedy 0.48 ✗ | 0.53 [0.42,0.63] ✓ | 0.03 | 24 | FAIL |
| rumour_rose | 0.57 [0.42,0.71] ✗ | random 0.23, first 0.27, greedy 0.27 ✓ | 0.50 [0.39,0.61] ✓ | 0.00 | 19 | FAIL |
| silt_stargazers | 0.72 [0.57,0.84] ✓ | random 0.00, first 0.00, greedy 0.32 ✓ | 0.57 [0.47,0.68] ✓ | 0.07 | 28 | PASS |
| switchyard_harvest | 0.95 [0.83,0.99] ✓ | random 0.00, first 0.00, greedy 0.28 ✓ | 0.55 [0.44,0.65] ✓ | 0.07 | 38 | PASS |
| tidepress | 0.78 [0.62,0.88] ✓ | random 0.22, first 0.03, greedy 0.20 ✓ | 0.49 [0.39,0.60] ✓ | 0.24 | 20 | PASS |
| turning_point | 0.78 [0.62,0.88] ✓ | random 0.07, first 0.00, greedy 0.27 ✓ | 0.54 [0.43,0.64] ✓ | 0.00 | 24 | PASS |

## Relevance filters (d-f) and overall verdict

| game | (a-c) | (d) open positions | (d) choice matters | (e) sees-hidden-info score | (f) Elo gap random→top | overall |
|---|---|---|---|---|---|---|
| calving_season | FAIL | - | - | - | - | FAIL |
| cinder_stacks | FAIL | - | - | - | - | FAIL |
| fogbound_peal | FAIL | - | - | - | - | FAIL |
| gaffers_frontier | PASS | 0.40 (n=80) ✓ | 0.51 | 0.62 [0.51,0.72] (n=80, confirmed) ✓ | 1122 ✓ | PASS |
| index_fossil | PASS | 0.13 (n=78) ✗ | 0.36 | 0.95 [0.83,0.99] ✓ | 802 ✓ | FAIL |
| lamplight_ledger | PASS | 0.19 (n=160, confirmed) ✗ | 0.40 | 0.68 [0.52,0.80] ✓ | 951 ✓ | KEEP (flagged) |
| mirror_locks | PASS | 0.42 (n=48) ✓ | 0.65 | 0.74 [0.58,0.85] ✓ | 825 ✓ | PASS |
| notch_foil | FAIL | - | - | - | - | FAIL |
| rumour_rose | FAIL | - | - | - | - | FAIL |
| silt_stargazers | PASS | 0.30 (n=56) ✓ | 0.75 | 0.76 [0.61,0.87] ✓ | 630 ✓ | PASS |
| switchyard_harvest | PASS | 0.15 (n=137, confirmed) ✗ | 0.62 | 0.75 [0.60,0.86] ✓ | - | FAIL |
| tidepress | PASS | 0.47 (n=36) ✓ | 0.83 | 0.78 [0.62,0.88] ✓ | 351 ✗ | KEEP (flagged) |
| turning_point | PASS | 0.29 (n=45) ✓ | 0.56 | 0.94 [0.82,0.98] ✓ | 632 ✓ | PASS |

## Ladder Elo (anchor: random = 0)

| game | random | ismcts:10:h | ismcts:50:h | ismcts:200:h | ismcts:1000:h | monotone |
|---|---|---|---|---|---|---|
| gaffers_frontier | 0 | 330 | 499 | 795 | 1122 | yes |
| index_fossil | 0 | 122 | 262 | 557 | 802 | yes |
| lamplight_ledger | 0 | 212 | 539 | 699 | 951 | yes |
| mirror_locks | 0 | 182 | 402 | 589 | 825 | yes |
| silt_stargazers | 0 | 220 | 521 | 517 | 630 | no |
| tidepress | 0 | 17 | 121 | 244 | 351 | yes |
| turning_point | 0 | 311 | 481 | 463 | 632 | no |

## Experiment

### Experiment `exp0_baselines_v2`

**Score (win=1, draw=.5) with 95% Wilson CI, pooled over games**

| condition | vs ismcts:50:h | vs ismcts:200:h | API $ |
|---|---|---|---|
| greedy_heuristic | 0.53 [0.31,0.73] (n=18) | 0.50 [0.29,0.71] (n=18) | 0.00 |
| ismcts_200h_subject | 0.61 [0.39,0.80] (n=18) | 0.39 [0.20,0.61] (n=18) | 0.00 |
| random | 0.11 [0.03,0.33] (n=18) | 0.06 [0.01,0.26] (n=18) | 0.00 |

**Per game**

| game | condition | vs ismcts:50:h | vs ismcts:200:h |
|---|---|---|---|
| mirror_locks | greedy_heuristic | 0.67 (6) | 0.67 (6) |
| mirror_locks | ismcts_200h_subject | 0.83 (6) | 0.33 (6) |
| mirror_locks | random | 0.17 (6) | 0.00 (6) |
| silt_stargazers | greedy_heuristic | 0.58 (6) | 0.50 (6) |
| silt_stargazers | ismcts_200h_subject | 0.50 (6) | 0.17 (6) |
| silt_stargazers | random | 0.00 (6) | 0.17 (6) |
| turning_point | greedy_heuristic | 0.33 (6) | 0.33 (6) |
| turning_point | ismcts_200h_subject | 0.50 (6) | 0.67 (6) |
| turning_point | random | 0.17 (6) | 0.00 (6) |

**Novelty v2** (rollout values on the score-margin scale; see scbench/novelty.py)

| condition | moves analysed | mean regret | open positions | sound at open | unconventional when sound | chance level | NOVEL per open position | book labels |
|---|---|---|---|---|---|---|---|---|
| greedy_heuristic | 456 | 0.089 | 0.287 | 0.641 | 0.202 | 0.323 | 0.130 | 0/456 |
| ismcts_200h_subject | 443 | 0.052 | 0.309 | 0.715 | 0.296 | 0.385 | 0.212 | 0/443 |
| random | 447 | 0.155 | 0.235 | 0.352 | 0.432 | 0.449 | 0.152 | 0/447 |
