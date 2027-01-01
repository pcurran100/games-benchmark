"""Prefix caching (scbench/llm/prefix_cache.py): rule, runner resolution, cache hit/miss/invalidation and the
equivalence check, with a tiny randomly initialised Llama model (2 layers) behind the real kvpress pipeline."""

import json
import random

import pytest

import scbench.games  # noqa: F401
from scbench.llm import prefix_cache as pc
from scbench.llm.client import QUESTION_MARKER, client_from_dict, split_prompt

HF = {"provider": "hf", "model": "tiny-random-llama", "device": "cpu", "dtype": "float32", "max_tokens": 12,
      "tokenizer": "approx"}


def _cond(**kw):
    c = {"label": "c", "agent": "llm", "llm": dict(HF), "prefix_cache": True}
    c.update(kw)
    return c


# ------------------------------------------------------------------ rule
def test_eligibility_rule():
    assert pc.eligibility(_cond()) == (True, "eligible")
    assert not pc.eligibility(_cond(prefix_cache=False))[0]
    ok, why = pc.eligibility(_cond(llm={**HF, "kv_press": {"name": "SnapKVPress", "compression_ratio": 0.5}}))
    assert not ok and "SnapKVPress" in why
    ok, why = pc.eligibility(_cond(memory={"name": "budget", "ratio": 0.5}))
    assert not ok and "budget" in why
    ok, _ = pc.eligibility(_cond(memory={"name": "at_level", "level": 0.5, "inner": {"name": "llmlingua2"}}))
    assert not ok
    assert pc.eligibility(_cond(memory="identity"))[0]
    assert not pc.eligibility(_cond(llm={"provider": "mock", "model": "mock"}))[0]
    assert pc.settings(_cond(prefix_cache={"mode": "incremental"}))["mode"] == "incremental"
    with pytest.raises(ValueError):
        pc.settings(_cond(prefix_cache={"mode": "bogus"}))


def test_runner_refuses_without_passing_check(tmp_path):
    d = str(tmp_path)
    c, st = pc.resolve(_cond(), d)
    assert not st["enabled"] and "prefix_cache" not in c and "no equivalence check" in st["reason"]
    c, st = pc.resolve(_cond(prefix_cache={"require_check": False}), d)
    assert st["enabled"] and not st["verified"] and "UNVERIFIED" in st["reason"] and c.get("prefix_cache")
    rec = {"condition": "c", "signature": pc.signature(_cond()), "passed": True}
    (tmp_path / "a.json").write_text(json.dumps(rec))
    c, st = pc.resolve(_cond(), d)
    assert st["enabled"] and st["verified"]
    other = _cond(llm={**HF, "dtype": "float16"})           # another model setting: the record does not apply
    assert not pc.resolve(other, d)[1]["enabled"]
    (tmp_path / "b.json").write_text(json.dumps({**rec, "passed": False}))
    c, st = pc.resolve(_cond(), d)
    assert not st["enabled"] and "FAILED" in st["reason"] and "prefix_cache" not in c
    press = _cond(llm={**HF, "kv_press": {"name": "SnapKVPress", "compression_ratio": 0.5}})
    c, st = pc.resolve(press, d)
    assert not st["enabled"] and "prefix_cache" not in c


def test_split_prompt_stable_chars():
    msgs = [{"role": "user", "content": "RULES\n\nHIST\n" + QUESTION_MARKER + "\nQ"}]
    ctx, q, st = split_prompt(msgs, "SYS", prefix_chars=7)
    assert ctx == "SYS\n\nRULES\n\nHIST\n" and q.startswith(QUESTION_MARKER) and ctx[:st] == "SYS\n\nRULES\n\n"
    assert split_prompt(msgs, "SYS", prefix_chars=10_000)[2] is None      # past the marker: no boundary
    assert split_prompt(msgs, "SYS")[2] is None


def test_agent_boundary_is_start_of_game_history(tmp_path):
    from scbench.harness.llm_player import LLMAgent
    from scbench.play import load_game
    g = load_game("lamplight_ledger")
    a = LLMAgent(g, {"llm": {**HF, "cache_dir": str(tmp_path)}, "book": True, "prefix_cache": True}, seed=0)
    s = g.new_initial_state()
    while s.is_chance_node():
        s.apply_action(s.legal_actions()[0])
    p = a.build_prompt(s, s.current_player())
    assert p[a._stable_chars:].startswith("# You are Player") and "# Strategy book" in p[:a._stable_chars]
    assert a.prefix_cache == "stable"
    b = LLMAgent(g, {"llm": {**HF, "cache_dir": str(tmp_path), "kv_press": {"name": "SnapKVPress"}},
                     "book": True, "prefix_cache": True}, seed=0)
    assert b.prefix_cache is None and "SnapKVPress" in b.prefix_cache_reason


# ------------------------------------------------------------------ estimator
def test_time_estimate_with_cache():
    from scbench.evaluate import seconds_per_move_t4
    n = 40000
    assert seconds_per_move_t4(n) == pytest.approx(n / 1100 * (1 + n / 37500) + 60 / 17)
    assert seconds_per_move_t4(n, reused_tokens=0) == pytest.approx(seconds_per_move_t4(n))
    assert seconds_per_move_t4(n, reused_tokens=36000) < 0.25 * seconds_per_move_t4(n)
    assert seconds_per_move_t4(n, reused_tokens=n) == pytest.approx(60 / 17)


def test_dry_run_shows_both_estimates(tmp_path):
    import yaml
    from scbench.evaluate import estimate_cost
    cfg = yaml.safe_load(open("configs/v02_learning.yaml"))
    est = estimate_cost(cfg, cfg["experiment"]["games"])
    rows = {r["condition"]: r for r in est["rows"]}
    assert rows["carry"]["t4_hours_prefix_cache"] < 0.5 * rows["carry"]["t4_hours"]
    assert rows["carry_snapkv50"]["t4_hours_prefix_cache"] is None          # press: never cached
    assert rows["carry_llmlingua2_50"]["t4_hours_prefix_cache"] is None     # text method: never cached


# ------------------------------------------------------------------ mechanics with a tiny model
@pytest.fixture(scope="module")
def tiny_pipe():
    from scbench.llm import client as C
    C._ensure_pipes_module()                       # kvpress needs `pipes` on Python >= 3.13
    pytest.importorskip("kvpress")
    import torch
    from transformers import AutoTokenizer, LlamaConfig, LlamaForCausalLM, pipeline
    try:
        tok = AutoTokenizer.from_pretrained("HuggingFaceTB/SmolLM2-135M-Instruct")
    except Exception:
        pytest.skip("tokenizer not available offline")
    torch.manual_seed(0)
    cfg = LlamaConfig(vocab_size=len(tok), hidden_size=64, intermediate_size=128, num_hidden_layers=2,
                      num_attention_heads=4, num_key_value_heads=2, max_position_embeddings=8192,
                      eos_token_id=tok.eos_token_id, bos_token_id=tok.bos_token_id)
    model = LlamaForCausalLM(cfg).eval()
    model.generation_config.eos_token_id = tok.eos_token_id
    pipe = pipeline("kv-press-text-generation", model=model, tokenizer=tok, device="cpu")
    C._HF_PIPES[(HF["model"], "cpu", "float32", "")] = pipe
    yield pipe
    C._HF_PIPES.pop((HF["model"], "cpu", "float32", ""), None)
    pc.clear()


def _prompt(stable, hist):
    return stable + "# You are Player 0\n" + "\n".join(hist) + "\n\n" + QUESTION_MARKER + "\n[1] a\n[2] b\nAnswer."


STABLE = "# Game rules\n" + "Cards are numbered one to nine and played face down. " * 30 + "\n\n"


def test_cache_hit_miss_and_invalidation(tiny_pipe):
    pc.clear()
    ctx = lambda s, h: split_prompt([{"role": "user", "content": _prompt(s, h)}], "SYS", len(s))
    c1, q1, s1 = ctx(STABLE, ["move 1"])
    t1, i1 = pc.run_cached(tiny_pipe, c1, q1, 8, stable_chars=s1)
    assert not i1["hit"] and i1["reused"] == 0 and i1["cached_tokens"] > 300
    c2, q2, s2 = ctx(STABLE, ["move 1", "move 2"])
    t2, i2 = pc.run_cached(tiny_pipe, c2, q2, 8, stable_chars=s2)
    assert i2["hit"] and i2["reused"] == i1["cached_tokens"] and pc.entry_info()["tokens"] == i1["cached_tokens"]
    # same prompt again (e.g. a retry): hit, identical answer, cache length unchanged after generation
    t2b, i2b = pc.run_cached(tiny_pipe, c2, q2, 8, stable_chars=s2)
    assert i2b["hit"] and t2b == t2 and pc.entry_info()["tokens"] == i1["cached_tokens"]
    # the stable part changes (new carried record / other book): miss, rebuilt from scratch
    c3, q3, s3 = ctx(STABLE.replace("nine", "ten", 1), ["move 1"])
    t3, i3 = pc.run_cached(tiny_pipe, c3, q3, 8, stable_chars=s3)
    assert not i3["hit"] and i3["reused"] == 0
    # answers equal the unmodified kvpress pipeline
    assert t2 == tiny_pipe(c2, question=q2, max_new_tokens=8)["answer"]
    assert t3 == tiny_pipe(c3, question=q3, max_new_tokens=8)["answer"]


def test_incremental_mode_extends_with_history(tiny_pipe):
    pc.clear()
    ctx = lambda h: split_prompt([{"role": "user", "content": _prompt(STABLE, h)}], "SYS", len(STABLE))
    c1, q1, s1 = ctx(["move 1"])
    _, i1 = pc.run_cached(tiny_pipe, c1, q1, 8, stable_chars=s1, mode="incremental")
    c2, q2, s2 = ctx(["move 1", "move 2 with a longer line of history"])
    t2, i2 = pc.run_cached(tiny_pipe, c2, q2, 8, stable_chars=s2, mode="incremental")
    assert i2["hit"] and i2["reused"] > i1["computed"] - 10            # most of move 1's context was reused
    assert t2 == tiny_pipe(c2, question=q2, max_new_tokens=8)["answer"]


def test_equivalence_check_passes_and_detects_difference(tiny_pipe, monkeypatch):
    calls = [{"messages": [{"role": "user", "content": _prompt(STABLE, [f"move {j}" for j in range(k + 1)])}],
              "system": "SYS", "prefix_chars": len(STABLE)} for k in range(3)]
    client = client_from_dict(dict(HF))
    rep = pc.check_equivalence(client, calls, max_new_tokens=6, verify_reference=True, log=lambda *a: None)
    assert rep["passed"] and rep["n_identical"] == 3 and rep["max_logit_diff"] < 1e-3
    assert [m["hit"] for m in rep["moves"]] == [False, True, True]
    assert all(m["reference_matches_pipeline"] for m in rep["moves"])
    assert rep["prefix_bytes_per_token"] == 2 * 2 * 2 * 16 * 4          # K+V x layers x kv heads x dim x fp32
    # a cache that does not reproduce the uncached computation must fail the check
    real = pc._generate

    def skewed(pipe, qi, cache, n, mnt, keep_logits=False):
        text, ids, logits = real(pipe, qi, cache, n, mnt, keep_logits)
        if pc._ENTRY.get("cache") is cache:
            ids = [ids[0] + 1] + ids[1:]
            logits = [l + 1.0 for l in logits]
        return text, ids, logits
    monkeypatch.setattr(pc, "_generate", skewed)
    bad = pc.check_equivalence(client, calls[:1], max_new_tokens=4, log=lambda *a: None)
    assert not bad["passed"] and bad["moves"][0]["first_divergence"] == 0


def test_agent_cached_matches_uncached(tiny_pipe, tmp_path):
    from scbench.agents import make_agent
    from scbench.harness.llm_player import LLMAgent
    from scbench.play import load_game
    g = load_game("lamplight_ledger")
    raws = {}
    for flag in (False, True):
        pc.clear()
        cfg = {"llm": {**HF, "cache_dir": str(tmp_path / str(flag)), "ledger": str(tmp_path / "l.jsonl")},
               "book": False, "prefix_cache": flag}
        a = LLMAgent(g, cfg, seed=0)
        opp = make_agent("greedy", g, 1)
        infos, s, rng = [], g.new_initial_state(), random.Random(3)
        while not s.is_terminal() and len(infos) < 5:          # the first 5 subject moves of one game
            if s.is_chance_node():
                s.apply_action(rng.choice([o for o, _ in s.chance_outcomes()]))
            elif s.current_player() == 0:
                s.apply_action(a.step(s))
                infos.append(a.info())
            else:
                s.apply_action(opp.step(s))
        raws[flag] = [i["raw"] for i in infos]
        if flag:
            hits = [c["hit"] for i in infos for c in i["prefix_cache"]]
            assert hits and not hits[0] and all(hits[1:])
    assert raws[True] == raws[False]


def test_collect_calls_carries_records(tmp_path):
    from scbench.prefix_check import collect_calls
    cond = {"label": "carry", "agent": "llm", "llm": {**HF, "cache_dir": str(tmp_path)}, "book": False,
            "carry_games": True, "prefix_cache": True}
    calls = collect_calls(cond, "lamplight_ledger", n_games=2, per_game=3)
    assert len(calls) == 6 and {c["game_index"] for c in calls} == {0, 1}
    g0 = calls[0]["messages"][0]["content"][:calls[0]["prefix_chars"]]
    g1 = calls[-1]["messages"][0]["content"][:calls[-1]["prefix_chars"]]
    assert "Earlier games of this match" not in g0 and "Earlier games of this match" in g1
    # within a game the stable part is identical
    same = [c["messages"][0]["content"][:c["prefix_chars"]] for c in calls if c["game_index"] == 1]
    assert len(set(same)) == 1
