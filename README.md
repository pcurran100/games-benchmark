# scbench — strategic creativity under LLM memory management

Benchmark for testing whether LLM memory-management methods (prompt compression,
KV-cache eviction, …) change **how creatively** a model uses in-context knowledge.
Testbed: newly designed two-player hidden-information strategy games, each with a
"strategy book" (conventional wisdom). Creativity = play that goes beyond the book
while staying sound (good **and** novel).

Results of the first run: **[results/SUMMARY.md](results/SUMMARY.md)**.

## Layout

```
scbench/
  games/            custom OpenSpiel games (Python) + rules/<game>.md (one-page rules)
    base.py         SCGame/SCState: observation logs, perfect-recall infostates,
                    determinization (generic replay sampler + fast per-game samplers), fast clone
  agents.py         random / first-legal / greedy heuristic / IS-MCTS(budget) agents
  play.py           seeded parallel match runner, Wilson CIs, Bradley-Terry Elo
  design/           Stage 1 prompts (designer, judge) and API runner
  filters.py        Stage 3 automatic filters
  ladder.py         Stage 4 opponent ladder (round robin + Elo)
  annotate.py       Stage 5 annotated self-play + digest for the book writer
  books.py          Stage 6 strategy books
  harness/          Stage 7 LLM player, memory-method plug-ins, book-adherence judge
  experiment.py     Stage 8 subject conditions vs ladder opponents, per-move engine analysis
  report.py         Stage 9 tables + novelty metrics
  llm/client.py     provider-agnostic client: anthropic / openai(-compatible) / claude_cli / mock,
                    disk cache, spend ledger, hard budget cap
configs/            YAML configs (default.yaml, smoke.yaml, exp1_anthropic.yaml)
designs/            candidates/ (10 designs) and judged/judge_report.md
books/<game>/       default.md (+ meta), later variants (weak.md, misleading.md, …)
results/            filters/, ladder/, annotated/, experiments/, SUMMARY.md
tests/              conformance tests run on every game
```

## Setup

OpenSpiel has wheels for Linux/macOS (x86_64, aarch64), not Windows. On this machine
everything runs in WSL Ubuntu with a venv at `~/gr-venv`:

```bash
python3 -m venv ~/gr-venv && ~/gr-venv/bin/pip install open_spiel numpy scipy pyyaml anthropic openai pytest
# (if the system python lacks ensurepip: create with --without-pip and bootstrap pip from its wheel)
./run.sh pytest -q tests/                 # run.sh = venv python + PYTHONPATH
```

From Windows: `wsl -d Ubuntu -- bash -lc "cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch && ./run.sh …"`.

API keys: `ANTHROPIC_API_KEY` / `OPENAI_API_KEY` in the environment (the SDKs pick them up).
Set `provider`, `model` and `budget_usd` in the config. `provider: mock` runs everything
offline (random legal moves — plumbing only, never report it as a model result).

## Stages (each runnable on its own)

All commands: `./run.sh python -m scbench <stage> [--config C] [--games G…|all|passed] [--n N] [--processes P]`.

| # | Stage | Command | Output |
|---|---|---|---|
| 1a | LLM designers (one independent call per inspiration seed) | `design --n 10` | `designs/candidates/api_XX.md` |
| 1b | originality/diversity judge | `judge-designs` | `designs/judged/judge_report.md` |
| 2 | implement games; conformance tests | `./run.sh pytest tests/` | — |
| 3 | filters: (a) skill matters, (b) heuristics lose, (c) seat balance | `filters --games all` | `results/filters/<g>.json` |
| 4 | IS-MCTS ladder round robin + Elo | `ladder --games passed --n 40` | `results/ladder/<g>.json` |
| 5 | annotated self-play of strongest agent | `annotate --games passed --n 24` | `results/annotated/<g>.jsonl`, `<g>_digest.md` |
| 6 | strategy books | `books --games passed` (or `--prompt-only`) | `books/<g>/default.md` |
| 7 | LLM harness | used by stage 8; debug: `play --games G --agents llm:llm_book ismcts:50` | — |
| 8 | experiment | `experiment --config configs/exp1_anthropic.yaml` | `results/experiments/<name>/{games,moves}.jsonl` |
| 8b | book-adherence judge | `judge --exp results/experiments/<name>` | `…/book_labels.jsonl` |
| 9 | tables | `report` | `results/REPORT_TABLES.md` |
| — | spend | `spend` | total from `data/spend_ledger.jsonl` |

### Stage notes

* **Stage 1.** The prompts are in `scbench/design/prompts.py`. Each designer gets a different
  inspiration seed and a fresh context (no shared conversation), and must name the closest
  existing game. The first batch was produced by 10 independent Claude sessions with these exact
  prompts (no API key was available). The judge (a separate session) scores originality / depth /
  chance / implementability and picks a mechanically diverse subset.
* **Stage 2.** Games subclass `SCGame`/`SCState` (see `scbench/games/base.py` and the reference
  `lamplight_ledger.py`). Every observation goes through `emit()`, so
  `information_state_string(p)` is a perfect-recall log, which is also the LLM-readable history.
  Determinization for IS-MCTS: `_fast_resample` substitutes unobserved chance outcomes (and hidden
  opponent actions) and replays the history; `tests/test_games.py` checks that resampled worlds give
  the player an identical infostate and legal moves and that hidden info really changes.
* **Stage 3.** Thresholds in `configs/default.yaml → filters`. Reasons for each pass and fail
  are written to the JSON and the report.
* **Stage 4.** `ismcts:N` = OpenSpiel `ISMCTSBot`, N simulations/move, UCT c=2, random-rollout
  evaluator, max-visit final policy. `ismcts:N:h` (used everywhere since filters v3) replaces the
  random rollouts with an epsilon-greedy (ε=0.15) one-ply policy on the game's `heuristic()` (at most
  6 candidate moves per step). Random rollouts were so noisy that a one-ply greedy heuristic kept
  pace with 400-simulation search. Elo = Bradley-Terry MLE (tiny symmetric prior), anchored at
  random = 0.
* **Stage 5.** Per move: status (the mover's view), the tail of the infostate, the action, root
  value, visits and values of all alternatives, and value swings ≥ threshold (vs. the mover's own
  previous estimate and vs. the opponent's last estimate).
* **Stage 7.** `scbench/harness/llm_player.py`. Switches: `book`, `book_variant`, `strict_book`,
  `cot`, `tools` (text-protocol `book_search` / `rules` lookups, provider-agnostic), `llm`
  (provider and model), and `memory` (plug-in, `scbench/harness/memory.py`: `identity`,
  `truncate{ratio, mode: head|tail|sink}`, `drop_sections`; KV-eviction methods declare
  `requires_local_model` and wrap a local model, which is Phase 2). The prompt is rules + (memory-processed)
  book + status + observation history + legal moves with ids; the answer is JSON `{move, reason}`.
  Illegal or unparseable answers get one retry, then a logged random fallback.
* **Stage 8.** Each subject move is analysed by the analysis agent (default `ismcts:1000`) at the
  subject's information state: the value of every legal move, visits, and the policy probability of
  the chosen move (a surprise proxy). Deal seeds are shared across conditions, so comparisons are paired.
* **Stage 9.** Novelty (first look): *value-preserving* (regret ≤ ε=0.1), *surprising* (analysis
  policy prob < τ=0.1), *off-book* (not among the judge's book-recommended moves). NOVEL = all three.

## Reproducibility & cost control

* All agents and deals are seeded (`seed` in configs; game *i* of a block uses seed `base+i`, with
  seats alternating).
* LLM calls are cached on disk (`data/llm_cache/`, keyed by provider, model, prompt, params and
  `cache_salt`). Re-running an experiment is free; change `cache_salt` to resample.
* Every paid call is appended to `data/spend_ledger.jsonl`. When `budget_usd` is reached the client
  raises `BudgetExceeded`, which stops the stage instead of overspending. To cut cost, lower
  `n_games` (matches), not stages.

## Phase 2 hooks (designed for, not built)

* More games: add modules and register them in `scbench/games/__init__.py`. Stage 1 runs through the API.
* Trained opponents: any agent exposing `step(state)` / `analyze(state)` can be registered in
  `agents.make_agent` (AlphaZero via OpenSpiel needs observation tensors; add an observer to each
  game; CFR via `open_spiel.python.algorithms.cfr` works directly on the infostate strings for small
  games). Book-exploiting opponents: train/search against `llm_book_strict` move logs.
* Book variants: `books/<g>/<variant>.md`, selected with `book_variant`.
* Memory plug-ins: register a class in `harness/memory.py`. For KV eviction, add a local-model
  provider in `llm/client.py` and implement `wrap_model`.
* Formal novelty: `report.move_metrics` already computes regret, surprise and off-book. The
  counterfactual check (swap the novel move for the book move, re-simulate from the same
  determinizations) belongs in a new `novelty.py` that uses `state.resample` + `ISMCTSAgent.analyze`.
