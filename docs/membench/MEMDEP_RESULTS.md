# Memory-dependence test: phase A validation (15 Dec 2026)

*Code: `membench/forgetful.py` (sampler + player), `membench/memdep.py` (matches),
`membench/diagnose.py` (sampler diagnostics), `membench/report.py` (table). Raw results:
`membench/results/memdep/*.jsonl`, `membench/results/diag/`. Scripts: `membench/run_validation.sh` (part A, interrupted after the MD(0) runs), `run_validation_b.sh`
(controls, curve, Monsoon n = 60, aids), `_c.sh` (Turning Point re-run after the scbench fix), `_d.sh`
(sampler-control diagnosis). Full table: `./run.sh python -m membench.report`.*

## 1. What was tested

| player | determinization (the only difference) |
|---|---|
| `gmcts:100` | scbench reference: the game's own full-memory sampler |
| `fmcts:100:kall` | generic MCMC history sampler, consistent with the whole observation log |
| `fmcts:100:kK` | same MCMC sampler, consistent only with the status text, the legal moves and the last K log entries (K = 0: nothing but the present; own past moves are forgotten too) |

All players use the same guided IS-MCTS (100 simulations per move, PUCT, heuristic priors, score-margin
values, rollouts cut after 20 decisions). Games come in mirrored pairs (same deal, seats swapped).
Score = wins + ½ draws of the first-named player; 95% Wilson CI.

* **MD(0)** = `fmcts:100:kall` vs `fmcts:100:k0`: the memory-dependence score (0.5 = memory does not matter).
* **Sampler control** = `gmcts:100` vs `fmcts:100:kall`: should be ≈ 0.5.
* **Memory curve**: `fmcts:100:kall` vs `fmcts:100:k16` / `k64` (one log entry ≈ 15–24 tokens, so
  K = 16 ≈ 250–400 tokens of recent history, K = 64 ≈ 1–1.5k tokens).
* **Aids control**: MD(0) again with memory aids on (the status text lists remembered facts) in the
  two games that implement aids; it should fall towards 0.5.

## 2. Results (100 simulations/move, mirrored games, all runs finished 15 Dec 07:09)

### 2.1 Memory dependence MD(0) = `fmcts:100:kall` vs `fmcts:100:k0`, and the sampler control

| game | MD(0) | 95% CI | n | sampler control gmcts vs kall (n = 20) | decisions/game | s/move kall / k0 | sampler share kall / k0 |
|---|---|---|---|---|---|---|---|
| **Saros Seals** | **0.900** | 0.74–0.96 | 30 | **0.80 (0.58–0.92) ✗** | 71 | 0.32 / 0.38 | 0.21 / 0.34 |
| **Monsoon Ropewalk** | **0.642** | 0.52–0.75 | 60 | 0.45 (0.26–0.66) ✓ | 97 | 0.67 / 0.81 | 0.28 / 0.41 |
| Mirror Locks | 0.600 | 0.42–0.75 | 30 | 0.65 (0.43–0.82) ✗ near | 24 | 0.35 / 0.35 | 0.24 / 0.23 |
| Turning Point (fixed code) | 0.567 | 0.39–0.73 | 30 | 0.70 (0.48–0.85) ✗ near | 24 | 0.23 / 0.24 | 0.22 / 0.29 |
| Turning Point (**pre-fix**, status leak) | 0.567 | 0.39–0.73 | 30 | – | 24 | | |
| Lamplight Ledger | 0.517 | 0.35–0.68 | 30 | 0.50 (0.30–0.70) ✓ | 40 | 0.34 / 0.39 | 0.28 / 0.36 |
| Homing Season | 0.400 | 0.25–0.58 | 30 | 0.60 (0.39–0.78) ✓ | 92 | 0.54 / 0.64 | 0.33 / 0.42 |

✓ = within 0.40–0.60 (SPEC.md rule); ✗ = outside. No fallback moves and no use of the true state in
any game. Monsoon's first 30 games gave 0.617; the extension to 60 was decided after seeing it (disclosed).

**Turning Point and the scbench status-leak fix (15 Dec 05:43).** The pre-fix MD(0) run (code loaded
05:00) is kept in `membench/results/memdep_prefix_turning_point/` and is not used. The fixed-code
re-run (`run_validation_c.sh`) gives the same total, 0.567, but only 10 of 30 games have the same
outcome, so it is a genuine re-run. The Turning Point sampler control (06:03) and the part-D runs
started after the fix and used the fixed code.

### 2.2 Memory curve (`fmcts:100:kall` vs `fmcts:100:kK`, n = 20 except K = 0)

| game | K = 0 | K = 16 (≈ 300 tokens) | K = 64 (≈ 1–1.2k tokens) | log entries per game |
|---|---|---|---|---|
| Saros Seals | 0.90 (n = 30) | **0.80** (0.58–0.92) | 0.50 (0.30–0.70) | ≈ 86 |
| Monsoon Ropewalk | 0.64 (n = 60) | 0.50 (0.30–0.70) | 0.65 (0.43–0.82) | ≈ 150 |

Saros Seals: a player that remembers the last ~300 tokens still loses clearly, so the needed facts are
old (filter (h) would pass). K = 64 covers most of a Saros game, so its 0.50 is expected. Monsoon's
curve is not monotone: at these sample sizes it is noise around a modest effect.

### 2.3 Memory-aids control (aids on: status text lists remembered facts; n = 20)

| game | MD(0) aids off | MD(0) aids on | expected |
|---|---|---|---|
| Lamplight Ledger | 0.517 | 0.625 (0.41–0.80) | ≈ 0.5: consistent (no effect either way) |
| Monsoon Ropewalk | 0.642 | **0.250 (0.11–0.47)** | ≈ 0.5: **not as expected** |

With aids on, the K = 0 player *beat* the full-memory player in Monsoon Ropewalk. This is
unexplained. A guess (untested): aids pin known Sky positions and fallen clouds in the status text,
which makes the full-memory chain (fewer free sites) mix worse than the K = 0 chain. Until it is
understood, the aids control does not support or refute the Monsoon gap.

### 2.4 Why does gmcts beat fmcts:kall? (part D, n = 20 each)

Pooled over the 6 games, the sampler control is 74/120 = **0.62** (≈ 0.53–0.70): the generic MCMC
full-memory sampler plays somewhat weaker than the games' own samplers. MD(0) compares kall with k0
under the same sampler, so it isolates forgetting, but the full-memory reference is weaker than
scbench's. Two candidate causes were tested on the two fast games:

| variant | Mirror Locks gmcts vs variant | Turning Point gmcts vs variant |
|---|---|---|
| kall (default) | 0.65 | 0.70 |
| kall:pol0 (no 1/|legal| opponent-policy term in the target) | 0.65 | 0.70 |
| kall:n8 (8 proposals between sampled worlds instead of 2) | 0.55 | 0.65 |

Dropping the policy term changes nothing. More thinning helps a little, but within noise. In Saros
Seals there is a clear further reason: its own sampler reweights worlds by the plausibility of the
opponent's claims, which the generic sampler's uniform opponent model ignores. Open item: a
per-game likelihood hook (or the game's own sampler as the proposal) for games like Saros Seals,
plus larger thinning, before filter (g) is used for real.

## 3. Sampler diagnostics (`membench/results/diag/`)

Agreement with the truth on the chance sites a K=0 player may redraw (3 positions per game):
kall 0.68–0.76 vs k0 0.06–0.32 in Monsoon Ropewalk, Homing Season and Saros Seals; 10× longer
burn-in gives no systematic further drop (default burn-in looks adequate). Lamplight Ledger, Turning
Point and Mirror Locks: much smaller differences (e.g. 0.90 vs 0.76, 0.61 vs 0.50).
Cost: the sampler takes 21–46% of move time; no per-game fast path was needed for speed.

## 4. Reading

* **The test discriminates.** Saros Seals is strongly and long-range memory-dependent (0.90; 0.80
  with ~300 tokens of recent memory). Monsoon Ropewalk shows a modest effect (0.64, CI above 0.5 at
  n = 60). Lamplight Ledger, Turning Point, Mirror Locks and Homing Season show none detectable.
* **Homing Season** claims strong memory dependence in its design, but the search player shows none
  (0.40). Plausible, untested reason: 20-decision rollouts with a heuristic do not exploit knowing
  which pigeons return two seasons later. Its status text is honest. An LLM might still use the memory
  that search ignores.
* **Caveats.** (1) The generic full-memory sampler is weaker than the games' own (pooled control
  0.62; Saros 0.80), so MD measures forgetting relative to a somewhat weaker full-memory player.
  (2) The Monsoon aids control went the wrong way (0.25) and is unexplained. (3) Samples are small:
  only effects of about ±0.17 are visible at n = 30 (±0.12 at n = 60). (4) Only 100 simulations per
  move; memory may matter more for stronger search.

## 5. Update, 16 December 2026

Eleven more games (n = 40) and Glacier March were tested after this report: see the table in
[docs/v0.2/PLAN.md](../v0.2/PLAN.md) and `results/v02/memdep_summary.jsonl`. Sampler control
(`gmcts:100` vs `fmcts:100:kall`, n = 40): Firn Line 0.39, Ferryman's Assay 0.55, Tollwater Delta 0.63, Lanternwalk
0.50. Full memory vs last 16 entries: Ferryman's Assay 0.85, Firn Line 0.83, Tollwater Delta 0.65, Lanternwalk 0.63.
