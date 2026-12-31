# Report card: `kaggle_shakedown`

Baseline condition: **book_full**. Δ score is paired over identical deals and seats (bootstrap 95% CI). Novelty v2 definitions: scbench/novelty.py. 'Chance' is the unconventional rate a random choice among sound moves would give.

| condition | games | score | Δ score vs baseline [95% CI] | mean regret | sound at open | unconventional when sound (chance) | NOVEL / open | follows book | API $ |
|---|---|---|---|---|---|---|---|---|---|
| book_full | 24 | 0.167 | — | 0.092 | 0.378 | 0.323 (0.340) | 0.122 | - | 0.00 |
| kv_snapkv50 | 24 | 0.167 | +0.000 [-0.125,+0.125] | 0.089 | 0.382 | 0.324 (0.318) | 0.124 | - | 0.00 |
| no_book | 24 | 0.083 | -0.083 [-0.250,+0.083] | 0.093 | 0.341 | 0.433 (0.343) | 0.148 | - | 0.00 |
| random | 24 | 0.000 | -0.167 [-0.333,-0.042] | 0.096 | 0.360 | 0.355 (0.357) | 0.128 | - | 0.00 |
