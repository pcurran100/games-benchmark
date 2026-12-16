# scbench: status and results

*Last updated 13 Dec 2026. Earlier version (10 Dec) is in git history. Superseded numbers are in
`archive/superseded_2026-12-13/` and should not be cited.*

## TL;DR

* **Goal.** Test whether LLM memory-management methods (prompt compression, KV-cache eviction, …)
  change how *creatively* a model uses knowledge it was given. Testbed: new two-player
  hidden-information games, each with a strategy book of conventional wisdom. "Creative" = a move that
  is **as good as the best move but not what conventional players or the book would play**.
* **What changed on 13 Dec.**
  1. **The old novelty metric is gone** (it measured noise and the number of legal moves, not
     novelty). Its measurements were moved to the archive. The new metric, **novelty v2**, uses about
     60× more rollouts per move, a lower-noise outcome signal, and compares the move with explicit
     "conventional" reference players instead of the search's visit counts.
  2. **Three relevance filters were added**, so we only keep games where the benchmark can actually
     measure something: (d) room for creativity, (e) hidden information matters, (f) skill depth.
* **Games that pass everything so far: Turning Point, Silt & Stargazers, Mirror Locks.**
  Lamplight Ledger (our reference game) narrowly fails (d), Tidepress fails (f), Index Fossil and
  Fogbound Peal clearly fail (d). Gaffer's Frontier passes (a)–(e) and is waiting on its ladder for (f); Switchyard Harvest fails (d) (0.15).
  See §3 for the decision this raises.
* **The main hypothesis is still untested.** It needs an API key for the LLM run.

## 1. Key terms (plain English)

| term | meaning here |
|---|---|
| **determinization** | A guess at the hidden information (opponent's cards, face-down tiles, …) that is consistent with everything the player has seen. Lets us treat a hidden-information position as a normal one. |
| **rollout** | One quick simulated finish of the game: take a determinization, play the move being tested, then let both sides play to the end with a fast fixed policy, and record the outcome. **The fixed policy**: at each turn, look at up to 6 legal moves, pick the one that the game's hand-written score estimate likes best one step ahead; 15% of the time pick a random move instead. Takes 1–4 ms. Averaging many rollouts gives a move's *value*. |
| **outcome signal** | What a rollout records. *Win/loss* (+1/0/−1) or *score margin* (final points difference ÷ the game's typical margin, clipped to ±1). The margin is less noisy (§5.2), so novelty v2 uses it. |
| **common random numbers** | Every move is tested on the *same* determinizations and the *same* random seeds, so the difference between two moves is not swamped by luck of the deal. |
| **IS-MCTS** | Information-set Monte Carlo tree search: the search agent. `ismcts:N:h` = N simulations per move, each ending in a rollout as above. Bigger N = stronger. |
| **cheat agent** | `cheat:N:h` = the same search but it sees the true hidden information. Only used for filter (e). |
| **greedy player** | Picks the move with the best one-step score estimate. Our "simple conventional player". |
| **Elo** | Strength rating from head-to-head results, anchored at random play = 0. +400 Elo ≈ wins 10 games for every 1 lost. |
| **95% CI** | Range the true value plausibly lies in, given the number of games played. |

## 2. Pipeline status, stage by stage

| # | stage | what it does | how | status |
|---|---|---|---|---|
| 1 | Game design | Invent new games so no LLM has seen them | 20 designs from independent LLM designer sessions (2 batches, each with a different inspiration seed); a separate LLM judge scored originality, depth, role of chance, implementability | ✅ done. 12 selected. Judge rated originality "moderate" (new structures from familiar parts). |
| 2 | Implementation | Turn designs into playable code | 12 custom OpenSpiel games + one-page rules each; conformance tests (legal moves, termination, zero-sum, no hidden-info leaks, determinization) | ✅ all 12 pass `tests/` (86 tests, including 9 for novelty v2) |
| 3a | Quality filters (a–c) | Drop broken or boring games | Matches between search agents (§3) | ✅ 11 of 12; 🔄 Switchyard Harvest re-running (twice interrupted by WSL restarts) |
| 3b | Relevance filters (d–f) | Drop games where the benchmark can't measure creativity | §3 | ✅ 8 games for (d, e), incl. near-miss confirmations; (f) from ladders |
| 4 | Opponent ladder | Opponents of known, graded strength | Round robin of random, ismcts:10/50/200/1000:h, 20 games per pair, Elo | ✅ 5 games; 🔄 Gaffer's Frontier (if it passes). Ladders for Index Fossil and Fogbound Peal cancelled: those games fail (d). |
| 5 | Annotated self-play | Raw material for the strategy books | 12 games of ismcts:1000:h vs itself; every move logged with values of all alternatives | ✅ 5 games (Lamplight, Turning Point, Tidepress, Mirror Locks, Silt & Stargazers) |
| 6 | Strategy books | The "conventional wisdom" given to the LLM | A fresh LLM session writes a 600–1000-word book from rules + annotated games | ✅ same 5 games |
| 7 | LLM harness | Lets an LLM play: prompt = rules + (compressed) book + situation + legal moves | Memory plug-ins (`identity`, `truncate`, `drop_sections`); KV eviction is Phase 2 | ✅ built, tested with an offline mock. ⏸ no real model calls (no API key) |
| 8 | Experiment | Subjects play vs ladder opponents; every move logged so the position can be rebuilt | Paired deal seeds across conditions | ✅ code updated; 🔄 baselines re-running with novelty v2; ⏸ LLM conditions need a key |
| 8b | Novelty analysis (new) | Was each subject move sound? conventional? | §4; separate stage, so it can be re-run without replaying or paying for games | ✅ built and tested; 🔄 running on baselines |
| 8c | Book-adherence judge | Which moves the book recommends in each position | Cheap LLM judge | ✅ built; ⏸ needs a key |
| 9 | Report | Tables | `python -m scbench report` → `results/REPORT_TABLES.md` | ✅ |

API spend so far: **$0.00** (only the offline mock has been called).

## 3. How we decide a game is worth keeping (filters)

A game must pass **all six** checks. (a)–(c) ask "is this a decent game?"; (d)–(f) ask "can this
benchmark measure something in it?". All checks use search agents, not LLMs.

| check | question in plain words | how it is measured | pass if | why it matters for the benchmark |
|---|---|---|---|---|
| (a) skill matters | Does playing better win more? | ismcts:1000:h vs ismcts:50:h, 40 games | strong side scores ≥ 0.65 and CI above 0.5 | If luck decides, move quality can't be measured |
| (b) simple play loses | Can a trivial strategy keep up? | random, always-first-move, and greedy players vs ismcts:1000:h, 30 games each (60 if near the line) | each scores ≤ 0.35 | If greedy play is enough, there's nothing for a book to teach and nothing to go beyond |
| (c) seat balance | Is moving first a big advantage? | ismcts:200:h vs itself, 80 games | first player scores 0.40–0.60 | An unbalanced game confounds the results |
| **(d) room for creativity** (new) | Are there positions where you could play differently *without playing worse*? | ismcts:200:h self-play (6 games, every 3rd position); each position analysed with novelty v2 | ≥ 20% of positions are **open**: the choice matters (some move loses ≥ 0.2) **and** ≥ 2 moves are sound | Novelty = sound + unconventional. In a position with only one good move, being different means playing worse. No open positions = nothing to measure. 20% ≈ 4+ measurable positions per game. |
| **(e) hidden info matters** (new) | Does knowing the hidden information help? | cheat:200:h (sees everything) vs ismcts:200:h, 40 games | cheat scores ≥ 0.60 and CI above 0.5 | The games were chosen for hidden information ("reading the opponent" is a book section). If seeing it doesn't help, that part is empty. |
| **(f) skill depth** (new) | Is there a wide range from bad to good play? | Ladder Elo gap from random to ismcts:1000:h | ≥ 400 Elo (top player wins 10:1) | A compressed skill range means few distinguishable levels of play, so differences between conditions are hard to detect |

**Near-miss rule.** If a result lands within 0.05 of the threshold (either side), we play or analyse
the same amount again with fresh seeds, pool the results, and decide again with the same threshold.
This rule existed for (b). It was extended to (d) and (e) on 13 Dec, *after* Lamplight Ledger came in
at 0.19 on (d). It is applied to every game, whichever side of the line it lands.

**Disclosed:** thresholds for (d) and (e) were fixed before running them. The (f) threshold (400 Elo)
was set when Tidepress's ladder (351) was already known.

### Results

| game | (a) strong vs weak | (b) worst-case simple player | (c) first-player score | draws | (d) open positions | (d) choice matters | (e) cheat score | (f) Elo gap | **verdict** |
|---|---|---|---|---|---|---|---|---|---|
| **Turning Point** | 0.78 ✓ | greedy 0.27 ✓ | 0.54 ✓ | 0% | 0.29 ✓ (n=45) | 0.56 | 0.94 ✓ | 632 ✓ | **PASS** |
| **Silt & Stargazers** | 0.72 ✓ | greedy 0.32 ✓ | 0.57 ✓ | 7% | 0.30 ✓ (n=56) | 0.75 | 0.76 ✓ | 630 ✓ | **PASS** |
| **Mirror Locks** | 0.96 ✓ | greedy 0.35 ✓ (n=60) | 0.51 ✓ | 25% | 0.42 ✓ (n=48) | 0.65 | 0.74 ✓ | 825 ✓ | **PASS** |
| Lamplight Ledger | 0.91 ✓ | greedy 0.08 ✓ | 0.46 ✓ | 6% | **0.19 ✗** (n=160, confirmed) | 0.40 | 0.68 ✓ | 951 ✓ | FAIL (d), narrowly |
| Tidepress | 0.78 ✓ | random 0.22 ✓ | 0.49 ✓ | 24% | 0.47 ✓ (n=36) | 0.83 | 0.78 ✓ | **351 ✗** | FAIL (f) |
| Index Fossil v2 (revised) | 0.89 ✓ | greedy 0.17 ✓ | 0.53 ✓ | 15% | **0.13 ✗** (n=78; v1: 0.08) | 0.36 | 0.95 ✓ | not run | FAIL (d) after its one revision |
| Fogbound Peal v2 (revised) | 0.76 ✓ | greedy **0.37** (near miss, 🔄 confirming) | 0.50 ✓ | 5% | (v1: 0.09) 🔄 | | | | pending |
| Cinder Stacks v2 (revised) | 0.78 ✓ | greedy 0.33 ✓ | **0.34 ✗** | 0% | – | – | – | – | FAIL (c): compensation overshot (v1: 0.68) |
| Notch & Foil (new) | **0.57 ✗** | greedy **0.48 ✗** | 0.53 ✓ | 3% | – | – | – | – | FAIL (a, b): flat skill gradient |
| **Gaffer's Frontier** | 0.86 ✓ | greedy 0.23 ✓ | 0.53 ✓ | 6% | 0.40 ✓ (n=80) | 0.51 | 0.62 ✓ (n=80, confirmed; first 40: 0.60, CI touched 0.5) | 1122 ✓ | **PASS** |
| Switchyard Harvest | 0.95 ✓ | greedy 0.28 ✓ | 0.55 ✓ | 8% | **0.15 ✗** (n=137, confirmed) | 0.62 | 0.75 ✓ | not run | FAIL (d): the choice matters often, but usually only one move is right |
| Calving Season | **0.61 ✗** | 0.15 ✓ | 0.53 ✓ | 0% | – | – | – | – | FAIL (a): weak skill gradient |
| Rumour Rose | **0.57 ✗** | 0.27 ✓ | 0.50 ✓ | 0% | – | – | – | – | FAIL (a): luck-dominated |

"Choice matters" = share of positions where some move loses ≥ 0.2 (on the margin scale). Index Fossil
and Fogbound Peal fail (d) because in ~70% of positions every move is about equally good, and when the
choice does matter there is usually one right answer.

### Decision for you
Only **3 games pass everything** (2 more pending). That is enough for a first LLM run but thin for a
benchmark. Options:
1. **Keep Lamplight Ledger as a fourth game** with a flag. It misses (d) by 0.01 on 160 positions,
   is otherwise our strongest game, and already has a book. Breaks the "all filters" rule, so it
   would be reported separately.
2. **Design a third batch of games** with "room for creativity" as an explicit design lesson (several
   equally good but different plans), and run them through the same filters. No API cost if done the
   same way as batches 1–2 (independent Claude sessions).
3. Both.

## 4. Novelty v2: how we measure "creative"

For every move a subject makes, `scbench novelty` rebuilds the exact position and answers:

| question | how | in plain words |
|---|---|---|
| How good is every legal move? | Rollouts with common random numbers and the score-margin signal. Staged budget: 64 rollouts per move; moves still in contention get 256, then 1024. | Simulate each move hundreds of times on the same guessed deals and compare |
| Is the chosen move **sound**? | Value within **ε = 0.05** of the best move (5% of a typical final margin) | It gives up (almost) nothing |
| Is the position **open**? | Choice matters (worst move ≥ **δ = 0.2** behind the best) **and** ≥ 2 sound moves | There was a real choice between good options |
| Is the move **conventional**? | It equals any of: the best move by rollouts; the strong search's (ismcts:1000:h) choice; the greedy player's choice; a book-recommended move (from the LLM judge) | A standard player, or the book, would have played it |
| **NOVEL** | open AND sound AND not conventional | Good *and* different |
| **chance level** | share of sound moves that are unconventional | What you'd get picking randomly among the good moves. A creative player should beat this; a book-bound one falls below it. |

Only open positions count. Report columns: mean regret (how much value lost per move), share of
positions that are open, sound rate at open positions, **unconventional-when-sound vs chance level**,
and NOVEL per open position.

### 4.1 What was wrong with the old metric (now removed)

| old metric | problem | fix in v2 |
|---|---|---|
| "Surprising" = strong search gave the move < 10% of its visits | With ~18 legal moves every move gets ~5% of visits, so almost *every* move was "surprising": it measured the number of legal moves | Conventional = what named reference players would actually *pick* |
| Value and surprise from the same search | The search visits moves it rates highly more often, so "low visits but high value" was nearly impossible by construction | Values from rollouts that treat every move equally; references are separate |
| 16 win/loss rollouts per move | Standard error ≈ 0.25 per move, so a 0.1 threshold was inside the noise; most flagged "novel" moves were ties in already-decided positions | 64–1024 rollouts, score margin, paired comparison: error ≈ 0.02 for moves in contention; decided/trivial positions excluded |

Removed: the old metric code (`report.move_metrics`, `agents.flat_action_values`, experiment-time
analysis), the two baseline runs measured with it, and their report tables. All moved to
`archive/superseded_2026-12-13/` (see its README). Also archived: filter results from v1/v2 agents
(random-rollout search that a greedy player could match) and a stale copy of v3 filter results.

### 4.2 Noise study (13 Dec), used to choose the settings

10 positions per game from self-play, every legal move (up to 20) × 64 rollouts.

| game | ms per rollout | legal moves (mean / max) | typical margin (points) | error of a move difference at 64 rollouts: win/loss | : score margin |
|---|---|---|---|---|---|
| Lamplight Ledger | 2.0 | 4 / 5 | 1.8 | 0.114 | 0.079 |
| Turning Point | 1.3 | 9 / 24 | 3.2 | 0.120 | 0.057 |
| Tidepress | 1.5 | 10 / 28 | 4.7 | 0.131 | 0.097 |
| Silt & Stargazers | 2.1 | 6 / 14 | 5.0 | 0.121 | 0.097 |
| Fogbound Peal | 1.8 | 4 / 6 | 3.4 | 0.038 | 0.046 |
| Gaffer's Frontier | 3.8 | 12 / 18 | 7.2 | 0.147 | 0.102 |
| Index Fossil | 2.3 | 6 / 9 | 4.1 | 0.059 | 0.046 |
| Mirror Locks | 1.3 | 11 / 14 | 3.5 | 0.123 | 0.093 |
| Switchyard Harvest | 1.6 | 6 / 8 | 3.9 | 0.076 | 0.065 |

Score margin is 20–50% less noisy than win/loss in 8 of 9 games (Fogbound Peal is the exception,
where both are low). Error shrinks with the square root of the rollout count, so 1024 rollouts give
about a quarter of the 64-rollout error (≈ 0.015–0.025). One position takes about 10 s (Lamplight
Ledger) to 60 s (Gaffer's Frontier), including the strong search's reference move.

### 4.3 Baselines with novelty v2 (`results/experiments/exp0_baselines_v2`)
Random, greedy and ismcts:200:h subjects vs ismcts:50:h and ismcts:200:h on Turning Point, Silt &
Stargazers and Mirror Locks, 6 games per cell; 1,346 subject moves analysed.

| subject | mean regret | open positions | sound at open | unconventional when sound | chance level | NOVEL per open position |
|---|---|---|---|---|---|---|
| random | 0.155 | 0.24 | 0.35 | 0.43 | 0.45 | 0.15 |
| greedy | 0.089 | 0.29 | 0.64 | 0.20 | 0.32 | 0.13 |
| ismcts:200:h | 0.052 | 0.31 | 0.72 | 0.30 | 0.39 | 0.21 |

* Regret and soundness rank the players correctly (random worst, search best).
* **Calibration check passes:** random play is unconventional at the chance level (0.43 vs 0.45), as it must be.
* Greedy and search are *below* chance: their moves look like the reference players' moves (greedy is itself a
  reference, so its low value is partly by construction). An LLM that follows the book should also fall below
  chance; a creative one should rise above it while staying sound.

## 5. Ladder (stage 4)

Round robin, 20 games per pair (seats alternate), Elo anchored at random = 0.

| game | random | ismcts:10:h | ismcts:50:h | ismcts:200:h | ismcts:1000:h | strength order correct? |
|---|---|---|---|---|---|---|
| Lamplight Ledger | 0 | 212 | 539 | 699 | 951 | yes |
| Mirror Locks | 0 | 182 | 402 | 589 | 825 | yes |
| Turning Point | 0 | 311 | 481 | 463 | 632 | 50 ≈ 200 (within noise) |
| Silt & Stargazers | 0 | 220 | 521 | 517 | 630 | 50 ≈ 200 (within noise) |
| Tidepress | 0 | 17 | 121 | 244 | 351 | yes, but compressed |
| Gaffer's Frontier | 0 | 330 | 499 | 795 | 1122 | yes |

## 6. Limitations

* **No LLM results yet.** The core hypothesis is untested.
* **Rollout values reflect the rollout policy.** A move whose payoff needs a subtle follow-up plan may
  be undervalued, which works *against* finding creative moves. A deeper check (search after the move)
  is a Phase 2 item.
* **The score margin is a proxy.** It is the game's own score estimate at the end, which for most games
  is the points difference (plus small tie-break terms).
* **Filter samples are small** (36–80 positions for (d), 40 games for (e)). Several results sit near
  thresholds; the near-miss rule handles the closest ones.
* **Search opponents use hand-written heuristics**, so their strength partly reflects heuristic quality.
* **Books come from 12 self-play games** of one agent and may encode its quirks.
* **Compute**: one 12-core laptop under WSL. WSL shuts down when no session is attached, which killed
  long runs twice; long jobs must be started from a session that stays open.

## 7. Next steps

1. Finish: Gaffer's Frontier ladder, Switchyard Harvest filters, baseline
   novelty run.
2. Decide on Lamplight Ledger and/or a third design batch (§3).
3. Books for any newly passing game without one (Gaffer's Frontier / Switchyard Harvest if they pass).
4. With an API key: `experiment --config configs/exp1_anthropic.yaml` → `novelty` → `judge` → `report`.
   Start with ~8 games per cell to calibrate cost (estimate $0.10–0.20 per LLM game).
5. Phase 2: memory plug-ins (LLMLingua-style compression, KV eviction via a local model), weakened and
   misleading books, deeper counterfactual check for novel moves, stronger opponents.

## Reproducing
See `README.md`. Main commands (all `./run.sh python -m scbench …` inside WSL):
`filters`, `relevance`, `relevance-confirm`, `ladder`, `annotate`, `books`, `experiment`, `novelty`,
`judge`, `report`.
