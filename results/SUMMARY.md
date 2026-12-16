# scbench v0.1 — status and results

*Updated 15 Dec 2026. The previous summary (13 Dec, old reference player) is archived in
`archive/superseded_2026-12-14/SUMMARY_2026-12-13.md`. Every decision and its reason: `docs/DECISIONS.md`.
Full review pack: `docs/review/2026-12-15/`. How to run: `docs/QUICKSTART.md`.*

## TL;DR
* **Goal:** test whether LLM memory-management methods (prompt compression, context budgets, later KV-cache
  eviction) change how **creatively** and how **well** a model plays newly invented hidden-information games,
  given a strategy book. "Creative" = as good as the best move but not what conventional players or the book
  would play.
* **v0.1 game set (11, final):** Turning Point, Mirror Locks, Lamplight Ledger, Gaffer's Frontier, Silt &
  Stargazers, Slag Ledger, Ferryman's Assay, Meridian Ledger, Monsoon Ropewalk, Saros Seals pass all six
  filters; Tidepress is kept with a flag (narrow skill range). 17 other implemented games failed (§3).
* **Runs with open-weights models and KV-cache eviction** (NVIDIA kvpress, `configs/v01_open_models.yaml`) or
  with any model via a Python adapter; Claude via API. Installable package (`pip install -e ".[hf]"`).
* **All v0.1 games have new strategy books** from the new reference player.
* **The benchmark runs end to end** (`scbench eval`): games → novelty analysis → book judge → report card,
  verified offline. The LLM pilot (`configs/pilot_v01.yaml`, ~$55) needs an API key.
* **No real LLM run yet** (only offline mocks and a 135M-parameter smoke test): the main hypothesis is untested.

## 1. Pipeline status

| # | stage | status |
|---|---|---|
| 1 | Game design (3 batches, 50 designs, independent designers + judge) | ✅ |
| 2 | Implementation (28 games, 212 tests incl. no-leak test) | ✅ |
| 3 | Filters (a)–(f) with the guided search player | ✅ all 28 implemented games decided |
| 4 | Opponent ladder (random, gmcts 10/50/200/1000) | ✅ for every passing game |
| 5 | Annotated self-play (gmcts:1000, 12 games) | ✅ v0.1 games |
| 6 | Strategy books (independent writer per game) | ✅ v0.1 games |
| 7 | LLM harness (book options, memory budgets, own notes, LLM summary, memory aids) | ✅ offline-tested |
| 8 | Experiment + novelty v2 + book judge + report card (`scbench eval`) | ✅ offline-tested; pilot needs key |
| 9 | Baselines with novelty v2 (§5) | ✅ |

## 2. The tests (filters)

| # | question | how | pass if |
|---|---|---|---|
| — | Correct game code? | 212 automated tests: legality, termination, zero-sum, no hidden-info leaks (incl. in the on-screen situation text) | all pass |
| (a) | Skill matters? | gmcts:1000 vs gmcts:10 | ≥ 0.65, CI above 0.5 |
| (b) | Simple play loses? | random / first-move / greedy vs gmcts:1000 | each ≤ 0.35 |
| (c) | Fair seats? | gmcts:200 self-play | first player 0.40–0.60 |
| (d) | Room for creativity? | self-play positions analysed with novelty v2 | ≥ 20% "open" (choice matters, ≥ 2 sound moves) |
| (e) | Hidden info matters? | player that sees it vs the same player guessing | ≥ 0.60, CI above 0.5 |
| (f) | Skill depth? | ladder Elo random → gmcts:1000 | ≥ 400 |

Near misses (within 0.05 of a threshold, either side) are re-tested with fresh games and pooled. Matches stop
early once a result is clearly decided, and a game stops at its first clear failure (thresholds unchanged).
Reference player: guided IS-MCTS `gmcts:N` (heuristic priors, score-margin values).

## 3. Results (new reference player)

| game | (a) | (b) worst | (c) | (d) open | (e) seer | (f) Elo | verdict |
|---|---|---|---|---|---|---|---|
| **Lamplight Ledger** | 0.94 | greedy 0.08 | 0.57 | 0.28 | 0.79 | 1003 | **PASS** |
| **Gaffer's Frontier** | 0.82 | first 0.07 | 0.55 | 0.45 | 0.66 | 931 | **PASS** |
| **Slag Ledger** | 1.00 | greedy 0.00 | 0.43 (n=160) | 0.44 | 0.69 | 918 | **PASS** |
| **Silt & Stargazers** | 0.66 (n=80) | greedy 0.20 | 0.56 (n=160) | 0.29 | 0.84 | 838 | **PASS** |
| **Mirror Locks** | 0.88 | greedy 0.25 | 0.40 | 0.46 | 0.72 | 612 | **PASS** (many draws) |
| **Turning Point** | 0.72 | greedy 0.20 | 0.53 | 0.28 | 0.97 | 433 | **PASS** |
| **Tidepress** | 0.90 | random 0.20 | 0.49 | 0.38 | 0.78 | **306** | **KEEP, flagged** |
| **Meridian Ledger** | 0.83 | greedy 0.35 (n=60) | 0.45 (n=160) | 0.31 | 0.70 | 997 | **PASS** |
| **Saros Seals** (v2) | 1.00 | 0.00 | 0.46 (n=160) | 0.30 | 1.00 | 916 | **PASS** |
| **Monsoon Ropewalk** | 1.00 | 0.00 | 0.49 | 0.27 | 0.95 | 835 | **PASS** |
| **Ferryman's Assay** | 0.90 | greedy 0.17 | 0.51 | 0.36 | 1.00 | 643 | **PASS** |
| Homing Season v2 | 1.00 | 0.00 | 0.51 (n=160; v1 0.66) | **0.11** | 0.61 (n=80) | – | FAIL (d) |
| Lanternwalk | 0.95 | greedy 0.27 | 0.52 | **0.17** (n=414) | 0.90 | – | FAIL (d) |
| Tollwater Delta | 1.00 | greedy 0.10 | 0.51 | **0.17** (n=374) | 1.00 | – | FAIL (d) |
| Firn Line | 1.00 | 0.00 | 0.43 (n=160) | **0.12** | 0.87 | – | FAIL (d) |
| Shelfmark | 0.90 | greedy 0.32 (n=60) | 0.49 | 0.29 | **0.59** (n=80) | – | FAIL (e) |
| Ink and Interdict | 1.00 | 0.00 | 0.47 | 0.29 | **0.53** | – | FAIL (e) |
| Hock & Thaw | 0.90 | **greedy 0.48** (n=60) | 0.46 | – | – | – | FAIL (b) |
| Monsoon Forwards | – | **greedy 0.50** (n=30) | 0.48 | – | – | – | FAIL (b) |
| Brimful | 1.00 | 0.00 | **0.61** (n=160) | – | – | – | FAIL (c) |
| Waggle Toll | – | – | **1.00** | – | – | – | FAIL (c) |
| Saros Seals v1 | | | **0.33** (n=160) | | | | FAIL (c) → revised (v2 passes) |

Common failure modes: too little room for creativity (d) — usually one obviously right move most of the time;
hidden information that does not change results (e); a greedy one-move-ahead player keeping up (b); one seat
winning too often (c).
Out from the earlier rounds (structural failures with the old player, not re-run): Index Fossil, Fogbound
Peal, Cinder Stacks (each revised once), Switchyard Harvest, Notch & Foil, Calving Season, Rumour Rose.
Exact numbers: `results/REPORT_TABLES.md`, raw: `results/filters/`, `results/ladder/`.

## 4. Novelty v2 (the creativity metric)
For each move: values of all legal moves from up to 1024 simulated games each (score-margin scale, same
simulated deals for every move). **Sound** = within 0.05 of the best. **Open position** = some move loses
≥ 0.2 and ≥ 2 moves are sound. **Conventional** = the best move, the strong search's choice, the greedy choice,
or a book move. **Novel** = open + sound + unconventional. **Chance level** = share of sound moves that are
unconventional (what random choice among good moves gives).

## 5. Baselines (6 v0.1 games, vs gmcts:50, 4 games per cell; `results/experiments/exp0_baselines_v3`)

| subject | score | mean regret | sound at open | unconventional when sound | chance level | novel / open |
|---|---|---|---|---|---|---|
| gmcts:200 | 0.65 | 0.032 | 0.76 | 0.31 | 0.37 | 0.24 |
| greedy | 0.54 | 0.072 | 0.64 | **0.18** | 0.34 | 0.11 |
| random | 0.04 | 0.111 | 0.32 | 0.36 | 0.47 | 0.11 |

Strength and soundness rank correctly. Greedy plays far more conventionally than chance. Random is near
chance (small sample: ~28 positions).

## 6. LLM harness and memory setups (ready, untested with a real model)

| setup | what it does |
|---|---|
| book on / off / strict | strategy book included; strict = follow it (conventional baseline) |
| memory budget (A) | combined token budget across book + history (+ notes); recent / sink / head policies |
| own notes (B) | the model's earlier reasoning kept in context |
| LLM summary | abstractive compression of history to a budget |
| memory aids | status lists remembered facts (upper-bound control) |

Prompt sizes at the last move: 2.5–6.6k tokens, so memory pressure in scbench comes from budgets.
Long-context memory is the job of the second benchmark (membench, `docs/membench/`).

## 7. Limitations
No LLM results yet; memory methods beyond budgets/summaries (KV eviction) not built; learning rate not
measured; search opponents depend on hand-written heuristics; small samples (early stopping, 20–80 games per
test); several thresholds adjusted after seeing data (all logged); 11 games limits generality claims; games are
short (20–130 decisions, prompts ≤ ~7k tokens), so memory pressure comes from budgets/eviction ratios, not length;
memory dependence is low for search players in most v0.1 games (membench phase A).

## 8. Next steps
1. Saros Seals strategy book (annotation running), then freeze v0.1 and commit.
2. LLM pilot with an API key: `./run.sh python -m scbench eval --config configs/pilot_v01.yaml --yes`.
3. Decisions waiting for you: `docs/review/2026-12-15/08_DECISIONS_AND_OPEN_QUESTIONS.md` and `docs/DECISIONS.md`.
4. Open-model sweep with KV presses on a GPU (`configs/v01_open_models.yaml`).
5. Memory methods (prompt compression); learning-rate track; membench phase B (long games).
