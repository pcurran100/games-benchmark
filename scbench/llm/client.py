"""Provider-agnostic LLM client with disk caching and spend tracking.

Providers
---------
anthropic   Anthropic Messages API (needs ANTHROPIC_API_KEY or SDK-resolvable creds)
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
        if provider == "mock":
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
        path.write_text(json.dumps(asdict(resp)))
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
