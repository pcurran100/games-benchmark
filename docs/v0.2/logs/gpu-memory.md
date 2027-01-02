# GPU memory on 2× T4 (v0.2, branch v02-gpu-memory, 1 Jan 2027)

Task: the first real Kaggle session (stage 1 of the creativity track, code 742740f, torch 2.11.0+cu130,
transformers 5.2.0, kvpress 0.5.5, Qwen2.5-7B-Instruct fp16 on 2× T4) hit two CUDA out-of-memory failures. Fix
them so the runs fit, without changing results (same prompts, greedy decoding, presses compress the same tokens).

## Evidence (results/kaggle_v02_dl/s1v2 in the v02 worktree)
1. Sanity check (c), one library32k move with YaRN: `Tried to allocate 130.91 GiB` on GPU 0 in the prefill.
2. `book_notes` died after 16/24 games: `Tried to allocate 660.00 MiB` on GPU 1 with 13.60 GiB allocated, inside
   `sdpa_attention_forward`, in the kvpress prefill (`self.model.model(input_ids=context_ids, ...)`). Largest
   recorded book_notes prompt: 3,767 tokens. The whole experiment process died, so `book_yarn` never ran; the
   session still judged/analysed what existed and exited 1.
3. Sanity check (b) peaks (GiB per GPU) grew quadratically with the prompt: 2,255 tok [7.5, 9.2], 2,938 [7.8, 9.5],
   3,259 [8.4, 10.1].

## Diagnosis
* **The prefill attention ran on PyTorch's math kernel.** transformers 5.2.0 `sdpa_attention_forward` passes
  `enable_gqa=True` whenever `attention_mask is None` (Qwen2.5-7B: 28 query heads, 4 KV heads). In the prefill the
  causal mask is dropped (`_ignore_causal_mask_sdpa`: no padding and q_len == kv_len) in favour of `is_causal=True`,
  so exactly the prefill gets `enable_gqa`. PyTorch implements GQA in the flash kernel (sm80+) and the math kernel;
  the T4 is sm75 and the memory-efficient kernel does not take `enable_gqa`, so SDPA falls back to math, which
  materialises the score matrix, in float32 for fp16 inputs (PyTorch >= 2.5 upcasts in the math backend).
  Arithmetic: 28 × L² × 4 bytes = 130.91 GiB ⇔ L = 35.4k tokens (the library prompt); at L ≈ 3.8k one such
  temporary is 1.6 GB and the math path holds ~3 (scores, softmax, masked-row fix-up), which on top of ~8 GB of
  weights on GPU 1 is the 13.6 GiB of the book_notes crash. The quadratic peaks in (3) fit 175 bytes/token²
  ≈ 28 heads × 4 bytes × 1.6 live copies.
* **No accumulation found.** Each kvpress call makes its own DynamicCache and returns only text; prefix caching
  was off in stage 1; `reserved but unallocated` was only 93 MiB (expandable segments were already on in the
  notebook), so neither a leak nor fragmentation: the book_notes crash is the math kernel at a moderate length.
  Part (c) of the GPU check measures it (allocated memory after each of 50 moves).
* **Second problem waiting behind the first:** at 35k tokens the MLP activations alone are 3 × L × 18,944 × 2
  bytes ≈ 4 GB per layer call (gate, up, product), on top of ~7.6 GB of weights and ~1 GB of KV per GPU.
* Decoding steps (one query row) and the question pass (it has a mask, so transformers repeats the KV heads and
  SDPA can use the memory-efficient kernel) were not the problem.

## Fixes (scbench/llm/gpu_memory.py; on by default for the hf provider, `SCBENCH_GPU_MEMORY=0` = off)
1. **Prefill attention**: a wrapper around the registered "sdpa" attention function. For a prefill (q_len ==
   kv_len > 1, no mask, grouped-query heads, causal) on a CUDA device with compute capability < 8.0, it repeats
   the KV heads (transformers' `repeat_kv`) and calls SDPA with `is_causal=True`, no `enable_gqa`, the same scale,
   and sets `module.masked_key_indices = None` as kvpress's own patch does in a prefill. Memory-efficient kernel,
   O(L) memory. Everything else goes through the original function unchanged.
2. **MLP in row chunks** above 8,192 tokens (4,096 rows per chunk), per decoder layer (the MLP is row-wise).
   Prompts of <= 8,192 tokens (all stage-1 conditions) run exactly as before.
3. **Not done: chunked prefill.** kvpress presses compress in a forward hook that fires only when
   `cache_position[-1] + 1 == q_len` (the first chunk), and SnapKV scores keys with the last `window_size` (64)
   queries of the pass, so a chunked prefill would keep different tokens (and compress only the first chunk).
   With fixes 1 and 2 the single pass fits, so presses see exactly the pass they saw before. kvpress 0.5.5 has no
   option that chunks the prefill while keeping the press semantics.
4. After a CUDA OOM, `LLMClient._with_retries` clears the prefix cache and calls `empty_cache()` **outside** the
   `except` block (inside it, the traceback still pins the tensors) before retrying. `scbench/__main__.py` sets
   `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` unless set (allocator only).
5. `max_memory` per GPU: not changed. With fixes 1–2 the activations are small, and changing the device map would
   only move layers between GPUs; the check reports the per-GPU peaks, so it can be revisited with data.

**Is it result-preserving?** Same prompts, same greedy decoding, same press code path on the same single prefill.
The attention kernel is different (memory-efficient: fp16 inputs, fp32 accumulation; the old math path upcast to
fp32), so logits can differ in the last bits and, at a near-tie, a greedy token could differ. On the CPU the
patched and unpatched paths give identical tokens (below). On the GPU, part (d) of the check measures it at real
2–3k-token prompts, where the old path still fits. Already-finished stage-1 conditions were computed with the
math kernel; the rest of stage 1 (8 book_notes games, book_yarn) and all of stage 2 use the new kernel.

## Crash containment (scbench/experiment.py, session.py)
`_job` catches any exception of a match, frees GPU memory outside the `except`, and returns a failure record;
later matches of that condition in the same worker are skipped (`{"skipped": true}`), so the session moves on to
the next condition (book_yarn would have run). The runner prints the failure, appends it to `failures.jsonl`,
keeps `failed_conditions` in `progress.json` (error, OOM flag, first failed game, failed/skipped jobs), exits 3;
the session logs it and writes `failed_conditions` into its SESSIONS.jsonl line; the notebook's final assert
still flags the session. The failed condition's games stay "to play", so the next resumed session retries them.
Not covered: a worker killed by the OS (host RAM OOM) still stalls the pool until the deadline.

## Verification on the CPU
Env: WSL venv (torch 2.16 CPU, transformers 5.27.1, kvpress 0.5.5) and, for presses, transformers **5.2.0** (the
Kaggle version) shadowed via PYTHONPATH (kvpress 0.5.5 presses crash on transformers 5.27: `KeyError:
'past_key_values'` in the press hook, so press tests skip there).
* tests/test_gpu_memory.py, tiny random Llama and Qwen2 models (GQA 4/2) behind the real kvpress pipeline, patch
  forced on the CPU (`PREFILL_MODE = "always"`): identical greedy tokens and max |Δlogit| < 1e-4 patched vs
  unpatched for Llama/Qwen2 × no rope scaling/YaRN; with SnapKV 0.5 (± YaRN) the kept token indices are identical
  in every layer and head and tokens identical; the patch fires once per layer in the prefill only; row-chunked
  MLP (forced: chunks of 37 rows) identical with and without SnapKV; prefix-cache path (stable part + masked rest)
  still matches the uncached run; OOM retry frees memory; a crashing condition is contained (resume retries it),
  CLI exit 3, SESSIONS.jsonl records it; `make_session.py --stage check`. 14/14 pass with transformers 5.2.0
  (run before the make_session test was added). Full suite with the venv's 5.27.1: 630 passed, 5 skipped (3
  of them: the press tests of this file, which need transformers 5.2.0).
* CPU smoke of the GPU check with a real Qwen2 model (Qwen2.5-0.5B-Instruct fp32, 14 query / 2 KV heads,
  transformers 5.2.0, patch forced, `--quick`): part d on real benchmark prompts (turning_point ply 0, 2,152
  tokens; lamplight_ledger ply 8, 2,250; saros_seals ply 16, 2,767), each without a press and with SnapKV 0.5:
  6/6 identical, max |Δlogit| **0.0** (bit-identical on the CPU), SnapKV kept tokens identical in 24/24 layers;
  part e (MLP chunked above 1,000 tokens, 2,549-token prompt, ± SnapKV): identical, max |Δlogit| 0.0, 24 chunked
  MLP calls; part c (4 book_notes moves through the real client, 2,271-2,490 tokens): ran, 4/4 parsed (no CUDA
  memory numbers on the CPU). Parts a, b, f (35-38k-token prompts) were not run on the CPU.

## GPU check (for the coordinator; not run here)
`notebooks/kaggle_v02.ipynb` with `STAGE = "check"` (or `make_session.py --session 0 --stage check`), ~25–30 min:
probe (which SDPA kernels accept which call), d (equivalence, 9 real prompts × no press/SnapKV), e (chunked MLP at
12k), c (50 book_notes moves padded to ~6k, memory growth < 0.1 GiB), a/b (library32k move at 38k tokens with YaRN,
without/with SnapKV, peak < 14 GiB per GPU), f (library32k prefix-cache check, 2 moves; record in
`gpu_check/prefix_cache_checks/`). Output: `v02_creativity/gpu_check/gpu_memory_check.json` and `gpu_check.log`.

## Open questions
* Part (d) may show rare token differences vs the math path at near-ties; if so, decide whether the finished
  stage-1 conditions (math kernel) should be re-run under the new kernel for strict comparability (~3.5 h).
* The question pass after a 38k context relies on the memory-efficient kernel accepting a boolean mask (the probe
  reports `efficient/masked_question_pass`); if it is refused, that pass falls back to math (~7 GB at 600 query
  rows × 38k keys) and needs query-row chunking.
* The prefix-cache record from part (f) must be copied into `results/prefix_cache_checks/` of the repo (commit)
  before stage 2 can cache library32k.
