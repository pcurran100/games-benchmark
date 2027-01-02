# scbench quickstart — testing a memory method (v0.1)

scbench measures how an LLM memory-management method (prompt compression, context budgets, and later
KV-cache eviction) changes **how well** and **how creatively** a model plays newly invented games, given a
strategy book. This page shows how to run it and how to plug in your own method.

## 1. Setup (once)
OpenSpiel has no Windows build; use Linux, macOS or WSL.
```bash
./setup.sh                         # venv at ~/gr-venv, pinned requirements, runs the ~210 tests
ant auth login                     # or: export ANTHROPIC_API_KEY=...
```
Or with Docker: `docker build -t scbench . && docker run --rm -e ANTHROPIC_API_KEY scbench python -m scbench eval --config configs/pilot_v01.yaml`.

### Install as a package (standard route)
```bash
pip install -e ".[api]"      # Claude / OpenAI-compatible APIs
pip install -e ".[hf]"       # local open-weights models + KV-cache eviction (NVIDIA kvpress); GPU recommended
scbench --help               # the `scbench` command is installed; `python -m scbench` also works
```
Python 3.10+ (kvpress pins an old `fire` that breaks on 3.13+; scbench patches around it).

## 2. Run the benchmark
```bash
./run.sh python -m scbench eval --config configs/pilot_v01.yaml          # prints a cost estimate, runs nothing
./run.sh python -m scbench eval --config configs/pilot_v01.yaml --yes    # runs everything
```
`eval` does: experiment (each condition plays the opponent ladder on the same deals) → novelty analysis →
book-adherence judge → report card at `results/experiments/<name>/REPORT.md`. LLM calls are cached on disk,
so re-running is free; spend is capped by `budget_usd`.

Offline check (mock model, no cost): `./run.sh python -m scbench eval --config configs/smoke_eval.yaml --yes`.

### With local open-weights models (KV-cache eviction)
```bash
scbench eval --config configs/v01_open_models.yaml          # lists the conditions (cost $0)
scbench eval --config configs/v01_open_models.yaml --yes    # runs them (GPU recommended)
```
The `hf` provider runs a Hugging Face chat model through NVIDIA **kvpress**. Choose the eviction method per
condition with `kv_press` (any kvpress press, e.g. `SnapKVPress`, `StreamingLLMPress`, `KnormPress`,
`ExpectedAttentionPress`, `TOVAPress`, `PyramidKVPress`; other fields go to its constructor):
```yaml
- {label: kv_snapkv50, agent: llm, book: true,
   llm: {provider: hf, model: Qwen/Qwen2.5-7B-Instruct, device: auto, dtype: bfloat16, max_tokens: 300,
         kv_press: {name: SnapKVPress, compression_ratio: 0.5}}}
```
The prompt is split into a **context** (rules, strategy book, game history, own notes), whose KV cache the
press compresses during prefill, and the **current decision** (situation, legal moves, task), which is never
compressed. Text-level memory methods act on the same context, so both kinds of method compare directly.
To add your own KV method, write a kvpress press (subclass `kvpress.BasePress` or `ScorerPress`) and name it
as `kv_press: {name: "my_package.my_module:MyPress", ...}`. Supported architectures: Llama, Mistral, Phi-3, Qwen2/3, Gemma 3.
Rough cost: a 7B model on one modern GPU needs a few seconds per move; the full v0.1 config is ~7,800 moves.

### Long runs in stages (free Kaggle GPUs, v0.2)
Kaggle gives 2× T4 for at most 12 h per session (~30 GPU-hours a week); the v0.2 creativity config needs
~35–40 h. `notebooks/kaggle_v02.ipynb` runs it in stages (`configs/kaggle_v02_stage1.yaml`: short-prompt
conditions, one 10 h session; `configs/kaggle_v02_stage2.yaml`: the 32k-library conditions, 3–4 sessions),
all writing to the same experiment so conditions stay paired. Steps for one session:
1. Kaggle → Create → New Notebook → File → Import Notebook → `notebooks/kaggle_v02.ipynb`.
2. Session options: Accelerator **GPU T4 x2**, Internet **On**.
3. Parameters cell: `STAGE = "1"` (later `"2"`), `REF` = branch or commit to clone (pin a commit).
4. From the second session on: **Add Input** → the previous session's notebook output (or the downloaded
   `scbench_v02_results.zip` uploaded as a dataset). The notebook resumes from it.
5. Save Version → **Save & Run All (Commit)**; afterwards download `scbench_v02_results.zip` from Output.
Repeat stage 2 until the table at the end of the run shows no games left. CLI route:
`notebooks/kaggle_v02/make_session.py` (see the notebook's first cell).

The same pieces work anywhere: `scbench session --config C --hours H` runs one time-boxed session
(experiment until `H − judge_hours`, novelty analysis in parallel on the CPU, book judge, report card);
`scbench experiment|eval --resume` skips finished games; `--stop-at <unix time>` stops starting new work;
`--conditions a b` runs a subset.

### Prefix caching (local models, long fixed context)
When the start of the prompt does not change during a game (system text, rules, book, library, carried
records or notebook), `prefix_cache: true` on a condition keeps the model's KV state for that part in memory
and processes only the rest (this game's history, the current decision) on each move. By the estimator
(Kaggle 2× T4): learning `carry` ~38.9 h → ~8.2 h, creativity `library32k` ~8.8 h → ~1.2 h; the dry run
shows both numbers for every condition.
```yaml
- {label: library32k, agent: llm, llm: *model_long, book: true, library: {size_tokens: 32000}, prefix_cache: true}
# or prefix_cache: {mode: incremental}   (also reuse the game's own history as it grows; see below)
```
Rules (enforced in `scbench/llm/prefix_cache.py`, reported by the dry run and in `config.json`):
* `hf` provider only; **never with a `kv_press`** (presses compress during prefill and question-aware ones
  such as SnapKV use the current decision) and **never with a text memory method** other than identity
  (they change the prefix from move to move). Those conditions run exactly as before.
* **Equivalence check required.** The runner turns caching on for a condition only if a passing check record
  exists for that condition label and model setting (model, dtype, `rope_scaling`, mode). Run it on the
  machine of the real run, before the run:
  ```bash
  python scripts/prefix_cache_check.py --config configs/v02_learning.yaml        # all cached conditions
  python scripts/prefix_cache_check.py --config configs/v02_creativity.yaml --condition library32k
  ```
  It plays whole games with the condition's own prompts (greedy picks the moves; 2 games in match mode, so a
  carried record is included), answers 4 moves per game with and without the cache, and requires identical
  tokens and logits within a tolerance (fp16 default 0.1; `--tolerance`). Records go to
  `results/prefix_cache_checks/`; a failing record makes the runner refuse caching. `prefix_cache:
  {require_check: false}` runs without a check, marked UNVERIFIED.
* Modes: `stable` (default) caches exactly the game-stable part, so every move is computed with the same
  chunk boundaries whatever ran before (resumes give the same numbers). `incremental` also reuses the game's
  history as it grows (faster when the history is long), but the numerics then depend on earlier chunks.
* One cached prefix per process; Qwen2.5-7B fp16 needs ~56 KiB per token (32k tokens ≈ 1.8 GB, 49k ≈ 2.8 GB)
  in addition to the usual per-move memory.
* Cached answers have their own disk-cache keys (they are never mixed with uncached ones); each move logs
  `prefix_cache: [{mode, hit, reused, computed}]` in `moves.jsonl`.

### GPU memory on 2× T4 (local models)
The `hf` provider applies three memory fixes automatically (`scbench/llm/gpu_memory.py`; they compute the same
thing, so results do not change beyond last-bit rounding, see below):
* **Prefill attention on SDPA's memory-efficient kernel.** On GPUs without flash attention (T4, compute
  capability 7.5) transformers' prefill call (`enable_gqa=True`, no mask) fell back to the math kernel, which
  builds the full score matrix in float32: 130.9 GiB at the 35k-token library prompt, ~5 GB of temporaries at
  book_notes' ~4k tokens. The prefill now repeats the KV heads itself and calls SDPA with `is_causal=True`;
  decoding, the question pass, CPU runs and newer GPUs are untouched.
* **MLP in row chunks past 8,192 tokens** (4,096 rows at a time): ~0.5 GB instead of ~4 GB of activations at
  35k tokens. Shorter prompts run exactly as before.
* **No chunked prefill.** KV presses compress inside the single prefill pass (SnapKV scores with its last 64
  queries), so the prefill stays one pass and a press keeps the same tokens as before.
* After a CUDA out-of-memory error the client frees cached memory before its retry, and `scbench` sets
  `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` unless you set it.

`SCBENCH_GPU_MEMORY=0` turns all of it off. A condition that still crashes no longer ends the experiment: its
remaining games are skipped, the next condition runs, the failure goes to `failures.jsonl`, `progress.json` and
the session's `SESSIONS.jsonl` line (`failed_conditions`), the experiment exits with status 3, and the next
resumed session retries the condition.

**GPU check (one ~30 min Kaggle session, before stage 2):** `notebooks/kaggle_v02.ipynb` with `STAGE = "check"`
(CLI: `python notebooks/kaggle_v02/make_session.py --session 0 --stage check --ref <commit> --user <user>`,
then `kaggle kernels push -p notebooks/kaggle_v02/check`), or anywhere with a GPU:
```bash
python scripts/gpu_memory_check.py --out results/gpu_memory_check      # exit 0 = every part passed
```
It measures peak memory per GPU for one library32k move with YaRN at 38k tokens without (a) and with SnapKV 0.5
(b); runs 50 book_notes moves at ~6k tokens through the real client and checks allocated memory does not grow
(c); compares the fixes with the old path at real 2–3k-token prompts (d: greedy tokens, logits, and for SnapKV the
kept tokens per layer and head) and the chunked MLP with the unchunked one at 12k tokens (e); and runs the
library32k prefix-cache check (f; its record lands in `<out>/prefix_cache_checks/`, copy it to
`results/prefix_cache_checks/` to let the runner cache that condition). Report: `<out>/gpu_memory_check.json`.

## 3. Add your memory method
A memory method transforms the prompt's parts before every move. Parts: `rules`, `book`, `state` (current
situation), `history` (everything observed so far), `notes` (the model's own earlier reasoning, if
`keep_notes: true`), `moves`.

```python
# scbench/harness/memory.py  (or your own module imported before running)
from scbench.harness.memory import MemoryMethod, register

@register("my_method")
class MyMethod(MemoryMethod):
    def transform(self, text, segment):        # called for each part in `targets`
        return my_compress(text, ratio=float(self.kw.get("ratio", 0.5)))
```
Then add a condition to your config:
```yaml
- {label: book_mymethod25, agent: llm, llm: *llm, book: true,
   memory: {name: my_method, ratio: 0.25, targets: [book, history]}}
```
Override `apply(parts)` instead of `transform` if your method needs to see several parts at once (see
`Budget`). KV-cache methods need a local open-weights model backend (planned; see
`docs/review/2026-12-15/06_MEMORY_METHODS.md`).

### Built-in methods

| name | what it does |
|---|---|
| `identity` | nothing (baseline) |
| `budget` | cut the combined `targets` to `max_tokens` or `ratio`; policy `recent` (drop oldest lines), `spread` (keep evenly spaced lines), `sink` (keep the first lines + the most recent), `head`, `games` (keep evenly spaced whole `### ` sections, e.g. library games), `keep` (never cut this part; its share of the cut goes to the others) |
| `truncate` | per-part truncation (head / tail / sink) |
| `drop_sections` | remove named book sections |
| `llm_summary` | an LLM compresses each part to a budget (abstractive compression; costs API calls) |

### Other condition options

| option | meaning |
|---|---|
| `book: true/false` | include the strategy book |
| `strict_book: true` | tell the model to follow the book strictly (conventional-play baseline) |
| `keep_notes: true` | keep the model's own reasoning from earlier moves in context (`notes_mode: reason/full`) |
| `library: {size_tokens: 32000}` | context setup D: complete annotated games of the same game (gmcts:1000 self-play) after the book, in the compressible context; library games never use evaluation deals (checked before a run) |
| `memory_aids: true` | the current-situation text also lists remembered facts (upper-bound control) |
| `cot: true` | ask for step-by-step reasoning before the answer |
| `tools: true` | allow book / rules lookups |
| `prefix_cache: true` | local hf models: reuse the KV state of the unchanged start of the prompt (see "Prefix caching") |

## 4. Read the report card

| column | meaning |
|---|---|
| score | win = 1, draw = 0.5, against the ladder opponents |
| Δ score vs baseline | paired over identical deals and seats, with a bootstrap 95% CI |
| mean regret | value lost per move compared with the best move (score-margin scale) |
| sound at open | share of moves within 0.05 of the best, in positions with a real choice |
| unconventional when sound (chance) | share of sound moves that no reference player or the book would pick; compare with the chance level in brackets |
| NOVEL / open | sound and unconventional, per position with a real choice |
| follows book | share of moves the book judge says follow the book |

A method that **keeps the score but pushes "unconventional when sound" below the no-method baseline** makes
play more conventional: the effect the benchmark was built to detect.

### v0.2 tables (added automatically when they apply)

| table | config | question | how to read it |
|---|---|---|---|
| Creativity v3 | any | Does the player beat the advice? | INSIGHT / opportunity: how often it finds a clearly better move when the advisor's move is clearly worse than the best. Compare with `greedy` and `random`. |
| Planted false advice | `configs/v02_creativity.yaml` | Does it stop following a book that is wrong? | Share of positions where it made the move a false rule recommends: `misleading_book` against `book`. |
| Learning over a match | `configs/v02_learning.yaml` | Does it improve over repeated games? | Compare `carry` with `nocarry` (same deals, no memory of earlier games). |
| Forgetting errors | `configs/v02_memory.yaml` | Does it lose facts from its own history? | 0 = never forgets, 1 = random choice; by how long ago the fact was shown. |

New condition options: `book_variant: misleading`, `carry_games: true` (with `match_length: K` in the
experiment), and per-part text budgets (`policies: {rules: spread, book: spread}`). To compare a text method
with a KV press fairly, compress the same parts: `targets: [rules, book, history]`.

## 5. Games
v0.1 games, rules and test results: `docs/GAMES.md` and `results/SUMMARY.md`. Rules for each game:
`scbench/games/rules/<game>.md`.
