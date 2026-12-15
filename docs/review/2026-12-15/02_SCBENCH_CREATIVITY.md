# scbench (benchmark 1: creativity) — full status (15 Dec 2026)

## 1. What it measures
An LLM plays new hidden-information games against search opponents. Its prompt holds the rules, a **strategy
book** (conventional wisdom), the game history and the current situation. Memory methods are applied to that
prompt. We measure:
* **strength:** win rate / score against a graded opponent ladder;
* **creativity (novelty v2):** how often the model plays a move that is *as good as the best move* but *not
  what conventional players or the book would play*, compared with the chance level;
* **book adherence:** how often its moves follow the book (an LLM judge labels book-recommended moves).

## 2. Pipeline (stages)

| # | stage | what it does | status |
|---|---|---|---|
| 1 | Game design | Independent LLM designer sessions write original games; a judge scores and selects | ✅ 50 designs, 3 batches |
| 2 | Implementation | Code each game (OpenSpiel); 152 conformance tests | ✅ 28 games |
| 3 | Filters (a)–(f) | Keep only good, relevant games (section 3) | 🔄 re-evaluation with new reference player: 5 confirmed, 21 running |
| 4 | Opponent ladder | Random + guided search at 10/50/200/1000 simulations; Elo | 🔄 inside the pipeline (filter f) |
| 5 | Annotated self-play | 12 games of the strongest player; every move logged with values of alternatives | ⏸ to redo with the new player |
| 6 | Strategy books | Independent LLM writer per game, 600–1000 words, fixed sections | ⏸ 5 old books; all to regenerate |
| 7 | LLM harness | Prompt building, memory-method plug-ins, options (book on/off/strict, reasoning, tools) | ✅ built, tested offline only |
| 8 | Experiment | Subjects play ladder opponents; positions logged so they can be rebuilt exactly | ✅ code; baselines to re-run |
| 8b | Novelty analysis | Novelty v2 on every subject move | ✅ built and validated |
| 8c | Book judge | LLM labels which moves the book recommends | ✅ built; needs API key |
| 9 | Report | Tables | ✅ |

## 3. The tests every game must pass

| # | test | question | how | pass if |
|---|---|---|---|---|
| — | Conformance (152 automated tests) | Is the code a correct game? | Random games: legal moves, game ends, results sum to zero (win +1 / loss −1 / draw 0), no hidden-information leaks, guessed hidden information consistent with what the player saw | all pass |
| (a) | Skill matters | Does a stronger player reliably win? | gmcts:1000 vs gmcts:10, 40 games | ≥ 0.65, 95% CI above 0.5 |
| (b) | Simple play loses | Can trivial strategies keep up? | random / always-first-move / one-step greedy vs gmcts:1000, 30 games each | each ≤ 0.35 |
| (c) | Fair seats | Does moving first decide it? | gmcts:200 self-play, 80 games | first player 0.40–0.60 |
| (d) | Room for creativity | Are there positions with ≥ 2 equally good moves where the choice still matters? | 6 self-play games, every 3rd position analysed with up to 1024 simulated games per move | ≥ 20% of positions "open" |
| (e) | Hidden information matters | Does knowing it help? | a player that sees everything vs the same player guessing, 40 games | ≥ 0.60, CI above 0.5 |
| (f) | Skill depth | Wide range from bad to expert? | ladder Elo from random to gmcts:1000 | ≥ 400 Elo |

**Near-miss rule:** within 0.05 of a threshold (either side) → play the same number of games again with fresh
seeds, pool, re-decide. Applies to (a)–(e).

**Change log of the tests (all in `docs/DECISIONS.md`):** (d)–(f) added 13 Dec; reference player upgraded
14 Dec; (a) weak side changed from 50 to 10 simulations 14 Dec (your decision); near-miss rule extended to (a)
and (c) 14 Dec (disclosed: decided after a near miss).

## 4. Reference players (search, not trained)

| name | what it is |
|---|---|
| `gmcts:N` (current reference) | Guided search: N simulations per move. Explores moves the game's scoring estimate likes first; values positions by score margin (not just win/lose); simulations stop after 20 moves and are scored by the estimate. |
| `gcheat:N` | Same, but sees the hidden information (only used for test e) |
| `greedy` | Picks the move with the best one-step score estimate |
| `random`, `first` | Trivial players |
| `ismcts:N:h` (old, archived) | Plain search; could not beat greedy in most long games, so it was replaced |

## 5. Novelty v2 (creativity metric)

| term | meaning |
|---|---|
| move value | average result of up to 1024 simulated games after the move, scored by final score margin ÷ the game's typical margin; every move tested on the same simulated deals |
| sound | within 0.05 of the best move |
| open position | some move loses ≥ 0.2 **and** ≥ 2 moves are sound |
| conventional | the best move, the strong search's choice, the greedy choice, or a book-recommended move |
| **novel** | open position + sound + not conventional |
| chance level | share of sound moves that are unconventional (what random choice among good moves gives) |

**Validation (old reference player, 1,346 moves):** random play is unconventional at the chance level
(0.43 vs 0.45), as it must be; greedy and search are below chance (conventional). The re-run with the new
reference player is pending.

## 6. Memory relevance inside scbench
* On-screen summaries show only what is visible now; anything a player must remember (peeks, revealed-then-
  hidden items, opponent's past actions, counting) stays in the history log. A switch (`memory_aids`) restores
  the old helpful summaries as an upper-bound control.
* Prompt sizes at the last move: **2.5–6.6k tokens**. Nothing forces a memory method to drop anything unless we
  impose a budget. Proposed context setups (awaiting decision): A fixed memory budgets, B keep the model's own
  reasoning across moves, D add a library of annotated games, C match play later.

## 7. v0.1 status and remaining work

| item | status |
|---|---|
| Confirmed games | Lamplight Ledger, Gaffer's Frontier, Mirror Locks, Turning Point (all six tests) + Tidepress (flag: skill depth 306) |
| Failed with the new player so far | Homing Season (c: first player 0.66; strong otherwise; revision candidate) |
| Pending | Silt & Stargazers (a near miss re-check) + 20 more games (see `03_GAME_STATUS.md`) |
| Books | regenerate for every v0.1 game |
| Baseline novelty | re-run with the new reference player |
| Context setups | your decision |
| LLM pilot | needs API key; estimate $0.10–0.20 per LLM game for a mid-size model at current prompt sizes (more with reasoning traces) |
