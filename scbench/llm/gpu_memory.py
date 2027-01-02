"""GPU memory fixes for the local hf (kvpress) provider on 2x T4 (Kaggle), without changing what is computed.

Diagnosis (first Kaggle session of v0.2 stage 1, 1 Jan 2027; docs/v0.2/logs/gpu-memory.md):

* The context prefill ran SDPA on PyTorch's **math kernel**, which materialises the full attention score matrix
  (and, since PyTorch 2.5, in float32 for float16 inputs): 28 heads x L x L x 4 bytes = 130.9 GiB at L = 35.4k
  (the library prompt; the OOM in sanity check c) and ~1.6 GB per temporary at L = 3.8k (book_notes; three such
  temporaries plus 7-8 GB of weights filled GPU 1). Why the math kernel: transformers' sdpa_attention_forward
  passes `enable_gqa=True` whenever there is no attention mask (i.e. exactly in the prefill, where the causal
  mask is dropped in favour of `is_causal=True`). PyTorch's GQA support is in the flash kernel (sm80+) and the
  math kernel only; a T4 (sm75) has no flash kernel, and the memory-efficient kernel does not take
  `enable_gqa`, so the dispatcher falls back to math. Decoding and the question pass were not affected in the
  same way (decoding: one query row; question pass: it has a mask, so transformers repeats the KV heads itself
  and SDPA uses the memory-efficient kernel).

Fixes (all on by default for the hf provider; `SCBENCH_GPU_MEMORY=0` turns every one off):

1. `prefill attention` - for a prefill (query length == key length > 1, no mask, grouped-query heads) on a GPU
   without flash attention (compute capability < 8.0), the KV heads are repeated explicitly (transformers' own
   `repeat_kv`) and SDPA is called with `is_causal=True` and no `enable_gqa`: the same causal attention, which
   the memory-efficient kernel computes in O(L) memory. Everything else (decoding steps, the question pass,
   prefix-cache continuation chunks, CPU runs, A100/H100) goes through the original function unchanged.
   Numerics: same prompt, same operations, but another kernel (fp32 accumulation over fp16 inputs instead of a
   fp32 upcast), so logits can differ in the last bits; scripts/gpu_memory_check.py measures it (part d).
2. `MLP in row chunks` - only for sequences longer than MLP_CHUNK_ABOVE (8192) tokens: each decoder layer's MLP
   (row-wise: the same function of every token) is evaluated over blocks of MLP_CHUNK rows and concatenated.
   The intermediate activations (3 x L x 18,944 x 2 bytes = 4 GB at L = 35k for Qwen2.5-7B) shrink to ~0.5 GB.
   Prompts of <= 8192 tokens (all stage-1 conditions) run exactly as before.
3. Not chunked: the prefill itself. KV presses compress inside the single prefill pass (the hook runs when
   `cache_position[-1] + 1 == q_len`, i.e. on the first chunk only, and SnapKV scores with the last
   `window_size` queries of the pass), so a chunked prefill would keep different tokens. With fixes 1 and 2 the
   38k-token prefill fits in one pass, so presses see exactly the same pass as before.
4. `free()` after an out-of-memory error (called outside the `except` block so the traceback no longer pins the
   tensors), before the client's retry; and `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` set by
   `scbench/__main__.py` before CUDA starts (allocator setting only).
"""

from __future__ import annotations

import gc
import os
import types
from typing import Optional

MLP_CHUNK_ABOVE = 8192          # sequences longer than this run the MLP in row chunks
MLP_CHUNK = 4096                # rows per chunk

# "auto": patch prefill attention on CUDA devices without flash attention (compute capability < 8.0);
# "always": also on CPU and newer GPUs (tests, experiments); "never": off. Env SCBENCH_GPU_MEMORY=0 -> never.
PREFILL_MODE = "auto"
STATS = {"prefill_patched": 0, "mlp_chunked": 0}   # counters (tests and the GPU check read them)

_CAPABILITY: dict = {}


def enabled() -> bool:
    return os.environ.get("SCBENCH_GPU_MEMORY", "1") not in ("0", "false", "False", "off")


def _needs_prefill_patch(t) -> bool:
    if PREFILL_MODE == "never":
        return False
    if PREFILL_MODE == "always":
        return True
    if not getattr(t, "is_cuda", False):
        return False
    import torch
    idx = t.device.index if t.device.index is not None else torch.cuda.current_device()
    if idx not in _CAPABILITY:
        _CAPABILITY[idx] = tuple(torch.cuda.get_device_capability(idx))
    return _CAPABILITY[idx] < (8, 0)


def _repeat_kv(x, n_rep: int):
    """transformers' repeat_kv: (b, kv_heads, L, d) -> (b, kv_heads * n_rep, L, d)."""
    if n_rep == 1:
        return x
    b, h, s, d = x.shape
    return x[:, :, None, :, :].expand(b, h, n_rep, s, d).reshape(b, h * n_rep, s, d)


def _wrap_sdpa(inner):
    def scbench_prefill_sdpa(module, query, key, value, attention_mask, dropout=0.0, scaling=None,
                             is_causal=None, **kwargs):
        groups = getattr(module, "num_key_value_groups", 1) or 1
        q_len = query.shape[2]
        if (enabled() and attention_mask is None and q_len > 1 and key.shape[2] == q_len and groups > 1
                and not kwargs.get("output_attentions", False) and kwargs.get("softcap") is None
                and kwargs.get("position_bias") is None and _needs_prefill_patch(query)):
            causal = is_causal if is_causal is not None else getattr(module, "is_causal", True)
            if causal:
                import torch
                module.masked_key_indices = None         # what kvpress's attention_patch does in a prefill
                out = torch.nn.functional.scaled_dot_product_attention(
                    query, _repeat_kv(key, groups), _repeat_kv(value, groups), attn_mask=None,
                    dropout_p=dropout, scale=scaling, is_causal=True)
                STATS["prefill_patched"] += 1
                return out.transpose(1, 2).contiguous(), None
        return inner(module, query, key, value, attention_mask, dropout=dropout, scaling=scaling,
                     is_causal=is_causal, **kwargs)
    scbench_prefill_sdpa._scbench_inner = inner
    return scbench_prefill_sdpa


def install_attention_patch() -> bool:
    """Wrap transformers' registered "sdpa" attention function (idempotent). Returns True if installed."""
    try:
        from transformers.modeling_utils import ALL_ATTENTION_FUNCTIONS
    except ImportError:
        return False
    cur = ALL_ATTENTION_FUNCTIONS["sdpa"]
    if getattr(cur, "_scbench_inner", None) is not None:
        return True
    ALL_ATTENTION_FUNCTIONS["sdpa"] = _wrap_sdpa(cur)
    return True


def uninstall_attention_patch():
    from transformers.modeling_utils import ALL_ATTENTION_FUNCTIONS
    cur = ALL_ATTENTION_FUNCTIONS["sdpa"]
    inner = getattr(cur, "_scbench_inner", None)
    if inner is not None:
        ALL_ATTENTION_FUNCTIONS["sdpa"] = inner


def _decoder_layers(model):
    base = getattr(model, "model", model)
    base = getattr(base, "language_model", base)
    return list(getattr(base, "layers", []))


def chunk_mlps(model, above: Optional[int] = None, chunk: Optional[int] = None) -> int:
    """Make every decoder layer's MLP process sequences longer than `above` tokens in blocks of `chunk` rows
    (idempotent; the thresholds are read at call time from MLP_CHUNK_ABOVE / MLP_CHUNK unless given here).
    Returns the number of MLPs wrapped."""
    n = 0
    for layer in _decoder_layers(model):
        mlp = getattr(layer, "mlp", None)
        if mlp is None or getattr(mlp, "_scbench_chunked", False):
            continue
        orig = mlp.forward                      # bound method (or accelerate's hooked forward)

        def fwd(self, x, *a, _orig=orig, **kw):
            lim = above if above is not None else MLP_CHUNK_ABOVE
            size = chunk if chunk is not None else MLP_CHUNK
            if not enabled() or x.dim() != 3 or x.shape[1] <= lim or a or kw:
                return _orig(x, *a, **kw)
            import torch
            STATS["mlp_chunked"] += 1
            return torch.cat([_orig(x[:, i:i + size]) for i in range(0, x.shape[1], size)], dim=1)
        mlp.forward = types.MethodType(fwd, mlp)
        mlp._scbench_chunked = True
        mlp._scbench_orig_forward = orig
        n += 1
    return n


def unchunk_mlps(model):
    for layer in _decoder_layers(model):
        mlp = getattr(layer, "mlp", None)
        if mlp is not None and getattr(mlp, "_scbench_chunked", False):
            mlp.forward = mlp._scbench_orig_forward
            del mlp._scbench_orig_forward
            mlp._scbench_chunked = False


def prepare_model(model) -> dict:
    """Apply the memory fixes to a loaded model (called by the hf provider when it loads a pipeline)."""
    if not enabled():
        return {"enabled": False}
    att = install_attention_patch()
    dev = str(getattr(model, "device", "cpu"))
    n = chunk_mlps(model) if dev.startswith("cuda") or PREFILL_MODE == "always" else 0
    return {"enabled": True, "attention_patch": att, "mlp_chunked_layers": n}


def free():
    """Return cached blocks to the driver (after an OOM, or between steps)."""
    gc.collect()
    try:
        import torch
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
    except ImportError:
        pass


def is_oom(e: BaseException) -> bool:
    try:
        import torch
        oom = getattr(torch, "OutOfMemoryError", None) or torch.cuda.OutOfMemoryError
        if isinstance(e, oom):
            return True
    except ImportError:
        pass
    return "out of memory" in str(e).lower()


def memory_report() -> dict:
    """Allocated / peak / reserved GiB per GPU (empty without CUDA)."""
    try:
        import torch
        if not torch.cuda.is_available():
            return {}
        g = 2 ** 30
        n = torch.cuda.device_count()
        return {"allocated": [round(torch.cuda.memory_allocated(i) / g, 3) for i in range(n)],
                "peak": [round(torch.cuda.max_memory_allocated(i) / g, 3) for i in range(n)],
                "reserved": [round(torch.cuda.memory_reserved(i) / g, 3) for i in range(n)]}
    except ImportError:
        return {}


def reset_peaks():
    try:
        import torch
        if torch.cuda.is_available():
            for i in range(torch.cuda.device_count()):
                torch.cuda.reset_peak_memory_stats(i)
    except ImportError:
        pass


# ---------------------------------------------------------------------------------------------------------
# instrumented run (equivalence checks): the kvpress pipeline's computation for a prefill press (or none),
# returning generated ids, per-step float32 logits and, for score-based presses, the kept token indices
# ---------------------------------------------------------------------------------------------------------
def run_instrumented(pipe, context: str, question: str, max_new_tokens: int, press=None,
                     keep_logits: bool = True) -> dict:
    """Mirror of KVPressTextGenerationPipeline._forward for press=None or a prefill press (ScorerPress family
    such as SnapKV): one prefill of the whole context inside the press context, then greedy decoding.
    Returns {text, ids, logits, context_tokens, kept}; kept = per layer, the sorted token indices a score-based
    press keeps (per KV head), or None."""
    import contextlib
    import torch
    from transformers import DynamicCache
    from scbench.llm import prefix_cache as pc
    kept = None
    if press is not None and hasattr(press, "score") and hasattr(press, "compression_ratio"):
        from kvpress.utils import compute_n_kept
        kept = []
        real_score = press.score

        def recording_score(module, hidden_states, keys, values, attentions, kwargs):
            s = real_score(module, hidden_states, keys, values, attentions, kwargs)
            if press.compression_ratio > 0:
                n = compute_n_kept(keys.shape[2], press.compression_ratio)
                kept.append(s.topk(n, dim=-1).indices.sort(dim=-1).values.cpu())
            return s
        press.score = recording_score
    try:
        with torch.no_grad():
            ci, qi = pc._prepare(pipe, context, question)
            ci = ci.to(pipe.model.device)
            cache = DynamicCache()
            with (press(pipe.model) if press is not None else contextlib.nullcontext()):
                pipe.model.model(input_ids=ci, past_key_values=cache)
            text, ids, logits = pc._generate(pipe, qi, cache, ci.shape[1], max_new_tokens, keep_logits)
            del cache
    finally:
        if kept is not None:
            del press.score
    return {"text": text, "ids": ids, "logits": logits, "context_tokens": int(ci.shape[1]), "kept": kept}


def compare_runs(a: dict, b: dict) -> dict:
    """Token-by-token / logit comparison of two instrumented runs, plus kept-token agreement for presses."""
    from scbench.llm.prefix_cache import compare
    r = compare(a, b)
    if a.get("kept") is not None and b.get("kept") is not None:
        same_layers, jacc = 0, []
        for ka, kb in zip(a["kept"], b["kept"]):
            if ka.shape == kb.shape and bool((ka == kb).all()):
                same_layers += 1
                jacc.append(1.0)
            else:
                inter = uni = 0
                for ha, hb in zip(ka.reshape(-1, ka.shape[-1]), kb.reshape(-1, kb.shape[-1])):
                    sa, sb = set(ha.tolist()), set(hb.tolist())
                    inter += len(sa & sb)
                    uni += len(sa | sb)
                jacc.append(inter / uni if uni else 1.0)
        r.update({"kept_layers": len(a["kept"]), "kept_layers_identical": same_layers,
                  "kept_min_jaccard": min(jacc) if jacc else None})
    return r
