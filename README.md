# scbench — LLM memory management in strategy games

A benchmark suite for testing how LLM memory-management methods (prompt compression, KV-cache eviction,
the model's own notes, …) change what a model can do in newly designed two-player hidden-information
strategy games. **v0.2 (in progress)** has three tracks, each with its own score (normalised between random
play = 0 and the search reference = 1) plus one aggregate:

| track | question | config | docs |
|---|---|---|---|
| **creativity** | does the model use a strategy book well, notice bad advice, and find better moves than the book? | `configs/v02_creativity.yaml` | [docs/v0.2/PLAN.md](docs/v0.2/PLAN.md) |
| **learning** | does the model improve over repeated games against the same opponent? | `configs/v02_learning.yaml` | [docs/v0.2/PLAN.md](docs/v0.2/PLAN.md) |
| **memory** | does the model keep what it needs from a long game history (32k / 64k / 128k tokens)? (formerly "membench") | `configs/v02_memory.yaml` | [docs/membench/](docs/membench/) |

Overview of v0.2 and where everything lives: **[docs/v0.2/README.md](docs/v0.2/README.md)**. Decisions and their
reasons: [docs/DECISIONS.md](docs/DECISIONS.md).

**v0.1 (tag `v0.1`, branch `release/v0.1`)** is the creativity benchmark alone: 11 games, each with rules and a
strategy book ([results/SUMMARY.md](results/SUMMARY.md), [docs/GAMES.md](docs/GAMES.md)). It is kept as a working
baseline: the pipeline was validated on a real model (Qwen2.5-7B), but that model sat at the floor against the
opponent, so no condition differed clearly from another.

## Quick start

Linux/macOS (OpenSpiel has no Windows wheels; on Windows use WSL or Docker). Python 3.10+.

```bash
pip install -e ".[hf]"          # local open-weights models + KV-cache eviction (NVIDIA kvpress); GPU recommended
pip install -e ".[api]"         # or: Claude / OpenAI-compatible APIs
scbench eval --config configs/v01_open_models.yaml          # dry run: lists the conditions and cost
scbench eval --config configs/v01_open_models.yaml --yes    # play, analyse, write the report card
```

Or `./setup.sh` (venv + pinned `requirements.txt` + tests), or `docker build -t scbench .`.
**Full guide, including how to plug in your own memory method, KV press or model:
[docs/QUICKSTART.md](docs/QUICKSTART.md).**

| What you want to test | How |
|---|---|
| KV-cache eviction | `provider: hf` + `kv_press: {name: SnapKVPress, compression_ratio: 0.5}` (any kvpress press, or your own `module:Class`) |
| Prompt compression / context budgets | `memory: {name: budget, ratio: 0.5, ...}` or register your own method in `scbench/harness/memory.py` |
| Your own model or inference stack | `provider: python, callable: "my_pkg.my_mod:generate"` (see `examples/my_model.py`) |
| Claude | `provider: anthropic` (`configs/pilot_v01.yaml`, needs an API key) |

The game set is frozen as `v0.1` (`--games v0.1`, defined in `scbench/games/__init__.py`).

## Layout

```
scbench/
  games/            custom OpenSpiel games (Python) + rules/<game>.md (one-page rules)
    base.py         SCGame/SCState: observation logs, perfect-recall infostates,
                    determinization (generic replay sampler + fast per-game samplers), fast clone
  agents.py         random / first-legal / greedy heuristic / IS-MCTS(budget) agents
  play.py           seeded parallel match runner, Wilson CIs, Bradley-Terry Elo
  design/           Stage 1 prompts (designer, judge) and API runner
  filters.py        Stage 3 automatic filters (a-c quality, d-f relevance)
  ladder.py         Stage 4 opponent ladder (round robin + Elo)
  annotate.py       Stage 5 annotated self-play + digest for the book writer
  books.py          Stage 6 strategy books
  harness/          Stage 7 LLM player, memory-method plug-ins, book-adherence judge
  experiment.py     Stage 8 subject conditions vs ladder opponents (logs replayable positions)
  novelty.py        Stage 8b novelty v2: rollout values, sound / unconventional / open positions
  report.py         Stage 9 tables
  llm/client.py     provider-agnostic client: anthropic / openai(-compatible) / hf (local + kvpress) /
                    python (bring your own model) / claude_cli / mock,
                    disk cache, spend ledger, hard budget cap
configs/            YAML configs (default.yaml; v01_open_models.yaml, pilot_v01.yaml = the v0.1 runs;
                    smoke_eval.yaml = offline check; exp0_baselines.yaml)
examples/           bring-your-own-model adapter
designs/            candidates/ (20 designs, 2 batches) and judged/ (one judge report per batch)
books/<game>/       default.md (+ meta), later variants (weak.md, misleading.md, …)
results/            filters/, ladder/, annotated/, experiments/, SUMMARY.md
archive/            superseded results (old novelty metric, old filter versions): do not cite
tests/              conformance tests run on every game
```

## Development setup (this machine)

Everything runs in WSL Ubuntu with a venv at `~/gr-venv` (`./setup.sh` creates it):

```bash
./setup.sh                                # venv + pinned requirements + tests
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
| 3b | relevance: (d) room for creativity, (e) hidden info matters; (f) skill depth is read from the ladder | `relevance --games …` | same JSON (+ `creativity_positions/`) |
| 4 | IS-MCTS ladder round robin + Elo | `ladder --games passed --n 40` | `results/ladder/<g>.json` |
| 5 | annotated self-play of strongest agent | `annotate --games passed --n 24` | `results/annotated/<g>.jsonl`, `<g>_digest.md` |
| 6 | strategy books | `books --games passed` (or `--prompt-only`) | `books/<g>/default.md` |
| 7 | LLM harness | used by stage 8; debug: `play --games G --agents llm:llm_book ismcts:50` | — |
| 8 | experiment | `experiment --config configs/exp1_anthropic.yaml` | `results/experiments/<name>/{games,moves}.jsonl` |
| 8b | novelty v2 analysis (no API cost) | `novelty --exp results/experiments/<name>` | `…/novelty.jsonl` |
| 8c | book-adherence judge | `judge --exp results/experiments/<name>` | `…/book_labels.jsonl` |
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
* **Stage 8.** Games only: every subject move is logged with the full action history, so the exact
  position can be rebuilt. Deal seeds are shared across conditions, so comparisons are paired.
* **Stage 8b, novelty v2** (`scbench/novelty.py`; settings in `configs/default.yaml → novelty`).
  Every legal move is valued by rollouts that end in a final score margin, scaled by the game's
  typical margin, using common random numbers and a staged budget (64 → 256 → 1024 rollouts for moves
  still in contention). *Sound* = within ε=0.05 of the best move. *Conventional* = the best move, the
  strong search's choice, the greedy player's choice, or a book move. *Open position* = the choice
  matters (some move loses ≥ 0.2) and ≥ 2 moves are sound. NOVEL = open, sound and unconventional,
  compared with the chance level (share of sound moves that are unconventional).
  The old metric (search visit share < 0.1) was dropped; see `archive/superseded_2026-12-13/README.md`.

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
* Counterfactual novelty check (deeper search after the novel move vs after the book move, from the
  same determinizations) can extend `novelty.RolloutValues`.
