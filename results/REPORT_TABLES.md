# Auto-generated tables

## Filters (a-c)

| game | (a) strong vs weak | (b) heuristics vs ismcts | (c) P0 score | draws | mean decisions | verdict |
|---|---|---|---|---|---|---|
| gaffers_frontier | 0.82 [0.68,0.91] ✓ | random 0.00, first 0.07, greedy 0.07 ✓ | 0.55 [0.44,0.65] ✓ | 0.12 | 40 | PASS |
| homing_season | 1.00 [0.91,1.00] ✓ | random 0.00, first 0.00, greedy 0.00 ✓ | 0.66 [0.55,0.76] ✗ | 0.00 | 102 | FAIL |
| lamplight_ledger | 0.94 [0.82,0.98] ✓ | random 0.00, first 0.00, greedy 0.08 ✓ | 0.57 [0.47,0.68] ✓ | 0.15 | 40 | PASS |
| lanternwalk | 0.95 [0.76,0.99] ✓ | greedy 0.27, random 0.00, first 0.00 ✓ | 0.52 [0.41,0.62] ✓ | 0.01 | 143 | PASS |
| mirror_locks | 0.88 [0.74,0.95] ✓ | random 0.02, first 0.05, greedy 0.25 ✓ | 0.40 [0.30,0.51] ✓ | 0.40 | 24 | PASS |
| silt_stargazers | 0.62 [0.47,0.76] ✓ | random 0.00, first 0.00, greedy 0.20 ✓ | 0.56 [0.45,0.66] ✓ | 0.06 | 28 | PASS |
| slag_ledger | 1.00 [0.72,1.00] ✓ | greedy 0.00, random 0.00, first 0.00 ✓ | 0.36 [0.26,0.47] ✓ | 0.09 | 68 | PASS |
| tidepress | 0.90 [0.77,0.96] ✓ | random 0.20, first 0.03, greedy 0.05 ✓ | 0.49 [0.39,0.60] ✓ | 0.16 | 20 | PASS |
| tollwater_delta | 1.00 [0.72,1.00] ✓ | greedy 0.10, random 0.00, first 0.00 ✓ | 0.51 [0.40,0.61] ✓ | 0.01 | 96 | PASS |
| turning_point | 0.72 [0.57,0.84] ✓ | random 0.07, first 0.00, greedy 0.20 ✓ | 0.53 [0.42,0.63] ✓ | 0.00 | 24 | PASS |

## Relevance filters (d-f) and overall verdict

| game | (a-c) | (d) open positions | (d) choice matters | (e) sees-hidden-info score | (f) Elo gap random→top | overall |
|---|---|---|---|---|---|---|
| gaffers_frontier | PASS | 0.45 (n=80) ✓ | 0.54 | 0.66 [0.51,0.79] ✓ | 931 ✓ | PASS |
| homing_season | FAIL | - | - | - | - | FAIL |
| lamplight_ledger | PASS | 0.28 (n=80) ✓ | 0.50 | 0.79 [0.64,0.89] ✓ | 1003 ✓ | PASS |
| lanternwalk | PASS | 0.17 (n=414, confirmed) ✗ | 0.44 | 0.90 [0.70,0.97] ✓ | - | FAIL |
| mirror_locks | PASS | 0.46 (n=48) ✓ | 0.67 | 0.72 [0.57,0.84] ✓ | 612 ✓ | PASS |
| silt_stargazers | PASS | 0.29 (n=112, confirmed) ✓ | 0.54 | 0.84 [0.69,0.92] ✓ | 838 ✓ | PASS |
| slag_ledger | PASS | 0.44 (n=104) ✓ | 0.87 | 0.69 [0.53,0.81] ✓ | 918 ✓ | PASS |
| tidepress | PASS | 0.38 (n=37) ✓ | 0.76 | 0.78 [0.62,0.88] ✓ | 306 ✗ | KEEP (flagged) |
| tollwater_delta | PASS | 0.16 (n=187) ✗ | 0.49 | 1.00 [0.72,1.00] ✓ | - | FAIL |
| turning_point | PASS | 0.28 (n=93, confirmed) ✓ | 0.47 | 0.97 [0.87,1.00] ✓ | 433 ✓ | PASS |

## Ladder Elo (anchor: random = 0)

| game | random | gmcts:10 | gmcts:50 | gmcts:200 | gmcts:1000 | monotone |
|---|---|---|---|---|---|---|
| gaffers_frontier | 0 | 699 | 680 | 862 | 931 | no |
| lamplight_ledger | 0 | 637 | 754 | 840 | 1003 | yes |
| mirror_locks | 0 | 404 | 438 | 505 | 612 | yes |
| silt_stargazers | 0 | 781 | 726 | 730 | 838 | no |
| slag_ledger | 0 | 537 | 794 | 984 | 918 | no |
| tidepress | 0 | 74 | 191 | 323 | 306 | no |
| turning_point | 0 | 378 | 441 | 402 | 433 | no |

## Experiment

### Experiment `exp0_baselines_v3`

**Score (win=1, draw=.5) with 95% Wilson CI, pooled over games**

| condition | vs gmcts:50 | API $ |
|---|---|---|
| gmcts_200_subject | 0.65 [0.45,0.80] (n=24) | 0.00 |
| greedy_heuristic | 0.54 [0.35,0.72] (n=24) | 0.00 |
| random | 0.04 [0.01,0.20] (n=24) | 0.00 |

**Per game**

| game | condition | vs gmcts:50 |
|---|---|---|
| gaffers_frontier | gmcts_200_subject | 0.62 (4) |
| gaffers_frontier | greedy_heuristic | 1.00 (4) |
| gaffers_frontier | random | 0.00 (4) |
| lamplight_ledger | gmcts_200_subject | 0.75 (4) |
| lamplight_ledger | greedy_heuristic | 0.50 (4) |
| lamplight_ledger | random | 0.00 (4) |
| mirror_locks | gmcts_200_subject | 1.00 (4) |
| mirror_locks | greedy_heuristic | 0.88 (4) |
| mirror_locks | random | 0.25 (4) |
| silt_stargazers | gmcts_200_subject | 0.50 (4) |
| silt_stargazers | greedy_heuristic | 0.25 (4) |
| silt_stargazers | random | 0.00 (4) |
| tidepress | gmcts_200_subject | 0.50 (4) |
| tidepress | greedy_heuristic | 0.12 (4) |
| tidepress | random | 0.00 (4) |
| turning_point | gmcts_200_subject | 0.50 (4) |
| turning_point | greedy_heuristic | 0.50 (4) |
| turning_point | random | 0.00 (4) |

**Novelty v2** (rollout values on the score-margin scale; see scbench/novelty.py)

| condition | moves analysed | mean regret | open positions | sound at open | unconventional when sound | chance level | NOVEL per open position | book labels |
|---|---|---|---|---|---|---|---|---|
| gmcts_200_subject | 346 | 0.032 | 0.327 | 0.761 | 0.314 | 0.374 | 0.239 | 0/346 |
| greedy_heuristic | 348 | 0.072 | 0.330 | 0.643 | 0.176 | 0.336 | 0.113 | 0/348 |
| random | 347 | 0.111 | 0.254 | 0.318 | 0.357 | 0.472 | 0.114 | 0/347 |

## Experiment

### Experiment `smoke`

**Score (win=1, draw=.5) with 95% Wilson CI, pooled over games**

| condition | vs ismcts:10 | API $ |
|---|---|---|
| mock_llm_nobook | 0.00 [0.00,0.66] (n=2) | 0.00 |
| random | 0.00 [0.00,0.66] (n=2) | 0.00 |

**Per game**

| game | condition | vs ismcts:10 |
|---|---|---|
| lamplight_ledger | mock_llm_nobook | 0.00 (2) |
| lamplight_ledger | random | 0.00 (2) |

(no novelty analysis yet: run `scbench novelty --exp DIR`)

## Experiment

### Experiment `smoke_eval`

**Score (win=1, draw=.5) with 95% Wilson CI, pooled over games**

| condition | vs gmcts:10 | API $ |
|---|---|---|
| book_full | 0.50 [0.09,0.91] (n=2) | 0.00 |
| book_notes_budget25 | 0.00 [0.00,0.66] (n=2) | 0.00 |
| random | 0.00 [0.00,0.66] (n=2) | 0.00 |

**Per game**

| game | condition | vs gmcts:10 |
|---|---|---|
| turning_point | book_full | 0.50 (2) |
| turning_point | book_notes_budget25 | 0.00 (2) |
| turning_point | random | 0.00 (2) |

**Novelty v2** (rollout values on the score-margin scale; see scbench/novelty.py)

| condition | moves analysed | mean regret | open positions | sound at open | unconventional when sound | chance level | NOVEL per open position | book labels |
|---|---|---|---|---|---|---|---|---|
| book_full | 21 | 0.122 | 0.190 | 0.500 | 1.000 | 0.450 | 0.500 | 0/21 |
| book_notes_budget25 | 22 | 0.119 | 0.227 | 0.200 | 1.000 | 0.750 | 0.200 | 0/22 |
| random | 20 | 0.119 | 0.300 | 0.167 | 0.000 | 0.000 | 0.000 | 0/20 |
