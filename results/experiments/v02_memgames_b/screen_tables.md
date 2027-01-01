
### harbour_cant

| test | n | score of A | 95% CI | median decisions | median Qwen tokens (est.) | s/move A | s/move B | min/game |
|---|---|---|---|---|---|---|---|---|
| (b) greedy vs gmcts:50 | 10 | 0.30 | 0.11–0.60 | 119 | 6693 | 0.006 | 0.357 | 0.4 |
| (b) random vs gmcts:50 | 6 | 0.00 | 0.00–0.39 | 115 | 6833 | 0.000 | 0.395 | 0.4 |
| MD load 0: all vs k0 | 12 | 1.00 | 0.76–1.00 | 128 | 6760 | 0.136 | 0.124 | 0.3 |
| (a) gmcts:100 vs gmcts:10 | 8 | 0.62 | 0.31–0.86 | 127 | 6696 | 0.586 | 0.075 | 0.7 |
| MD load 1: all vs k0 | 10 | 1.00 | 0.72–1.00 | 604 | 32961 | 0.126 | 0.104 | 1.2 |
| (h) look, load 1: all vs r8000 | 10 | 0.50 | 0.24–0.76 | 629 | 32432 | 0.165 | 0.145 | 1.6 |
| HS look, load 1: all vs s1000 | 10 | 0.70 | 0.40–0.89 | 638 | 32460 | 0.176 | 0.167 | 1.8 |

First-player score, all load-0 games pooled: 0.50 (0.34–0.66), n = 36.

### canker_comb

| test | n | score of A | 95% CI | median decisions | median Qwen tokens (est.) | s/move A | s/move B | min/game |
|---|---|---|---|---|---|---|---|---|
| (b) greedy vs gmcts:50 | 10 | 0.10 | 0.02–0.40 | 122 | 8542 | 0.005 | 0.200 | 0.2 |
| (b) random vs gmcts:50 | 6 | 0.00 | 0.00–0.39 | 122 | 8414 | 0.000 | 0.211 | 0.2 |
| MD load 0: all vs k0 | 12 | 1.00 | 0.76–1.00 | 122 | 9036 | 0.084 | 0.083 | 0.2 |
| (a) gmcts:100 vs gmcts:10 | 8 | 1.00 | 0.68–1.00 | 122 | 8945 | 0.508 | 0.057 | 0.6 |
| MD load 1: all vs k0 | 10 | 1.00 | 0.72–1.00 | 424 | 34552 | 0.100 | 0.094 | 0.7 |
| (h) look, load 1: all vs r8000 | 10 | 0.30 | 0.11–0.60 | 424 | 33201 | 0.147 | 0.147 | 1.0 |
| HS look, load 1: all vs s1000 | 10 | 0.40 | 0.17–0.69 | 424 | 33343 | 0.150 | 0.150 | 1.1 |

First-player score, all load-0 games pooled: 0.53 (0.37–0.68), n = 36.

### bonded_relay

| test | n | score of A | 95% CI | median decisions | median Qwen tokens (est.) | s/move A | s/move B | min/game |
|---|---|---|---|---|---|---|---|---|
| (b) greedy vs gmcts:50 | 10 | 0.10 | 0.02–0.40 | 145 | 5906 | 0.006 | 0.373 | 0.5 |
| (b) random vs gmcts:50 | 6 | 0.00 | 0.00–0.39 | 136 | 5827 | 0.000 | 0.358 | 0.4 |
| MD load 0: all vs k0 | 12 | 1.00 | 0.76–1.00 | 143 | 5903 | 0.122 | 0.113 | 0.3 |
| (a) gmcts:100 vs gmcts:10 | 8 | 1.00 | 0.68–1.00 | 143 | 5881 | 0.719 | 0.085 | 1.0 |
| MD load 1: all vs k0 | 10 | 1.00 | 0.72–1.00 | 805 | 33153 | 0.153 | 0.126 | 1.9 |
| (h) look, load 1: all vs r8000 | 10 | 0.70 | 0.40–0.89 | 800 | 32987 | 0.238 | 0.211 | 3.0 |
| HS look, load 1: all vs s1000 | 10 | 0.60 | 0.31–0.83 | 802 | 32986 | 0.238 | 0.216 | 3.0 |

First-player score, all load-0 games pooled: 0.47 (0.32–0.63), n = 36.

### hearsay_hustings

| test | n | score of A | 95% CI | median decisions | median Qwen tokens (est.) | s/move A | s/move B | min/game |
|---|---|---|---|---|---|---|---|---|
| (b) greedy vs gmcts:50 | 10 | 0.10 | 0.02–0.40 | 120 | 3876 | 0.002 | 0.164 | 0.2 |
| (b) random vs gmcts:50 | 6 | 0.00 | 0.00–0.39 | 120 | 3442 | 0.000 | 0.163 | 0.2 |
| MD load 0: all vs k0 | 12 | 0.58 | 0.32–0.81 | 120 | 4009 | 0.065 | 0.065 | 0.1 |
| (a) gmcts:100 vs gmcts:10 | 8 | 0.62 | 0.31–0.86 | 120 | 4188 | 0.375 | 0.041 | 0.4 |
| MD load 1: all vs k0 | 10 | 0.90 | 0.60–0.98 | 960 | 32306 | 0.084 | 0.084 | 1.3 |
| (h) look, load 1: all vs r8000 | 10 | 0.60 | 0.31–0.83 | 960 | 32167 | 0.131 | 0.130 | 2.1 |
| HS look, load 1: all vs s1000 | 10 | 0.40 | 0.17–0.69 | 960 | 34015 | 0.125 | 0.122 | 2.0 |

First-player score, all load-0 games pooled: 0.75 (0.59–0.86), n = 36.
