# Report card: `smoke_eval`

Baseline condition: **book_full**. Δ score is paired over identical deals and seats (bootstrap 95% CI). Novelty v2 definitions: scbench/novelty.py. 'Chance' is the unconventional rate a random choice among sound moves would give.

| condition | games | score | Δ score vs baseline [95% CI] | mean regret | sound at open | unconventional when sound (chance) | NOVEL / open | follows book | API $ |
|---|---|---|---|---|---|---|---|---|---|
| book_full | 2 | 0.500 | — | 0.122 | 0.500 | 1.000 (0.450) | 0.500 | - | 0.00 |
| book_notes_budget25 | 2 | 0.000 | -0.500 [-1.000,+0.000] | 0.119 | 0.200 | 1.000 (0.750) | 0.200 | - | 0.00 |
| random | 2 | 0.000 | -0.500 [-1.000,+0.000] | 0.119 | 0.167 | 0.000 (0.000) | 0.000 | - | 0.00 |
