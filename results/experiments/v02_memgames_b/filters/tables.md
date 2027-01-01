
### harbour_cant

| load | test | n | score of A | 95% CI | verdict | median decisions | median Qwen tokens (est.) | min/game |
|---|---|---|---|---|---|---|---|---|
| 1 | (g) MD(0): all vs k0 | 12 | 1.00 | 0.76–1.00 | pass | 602 | 33124 | 1.5 |
| 2 | (g) MD(0): all vs k0 | 8 | 1.00 | 0.68–1.00 | pass | 1224 | 66000 | 2.3 |
| 3 | (g) MD(0): all vs k0 | 8 | 1.00 | 0.68–1.00 | pass | 2406 | 131438 | 5.9 |
| 1 | (h) all vs r8000 | 14 | 0.50 | 0.27–0.73 | FAIL | 638 | 32379 | 1.7 |
| 2 | (h) all vs r8000 | 10 | 0.50 | 0.24–0.76 | FAIL | 1293 | 64569 | 2.5 |
| 3 | (h) all vs r8000 | 10 | 0.50 | 0.24–0.76 | FAIL | 2624 | 128828 | 6.6 |
| 1 | HS all vs s1000 | 14 | 0.36 | 0.16–0.61 | FAIL | 626 | 32449 | 1.6 |
| 2 | HS all vs s1000 | 10 | 0.80 | 0.49–0.94 | pass | 1216 | 64721 | 2.7 |
| 3 | HS all vs s1000 | 10 | 1.00 | 0.72–1.00 | pass | 2472 | 129501 | 7.5 |
| 1 | sampler control gmcts:20 vs lfmcts:20:all | 8 | 0.12 | 0.02–0.47 | FAIL | 632 | 32389 | 1.6 |
| 1 | (a) gmcts:100 vs gmcts:10 | 7 | 1.00 | 0.65–1.00 | pass | 618 | 32716 | 4.1 |
| 1 | (b) greedy vs gmcts:50 | 12 | 0.33 | 0.14–0.61 | pass (near) | 645 | 32413 | 2.0 |
| 1 | (b) random vs gmcts:50 | 8 | 0.00 | 0.00–0.32 | pass | 550 | 33208 | 2.4 |

(c) first-player score, load 1, all games pooled: 0.57 (0.46–0.68), n = 75: pass (near).

(c) first-player score, load 2, all games pooled: 0.46 (0.30–0.64), n = 28: pass.

(c) first-player score, load 3, all games pooled: 0.39 (0.24–0.58), n = 28: FAIL (near).

### bonded_relay

| load | test | n | score of A | 95% CI | verdict | median decisions | median Qwen tokens (est.) | min/game |
|---|---|---|---|---|---|---|---|---|
| 1 | (g) MD(0): all vs k0 | 12 | 1.00 | 0.76–1.00 | pass | 769 | 25971 | 1.6 |
| 2 | (g) MD(0): all vs k0 | 8 | 1.00 | 0.68–1.00 | pass | 1501 | 53845 | 2.5 |
| 3 | (g) MD(0): all vs k0 | 8 | 0.75 | 0.41–0.93 | FAIL | 2984 | 111813 | 7.0 |
| 1 | (h) all vs r8000 | 14 | 0.50 | 0.27–0.73 | FAIL | 777 | 26459 | 1.6 |
| 2 | (h) all vs r8000 | 10 | 0.80 | 0.49–0.94 | pass | 1510 | 53621 | 2.6 |
| 3 | (h) all vs r8000 | 10 | 0.40 | 0.17–0.69 | FAIL | 2991 | 112273 | 7.7 |
| 1 | HS all vs s1000 | 14 | 0.57 | 0.33–0.79 | FAIL (near) | 776 | 25975 | 1.6 |
| 2 | HS all vs s1000 | 10 | 0.90 | 0.60–0.98 | pass | 1504 | 53377 | 2.6 |
| 3 | HS all vs s1000 | 10 | 0.60 | 0.31–0.83 | pass (near) | 2987 | 111865 | 7.4 |
| 1 | sampler control gmcts:20 vs lfmcts:20:all | 8 | 0.25 | 0.07–0.59 | FAIL | 777 | 26280 | 1.5 |
| 1 | (a) gmcts:100 vs gmcts:10 | 8 | 1.00 | 0.68–1.00 | pass | 778 | 26869 | 4.6 |
| 1 | (b) greedy vs gmcts:50 | 12 | 0.00 | 0.00–0.24 | pass | 772 | 26870 | 2.2 |
| 1 | (b) random vs gmcts:50 | 8 | 0.00 | 0.00–0.32 | pass | 764 | 27828 | 2.2 |

(c) first-player score, load 1, all games pooled: 0.46 (0.35–0.57), n = 76: pass.

(c) first-player score, load 2, all games pooled: 0.54 (0.36–0.70), n = 28: pass.

(c) first-player score, load 3, all games pooled: 0.43 (0.27–0.61), n = 28: pass (near).

### hearsay_hustings

| load | test | n | score of A | 95% CI | verdict | median decisions | median Qwen tokens (est.) | min/game |
|---|---|---|---|---|---|---|---|---|
| 1 | (g) MD(0): all vs k0 | 12 | 1.00 | 0.76–1.00 | pass | 960 | 33164 | 1.8 |
| 2 | (g) MD(0): all vs k0 | 8 | 0.88 | 0.53–0.98 | pass | 1680 | 57970 | 2.5 |
| 3 | (g) MD(0): all vs k0 | 8 | 1.00 | 0.68–1.00 | pass | 3120 | 109027 | 5.8 |
| 1 | (h) all vs r8000 | 14 | 0.43 | 0.21–0.67 | FAIL | 960 | 32760 | 1.7 |
| 2 | (h) all vs r8000 | 10 | 0.90 | 0.60–0.98 | pass | 1680 | 58464 | 2.5 |
| 3 | (h) all vs r8000 | 10 | 0.90 | 0.60–0.98 | pass | 3120 | 110458 | 5.8 |
| 1 | HS all vs s1000 | 14 | 0.43 | 0.21–0.67 | FAIL | 960 | 33728 | 1.7 |
| 2 | HS all vs s1000 | 10 | 0.50 | 0.24–0.76 | FAIL | 1680 | 61397 | 2.5 |
| 3 | HS all vs s1000 | 10 | 0.80 | 0.49–0.94 | pass | 3120 | 113361 | 5.9 |
| 1 | sampler control gmcts:20 vs lfmcts:20:all | 8 | 0.62 | 0.31–0.86 | FAIL (near) | 960 | 32813 | 1.3 |
| 1 | (a) gmcts:100 vs gmcts:10 | 8 | 1.00 | 0.68–1.00 | pass | 960 | 33100 | 3.5 |
| 1 | (b) greedy vs gmcts:50 | 12 | 0.08 | 0.01–0.35 | pass | 960 | 32945 | 1.6 |
| 1 | (b) random vs gmcts:50 | 8 | 0.00 | 0.00–0.32 | pass | 960 | 29493 | 1.5 |

(c) first-player score, load 1, all games pooled: 0.39 (0.29–0.51), n = 76: FAIL (near).

(c) first-player score, load 2, all games pooled: 0.61 (0.42–0.76), n = 28: FAIL (near).

(c) first-player score, load 3, all games pooled: 0.54 (0.36–0.70), n = 28: pass.
