# membench: specification (draft v0, 15 Dec 2026)

*Since 31 Dec 2026: the memory track of v0.2 (see `docs/v0.2/PLAN.md`); targets 32k / 64k / 128k tokens of
history. Originally planned as a second benchmark next to scbench. Decision log: `docs/membench/DECISIONS.md`.
Code: `membench/`. Phase A (this document, the memory-dependence test, the game plan) is done;
no membench games exist yet.*

## 1. Goal

scbench asks whether memory methods change *how creatively* an LLM uses a strategy book. Its
prompts are only 2.5–6.6k tokens at the last move, so no memory method is forced to drop anything.

**membench asks a narrower, harder question: does an LLM agent keep the game context it needs?**
The games are long (hundreds of decisions, or several rounds), and information that matters
appears **once** in the history and is needed **much later**. A memory method (prompt compression,
KV-cache eviction, summarisation, the agent's own notes) is good on membench if the agent still
plays as well as with the full history while holding much less of it.

What membench is not: a recall quiz. The agent is never asked "what did you see on turn 12?". It
plays a strategic game; remembering is only worth points when it changes the right move.

## 2. What is measured

### 2.1 Headline numbers (per game, per condition)

| measure | what it is | how | why |
|---|---|---|---|
| **Score vs the ladder** | Strength of the LLM agent under a memory condition | Matches against search opponents of graded strength (gmcts:10/50/200/1000), seeded, seats alternating, mirrored deals; Bradley–Terry Elo anchored at random = 0 (as in scbench) | The end-to-end effect of the memory method on play |
| **Memory retention R** | Share of the memory benefit a method keeps | R = (Elo(method) − Elo(status-only)) / (Elo(full history) − Elo(status-only)) | 1 = loses nothing, 0 = as bad as forgetting everything. Normalises away how good the model is at the game |
| **Memory-critical accuracy (MCA)** | How often the agent finds the right move in positions where remembering decides the move | Offline probe positions (§2.3); one LLM call per position; no full games needed | More sensitive and much cheaper than full games; can be split by recall distance |
| **Recall-distance curve** | MCA as a function of how far back (in tokens) the needed fact lies | Probe positions binned by recall distance (§2.3) | Shows *where* a method starts to forget (recency vs long range) |

The two anchors of R are measured for every model: **full history** (no memory method) and
**status-only** (the history is removed; the agent sees rules, the current position and legal moves).
A third control, **memory aids on** (the status text lists remembered facts, `SCState.memory_aids`),
gives a ceiling: what perfect summarisation would achieve.

### 2.2 The memory-dependence score of a game (search players, no LLM)

Before any LLM is run, every game must show that memory matters for a strong player. This uses the
forgetful search player built in phase A (`membench/forgetful.py`):

| player | what it is |
|---|---|
| `gmcts:N` | scbench's reference guided IS-MCTS; determinizations consistent with the full observation log (the game's own fast sampler) |
| `fmcts:N:kall` | same search; determinizations from the generic MCMC history sampler, consistent with the full log (control) |
| `fmcts:N:kK` | same search and sampler; worlds need to agree only with the current status text, the current legal moves and the **last K log entries**. K = 0 remembers nothing but the present |

* **MD(K)** = score of `fmcts:N:kall` against `fmcts:N:kK` (win 1, draw ½), mirrored deals.
  MD = 0.5 means memory does not matter. MD(0) is the **memory-dependence score** of the game.
* **Sampler control** = score of `gmcts:N` against `fmcts:N:kall`; must be close to 0.5. If not,
  the generic sampler is distorting the search in that game and MD is not trustworthy there.
* **Memory curve** MD(K) for K = 0, 16, 64, … (log entries). A game where MD(16) ≈ MD(0) needs
  long-range memory; one where MD(16) ≈ 0.5 needs only recent context.

Phase A results: `docs/membench/MEMDEP_RESULTS.md`.

### 2.3 Memory-critical positions (phase B, design only)

From full-memory self-play (`gmcts:200`), each candidate position is searched twice from the same
seeds, once with full-memory and once with forgetful determinization, and the moves are valued with
scbench novelty-v2 rollouts under **full-memory** worlds (common random numbers, staged budgets).

* **Memory-critical**: the forgetful search's move loses ≥ δ = 0.2 (score-margin scale) against
  the best move, and the full-memory search's move does not (it is sound, within ε = 0.05).
* **Recall distance**: the smallest window K (converted to tokens of the rendered history) for which
  the forgetful search's move is sound. Bins: < 1k, 1–4k, 4–16k, > 16k tokens.
* **Probe set**: per game, ~50 memory-critical positions spread over the bins, plus ~25 matched
  "memory-free" positions (forgetful and full search agree) as a control: a memory method should not
  hurt there.
* MCA = share of probe positions where the agent's move is sound (full-memory values); also mean
  regret. Same rendering and memory method as in full games.

## 3. Game requirements

| requirement | target | how checked |
|---|---|---|
| Two players, zero-sum, finite, seeded | as scbench (`SCGame`/`SCState`, OpenSpiel) | conformance tests (reuse `tests/test_games.py` checks) |
| Hidden information, perfect-recall log | every observation through `emit()`; `status_text` shows only what is visible now plus own holdings (memory aids off) | conformance test + aids-on/off comparison |
| **Long history** | rendered history at the last move ≥ **16k tokens** at the default memory load, ≥ 64k at the highest load; ≥ 150 decisions per game, or ≥ 3 rounds whose information carries over | measured from self-play logs (chars / 4) |
| **Information revealed once, needed later** | ≥ 30% of memory-critical positions have recall distance > 4k tokens | probe-position analysis (§2.3) |
| **Tunable memory load** | a game parameter `load` ∈ {1, 2, 3, 4} that scales the number of facts to track and/or the delay (more items, more rounds, longer queues), without changing the core rules | MD(0) and history length must grow with `load` |
| **Strategic, not a recall quiz** | skill must matter at full memory, and memory must matter at full skill | filters (a), (f) and (g) together; designs must list several viable plans |
| No memory crutches in the status | counts, scores and positions that a careful player could *see* on a real table are allowed; anything that has to be *remembered* is not | design review + implementer brief |
| Search-friendly | branching ≤ 25 (factor larger decisions), ≥ 1k simulations/move affordable | timing |
| Determinization | the game's own fast full-memory sampler, plus it must work with the generic forgetful MCMC sampler (sampler control within 0.40–0.60) | filter (g) control |

## 4. Filters

A game must pass all of these. (a)–(f) are scbench's (see `results/SUMMARY.md` §3), with the
guided search players.

| check | keep from scbench? | membench rule |
|---|---|---|
| (a) skill matters | yes | gmcts:1000 vs gmcts:10 ≥ 0.65, CI above 0.5 |
| (b) simple play loses | yes | random / first / greedy vs gmcts:1000 ≤ 0.35 |
| (c) seat balance | yes | first player 0.40–0.60 |
| (d) room for creativity | **no (report only)** | membench does not measure creativity |
| (e) hidden information matters | yes, report; not required | memory of hidden info is what (g) tests; (e) helps diagnose |
| (f) skill depth | yes | ladder Elo gap random → gmcts:1000 ≥ 400 (needed to place LLM conditions on the ladder) |
| **(g) memory dependence** (new) | – | MD(0) = fmcts:200:kall vs fmcts:200:k0 ≥ **0.65** with CI above 0.5, 40 mirrored games; sampler control gmcts:200 vs fmcts:200:kall within 0.40–0.60 |
| **(h) long-range memory** (new) | – | MD(K_recent) ≥ **0.60**, where K_recent = the log entries of the last ~2k tokens of history. Ensures the needed information is old, not just recent |
| **(i) length** (new) | – | history ≥ 16k tokens at the last move at default load (self-play median) |
| **(j) load response** (new) | – | MD(0) and history length at `load` = 3 ≥ those at `load` = 1 (no reversal beyond noise) |

Near-miss rule as in scbench (within 0.05 of a threshold: double the sample, pool, decide again).
Thresholds for (g)–(j) are proposals; they should be fixed before the first membench game is
filtered (see open questions).

## 5. LLM harness conditions

Reuse scbench's `harness/llm_player.py` and `harness/memory.py` (prompt = rules + status + history +
legal moves; memory plug-ins with `targets`). For membench the memory method targets the
**history** segment (scbench targets the book). New pieces are marked *new*.

| condition | what the agent sees | role |
|---|---|---|
| full history | everything | upper anchor of R |
| status-only | rules + current status + legal moves | lower anchor of R (the LLM analogue of `fmcts:k0`) |
| memory aids on | status lists remembered facts | ceiling (perfect summary) |
| **fixed budgets** | history cut to B ∈ {1k, 4k, 16k} tokens (or 50/25/10%) by each method: truncate-tail (recency), sink+recent (StreamingLLM-like), LLMLingua-style compression, *new*: LLM summary of dropped part | the main comparison; same budget for every method |
| **KV eviction** (Phase 2) | streaming session (below) with a KV budget of B tokens: SnapKV, H2O, StreamingLLM on a local model | the target method family |
| **own reasoning trace** *new* | the agent may write a short note each move (≤ 150 tokens); its notes persist and count towards the budget | tests self-managed memory: does the model write down what it will need? |

Two protocols:

* **P1 re-prompt** (scbench's): a fresh prompt each move, history re-sent through the memory method.
  Simple, provider-agnostic, works for text methods. Cost is quadratic in game length; use prompt
  caching (the history is append-only, so the prefix is reusable).
* **P2 streaming session** *new*: one growing conversation per game; each move appends the new
  observations and the legal moves. This is the natural setting for KV-cache eviction (the cache is
  what gets evicted) and for the own-notes condition.

Cost guard: at 16k tokens × 150 decisions ≈ 2.4M input tokens per game without caching. Use MCA
probes (§2.3) for most comparisons and full games only for the headline Elo of a few conditions.

## 6. What is reused from scbench and what is new

| component | reuse | new for membench |
|---|---|---|
| Game API (`SCGame`/`SCState`, `emit`, `status_text`, `memory_aids`, fast clone, `_fast_resample`) | as is | a `load` game parameter |
| Agents (`gmcts`, `greedy`, ladder, Elo, Wilson CIs, match runner) | as is | `fmcts:N:kK` forgetful search (`membench/forgetful.py`) |
| Filters (a)–(c), (f) | as is | (g) memory dependence, (h) long-range memory, (i) length, (j) load response (`membench/memdep.py`) |
| Novelty-v2 rollout values | the valuation engine | memory-critical positions, recall distance (phase B) |
| LLM harness, memory plug-ins, LLM client, spend ledger, cache | as is | history targeting, budgets in tokens, P2 streaming sessions, own-notes condition |
| Strategy books | not now (may be added later) | – |
| Conformance tests | reuse the generic checks | a test that the forgetful sampler's worlds match status, legal moves and the K-window (`membench/tests/`) |

## 7. Pipeline (planned)

1. Design batch (prompt draft in `GAMES_PLAN.md`) → judge → implement with `load` parameter.
2. Conformance tests (scbench's + membench's).
3. Filters (a)–(c), (g), (i) on all candidates; (h), (j) on survivors; ladder for (f).
4. Probe positions (§2.3) for survivors.
5. LLM runs: anchors (full, status-only, aids) then memory methods at fixed budgets; MCA first, full
   games for the headline Elo.
