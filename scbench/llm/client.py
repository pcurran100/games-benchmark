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
            compression_ratio: 0.5, ...}); fields device ("auto"/"cuda"/"cpu"), dtype ("bfloat16"/...)
            Needs the [hf] extra. The prompt is split at QUESTION_MARKER: everything before it is the
            context the press compresses, everything after it (current decision) is never compressed.
openai      OpenAI Chat Completions; also any OpenAI-compatible server via base_url
            (vLLM, OpenRouter, Together, local llama.cpp ...)
claude_cli  shells out to `claude -p` (uses a logged-in Claude Code; no key). Extra field `isolated: true`
            runs it with no tools, project files, settings or memory, and replaces the system prompt
            (needed whenever the CLI is the model under test or a blind judge).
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
                 max_tokens: Optional[int] = None, seed: int = 0) -> LLMResponse:
        cfg = self.cfg
        params = {"max_tokens": max_tokens or cfg.max_tokens, "effort": cfg.effort,
                  "temperature": cfg.temperature, "seed": seed, "salt": cfg.cache_salt}
        if cfg.extra:
            params["extra"] = cfg.extra          # e.g. kv_press settings, device: part of the cache key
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
        resp = self._with_retries(lambda: fn(messages, system, params))
        resp.cost_usd = _cost(cfg.model, resp.input_tokens, resp.output_tokens)
        self.spend.record(resp, tag)
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(f".{os.getpid()}.{threading.get_ident()}.tmp")
        tmp.write_text(json.dumps(asdict(resp)))
        os.replace(tmp, path)
        return resp

    # ---------------- providers -----------------
    def _with_retries(self, f, tries=4):
        for i in range(tries):
            try:
                return f()
            except BudgetExceeded:
                raise
            except Exception as e:  # network / rate limit
                if i == tries - 1:
                    raise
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

    def _call_hf(self, messages, system, params):
        """Local open-weights model through kvpress. Greedy decoding (deterministic)."""
        import kvpress  # noqa: F401  (registers the "kv-press-text-generation" pipeline)
        import torch
        from transformers import pipeline
        ex = self.cfg.extra
        device = ex.get("device", "auto")
        dtype = ex.get("dtype", "auto")
        key = (self.cfg.model, device, dtype)
        if key not in _HF_PIPES:
            kw = {"model": self.cfg.model, "model_kwargs": {"dtype": dtype if dtype == "auto" else getattr(torch, dtype)}}
            if device == "auto":
                kw["device_map"] = "auto"
            else:
                kw["device"] = device
            _HF_PIPES[key] = pipeline("kv-press-text-generation", **kw)
        pipe = _HF_PIPES[key]
        # first user message holds context + marker + question; later turns (retries, tool results) are
        # appended to the uncompressed question
        first = messages[0]["content"]
        if QUESTION_MARKER in first:
            context, question = first.split(QUESTION_MARKER, 1)
            question = QUESTION_MARKER + question
        else:
            context, question = "", first
        if system:
            context = system + "\n\n" + context
        for m in messages[1:]:
            question += f"\n\n[{m['role']}]\n{m['content']}"
        press = None
        spec = ex.get("kv_press")
        if spec:
            spec = dict(spec)
            name = spec.pop("name")
            if ":" in name:                       # your own press: "my_package.my_module:MyPress"
                press = _import_target(name)(**spec)
            else:                                 # any press shipped with kvpress
                press = getattr(kvpress, name)(**spec)
        out = pipe(context, question=question, press=press, max_new_tokens=params["max_tokens"])
        text = out["answer"]
        tok = pipe.tokenizer
        return LLMResponse(text=text, input_tokens=len(tok.encode(context + question)),
                           output_tokens=len(tok.encode(text)), model=self.cfg.model, provider="hf",
                           stop_reason="end_turn")

    def _call_python(self, messages, system, params):
        """Bring-your-own-model adapter (see module docstring)."""
        ex = dict(self.cfg.extra)
        gen = _import_target(ex.pop("callable"))
        first = messages[0]["content"]
        if QUESTION_MARKER in first:
            context, question = first.split(QUESTION_MARKER, 1)
            question = QUESTION_MARKER + question
        else:
            context, question = "", first
        if system:
            context = system + "\n\n" + context
        for m in messages[1:]:
            question += f"\n\n[{m['role']}]\n{m['content']}"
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
        cwd = None
        if self.cfg.extra.get("isolated"):
            import tempfile
            cwd = Path(tempfile.gettempdir()) / "scbench_isolated"
            cwd.mkdir(exist_ok=True)
            cmd += ["--tools", "", "--setting-sources", "", "--strict-mcp-config", "--disable-slash-commands",
                    "--no-session-persistence", "--system-prompt", system or "You are a helpful assistant."]
        elif system:
            cmd += ["--append-system-prompt", system]
        if params["effort"]:
            cmd += ["--effort", params["effort"]]
        out = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8",
                             timeout=900, cwd=cwd)
        try:
            d = json.loads(out.stdout)
        except json.JSONDecodeError:
            raise RuntimeError(f"claude CLI failed: {(out.stderr or out.stdout)[-400:]}")
        if isinstance(d, list):
            d = d[-1]
        if d.get("is_error"):                 # e.g. rate limit: never cache an error as an answer
            raise RuntimeError(f"claude CLI error: {str(d.get('result'))[:400]}")
        u = d.get("usage", {})
        tin = sum(u.get(k) or 0 for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
        return LLMResponse(text=d.get("result", ""), input_tokens=tin,
                           output_tokens=u.get("output_tokens", 0), model=self.cfg.model,
                           provider="claude_cli", stop_reason=d.get("stop_reason") or "")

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
