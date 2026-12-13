# scbench — Phase 1 summary (MVP)

*Status at the time of writing: 10 Dec 2026, ~13:00. No LLM API key was available, so every stage that
does not need a paid model has been run. The LLM experiment (stage 8 with LLM subjects) and the
book-adherence judge are implemented, tested against an offline mock provider, and ready to run with
`configs/exp1_anthropic.yaml` as soon as a key is set.*

## TL;DR

* **20 game designs** came from independent LLM designer sessions in two batches. A separate LLM judge
  selected 12, and all 12 were implemented as custom OpenSpiel games. They pass a 42+-test conformance
  suite covering legality, termination, zero-sum, clone integrity, and determinization with no
  information leaks.
* **8 games pass all automatic filters** (skill matters, simple heuristics lose, seat balance):
  Lamplight Ledger, Turning Point, Tidepress, Silt & Stargazers, Fogbound Peal, Gaffer's Frontier,
  Index Fossil, Mirror Locks (marginal). Calving Season, Rumour Rose and Cinder Stacks fail, and the
  reasons are recorded below. Switchyard Harvest is still being filtered.
* **The opponent ladder** (IS-MCTS with heuristic rollouts at 10/50/200/1000 simulations, plus random) gives
  strength ordering by Elo in all finished games: monotone in 3 of 5, with a 50≈200 inversion within noise in 2.
* **Strategy books** were written from annotated self-play of the strongest agent for 5 games so far.
* **A baseline experiment** (random / greedy / IS-MCTS subjects through the full stage-8 pipeline)
  validates the per-move analysis (regret ranks random > greedy > search). It also showed that the
  first novelty metric was an artifact: surprise was confounded with branching, and value and surprise
  came from the same search. The redesigned metric (search-independent flat values, branching-normalised
  surprise) is implemented, but at current budgets it is still noise-dominated. It needs score-margin
  values and more rollouts before the LLM run (see *Novelty, first look*).
* **The main hypothesis is untested** until the LLM run.

## 1. Pipeline status

| # | Stage | Status |
|---|---|---|
| 1 | Game design (designers + judge) | ✅ 2 batches × 10 designs; judge reports in `designs/judged/` |
| 2 | Implementation + random-play tests | ✅ 12 games, all pass `tests/test_games.py` |
| 3 | Automatic filters | ✅ 11 of 12 games evaluated (Switchyard Harvest still running) |
| 4 | Opponent ladder + Elo | ✅ 5 games; 🔄 Index Fossil, Fogbound Peal, Gaffer's Frontier running |
| 5 | Annotated self-play | ✅ 5 games (12 games each, ismcts:1000:h); 🔄 3 running |
| 6 | Strategy books | ✅ 5 games (`books/<game>/default.md`); the other 3 follow annotation |
| 7 | LLM harness | ✅ implemented and tested with the mock provider; ⏸ no real model calls (no key) |
| 8 | Experiment | ✅ non-LLM baselines (`results/experiments/exp0_baselines*`); ⏸ LLM conditions need a key |
| 9 | Report | ✅ this file + `results/REPORT_TABLES.md` (`python -m scbench report`) |

API spend so far: **$0.00**. All LLM work so far (designers, judges, book writers) was done by
independent Claude Code sessions using the exact prompts in the repo.

## 2. Game design (stage 1)

Each designer session got the same prompt (`scbench/design/prompts.py`), a different two-word
inspiration seed and a fresh context, and had to name the closest existing game and explain the
difference. Batch 2's prompt also included **lessons from batch 1's filter failures** (luck-dominated
outcomes, last-mover advantage, shallow greedy play, ping-pong loops). A separate judge session
scored originality, depth, chance role and implementability, and selected a mechanically diverse
subset. Batch 2 was judged against the 7 games already implemented.

The judge rejected no candidate outright, but **rated originality as only moderate**: no batch-1
design scored above 4/5, and 7 of 10 shared a "secret goal over shared pieces" shell. Batch 2 was
more varied (two designs scored 5/5).

## 3. Games and filter results (stage 3)

Filters (current version v3; thresholds in `configs/default.yaml`):
(a) **skill**: `ismcts:1000:h` must score ≥ 0.65 vs `ismcts:50:h` with the 95% CI above 0.5 (n=40);
(b) **heuristics lose**: random, first-legal and one-ply greedy must each score ≤ 0.35 vs
`ismcts:1000:h` (n=30; near misses within 0.1 were re-run to n=60 pooled);
(c) **balance**: seat-0 score in `ismcts:200:h` self-play in [0.40, 0.60] (n=80).

| game | (a) strong vs weak | (b) greedy vs strong | (c) seat-0 score | draws | decisions | verdict |
|---|---|---|---|---|---|---|
| **Lamplight Ledger** | 0.91 [0.79,0.97] | 0.08 | 0.46 | 6% | 40 | **PASS** |
| **Turning Point** | 0.78 [0.62,0.88] | 0.27 | 0.54 | 0% | 24 | **PASS** |
| **Tidepress** | 0.78 [0.62,0.88] | 0.20 | 0.49 | 24% | 20 | **PASS** |
| **Silt & Stargazers** | 0.72 [0.57,0.84] | 0.32 | 0.57 | 7% | 28 | **PASS** |
| **Fogbound Peal** | 0.76 [0.61,0.87] | 0.10 | 0.57 | 16% | ~35 | **PASS** |
| **Gaffer's Frontier** | 0.86 [0.72,0.94] | 0.23 | 0.53 | 6% | 40 | **PASS** |
| **Index Fossil** | 0.94 [0.82,0.98] | 0.33 (n=60; 0.40 at n=30) | 0.49 | 11% | 39 | **PASS** (after confirmation) |
| **Mirror Locks** | 0.96 [0.85,0.99] | 0.35 (n=60; 0.38 at n=30) | 0.51 | 25% | 24 | **PASS (marginal)** |
| Calving Season | 0.61 [0.46,0.75] ✗ | 0.15 | 0.53 | 0% | 20 | FAIL: weak skill gradient |
| Rumour Rose | 0.57 [0.42,0.71] ✗ | 0.27 | 0.50 | 0% | 19 | FAIL: luck-dominated |
| Cinder Stacks (v1.1) | 0.75 | 0.20 | 0.68 ✗ | 0% | 17 | FAIL: seat balance (tie-break decides about 1/3 of games) |
| Switchyard Harvest | — | — | — | — | 38 | 🔄 running |

### How the filters evolved (disclosed)
1. **v1** (random-rollout IS-MCTS; heuristics vs `ismcts:100`): **all 7 batch-1 games failed**, mostly
   because the one-ply greedy heuristic beat the searcher.
2. **v2** (heuristics vs `ismcts:400`): greedy still kept pace (0.42–0.60). The diagnosis was that
   random rollouts are nearly meaningless in these games, so the *agent* was weak, not the games.
3. **v3** (current): rollouts use an ε-greedy one-ply policy on each game's heuristic (`ismcts:N:h`).
   With the same thresholds, greedy now loses clearly in most games. Two rule fixes were tried during
   implementation or filtering, and both are documented in code and rules: Silt & Stargazers' komi was
   tuned per the design's instruction, and Cinder Stacks' final tie-break was flipped (v1.1). The
   Cinder Stacks fix overshot from 0.36 to 0.68, showing that ties decide too many games, so the game
   was dropped instead of tuned further.
   v1/v2 results are kept in `results/filters_v1/` and `results/filters_v2_partial/`.

### Rules summaries of the passing games
(Full one-page rules: `scbench/games/rules/<game>.md`; design docs: `designs/candidates/`.)

* **Lamplight Ledger.** Two keepers share one rotating beam over a ring of 7 face-down tiles
  (3 colours × values −2…4). Each turn: sweep the beam 1–3 slots and privately inspect the lit tile,
  then hold or swap it into your secret 4-tile ledger, which puts one of your tiles face-up in the ring.
  After 20 turns each colour goes to the higher ledger sum, and your secret charter colour counts double.
  *Hidden:* ledgers, charter, private peeks. *Closest:* Cabo/Golf. It differs through the shared pointer
  that restricts reach and through face-up discards the opponent can take.
* **Turning Point.** A decaying pendulum swings across 7 grounds (1–5 points). Each swing both players
  land a face-down flock (value 0–5) on the destination side, then secretly push or brake with Gust cards,
  revealed together. Only the ground where it turns is scored (by flock majority). Wins on your secret
  Nest count double. *Closest:* El Grande's Castillo / area majorities. Here the scored region is set
  by a shared, decaying, jointly steered pendulum.
* **Tidepress.** Players set tiles (1–12) face-down into a sliding 4-slot window ahead of a press that
  reveals one slot per turn. Runs of tiles rising or falling with the "tide" score their length for
  whoever owns the run's last tile when it breaks. *Hidden:* hand and tiles placed 1–3 slots ahead.
* **Silt & Stargazers.** Eight river fields have secret heights. Each round the river floods the next
  lowest field. Players sow, time harvests, and buy surveys, inferring the flood order from their own
  partial knowledge and from the opponent's sowing.
* **Fogbound Peal.** Players take turns changing a shared 5-bell row by swapping adjacent bells. No row
  may repeat, so the game cannot loop. Each player holds secret "bell-in-place" target cards and tolls
  them (alone or as chords for a bonus) when the row satisfies them, if they survive the opponent's change.
* **Gaffer's Frontier.** On a 5×5 grid, players place glass tiles face-down ("blown", only next to your
  own frontier, revealed after a delay) or face-up ("cast", anywhere adjacent). Same-colour neighbours
  fuse into vessels, and each vessel scores for whoever contributed most value.
* **Index Fossil.** Players stack fossil tiles on 5 shared columns, each trying to lay a secret
  4-species lineage in order. A relay token restricts the next player to columns adjacent to the last one played.
* **Mirror Locks.** In a seven-chamber canal with mirror-coupled pumps, a barge passes only between
  chambers of equal level, so every gate you open also opens for the opponent. Each player holds secret
  directional charters for the four shared barges.

## 4. Opponent ladder (stage 4)

Round robin, 20 games per pair (seats alternating), Bradley-Terry Elo anchored at random = 0:

| game | random | ismcts:10:h | ismcts:50:h | ismcts:200:h | ismcts:1000:h | monotone |
|---|---|---|---|---|---|---|
| Lamplight Ledger | 0 | 212 | 539 | 699 | 951 | yes |
| Mirror Locks | 0 | 182 | 402 | 589 | 825 | yes |
| Turning Point | 0 | 311 | 481 | 463 | 632 | no (50≈200) |
| Silt & Stargazers | 0 | 220 | 521 | 517 | 630 | no (50≈200) |
| Tidepress | 0 | 17 | 121 | 244 | 351 | yes |
| Index Fossil / Fogbound Peal / Gaffer's Frontier | 🔄 | | | | | |

The top level is clearly strongest in every game. The 50 vs 200 inversions are within noise at
n=20 per pair (e.g. Turning Point 50:h vs 200:h), so larger matches are needed. **Tidepress has a
compressed skill range** (+351 Elo from random to the strongest agent), consistent with its short length
and limited hidden information. It is a weaker testbed than Lamplight Ledger or Mirror Locks.

## 5. Annotated games and strategy books (stages 5–6)

`ismcts:1000:h` self-play, 12 games per game. Per move the log holds the mover's view, the action, root
value, visits and values of every alternative, and value swings ≥ 0.3. Each game's digest
(`results/annotated/<game>_digest.md`) contains move frequencies by phase, the 25 largest swings and
3 complete games. A fresh LLM session wrote each book from rules + digest with the prompt in
`scbench/books.py` (sections: core principles, openings, key situations, reading the opponent, common
mistakes, endgame; 600–1000 words; general, no opponent-specific advice).

Books so far: Lamplight Ledger (891 words), Tidepress (991), Turning Point (989), Mirror Locks (959),
Silt & Stargazers (976). Example rules from the Lamplight Ledger book, which are concrete enough for
an adherence judge to apply: *"Hold course is your default Log"*, *"aim for two colours, not three"*,
*"get rid of −2 tiles in your colours"*.

## 6. Experiments (stage 8)

### 6a. LLM conditions: not yet run (no API key)
Ready to run (`configs/exp1_anthropic.yaml`): one capable model (default `claude-sonnet-5-5`) with
book off / book on / strict book-follower, plus a random baseline, against `ismcts:50:h` and
`ismcts:200:h`, on all passing games with books. Every subject move gets engine values for all legal
moves, the strongest agent's policy probability for the chosen move, search-independent flat values,
and (via `scbench judge`) a book-adherence label with the set of book-recommended moves.
Estimated cost: roughly $0.10–0.20 per LLM game (about 3k input tokens × ~20 moves). With 3 LLM conditions ×
2 opponents × 8 games × 12 games that is roughly $60–120. Set `budget_usd` accordingly, or lower `n_games`.

### 6b. Non-LLM baselines (completed)
Subjects: uniform random, one-ply greedy heuristic, `ismcts:200:h`. Opponents: `ismcts:50:h` and
`ismcts:200:h`. Games: Lamplight Ledger, Turning Point, Tidepress; 6 games per cell (18 per condition ×
opponent). Analysis agent `ismcts:400:h` (reduced from 1000 because the machine was shared).

| subject | score vs ismcts:50:h | score vs ismcts:200:h | mean regret |
|---|---|---|---|
| random | 0.08 [0.02,0.29] | 0.17 [0.06,0.39] | 0.223 |
| greedy heuristic | 0.28 [0.12,0.51] | 0.28 [0.12,0.51] | 0.159 |
| ismcts:200:h | 0.58 [0.36,0.78] | 0.64 [0.41,0.82] | 0.092 |

Win rate and per-move regret both rank the subjects correctly, so the per-move analysis works.

### 6c. Novelty, first look: a measurement problem found and fixed
The planned "value-preserving and surprising" metric (regret ≤ ε and analysis-policy probability
< τ=0.1) gave **0.017 / 0.040 / 0.039** for random / greedy / IS-MCTS. Even random play looked "novel".
Inspecting the flagged moves showed two artifacts:
1. **Surprise was confounded with branching factor.** With ~18 legal moves and a 400-simulation search, visits
   are nearly uniform (22–25 each), so *every* move has p < 0.1. Normalising by branching
   (p·|A| < 0.5, i.e. less than half the uniform share) removes this.
2. **Value and surprise came from the same search.** UCT gives fewer visits to moves it values lower, so
   "low policy but full value" is nearly impossible by construction. With normalised surprise, the rate
   was **0.000 for all baselines**.

Fix (implemented): values for the novelty metric now come from a **search-independent flat
evaluator** (`agents.flat_action_values`: every legal move gets the same number of determinized
heuristic rollouts, with common random numbers), and surprise from the search policy normalised by
branching. The baselines were re-run with this estimator using k=16 rollouts per move
(`results/experiments/exp0_baselines`; the first run is in `exp0_baselines_v1`):

| subject | mean regret (flat) | value-preserving | surprising (p·\|A\|<0.5) | VP & surprising |
|---|---|---|---|---|
| random | 0.294 | 0.376 | 0.157 | 0.025 |
| greedy heuristic | 0.234 | 0.458 | 0.074 | 0.012 |
| ismcts:200:h | 0.165 | 0.534 | 0.025 | 0.004 |

The ranking by regret is still correct, but **the novelty estimate is noise-dominated**:
* The flat and UCT estimators agree on the best move only **46%** of the time (1,469 positions).
* k=16 rollouts with ±1 outcomes gives a standard error of about 0.25 per move, so ε=0.1 is well inside the noise.
* The flagged "novel" moves are almost all 2–3-option decisions where all options tie (e.g. already
  decided Turning Point endings, Lamplight Ledger sweeps).

**Conclusion for the metric design** (to settle before the LLM run): (i) estimate values with
hundreds of rollouts per candidate move (SE ≤ 0.05), at least for the chosen move and the top
alternatives; (ii) use the **final score margin** instead of win/loss as the rollout signal, which
lowers variance; (iii) exclude positions where all moves are within noise of each other
(decided or trivial positions); (iv) report novelty as a rate *relative to the baselines' floor*.
The machinery is in place (`flat_value_k`, `report.move_metrics`). Only budgets and the value signal
need changing.

### 6d. Example moves
*(With LLM subjects, this section will show value-preserving, surprising, off-book moves. From the
baselines, the instructive examples are the artifacts above.)* Example: in Tidepress turn 2, the
IS-MCTS subject set an 8 rather than the engine's preferred 7 in the slot about to be revealed
(values 0.05 vs 0.08 from ~22 visits each, policy 0.055). It was flagged "surprising and
value-preserving", but it is really one of 18 near-equivalent, barely explored moves.

## 7. Limitations

* **No LLM results yet.** The core hypothesis (memory methods keep win rate while making play more
  conventional) is untested.
* **Opponents are search agents with hand-written heuristics.** Heuristic rollouts were needed for
  meaningful play, so ladder strength partly reflects heuristic quality, which varies by game.
  `ismcts:1000:h` is far from optimal play.
* **Small samples.** 20–80 games per filter or ladder cell. Several verdicts sit near thresholds
  (Mirror Locks 0.35, Index Fossil 0.33, Silt & Stargazers balance 0.57). Filter thresholds changed
  once after seeing data (v1→v2), and near misses were confirmed with more games. Both are disclosed above.
* **Originality is moderate.** Designs are "new structures from familiar parts", per the judge.
* **Books come from 12 self-play games** of one agent, so they may encode that agent's quirks.
* **Draw rates of 16–25%** (Tidepress, Mirror Locks, Fogbound Peal) reduce statistical power.
* **Compute.** Everything ran on one shared 12-core laptop under WSL. Match counts were cut to fit,
  not stages.

## 8. Next steps

1. **Run the LLM experiment** (`configs/exp1_anthropic.yaml`), then `scbench judge`, then `scbench report`.
   Start with 3–4 games and ~8 games per cell to calibrate cost.
2. **Make the novelty metric low-noise before the LLM run** (see 6c): score-margin rollouts,
   ≥ 200 rollouts for the chosen and top-3 moves, exclusion of trivial positions; then fix ε and τ
   against the baseline floor.
3. **Larger ladder matches** (≥ 60 per adjacent pair) to resolve the 50/200 inversions.
4. **Phase 2:** memory plug-ins (`harness/memory.py`: truncation is in; add LLMLingua-style compression,
   and KV eviction via a local-model provider), weakened and misleading book variants, a counterfactual
   novelty check, opponents trained with AlphaZero (requires observation tensors) or CFR for small
   endgames, and book-exploiting opponents.

## Reproducing
See `README.md`. Main commands:
`python -m scbench filters --games all`, `ladder --games passed`, `annotate --games passed`,
`books --games passed`, `experiment --config configs/exp0_baselines.yaml`, `report`.
