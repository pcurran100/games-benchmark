# Project checkpoint: overview (15 Dec 2026)

This folder is a snapshot for review. Read this file first; the others go deeper.

| file | content |
|---|---|
| `00_OVERVIEW.md` | this page: goals, tracks, status, next steps |
| `01_AVENUES_AND_GAPS.md` | what we explore, what we could explore but don't, and what the games miss as a result |
| `02_SCBENCH_CREATIVITY.md` | benchmark 1 in full: pipeline, tests, novelty metric, reference players, v0.1 status |
| `03_GAME_STATUS.md` | every game (28), what it is, its test results, verdict |
| `04_MEMBENCH.md` | benchmark 2 (memory): idea, phase A, what is missing |
| `05_LEARNING_RATE.md` | the untested goal: ideas and a proposed track |
| `06_MEMORY_METHODS.md` | the memory methods to be tested: what exists, what is missing |
| `07_INFRASTRUCTURE.md` | code, compute, costs, how to run, operational lessons |
| `08_DECISIONS_AND_OPEN_QUESTIONS.md` | decisions taken and decisions waiting for you |
| `09_RISKS_AND_LIMITATIONS.md` | what could undermine the results |

## 1. What the project is for

We want to know how **LLM memory-management methods** (prompt compression, KV-cache eviction) affect three
abilities, and especially how they interact:

| goal | question |
|---|---|
| **Creativity** | Does the model find moves that are as good as the best move but not what conventional play or the strategy book suggests? |
| **Learning rate** | How quickly does the model adapt and improve, within a game and across games? |
| **Memory management** | When context is compressed or evicted, does the model keep what matters? |

The testbed is **newly invented two-player games with hidden information**, so no model has seen them. That
avoids memorised strategy.

## 2. The tracks

| track | tests | status |
|---|---|---|
| **scbench** (benchmark 1) | Creativity under memory management, with a strategy book the model must read and use | v0.1 being finalised: 5 games confirmed, 21 under evaluation |
| **membench** (benchmark 2) | Retaining earlier game history in long games where information appears once and is needed later | Phase A (specification, memory-dependence test) started by a separate agent; 0 games |
| **learning-rate track** (proposed) | Adaptation within and across games; games that get harder over time | Not started; **awaiting your decision** |
| **memory methods** (shared) | The methods themselves: compression, KV eviction | Only simple truncation exists; **the biggest practical gap** |

## 3. Where we are in numbers

| item | count |
|---|---|
| Game designs written | 50 (3 batches) |
| Games implemented as code | 28 |
| Games confirmed for scbench v0.1 (new reference player) | 5 (4 pass all + Tidepress flagged) |
| Games still under evaluation | 21 (about 1.5–2 days of laptop compute) |
| Strategy books | 5, from the old reference player; all to be regenerated |
| Conformance tests | 152, all passing |
| API spend | $0 (no API key yet; no LLM has played) |

## 4. What happened since 10 Dec (headline)

1. **The old novelty metric was broken** (it measured noise and the number of legal moves). It was replaced by
   **novelty v2**, validated on baseline players: random play lands exactly at the chance level.
2. **Three relevance filters were added** so games must be useful for the benchmark: room for creativity,
   hidden information matters, skill depth.
3. **A large design batch** (30 designers aimed at missing game types, plus a memory-relevance requirement)
   produced 15 new games.
4. **On-screen summaries no longer do the model's remembering for it** (memory aids are off by default).
5. **The reference search player was upgraded** (guided search), because the old one could not beat a simple
   greedy player in most long games. Every game is being re-evaluated with it.
6. **Prompt sizes were measured:** 2.5–6.6k tokens, which fits any context window. This led to the
   two-benchmark plan.

## 5. Next steps (in order)

| # | step | needs |
|---|---|---|
| 1 | Finish the scbench evaluation; write the final v0.1 game list | compute (running) |
| 2 | Strategy books for every v0.1 game (annotated self-play, then an independent writer per game) | compute + agent sessions |
| 3 | Re-run the baseline novelty experiment with the new reference player | compute |
| 4 | Decide context setups for v0.1 (memory budgets + own-reasoning trace recommended) | **your decision** |
| 5 | Build the memory methods (prompt compression; local open-weights model for KV eviction) | planning + engineering |
| 6 | LLM pilot run | **API key**, budget |
| 7 | Teammate-ready packaging (one command, report card, Docker or server) | engineering |
| 8 | membench phase B (design games) after reviewing phase A | your review |
| 9 | Learning-rate track | **your decision** |
