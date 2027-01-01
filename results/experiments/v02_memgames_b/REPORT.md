# Update, 1 January 2027: design-stage fixes and the pre-registered full filters

## Short answer

The pre-registered filter plan is now complete. **No game in batch B passes all filters.**

| game | status | main reason |
|---|---|---|
| **Canker & Comb** | dropped at the pre-registered load-3 gate | all vs r8000 = 0.30 (3 of 10) |
| **Harbour Cant** | fails | (h) = 0.50 at every load; sampler control fails (0.12) |
| **Bonded Relay** | fails | (h) 0.50 / 0.80 / 0.40 at loads 1 / 2 / 3; MD(0) at load 3 = 0.75 (CI reaches 0.41); sampler control fails (0.25) |
| **Hearsay Hustings** | fails, closest to passing | (h) at load 1 = 0.43; HS at load 2 = 0.50 |

Hearsay Hustings passes (h) at loads 2 and 3 (0.90, 0.90) and HS at load 3 (0.80). It also passes (g), (a) and (b).

**Design-stage changes made before the filters** (coordinator's decisions):
- Canker & Comb: drier weather kept.
- Hearsay Hustings: both agents start on the same villager (the first hub). Seat 0 in self-play scored 0.43 at load 0 (n 70) and 0.50 at load 1 (n 12).
- Bonded Relay: dispatch only with the courier at station 1.
  - Yard share of courier time fell from 0.62 to 0.20.
  - Side effect: history is about 26k Qwen tokens at load 1 (−19% against 32k, within the ±25% rule) and 112k at load 3.

## Full filter results

Setup:
- Players: `lfmcts:20:<mode>:w8:t0.08:rel`; fresh deals (seed base 1000).
- The plan was committed before any result (docs/v0.2/logs/memgames-b.md).
- Tables come from `membench.filters_b report`: [filters/tables.md](filters/tables.md), [filters/summary.json](filters/summary.json).
- Score of the first-named player, 95% Wilson CI.

| test (threshold) | load | Harbour Cant | Bonded Relay | Hearsay Hustings |
|---|---|---|---|---|
| (g) MD(0) all vs k0 (≥ 0.65, CI > 0.5) | 1 | 1.00 (0.76–1.00) | 1.00 (0.76–1.00) | 1.00 (0.76–1.00) |
| | 2 | 1.00 (0.68–1.00) | 1.00 (0.68–1.00) | 0.88 (0.53–0.98) |
| | 3 | 1.00 (0.68–1.00) | **0.75 (0.41–0.93) FAIL** | 1.00 (0.68–1.00) |
| (h) all vs r8000 (≥ 0.60) | 1 | **0.50 FAIL** | **0.50 FAIL** | **0.43 FAIL** |
| | 2 | **0.50 FAIL** | 0.80 | 0.90 |
| | 3 | **0.50 FAIL** | **0.40 FAIL** | 0.90 |
| HS all vs s1000 (≥ 0.60) | 1 | **0.36 FAIL** | 0.57 (near) | 0.43 (not judged: summary fits 1k) |
| | 2 | 0.80 | 0.90 | **0.50 FAIL** |
| | 3 | 1.00 | 0.60 (near pass) | 0.80 |
| sampler control gmcts:20 vs lfmcts:20:all (0.40–0.60) | 1 | **0.12 FAIL** | **0.25 FAIL** | 0.62 (near) |
| (a) gmcts:100 vs gmcts:10 (≥ 0.65, CI > 0.5) | 1 | 1.00 (n 7*) | 1.00 | 1.00 |
| (b) greedy vs gmcts:50 (≤ 0.35) | 1 | 0.33 (near pass) | 0.00 | 0.08 |
| (b) random vs gmcts:50 (≤ 0.35) | 1 | 0.00 | 0.00 | 0.00 |
| (c) first player (0.40–0.60), loads 1 / 2 / 3 | | 0.57 / 0.46 / 0.39 (near) | 0.46 / 0.54 / 0.43 | 0.39 (near) / 0.61 (near) / 0.54 |
| (j) MD(0) load 3 ≥ load 1 | | yes (1.00 = 1.00) | reversal 0.75 < 1.00 (CIs overlap) | yes |
| median history (Qwen est.), loads 1 / 2 / 3 | | 33k / 66k / 131k | 26k / 54k / 112k | 33k / 58k / 109k |

\* One Harbour Cant (a) game crashed (see below), so (a) has n = 7.

Sample sizes: load 1 (g) 12, (h) 14, HS 14; loads 2–3 (g) 8, (h) 10, HS 10; control 8; (a) 8; (b) 12 / 8.

**Near-miss reruns were not run.** Every game already fails at least one test by more than 0.05 (the (h) failures at load 1), so doubling n on the near misses cannot change any verdict. The near misses were:
- Harbour Cant: (b) greedy, (c) at load 3.
- Bonded Relay: HS at loads 1 and 3.
- Hearsay Hustings: control; (c) at loads 1 and 2.

## What this means

- **Memory of the present round always matters.** Memory of old events often does not. A player that keeps the last 8k tokens does as well as full memory in Harbour Cant (all loads) and in Bonded Relay (loads 1 and 3).
  - Harbour Cant: sound-outs are about half of all turns, so the lexicon is re-learnt from recent play.
  - Bonded Relay: recent checks cover the crates that matter at the Yard.
- **Hearsay Hustings has the right load response.** Old memory matters more as the game grows: (h) 0.43 → 0.90 → 0.90, HS 0.43 → 0.50 → 0.80. Two caveats:
  - Its memory dependence is a lower bound, because worlds keep the public telling structure.
  - It fails at load 1 and, for HS, at load 2.
  - Judged on loads 2–3 alone, it would miss only HS at load 2.
- **Sampler control fails in Harbour Cant and Bonded Relay.** gmcts (the game's own `_fast_resample`) loses clearly to `lfmcts:all` at the same simulation count. For Firn Line and Waggle Toll this control passed (0.50, 0.54).
  - Both agents draw worlds from the same full-memory view, so the difference is in the search. gmcts keys opponent tree nodes by the opponent's full (per-world) information state; lfmcts keys them by the log since the root.
  - In these two games the opponent's hidden hand changes its legal moves between worlds. That likely hurts gmcts more than in Firn or Waggle.
  - This is a hypothesis, not yet checked.
  - It means gmcts, the reference opponent in (a) and (b), is weaker here than lfmcts. (a) and (b) still passed.
- **Open bugs in Harbour Cant:**
  - One more rare sampler failure: "no consistent world found" after 60 fallback tries, in a gmcts:100 game. It is not fixed; the (a) game was not replaced.
  - The fix earlier today (clause groups without solutions) did not cover it.
- **Reference search:** worktree-v02 gained an optional belief-leaf flag for gmcts/lfmcts (`:b`, commit 454abde) while this ran. Specs without `:b` are unchanged, and this run used none.

## CPU used

The full plan used about 20.3 CPU-hours across the three games (sum of game wall times, 395 games), below the earlier estimate of 31 CPU-hours for them; the machine was less loaded than during the screen. The Canker & Comb gate took 0.8 CPU-hours.

---

# Batch-4 memory games B: build, cheap screen, filter plan

*1 January 2027. Branch `v02-memgames-b`. Proposed by Claude; not yet approved by the lead. Decisions and their reasons
are in [docs/v0.2/logs/memgames-b.md](../../../docs/v0.2/logs/memgames-b.md). Full screen tables:
[screen_tables.md](screen_tables.md). Raw games (with full action lists and seeds, replayable with
`state.replay(actions)`): `raw/`.*

## Short answer

All four games are built as long games on `membench/games/longbase.py`. Each has loads 0–3, tests, and the samplers
for every memory condition (`all`, `kK`, `rT`, `sB`), so the long-games filter plan can run on them unchanged.

In the cheap screen, at loads 0 and 1:
- Search beats greedy and random in all four games.
- A full-memory player beats a present-only player clearly in all four.
- Whether memory of *old* events matters is not yet clear. The (h) look (full memory against the last 8k tokens) and
  the HS look (full memory against a 1,000-token summary) are close to 0.5 at load 1 with 10 games each.

Two games have a problem to fix before the full filter:
- **Hearsay Hustings:** seat balance (the first player scores 0.75 at load 0).
- **Canker & Comb:** (h) and HS look unlikely to pass (0.30 and 0.40 at load 1).

The full battery is estimated at about **37 CPU-hours** on this machine (about 48 with near-miss reruns).

## What was built

| | Harbour Cant (cand4_22) | Canker & Comb (cand4_08) | Bonded Relay (cand4_10) | Hearsay Hustings (cand4_17) |
|---|---|---|---|---|
| module | `harbour_cant` | `canker_comb` | `bonded_relay` | `hearsay_hustings` |
| judge's revision, as applied | 2 public visits per tide; drift cycle Rebirth, Rebirth, Swap | one gust per turn, reporting only its sporing count and their strains; a scout shows strain only at rot ≥ 4 | exact customs checks only on stations 1..⌊S/3⌋, sign-only beyond; Flush removed, the Yard opens automatically at each intake and at the end | a tale's content stays hidden until its matter is next in the air; Fate meets every second turn |
| other changes (long form / framework) | T recalibrated; a forced "Wait" only when fewer than 2 moves exist | S recalibrated; **weather dry 2/3 (design 1/3 each): needs the lead's OK** (see below) | T = 120/700/1400/2800 and bag copies k = 11/33/45/63 (the design's bags ran empty); exchange split into 2 decisions | card type public; first-impression bonus over all counted tales; Blue starts at the middle villager; slurs still revealed at season end |
| hidden values (facts are about these) | word-epoch meanings, blind draws, goods in opponent deliveries | each tree's starting (rot, strain), opponent patrons | opponent tile values, hand, exchange slot choices | opponent card contents, slur targets |
| sampler | near-exact Gibbs chain (checked against enumeration: marginals within 0.035) | exact chain DP over spots | exact over exchange components; bag counts with importance resampling (TV ≤ 0.02 against brute force) | exact per season deck; votes enforced with full memory |
| what a k0 world still knows | nothing hidden | only the status (window modes re-draw trees alive at the cut from a measured prior) | nothing about values | **the whole public telling structure** (who told what to whom): measured memory dependence is a lower bound |
| action ids / max branching | 52 / 24 | 25 + N / 25 | 28 / 21 | 18 / 15 |
| margin scale (configs/default.yaml) | 4 | 6 | 5 | 8 |

## History length (exact Qwen2.5 tokens at the last decision)

Self-play measured by the implementing agents. The player types are noted under the table.

| load | Harbour Cant | Canker & Comb | Bonded Relay | Hearsay Hustings |
|---|---|---|---|---|
| 0 | 6.4k (115–128 decisions) | 8.6–9.0k (122) | 5.6–5.8k (~140) | ~4k (120) |
| 1 | 32.3k (590–700) | 32.3k (424) | 32.6–33.1k (~790) | 32.0–32.8k (960) |
| 2 | 65k (~1,200) | 65.3k (838) | 64.1–64.6k (~1,540) | 59.8–75.5k (1,680) |
| 3 | 129.4k (2,460–2,600) | 126.3k (1,608) | 126.9–128.3k (~3,000) | 110.9–144k (3,120) |
| complete fact summary, load 1 / 3 | 1.3–1.8k / 6.5k | 28k / 113k | 9.6k / 29k | 0.87k / 2.6–3.1k |

Players used:
- Harbour Cant: greedy.
- Canker & Comb: greedy with 10% random moves.
- Bonded Relay: one-ply heuristic.
- Hearsay Hustings: gmcts:20, greedy and a scripted mix.

The in-game estimates in the screen agree within a few percent: 32.4k, 33.2k, 33.0k and 32.2k at load 1.

Against the 1,000-token note, the complete summary is larger at every load from 1 up, with one exception: Hearsay
Hustings at load 1 (0.87k fits), so HS should fail there.

## Cost per move

`lfmcts:20:<mode>:w8:t0.08:rel`, seconds per move. Machine shared, load 9–18 on 12 cores.

| | Harbour | Canker | Bonded | Hearsay |
|---|---|---|---|---|
| load 1, all / k0 (screen, whole games) | 0.13 / 0.10 | 0.10 / 0.09 | 0.15 / 0.13 | 0.08 / 0.08 |
| load 1, all vs r8000 / s1000 (screen) | 0.17 | 0.15 | 0.24 | 0.13 |
| load 3, all / k0 (agents, late moves) | 0.49 / 0.17 | 0.27 / 0.20 | 0.55 / 0.37 | 0.28 / 0.21 |
| minutes per load-1 game (screen) | 1.2–1.8 | 0.7–1.1 | 1.9–3.1 | 1.3–2.1 |

Random playout at load 1 / load 3: 0.05 / 0.2 s, 0.02 / 0.07 s (log-free), 0.1 / 0.36 s and 0.05 / 0.30 s.

## Cheap screen

- One process, mirrored pairs; scores are for the first-named player with 95% Wilson intervals.
- The screen is a first look, not a filter: n is small and the search uses fewer simulations than the filter plan.

| test | Harbour Cant | Canker & Comb | Bonded Relay | Hearsay Hustings |
|---|---|---|---|---|
| (b) greedy vs gmcts:50, load 0 (n 10) | 0.30 (0.11–0.60) | 0.10 (0.02–0.40) | 0.10 (0.02–0.40) | 0.10 (0.02–0.40) |
| (b) random vs gmcts:50, load 0 (n 6) | 0.00 (0.00–0.39) | 0.00 (0.00–0.39) | 0.00 (0.00–0.39) | 0.00 (0.00–0.39) |
| (a) gmcts:100 vs gmcts:10, load 0 (n 8) | 0.62 (0.31–0.86) | 1.00 (0.68–1.00) | 1.00 (0.68–1.00) | 0.62 (0.31–0.86) |
| MD all vs k0, load 0 (n 12) | 1.00 (0.76–1.00) | 1.00 (0.76–1.00) | 1.00 (0.76–1.00) | 0.58 (0.32–0.81) |
| MD all vs k0, load 1 (n 10) | 1.00 (0.72–1.00) | 1.00 (0.72–1.00) | 1.00 (0.72–1.00) | 0.90 (0.60–0.98) |
| (h) look: all vs r8000, load 1 (n 10) | 0.50 (0.24–0.76) | 0.30 (0.11–0.60) | 0.70 (0.40–0.89) | 0.60 (0.31–0.83) |
| HS look: all vs s1000, load 1 (n 10) | 0.70 (0.40–0.89) | 0.40 (0.17–0.69) | 0.60 (0.31–0.83) | 0.40 (0.17–0.69) |
| first-player score, load 0 (n 36) | 0.50 (0.34–0.66) | 0.53 (0.37–0.68) | 0.47 (0.32–0.63) | **0.75 (0.59–0.86)** |
| first-player score, load 1 (n 29–30) | 0.52 (0.34–0.69) | 0.53 (0.36–0.70) | 0.47 (0.30–0.64) | 0.60 (0.42–0.75) |

### Reading, per game

- **Harbour Cant.** It is the most promising game, as the judge ranked it.
  - Memory decides the game against a present-only player.
  - HS looks favourable (0.70).
  - (h) is undecided (0.50 with n 10).
  - Greedy is beaten less clearly than in the other games (0.30, upper CI bound 0.60).
  - One sampler crash in an r8000 game was found and fixed (see the log).
- **Canker & Comb.** Strong skill and memory signal at present-only, but old memory looks weak.
  - Recent hums and harvests pin the trees: all vs r8000 is 0.30 and all vs s1000 is 0.40.
  - This confirms the implementer's warning about (h). It probably fails (h) at load 1.
  - Loads 2–3 are untested. There, strains of long-healthy trees matter longer.
  - The weather change (dry 2/3) was needed even to get this far. With the design's weather, an 8k window knew the
    strains almost as well as full memory (0.86 against 0.88).
- **Bonded Relay.** Clear skill and memory at present-only; (h) 0.70 looks promising; HS 0.60 is borderline.
  - The implementer saw "Yard camping" in load-0 search play: couriers stay in the Yard and road tampering is rare.
    A possible fix (dispatch only at station 1) is not applied.
- **Hearsay Hustings.**
  - Memory dependence is a lower bound by construction, because worlds keep the public telling structure. Even so,
    all vs k0 is 0.90 at load 1.
  - **Seat balance fails at load 0 (0.75).** It is 0.60 at load 1. Komi or the start positions need tuning before (c).
  - At load 1 the complete summary fits in 1,000 tokens, so HS is not meaningful there. The HS look (0.40) is
    consistent with that.

The very large present-only effects (1.00) partly reflect that k0 forgets even what was learned earlier in the same
round. The harder and more informative tests are (h) and HS.

## Filter plan and CPU estimate

This is the long-games plan as re-planned for cost (docs/v0.2/logs/long-games.md), unchanged, with
`lfmcts:20:<mode>:w8:t0.08:rel` players.

| load | tests | sample sizes |
|---|---|---|
| 1 | MD(0), (h), HS, sampler control | 12 / 14 / 14 / 8 |
| 1 | (a) gmcts:100 vs gmcts:10 | 8 |
| 1 | (b) greedy / random vs gmcts:50 | 12 / 8 |
| 2 | MD(0), (h), HS | 8 / 10 / 10 |
| 3 | MD(0), (h), HS | 8 / 10 / 10 |

- (c) is pooled; (j) compares load 3 with load 1; (d) and (f) are not run (as for Firn and Waggle).
- The estimates below are this machine's shared-load costs.
- (a) games cost about 2.7× a memory game and (b) games about 1.5×, as measured in the screen.
- Load 2 and 3 per-game minutes are extrapolated from decisions × the per-move growth the agents measured.

| | Harbour | Canker | Bonded | Hearsay | total |
|---|---|---|---|---|---|
| minutes per game, load 1 / 2 / 3 | 1.5 / 3.9 / 10.8 | 1.0 / 2.6 / 6.1 | 2.5 / 5.8 / 13.1 | 1.7 / 3.7 / 8.3 | |
| load 1 (≈100 game-equivalents) | 2.5 h | 1.7 h | 4.2 h | 2.8 h | 11.2 h |
| load 2 (28 games) | 1.8 h | 1.2 h | 2.7 h | 1.7 h | 7.4 h |
| load 3 (28 games) | 5.0 h | 2.8 h | 6.1 h | 3.9 h | 17.9 h |
| **total CPU-hours** | **9.4** | **5.7** | **13.0** | **8.4** | **≈ 37** |

- Near-miss reruns (doubling n) add perhaps 30%, about 48 CPU-hours in all.
- The spec-sized plan (40 simulations and the larger samples first pre-registered for Firn and Waggle) would be about
  2.4×, about 90 CPU-hours.
- On dedicated cloud cores the per-move cost should be lower than measured here (this machine was oversubscribed).
- Each process needs under 1 GB.
- Run it with `membench.longrun --plan` (resumable).
- Wall clock for the 37-hour plan: about 5 h on 8 processes. The longest single game is a load-3 Bonded Relay game of
  about 13 min.

**Before the full battery, I recommend:**
1. Tune Hearsay Hustings' komi or start positions.
2. Decide on the Canker & Comb weather change.
3. Run Canker & Comb's (h) at load 3 first (about 1 CPU-hour). If it also fails there, drop the game rather than
   spend about 5 CPU-hours on it.
4. Consider the Bonded Relay dispatch rule.
5. Add an HS exemption or note for Hearsay Hustings at load 1.

## Reproduce

```
LONGRUN_OUT=results/experiments/v02_memgames_b/raw ./run.sh python -m membench.screen_b plan harbour_cant canker_comb bonded_relay hearsay_hustings
LONGRUN_OUT=results/experiments/v02_memgames_b/raw ./run.sh python -m membench.longrun --plan results/experiments/v02_memgames_b/plan.json --processes 1
./run.sh python -m membench.screen_b report
```
