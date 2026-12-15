# Infrastructure, compute and operations (15 Dec 2026)

## 1. Code layout

| path | content |
|---|---|
| `scbench/games/` | 28 games (+ `rules/` one-page rules each); `base.py` shared game machinery (history logs, determinization, memory aids) |
| `scbench/agents.py` | random, first, greedy, old search (`ismcts`), guided search (`gmcts`, current reference), seer variants |
| `scbench/filters.py`, `pipeline.py` | tests (a)–(e), near-miss rules; resumable per-game pipeline (filters → relevance → ladder) |
| `scbench/novelty.py` | novelty v2, room-for-creativity filter, margin-scale estimator |
| `scbench/harness/` | LLM player, memory plug-ins, book judge |
| `scbench/design/` | designer and judge prompts (all three batches) |
| `configs/default.yaml` | all thresholds, agents, novelty settings, per-game margin scales, flagged games |
| `designs/` | 50 designs, judge reports, batch-3 prompts |
| `books/` | strategy books (5, to regenerate) |
| `results/` | filters, ladders, annotated games, experiments, logs, `SUMMARY.md` |
| `archive/` | superseded results (do not cite), with READMEs explaining why |
| `docs/` | briefs, game catalogue, `DECISIONS.md`, this review folder |
| `membench/`, `docs/membench/` | benchmark 2 (in progress, separate agent) |

Main command: `./run.sh python -m scbench <stage>` inside WSL (stages: filters, relevance, pipeline, ladder,
annotate, books, experiment, novelty, judge, report, margin-scale, …). Git: one initial commit; **everything
since is uncommitted**. Recommend committing a checkpoint after your review.

## 2. Compute
* One 12-core laptop, OpenSpiel inside WSL (no Windows build of OpenSpiel). No GPU.
* Costs: rollouts take 1–4 ms; one novelty-analysed position takes 10–60 s; one game between 1000-simulation
  guided search players takes seconds (short games) to about 11 minutes (long games).
* Full evaluation of ~20 games: about 1.5–2 days at 6 processes.

## 3. Operational lessons (things that went wrong)

| problem | effect | mitigation now |
|---|---|---|
| WSL shuts down when the session ends or the laptop sleeps | long runs killed three times | runs started from an open session; pipeline is **resumable** (finished steps skipped) |
| Claude Code stops background jobs when Windows memory is low | evaluation stopped once | now 6 processes instead of 11; can be disabled with `CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP=1` |
| Account usage limit (5-hour window) | agents stopped mid-task once | run agents a few at a time; they resume after the reset |

Recommendation for v1: move compute to a Linux server (or cloud machine with a GPU, also needed for KV
eviction) and package as a Docker image.

## 4. Costs so far
* API spend: **$0** (no key). All LLM work (design, judging, implementing, writing books) was done by Claude Code
  agent sessions under your subscription.
* Estimated LLM pilot: about $0.10–0.20 per LLM game for a mid-size model at current prompt sizes; more with
  reasoning traces, long-context setups or membench.

## 5. Reproducibility
Seeded agents and deals; LLM calls cached on disk; spend ledger with a hard budget cap; every design prompt and
judge report stored; every threshold change logged in `docs/DECISIONS.md`.
