Lossless size L (median end-of-game in-game estimate, original runs) and 25% budgets:

| game | L (Qwen est.) | budget B = round(0.25 L) |
|---|---|---|
| firn_long_1 | 1208 | 302 |
| firn_long_2 | 2066 | 516 |
| firn_long_3 | 3938 | 984 |
| waggle_long_1 | 1248 | 312 |
| waggle_long_2 | 2400 | 600 |
| waggle_long_3 | 4800 | 1200 |

| game | test | score of A | 95% CI | n | rule | verdict | min/game (median) |
|---|---|---|---|---|---|---|---|
| firn_long_1 | (a) gmcts:100 vs gmcts:10 | 0.667 | 0.47-0.82 | 24 | >= 0.65, CI > 0.5 | FAIL (near) | 5.9 |
| firn_long_1 | ↳ earlier run (n=8) | 0.500 | 0.22-0.78 | 8 | | not used to decide | |
| firn_long_1 | ↳ pooled, information only | 0.625 | 0.45-0.77 | 32 | | not used to decide | |
| waggle_long_1 | (a) gmcts:100 vs gmcts:10 | 0.583 | 0.39-0.76 | 24 | >= 0.65, CI > 0.5 | FAIL | 3.3 |
| waggle_long_1 | ↳ earlier run (n=8) | 0.625 | 0.31-0.86 | 8 | | not used to decide | |
| waggle_long_1 | ↳ pooled, information only | 0.594 | 0.42-0.74 | 32 | | not used to decide | |
| waggle_long_1 | sampler control gmcts vs lfmcts:all | 0.542 | 0.35-0.72 | 24 | 0.4-0.6 | pass | 1.4 |
| waggle_long_1 | ↳ earlier run (n=8) | 0.625 | 0.31-0.86 | 8 | | not used to decide | |
| waggle_long_1 | ↳ pooled, information only | 0.562 | 0.39-0.72 | 32 | | not used to decide | |
| firn_long_3 | HS full vs 25% summary (s984) | 1.000 | 0.76-1.00 | 12 | >= 0.6 | pass | 6.8 |
| waggle_long_3 | HS full vs 25% summary (s1200) | 0.917 | 0.65-0.99 | 12 | >= 0.6 | pass | 4.2 |
| firn_long_2 | HS full vs 25% summary (s516) | 1.000 | 0.81-1.00 | 16 | >= 0.6 | pass | 3.0 |
| waggle_long_2 | HS full vs 25% summary (s600) | 1.000 | 0.81-1.00 | 16 | >= 0.6 | pass | 1.5 |
| firn_long_1 | HS full vs 25% summary (s302) | 1.000 | 0.84-1.00 | 20 | >= 0.6 | pass | 1.4 |
| waggle_long_1 | HS full vs 25% summary (s312) | 1.000 | 0.84-1.00 | 20 | >= 0.6 | pass | 0.7 |
