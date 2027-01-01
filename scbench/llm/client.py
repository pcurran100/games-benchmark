"""Provider-agnostic LLM client with disk caching and spend tracking.

Providers
---------
anthropic   Anthropic Messages API (needs ANTHROPIC_API_KEY or SDK-resolvable creds)
python      bring your own model: extra field `callable: "my_package.my_module:generate"`, a function
            generate(context: str, question: str, max_new_tokens: int, **kwargs) -> str. Same
            context/question split as hf; any other config fields are passed as kwargs. Use this
            to plug in a model or KV-cache method that is not built on kvpress.
hf          local open-weights model (Hugging Face transformers) run through NVIDIA kvpress, with an
            optional KV-cache compression "press" (extra field kv_press: {name: SnapKVPress,
            compression_ratio: 0.5, ...}); fields device ("auto"/"cuda"/"cpu"), dtype ("bfloat16"/...),
            rope_scaling (passed to the model config, e.g. YaRN for prompts past the native window)
            Needs the [hf] extra. The prompt is split at QUESTION_MARKER: everything before it is the
            context the press compresses, everything after it (current decision) is never compressed.
            Prefix caching (no press only): complete(..., prefix_cache=mode, prefix_chars=n) reuses the
            model's KV state for the unchanged start of the prompt; see scbench/llm/prefix_cache.py.
            GPU memory (2x T4): the prefill uses SDPA's memory-efficient kernel and the MLP runs in row
            chunks past 8k tokens; same computation, see scbench/llm/gpu_memory.py.
openai      OpenAI Chat Completions; also any OpenAI-compatible server via base_url
            (vLLM, OpenRouter, Together, local llama.cpp ...)
claude_cli  shells out to `claude -p` (uses a logged-in Claude Code; no key)
mock        deterministic offline stand-in for plumbing tests (NOT a model)

Every call goes through `LLMClient.complete`, which
  * looks up / stores the response in an on-disk cache keyed by a hash of
    (provider, model, system, messages, params, cache_salt),
  * records token usage and estimated USD cost in a JSONL spend ledger,
  * refuses calls once the configured budget is exhausted (BudgetExceeded).
"""

from __future__ import annotations

import hashlib
import json
import os
import random
import re
import subprocess
import threading
import time
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Any, Dict, List, Optional

# USD per 1M tokens (input, output). Extend as needed; unknown models cost 0
# in the ledger but are flagged.
PRICES = {
    "claude-fable-5-2": (8.0, 40.0),
    "claude-opus-5-5": (4.0, 20.0),
    "claude-opus-5": (5.0, 25.0),
    "claude-sonnet-5-5": (2.0, 10.0),
    "claude-sonnet-5": (2.0, 10.0),
    "claude-haiku-5-5": (0.10, 0.50),
    "claude-haiku-4-5": (1.0, 5.0),
    "gpt-4o": (2.5, 10.0),
    "gpt-4o-mini": (0.15, 0.6),
    "mock": (0.0, 0.0),
}


# Models that accept the server-side refusal fallback ("fallbacks": "default").
FALLBACK_MODELS = {"claude-fable-5-2", "claude-fable-5-1", "claude-opus-5-5", "claude-opus-5", "claude-sonnet-5-5"}


# The harness puts this line between the compressible context (rules, book, history, notes) and the
# current decision (situation, legal moves, task). The hf provider compresses only the part before it.
QUESTION_MARKER = "=== CURRENT DECISION ==="

_HF_PIPES = {}  # (model, device, dtype) -> kvpress pipeline, one per process
# Local models (hf, python providers) are loaded once per process and are not thread-safe: callers that use
# threads (e.g. the book judge) are serialised here, so a model is never loaded or run twice at once.
_LOCAL_LOCK = threading.Lock()


def release_local_models():
    """Drop every loaded hf pipeline and free its GPU memory. Called before a model with a different setting
    (e.g. the YaRN variant of the same model) is loaded, and by notebooks between steps."""
    if not _HF_PIPES:
        return
    _HF_PIPES.clear()
    import gc
    gc.collect()
    try:
        import torch
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
    except ImportError:
        pass


def _ensure_pipes_module():
    """kvpress pins fire<0.7, which imports the `pipes` module removed in Python 3.13. Provide the one
    function fire uses (pipes.quote == shlex.quote) so kvpress imports on any Python version."""
    import sys
    if sys.version_info >= (3, 13) and "pipes" not in sys.modules:
        import importlib.util
        if importlib.util.find_spec("pipes") is None:
            import shlex
            import types
            sys.modules["pipes"] = types.SimpleNamespace(quote=shlex.quote)


def _config_with_rope(model: str, rope: dict):
    """Model config with RoPE scaling (e.g. YaRN) applied; works with transformers 4.x (`rope_scaling`) and
    5.x (`rope_parameters`, which also holds rope_theta). Accepts `type` or `rope_type`."""
    from transformers import AutoConfig
    cfg = AutoConfig.from_pretrained(model)
    rope = dict(rope)
    kind = rope.pop("rope_type", None) or rope.pop("type")
    if isinstance(getattr(cfg, "rope_parameters", None), dict):
        cfg.rope_parameters = {**cfg.rope_parameters, "rope_type": kind, **rope}
    else:
        cfg.rope_scaling = {"rope_type": kind, "type": kind, **rope}
    return cfg


def _import_target(target: str):
    """'pkg.module:attr' -> attr. The working directory is importable, as with `python -m`, so user code in
    the run directory (e.g. examples/my_model.py) is found when running the installed `scbench` command."""
    import importlib
    import os
    import sys
    if os.getcwd() not in sys.path:
        sys.path.insert(0, os.getcwd())
    mod, attr = target.split(":", 1)
    return getattr(importlib.import_module(mod), attr)


def split_prompt(messages: List[dict], system: str = "", prefix_chars: Optional[int] = None):
    """(context, question, stable_chars) as the local providers see a prompt: the first user message is split
    at QUESTION_MARKER (context before, protected current decision after); the system text is prepended to
    the context; later turns (retries, tool results) are appended to the question. `prefix_chars` (characters
    of the first message that are unchanged during a game, e.g. rules + book + library) becomes
    `stable_chars`, the matching length in `context`; None if not given or not inside the context."""
    first = messages[0]["content"]
    if QUESTION_MARKER in first:
        context, question = first.split(QUESTION_MARKER, 1)
        question = QUESTION_MARKER + question
    else:
        context, question = "", first
    offset = 0
    if system:
        context = system + "\n\n" + context
        offset = len(system) + 2
    for m in messages[1:]:
        question += f"\n\n[{m['role']}]\n{m['content']}"
    stable = None
    if prefix_chars is not None and 0 <= prefix_chars and offset + prefix_chars <= len(context):
        stable = offset + int(prefix_chars)
    return context, question, stable


class BudgetExceeded(RuntimeError):
    pass


@dataclass
class LLMResponse:
    text: str
    input_tokens: int = 0
    output_tokens: int = 0
    cost_usd: float = 0.0
    cached: bool = False
    model: str = ""
    provider: str = ""
    stop_reason: str = ""
    raw: Optional[dict] = None
    prefix_cache: Optional[dict] = None   # hf prefix caching: mode, tokens reused / computed (None = not used)


@dataclass
class LLMConfig:
    provider: str = "mock"
    model: str = "mock"
    max_tokens: int = 2048
    effort: Optional[str] = None          # anthropic output_config.effort
    temperature: Optional[float] = None   # only sent to providers that accept it
    base_url: Optional[str] = None        # openai-compatible servers
    cache_dir: str = "data/llm_cache"
    ledger: str = "data/spend_ledger.jsonl"
    budget_usd: float = 0.0               # 0 = no API calls allowed for paid models
    cache_salt: str = ""                  # change to force fresh samples
    extra: Dict[str, Any] = field(default_factory=dict)


class SpendTracker:
    _lock = threading.Lock()

    def __init__(self, ledger_path: str, budget_usd: float):
        self.path = Path(ledger_path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.budget = budget_usd

    def total(self) -> float:
        if not self.path.exists():
            return 0.0
        s = 0.0
        with open(self.path) as f:
            for line in f:
                try:
                    s += json.loads(line).get("cost_usd", 0.0)
                except json.JSONDecodeError:
                    pass
        return s

    def check(self, provider: str, model: str):
        if provider in ("mock", "hf", "python"):  # offline / local models cost nothing
            return
        if PRICES.get(model, (1, 1)) == (0.0, 0.0):
            return
        spent = self.total()
        if spent >= self.budget:
            raise BudgetExceeded(f"spent ${spent:.4f} >= budget ${self.budget:.2f}")

    def record(self, resp: LLMResponse, tag: str = ""):
        with self._lock, open(self.path, "a") as f:
            f.write(json.dumps({
                "t": time.time(), "provider": resp.provider, "model": resp.model,
                "in": resp.input_tokens, "out": resp.output_tokens,
                "cost_usd": resp.cost_usd, "tag": tag,
            }) + "\n")


def _cost(model: str, tin: int, tout: int) -> float:
    pin, pout = PRICES.get(model, (0.0, 0.0))
    return tin / 1e6 * pin + tout / 1e6 * pout


class LLMClient:
    def __init__(self, cfg: LLMConfig):
        self.cfg = cfg
        self.cache_dir = Path(cfg.cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.spend = SpendTracker(cfg.ledger, cfg.budget_usd)
        self._client = None

    # ---------------- public -----------------
    def complete(self, messages: List[dict], system: str = "", tag: str = "",
                 max_tokens: Optional[int] = None, seed: int = 0, prefix_cache: Optional[str] = None,
                 prefix_chars: Optional[int] = None) -> LLMResponse:
        """prefix_cache ("stable"/"incremental") + prefix_chars: reuse the model's KV state for the unchanged
        start of the prompt (hf provider only, see scbench/llm/prefix_cache.py); other providers ignore it.
        The mode is part of the disk-cache key, so cached and uncached answers are never mixed."""
        cfg = self.cfg
        params = {"max_tokens": max_tokens or cfg.max_tokens, "effort": cfg.effort,
                  "temperature": cfg.temperature, "seed": seed, "salt": cfg.cache_salt}
        if cfg.extra:
            params["extra"] = cfg.extra          # e.g. kv_press settings, device: part of the cache key
        use_pc = bool(prefix_cache) and cfg.provider == "hf" and prefix_chars is not None
        if use_pc:
            params["prefix_cache"] = prefix_cache
        key = hashlib.sha256(json.dumps(
            [cfg.provider, cfg.model, system, messages, params], sort_keys=True).encode()).hexdigest()
        path = self.cache_dir / key[:2] / f"{key}.json"
        if path.exists():
            d = json.loads(path.read_text())
            d.pop("raw", None)
            r = LLMResponse(**d)
            r.cached = True
            r.cost_usd = 0.0
            return r
        self.spend.check(cfg.provider, cfg.model)
        fn = getattr(self, f"_call_{cfg.provider}")
        if use_pc:
            params = {**params, "prefix_chars": prefix_chars}     # not in the key: fixed by the prompt itself
        if cfg.provider in ("hf", "python"):
            with _LOCAL_LOCK:
                resp = self._with_retries(lambda: fn(messages, system, params))
        else:
            resp = self._with_retries(lambda: fn(messages, system, params))
        resp.cost_usd = _cost(cfg.model, resp.input_tokens, resp.output_tokens)
        self.spend.record(resp, tag)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(asdict(resp)))
        return resp

    # ---------------- providers -----------------
    def _with_retries(self, f, tries=4):
        for i in range(tries):
            oom = False
            try:
                return f()
            except BudgetExceeded:
                raise
            except Exception as e:  # network / rate limit; CUDA out of memory (local models)
                if i == tries - 1:
                    raise
                from scbench.llm.gpu_memory import is_oom
                oom = is_oom(e)
            if oom:                 # outside the except block: the traceback no longer holds the tensors
                from scbench.llm import gpu_memory, prefix_cache
                prefix_cache.clear()
                gpu_memory.free()
            time.sleep(2 ** i + random.random())

    def _call_anthropic(self, messages, system, params):
        import anthropic
        if self._client is None:
            self._client = anthropic.Anthropic()
        kw = dict(model=self.cfg.model, max_tokens=params["max_tokens"], messages=messages)
        if system:
            kw["system"] = system
        if params["effort"]:
            kw["output_config"] = {"effort": params["effort"]}
        if self.cfg.model in FALLBACK_MODELS:
            # Server-side refusal fallback (beta): a refused move is retried on a fallback model chosen
            # by refusal category, instead of becoming an unparseable answer.
            r = self._client.beta.messages.create(**kw, betas=["server-side-fallback-2026-07-01"],
                                                  fallbacks="default")
        else:
            r = self._client.messages.create(**kw)
        if r.stop_reason == "refusal":
            text = ""
        else:
            text = "".join(b.text for b in r.content if getattr(b, "type", "") == "text")
        return LLMResponse(text=text, input_tokens=r.usage.input_tokens,
                           output_tokens=r.usage.output_tokens, model=self.cfg.model,
                           provider="anthropic", stop_reason=r.stop_reason or "")

    def _call_openai(self, messages, system, params):
        import openai
        if self._client is None:
            self._client = openai.OpenAI(base_url=self.cfg.base_url) if self.cfg.base_url else openai.OpenAI()
        msgs = ([{"role": "system", "content": system}] if system else []) + messages
        kw = dict(model=self.cfg.model, messages=msgs, max_completion_tokens=params["max_tokens"])
        if params["temperature"] is not None:
            kw["temperature"] = params["temperature"]
        r = self._client.chat.completions.create(**kw)
        u = r.usage
        return LLMResponse(text=r.choices[0].message.content or "",
                           input_tokens=getattr(u, "prompt_tokens", 0),
                           output_tokens=getattr(u, "completion_tokens", 0),
                           model=self.cfg.model, provider="openai",
                           stop_reason=r.choices[0].finish_reason or "")

    def _hf_pipe(self):
        """The kvpress pipeline for this config, loaded once per process (cached in _HF_PIPES)."""
        _ensure_pipes_module()
        import kvpress  # noqa: F401  (registers the "kv-press-text-generation" pipeline)
        import torch
        from transformers import pipeline
        ex = self.cfg.extra
        device = ex.get("device", "auto")
        dtype = ex.get("dtype", "auto")
        rope = ex.get("rope_scaling")       # e.g. {rope_type: yarn, factor: 2.0, original_max_position_embeddings: 32768}
        key = (self.cfg.model, device, dtype, json.dumps(rope, sort_keys=True) if rope else "")
        if key not in _HF_PIPES:
            release_local_models()          # one 7B model fills 2x T4: never keep two settings loaded at once
            kw = {"model": self.cfg.model, "model_kwargs": {"dtype": dtype if dtype == "auto" else getattr(torch, dtype)}}
            if device == "auto":
                kw["device_map"] = "auto"
            else:
                kw["device"] = device
            if rope:                         # long contexts beyond the native window (Qwen2.5: YaRN past 32k)
                # load the model ourselves: pipeline(config=...) is ignored for the weights (transformers 5.2)
                from transformers import AutoModelForCausalLM, AutoTokenizer
                mkw = dict(kw["model_kwargs"])
                if device == "auto":
                    mkw["device_map"] = "auto"
                model = AutoModelForCausalLM.from_pretrained(
                    self.cfg.model, config=_config_with_rope(self.cfg.model, rope), **mkw)
                if device != "auto":
                    model = model.to(device)
                kw = {"model": model, "tokenizer": AutoTokenizer.from_pretrained(self.cfg.model)}
            _HF_PIPES[key] = pipeline("kv-press-text-generation", **kw)
            # memory-efficient prefill attention on T4s + row-chunked MLP past 8k tokens (same computation;
            # scbench/llm/gpu_memory.py)
            from scbench.llm import gpu_memory
            gpu_memory.prepare_model(_HF_PIPES[key].model)
        return _HF_PIPES[key]

    def _make_press(self):
        """The configured kvpress press instance, or None."""
        spec = self.cfg.extra.get("kv_press")
        if not spec:
            return None
        import kvpress
        spec = dict(spec)
        name = spec.pop("name")
        if ":" in name:                       # your own press: "my_package.my_module:MyPress"
            return _import_target(name)(**spec)
        return getattr(kvpress, name)(**spec)  # any press shipped with kvpress

    def _call_hf(self, messages, system, params):
        """Local open-weights model through kvpress. Greedy decoding (deterministic).

        Prefix caching (scbench/llm/prefix_cache.py) is used only when the caller passed `prefix_chars`
        (LLMAgent does so for an eligible condition with `prefix_cache` set) and no KV press is configured;
        otherwise the kvpress pipeline runs exactly as before."""
        pipe = self._hf_pipe()
        context, question, stable_chars = split_prompt(messages, system, params.get("prefix_chars"))
        press = self._make_press()
        pc = params.get("prefix_cache")
        info = None
        if pc and press is None and stable_chars is not None:
            from scbench.llm import prefix_cache
            text, info = prefix_cache.run_cached(pipe, context, question, params["max_tokens"],
                                                 stable_chars=stable_chars, mode=pc)
        else:
            out = pipe(context, question=question, press=press, max_new_tokens=params["max_tokens"])
            text = out["answer"]
        tok = pipe.tokenizer
        return LLMResponse(text=text, input_tokens=len(tok.encode(context + question)),
                           output_tokens=len(tok.encode(text)), model=self.cfg.model, provider="hf",
                           stop_reason="end_turn", prefix_cache=info)

    def _call_python(self, messages, system, params):
        """Bring-your-own-model adapter (see module docstring)."""
        ex = dict(self.cfg.extra)
        gen = _import_target(ex.pop("callable"))
        context, question, _ = split_prompt(messages, system)
        text = gen(context, question, params["max_tokens"], **ex)
        return LLMResponse(text=str(text), input_tokens=len(context + question) // 4,
                           output_tokens=len(str(text)) // 4, model=self.cfg.model, provider="python",
                           stop_reason="end_turn")

    def _call_claude_cli(self, messages, system, params):
        prompt = "\n\n".join(m["content"] if isinstance(m["content"], str) else json.dumps(m["content"])
                             for m in messages)
        cmd = ["claude", "-p", "--output-format", "json"]
        if self.cfg.model and self.cfg.model != "default":
            cmd += ["--model", self.cfg.model]
        if system:
            cmd += ["--append-system-prompt", system]
        out = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=600)
        d = json.loads(out.stdout)
        u = d.get("usage", {})
        return LLMResponse(text=d.get("result", ""), input_tokens=u.get("input_tokens", 0),
                           output_tokens=u.get("output_tokens", 0), model=self.cfg.model,
                           provider="claude_cli")

    def _call_mock(self, messages, system, params):
        """Offline stand-in: picks a random legal move id from the prompt.

        Used ONLY to test plumbing; never report its outputs as model results.
        """
        last = messages[-1]["content"] if messages else ""
        if not isinstance(last, str):
            last = json.dumps(last)
        h = int(hashlib.md5((last + str(params["seed"])).encode()).hexdigest(), 16)
        ids = re.findall(r"^\s*\[(\d+)\]", last, flags=re.M)
        if "MOCK_JUDGE" in system or '"follows_book"' in last:
            text = json.dumps({"follows_book": ["yes", "no", "unclear"][h % 3], "rule": "mock"})
        elif ids:
            text = json.dumps({"move": int(ids[h % len(ids)]), "reason": "mock provider: random legal move"})
        else:
            text = "MOCK RESPONSE. (mock provider; no model was called)\n" + last[:200]
        return LLMResponse(text=text, input_tokens=len(last) // 4, output_tokens=20,
                           model="mock", provider="mock", stop_reason="end_turn")


def client_from_dict(d: Optional[dict]) -> LLMClient:
    d = dict(d or {})
    extra = {k: d.pop(k) for k in list(d) if k not in LLMConfig.__dataclass_fields__}
    cfg = LLMConfig(**d)
    cfg.extra.update(extra)
    return LLMClient(cfg)


def extract_json(text: str) -> Optional[dict]:
    """Return the last JSON object in text (handles ```json fences)."""
    m = re.findall(r"```(?:json)?\s*(\{.*?\})\s*```", text, flags=re.S)
    cands = m or re.findall(r"(\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\})", text, flags=re.S)
    for c in reversed(cands):
        try:
            return json.loads(c)
        except json.JSONDecodeError:
            continue
    return None
