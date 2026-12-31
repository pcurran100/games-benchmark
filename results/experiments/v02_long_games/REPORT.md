# v0.2 memory track: long games (Firn Line long, Waggle Toll long)

Date: 2026-12-31. Branch `v02-long-games`. Plan and thresholds were registered in
`docs/v0.2/logs/long-games.md` before any filter result. The one change made later (20 instead of 40
simulations, smaller n) was made for cost, before any filter result; the 3 games played at 40
simulations are in `discarded_40sims/` and are not used. Raw records (with full action lists, so every
game can be replayed and any position extracted): `raw/*.jsonl`. Tables: `tables.md`, `summary.json`
(`./run.sh python -m membench.longreport`). Exact token counts: `tokens.json` (`membench/longtokens.py`;
the texts it counts are regenerated with `dump`, and are not committed, 6.7 MB).

## Games

| game | what must be remembered | load 1 / 2 / 3 |
|---|---|---|
| `firn_long_L`: Firn Line board over S glacier sections, round r on section r mod S, each section visited V times | Hollow/Firm grades of edges (from surveys, probes, ropes) of sections seen 12–36 rounds ago; the board shows only the open section | S=12,V=4 / S=19,V=5 / S=36,V=5 |
| `waggle_long_L`: Waggle Toll valley of NB blocks of 8 meadows, each block opened twice ~NB seasons apart | meadow values flipped, surveyed or scouted, and public Sum/Gap announcements, from the first visit of a block | NB=26 / 50 / 100 |

Tollwater Delta and Lanternwalk were not ported: Tollwater's memory is a 6-count table (too small to need
32k tokens of history), Lanternwalk's facts are needed only a few turns later (recent-window players
would pass). See the log.

## History length (end of game, one player's complete log)

| game | load | decisions (median) | Qwen2.5 tokens, exact (median of 6 logs) | Qwen est. in game (median, range over all games) | lossless fact summary, exact Qwen | summary / history |
|---|---|---|---|---|---|---|
| Firn | 1 | 994 | 34,955 | 33,945 (31,057–37,186) | 1,218 | 3.5% |
| Firn | 2 | 2,004 | 69,451 | 69,105 (64,797–72,076) | 2,009 | 2.9% |
| Firn | 3 | 3,831 | 133,580 | 132,446 (127,094–136,314) | 3,823 | 2.9% |
| Waggle | 1 | 1,050 | 36,038 | 36,249 (35,567–36,835) | 1,216 | 3.4% |
| Waggle | 2 | 2,019 | 70,003 | 70,884 (69,957–71,586) | 2,320 | 3.3% |
| Waggle | 3 | 4,053 | 143,893 | 144,285 (142,208–145,709) | 4,651 | 3.2% |

All of it is game history (no filler). The model sees the history grow; the full length is reached at the
last move, so the average decision sees about half of it. Qwen/(chars/4) = 1.82 (Firn), 1.70 (Waggle).

## Filters (search players; A's score, mirrored seats, Wilson 95% CI)

Memory players: `lfmcts:20:<mode>:w8:t0.08:rel` (exact per-game samplers). Modes: `all` full history, `k0`
present position only, `r8000` last 8,000 Qwen tokens, `s1000` best 1,000-token streaming summary
(Belady eviction by the public schedule).

| game | load | (g) all vs k0, ≥0.65 & CI>0.5 | (h) all vs r8000, ≥0.60 | HS all vs s1000, ≥0.60 | control gmcts vs lfmcts:all, 0.40–0.60 | (a) gmcts:100 vs gmcts:10, ≥0.65 & CI>0.5 | (b) greedy / random vs gmcts:50, ≤0.35 |
|---|---|---|---|---|---|---|---|
| Firn | 1 | **1.00** (0.76–1.00) n=12 pass | **1.00** (0.78–1.00) n=14 pass | **0.79** (0.52–0.92) n=14 pass | 0.50 (0.22–0.78) n=8 pass | 0.50 (0.22–0.78) n=8 **FAIL** | 0.25 (0.09–0.53) n=12 / 0.00 (0–0.32) n=8 pass |
| Firn | 2 | 1.00 (0.68–1.00) n=8 pass | 1.00 (0.72–1.00) n=10 pass | 1.00 (0.72–1.00) n=10 pass | – | – | – |
| Firn | 3 | 1.00 (0.68–1.00) n=8 pass | 1.00 (0.72–1.00) n=10 pass | 1.00 (0.72–1.00) n=10 pass | – | – | – |
| Waggle | 1 | 1.00 (0.76–1.00) n=12 pass | 1.00 (0.78–1.00) n=14 pass | 0.57 (0.33–0.79) n=14 **FAIL (near)** | 0.625 (0.31–0.86) n=8 **FAIL (near)** | 0.625 (0.31–0.86) n=8 **FAIL** | 0.25 (0.09–0.53) n=12 / 0.00 (0–0.32) n=8 pass |
| Waggle | 2 | 1.00 (0.68–1.00) n=8 pass | 1.00 (0.72–1.00) n=10 pass | 0.80 (0.49–0.94) n=10 pass | – | – | – |
| Waggle | 3 | 1.00 (0.68–1.00) n=8 pass | 1.00 (0.72–1.00) n=10 pass | 1.00 (0.72–1.00) n=10 pass | – | – | – |

(c) seat balance (first-player score, all games): Firn 0.47 (0.37–0.58) n=76 / 0.50 / 0.50; Waggle 0.49
(0.38–0.60) / 0.50 / 0.50. Pass. (f) and (d) were not run (out of budget for this pass; (d) is report
only). (a), (b) and the control were run at load 1 only, as planned.

**(j) load response.** With search players, memory loss is total at every load ((g), (h) = 1.00), so
those tests cannot show a gradient. The fixed-budget summary does: HS goes 0.79 → 1.00 → 1.00 (Firn) and
0.57 → 0.80 → 1.00 (Waggle) as the lossless summary grows from ~1.2k to ~2.1k/2.3k to ~3.8k/4.7k
tokens against a 1k budget. Rope errors at >16k tokens distance (below) also rise with load for s1000.

### Verdicts

- **Memory tests (g), (h): both games pass at all three loads,** with the largest possible margin
  (every game won by the full-memory player).
- **Hard to summarise:** Firn passes at all loads; Waggle passes at loads 2 and 3 and fails load 1 near
  the threshold (0.57; CI includes 0.60).
- **(a) more search beats less: both games FAIL at load 1** (n=8, 0.50 and 0.625). This is the main
  problem. Over ~1,000 decisions, gmcts:100 is not reliably better than gmcts:10; the games are long and
  the per-move edge of deeper search seems small next to the outcome noise, or 10 simulations with the
  heuristic are already near what this search can do. n=8 is small (CI 0.22–0.78), so this is weak
  evidence either way, but it does not pass.
- **Sampler control:** Firn passes (0.50); Waggle 0.625 is just outside 0.40–0.60 with n=8 (CI
  0.31–0.86, consistent with 0.5).
- **(b):** both pass.

Per the binding rule (all scbench filters must pass), **neither game passes overall yet**, because of
(a). Both pass every memory-specific filter. Not tuned after the results: thresholds and n stayed as
registered and no games were added.

## Hard to summarise: measure and result

Measure (proposed and applied): score of the full-memory search player against the same player that
keeps only the best possible 1,000-Qwen-token streaming summary of its own facts (exact facts, Belady
eviction using the public schedule, so a perfect summariser of that size), ≥0.60. We also report the
size of the lossless summary.

Honest reading: a **lossless** summary is only ~3% of the history (1.2k / 2.0–2.3k / 3.8–4.7k tokens),
so for a perfect summariser these games compress ~30×. They are hard to summarise only in the sense that
(1) one fixed small budget (1k) loses games from load 2 onward, and (2) the facts are spread over a long,
verbose log and must be extracted exactly (digits and labels). The second part is what LLM players will
actually find hard; search players cannot measure it.

## Forgetting errors (report only, not used to pass)

Valid measure: **Firn ropes** onto an edge the player's own log shows as Hollow (lose rope progress).
Errors / opportunities (chance rate of a uniform choice in brackets):

| load | all | k0 | r8000 | s1000 |
|---|---|---|---|---|
| 1 | 40/9,985 = 0.4% (12%) | 564/2,861 = 20% (12%) | 554/3,402 = 16% | 37/3,641 = 1.0% |
| 2 | 82/11,397 = 0.7% | 770/3,684 = 21% | 714/3,593 = 20% | 265/3,853 = 6.9% |
| 3 | 147/29,388 = 0.5% | 1,580/7,887 = 20% | 2,030/10,084 = 20% | 1,300/10,149 = 13% |

At load 3, facts >16k tokens old: all 0.5%, k0 22%, r8000 23%, s1000 15%. Full tables by distance bin
are in `tables.md`.

Not valid (shown in `tables.md` but should be ignored): Firn probes of a known pair and Waggle scouts of a
known meadow. The full-memory player makes them at the chance rate (22–24% and ~32%). Probing or scouting
a known item is sometimes a sound move: Waggle's scouting floor requires scouts before claims, and a
Sum/Gap on known meadows tells the opponent less. So these are not provable mistakes.

## Runtime

- Plan run: 264 games, 15.4 process-hours, ~3.2 h wall on 5 processes on a shared machine (load
  9–23 on 12 cores from other sessions).
- `lfmcts:20` s/move: Firn 0.15, Waggle 0.07–0.09, flat across loads after the speed-ups. Minutes per
  memory game (both seats lfmcts:20): Firn 2.6 / 5.5 / 9.0, Waggle 1.3 / 3.0 / 5.4. Forgetful search at
  128k is **not** too slow with exact samplers. The generic MCMC sampler (`fmcts`) would be: it replays
  the whole game per proposal, cost grows with length.
- At 40 simulations under heavy machine load, load-1 Firn games took 11–13 min (these are the discarded
  games), which prompted the re-plan.
- The WSL clock jumped ~35,000 s once during the run. 5 load-1 games show inflated wall times; their
  outcomes are valid, and their timings are left out of the runtime figures.

## Open questions

1. (a) fails: run larger n (e.g. 24) of gmcts:100 vs gmcts:10, try gmcts:200 vs gmcts:5, or accept that
   (a) means less for 1,000-decision games? Any of these is a new pre-registration.
2. HS: is "1k summary ≥0.60" the right bar, given that lossless summaries are only ~3% of the history? A
   budget relative to the lossless size (e.g. 25%) would be load-independent.
3. (f) was not run, (d) neither.
4. A third game was not ported (budget). Glacier March already uses the Firn board, so a third family
   should have a different kind of memory (e.g. hidden hands / card counting).
