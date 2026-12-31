"""Required comparison baselines (31 Dec 2026): llmlingua2 and llm_summary at the same compression level as
budget / KV presses. Fast tests use a fake LLMLingua-2 compressor and a python-provider summariser; one test
runs the real small LLMLingua-2 model if it is installed and cached."""

import json
import os
import re

import pyspiel
import pytest

import scbench.games  # noqa: F401
import scbench.harness.memory as M
from scbench.harness.memory import make_memory
from scbench.harness.tokens import tokenizer_for


def _lines(tag, n, width=8):
    return "\n".join(f"{tag} {i:04d} " + " ".join(["word"] * width) for i in range(n))


class FakeLingua:
    """Stands in for llmlingua.PromptCompressor: keeps evenly spaced words, about `rate` of them."""

    def __init__(self):
        self.calls = 0

    def compress_prompt(self, text, rate=0.5, force_tokens=(), drop_consecutive=True, chunk_end_tokens=()):
        self.calls += 1
        words = [w for w in re.split(r"( |\n)", text) if w not in ("", " ")]
        keep, j = [], 0
        for w in words:
            if w == "\n":
                keep.append(w)
                continue
            if int((j + 1) * rate) > int(j * rate):
                keep.append(w)
            j += 1
        return {"compressed_prompt": " ".join(keep).replace(" \n ", "\n")}


@pytest.fixture
def fake_lingua(monkeypatch):
    f = FakeLingua()
    monkeypatch.setattr(M, "_get_lingua", lambda model, device, bs=50: f)
    return f


def test_llmlingua2_hits_ratio_keeps_parts_and_caches(tmp_path, fake_lingua, monkeypatch):
    parts = {"rules": _lines("rule", 40), "library": _lines("game", 400), "history": _lines("ev", 60)}
    spec = {"name": "llmlingua2", "ratio": 0.5, "targets": ["rules", "library", "history"], "device": "cpu",
            "policies": {"rules": "keep", "history": "keep"}, "cache_dir": str(tmp_path)}
    m = make_memory(spec).bind("approx")
    out = m.apply(parts)
    assert out["rules"] == parts["rules"] and out["history"] == parts["history"]
    st = m.last_stats
    assert 0.5 * (1 - 0.03) - 0.01 <= st["achieved_ratio"] <= 0.5 + 0.005
    assert st["parts"]["library"][1] <= st["budget"] - st["parts"]["rules"][0] - st["parts"]["history"][0] + 1
    assert list(tmp_path.glob("memory/*/*.json"))
    # a new instance (new process) reads the disk cache and never calls the compressor
    monkeypatch.setattr(M, "_get_lingua", lambda *a, **k: (_ for _ in ()).throw(AssertionError("not cached")))
    m2 = make_memory(spec).bind("approx")
    assert m2.apply(parts) == out and m2.last_stats["lingua"]["library"]["cached_from_disk"]


def test_same_settings_same_level_across_methods(tmp_path, fake_lingua):
    """budget, llmlingua2 and llm_summary with the same spec land on (about) the same keep ratio."""
    parts = {"rules": _lines("rule", 30), "library": "\n".join(f"### Game {g}\n" + _lines(f"g{g}", 60)
                                                               for g in range(8)), "history": _lines("ev", 40)}
    common = {"ratio": 0.5, "targets": ["rules", "library", "history"],
              "policies": {"rules": "keep", "history": "keep"}}
    got = {}
    for name, extra in [("budget", {"policies": {"rules": "keep", "history": "keep", "library": "games"}}),
                        ("llmlingua2", {"cache_dir": str(tmp_path), "device": "cpu"}),
                        ("llm_summary", {"llm": _summ_llm(tmp_path)})]:
        m = make_memory({"name": name, **common, **extra}).bind("approx")
        m.apply(parts)
        got[name] = m.last_stats["achieved_ratio"]
    assert all(0.40 <= r <= 0.505 for r in got.values()), got


# ---------------------------------------------------------------- llm summary (python provider stand-in)

CALLS = []


def _summ_generate(context, question, max_new_tokens, **kw):
    """Fake summariser: returns the start of the text to compress, as long as the prompt asks."""
    CALLS.append(len(context))
    chars = int(re.findall(r"about (\d+) characters", question)[-1])
    body = context.split("Below is the ", 1)[1].split("\n\n", 1)[1]
    return body[:chars]


def _summ_llm(tmp_path):
    return {"provider": "python", "model": "fake-summariser", "callable": "tests.test_baselines:_summ_generate",
            "cache_dir": str(tmp_path / "c"), "ledger": str(tmp_path / "l.jsonl")}


def test_llm_summary_chunks_long_input_within_budget_and_caches(tmp_path):
    lib = "header line\n" + "\n".join(f"### Game {g}\n" + _lines(f"g{g}", 300) for g in range(10))  # ~37k approx
    parts = {"library": lib, "rules": _lines("rule", 20)}
    spec = {"name": "llm_summary", "ratio": 0.25, "targets": ["library"], "llm": _summ_llm(tmp_path),
            "chunk_tokens": 4000, "max_chunk_output": 1000}
    import importlib
    calls = importlib.import_module("tests.test_baselines").CALLS   # the module the python provider imports
    calls.clear()
    m = make_memory(spec).bind("approx")
    out = m.apply(parts)
    st = m.last_stats
    assert out["rules"] == parts["rules"]
    assert st["summary_calls"]["calls"] >= 8                       # map step over chunks
    assert max(calls) < 4 * 4000 + 2000                            # no call reads much more than a chunk
    assert st["parts"]["library"][1] <= st["budget"]
    assert 0.2 <= st["achieved_ratio"] <= 0.25
    m2 = make_memory(spec).bind("approx")                          # new process: every call from the disk cache
    assert m2.apply(parts) == out
    assert m2.last_stats["summary_calls"]["cached"] == m2.last_stats["summary_calls"]["calls"]


def test_llm_summary_reuses_summary_for_growing_history(tmp_path):
    hist = _lines("ev", 400)
    m = make_memory({"name": "llm_summary", "ratio": 0.3, "targets": ["history"], "llm": _summ_llm(tmp_path)}).bind()
    o1 = m.apply({"history": hist})
    assert m.last_stats["summary_calls"]["calls"] >= 1
    o2 = m.apply({"history": hist + "\nev new line"})              # headroom: no new call, new line verbatim
    assert m.last_stats["summary_calls"]["calls"] == 0
    assert o2["history"].endswith("ev new line") and o2["history"].startswith(o1["history"])
    assert m.last_stats["after"] <= m.last_stats["budget"]


def test_llm_summary_defaults_to_tested_model_without_press(tmp_path):
    llm = {**_summ_llm(tmp_path), "kv_press": {"name": "SnapKVPress", "compression_ratio": 0.5}}
    m = make_memory({"name": "llm_summary", "ratio": 0.5}).bind("approx", llm)
    assert "kv_press" not in m.client.cfg.extra and m.client.cfg.model == "fake-summariser"


def test_tokenizer_choice():
    assert tokenizer_for({"llm": {"provider": "hf", "model": "Qwen/Qwen2.5-7B-Instruct"}}) == "Qwen/Qwen2.5-7B-Instruct"
    assert tokenizer_for({"llm": {"provider": "anthropic", "model": "claude-opus-5-5"}}) == "approx"
    assert tokenizer_for({"llm": {"provider": "openai", "tokenizer": "x/y"}, "memory": {"tokenizer": "a/b"}}) == "a/b"


def test_agent_logs_achieved_compression(tmp_path, fake_lingua):
    from scbench.harness.llm_player import LLMAgent
    from scbench.play import play_game
    from scbench.agents import make_agent
    game = pyspiel.load_game("turning_point")
    llm = {"provider": "mock", "model": "mock", "cache_dir": str(tmp_path / "c"), "ledger": str(tmp_path / "l.jsonl")}
    cfg = {"llm": llm, "book": True, "library": {"size_tokens": 6000},
           "memory": {"name": "llmlingua2", "ratio": 0.5, "targets": ["rules", "book", "library", "history", "notes"],
                      "policies": {"rules": "keep", "book": "keep", "history": "keep", "notes": "keep"},
                      "device": "cpu"}}
    a = LLMAgent(game, cfg, seed=0)
    play_game(game, [a, make_agent("random", game, 1)], seed=0, log_moves=True)
    c = a.info()["compression"]
    assert 0.45 <= c["text_keep"] <= 0.52 and c["kv_keep"] == 1.0 and c["keep_ratio"] == c["text_keep"]
    assert c["memory"]["parts"]["library"][1] < c["memory"]["parts"]["library"][0]
    cfg2 = {"llm": {**llm, "kv_press": {"name": "SnapKVPress", "compression_ratio": 0.5}}, "book": True}
    b = LLMAgent(game, cfg2, seed=0)
    play_game(game, [b, make_agent("random", game, 1)], seed=0)
    assert b.info()["compression"]["keep_ratio"] == 0.5


def _hf_cached(name):
    try:
        from huggingface_hub import try_to_load_from_cache
        return isinstance(try_to_load_from_cache(name, "config.json"), str)
    except Exception:
        return False


SMALL = "microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank"


@pytest.mark.skipif(not _hf_cached(SMALL), reason="small LLMLingua-2 model not cached")
def test_real_llmlingua2_small_model(tmp_path):
    pytest.importorskip("llmlingua")
    game = pyspiel.load_game("turning_point")
    from scbench.library import build_library
    lib = build_library("turning_point", game, {"size_tokens": 6000})["text"][:6000]
    tok = "Qwen/Qwen2.5-0.5B-Instruct" if _hf_cached("Qwen/Qwen2.5-0.5B-Instruct") else "approx"
    spec = {"name": "llmlingua2", "model": SMALL, "device": "cpu", "ratio": 0.4, "targets": ["library"],
            "cache_dir": str(tmp_path)}
    m = make_memory(spec).bind(tok)
    out = m.apply({"library": lib})["library"]
    st = m.last_stats
    assert 0.4 * 0.97 - 0.005 <= st["achieved_ratio"] <= 0.4 + 0.002, st
    assert out.count("\n") > 20                                     # line structure kept (force token \n)
    assert make_memory(spec).bind(tok).apply({"library": lib})["library"] == out   # deterministic / cached


def test_estimate_puts_baselines_at_the_same_level_and_adds_summary_time():
    import yaml
    from scbench.evaluate import _prompt_tokens, estimate_cost
    cfg = yaml.safe_load(open("configs/v02_creativity.yaml"))
    conds = {c["label"]: c for c in cfg["experiment"]["conditions"]}
    p = {k: _prompt_tokens("turning_point", conds[k]) for k in
         ("library32k_text50", "library32k_llmlingua2_50", "library32k_llm_summary50", "library32k")}
    assert p["library32k_text50"] == p["library32k_llmlingua2_50"] == p["library32k_llm_summary50"]
    assert p["library32k_text50"] < 0.6 * p["library32k"]
    cfg["experiment"]["conditions"] = [conds["library32k_text50"], conds["library32k_llm_summary50"]]
    rows = {r["condition"]: r for r in estimate_cost(cfg, ["turning_point"])["rows"]}
    assert rows["library32k_llm_summary50"]["memory_method_hours"] > 0
    assert rows["library32k_llm_summary50"]["t4_hours"] > rows["library32k_text50"]["t4_hours"]
