"""GPU memory fixes (scbench/llm/gpu_memory.py) are result-preserving, checked on the CPU with tiny random models
behind the real kvpress pipeline: the patched prefill attention and the row-chunked MLP give the same generated
tokens (and logits within float32 rounding) as the unpatched path, with and without SnapKV (same kept tokens),
with and without YaRN. Also: a crashing condition no longer ends the experiment."""

import json
import sys

import pytest

import scbench.games  # noqa: F401
from scbench.llm import gpu_memory as gm
from scbench.llm.client import QUESTION_MARKER, split_prompt

THIS = sys.modules[__name__].__name__          # not `tests.<module>` (Kaggle has another `tests` package)


@pytest.fixture(scope="module")
def tok():
    from scbench.llm import client as C
    C._ensure_pipes_module()
    pytest.importorskip("kvpress")
    from transformers import AutoTokenizer
    try:
        return AutoTokenizer.from_pretrained("HuggingFaceTB/SmolLM2-135M-Instruct")
    except Exception:
        pytest.skip("tokenizer not available offline")


def _pipe(tok, arch="llama", rope=None):
    import torch
    from transformers import pipeline
    torch.manual_seed(0)
    kw = dict(vocab_size=len(tok), hidden_size=64, intermediate_size=128, num_hidden_layers=2,
              num_attention_heads=4, num_key_value_heads=2, max_position_embeddings=4096,
              eos_token_id=tok.eos_token_id, bos_token_id=tok.bos_token_id)
    if arch == "llama":
        from transformers import LlamaConfig as Cfg, LlamaForCausalLM as M
    else:
        from transformers import Qwen2Config as Cfg, Qwen2ForCausalLM as M
    cfg = Cfg(**kw)
    if rope:                      # YaRN, as in the library conditions (same edit as client._config_with_rope)
        rp = dict(rope)
        kind = rp.pop("type")
        if isinstance(getattr(cfg, "rope_parameters", None), dict):
            cfg.rope_parameters = {**cfg.rope_parameters, "rope_type": kind, **rp}
        else:
            cfg.rope_scaling = {"rope_type": kind, "type": kind, **rp}
    model = M(cfg).eval()
    model.generation_config.eos_token_id = tok.eos_token_id
    return pipeline("kv-press-text-generation", model=model, tokenizer=tok, device="cpu")


YARN = {"type": "yarn", "factor": 2.0, "original_max_position_embeddings": 256}
TEXT = ("# Game rules\n" + "Cards are numbered one to nine and played face down; the higher card wins the trick. " * 14
        + "\n# History\n" + "\n".join(f"ply {i}: player {i % 2} plays card {(i * 7) % 9 + 1}" for i in range(40)))


def _ctx(extra=""):
    prompt = TEXT + extra + "\n\n" + QUESTION_MARKER + "\n[1] play high\n[2] play low\nAnswer with JSON."
    c, q, _ = split_prompt([{"role": "user", "content": prompt}], "You are a careful player.")
    return c, q


def _both(pipe, press_factory=None, n=10, extra=""):
    """(unpatched, patched) instrumented runs of the same prompt."""
    c, q = _ctx(extra)
    gm.PREFILL_MODE = "never"
    before = dict(gm.STATS)
    a = gm.run_instrumented(pipe, c, q, n, press=press_factory() if press_factory else None)
    assert gm.STATS == before
    gm.PREFILL_MODE = "always"
    b = gm.run_instrumented(pipe, c, q, n, press=press_factory() if press_factory else None)
    gm.PREFILL_MODE = "auto"
    return a, b


def _need_working_press(pipe):
    """kvpress 0.5.5's press hook reads kwargs["past_key_values"], which newer transformers renamed (5.2.0, the
    Kaggle version, still passes it): skip press tests where presses cannot run at all."""
    from kvpress import SnapKVPress
    c, q = _ctx()
    try:
        pipe(c, question=q, press=SnapKVPress(compression_ratio=0.5, window_size=32), max_new_tokens=1)
    except KeyError as e:
        pytest.skip(f"kvpress presses do not run with this transformers version ({e!r})")


@pytest.fixture(autouse=True)
def _patch_installed():
    pytest.importorskip("transformers")
    gm.install_attention_patch()
    yield
    gm.PREFILL_MODE = "auto"


@pytest.mark.parametrize("arch,rope", [("llama", None), ("qwen2", None), ("qwen2", YARN), ("llama", YARN)])
def test_patched_prefill_attention_is_equivalent(tok, arch, rope):
    pipe = _pipe(tok, arch, rope)
    n0 = gm.STATS["prefill_patched"]
    a, b = _both(pipe)
    # the patch ran once per layer, in the prefill only (not for the question pass or decoding steps)
    assert gm.STATS["prefill_patched"] - n0 == 2
    r = gm.compare_runs(b, a)
    assert a["context_tokens"] > 300
    assert r["identical"] and r["tokens"] == len(a["ids"]) and r["max_logit_diff"] < 1e-4, r


@pytest.mark.parametrize("rope", [None, YARN])
def test_patched_prefill_with_snapkv_keeps_same_tokens(tok, rope):
    from kvpress import SnapKVPress
    pipe = _pipe(tok, "qwen2", rope)
    _need_working_press(pipe)
    a, b = _both(pipe, lambda: SnapKVPress(compression_ratio=0.5, window_size=32))
    r = gm.compare_runs(b, a)
    assert r["kept_layers"] == 2 and r["kept_layers_identical"] == 2, r
    assert r["identical"] and r["max_logit_diff"] < 1e-4, r
    # the instrumented path is the pipeline's own computation
    c, q = _ctx()
    gm.PREFILL_MODE = "always"
    ref = pipe(c, question=q, press=SnapKVPress(compression_ratio=0.5, window_size=32), max_new_tokens=10)["answer"]
    assert ref == b["text"]


@pytest.mark.parametrize("with_press", [False, True])
def test_chunked_mlp_is_equivalent(tok, with_press):
    from kvpress import SnapKVPress
    pipe = _pipe(tok, "qwen2", YARN)
    if with_press:
        _need_working_press(pipe)
    mk = (lambda: SnapKVPress(compression_ratio=0.5, window_size=32)) if with_press else (lambda: None)
    c, q = _ctx()
    gm.PREFILL_MODE = "always"
    plain = gm.run_instrumented(pipe, c, q, 10, press=mk())
    n0 = gm.STATS["mlp_chunked"]
    assert gm.chunk_mlps(pipe.model, above=16, chunk=37) == 2
    assert gm.chunk_mlps(pipe.model) == 0                          # idempotent
    try:
        chunked = gm.run_instrumented(pipe, c, q, 10, press=mk())
    finally:
        gm.unchunk_mlps(pipe.model)
    assert gm.STATS["mlp_chunked"] > n0
    r = gm.compare_runs(chunked, plain)
    assert r["identical"] and r["max_logit_diff"] < 1e-4, r
    if with_press:
        assert r["kept_layers_identical"] == 2, r


def test_short_sequences_and_cpu_default_untouched(tok):
    pipe = _pipe(tok, "llama")
    gm.chunk_mlps(pipe.model)                  # default threshold 8192: a 400-token prompt is not chunked
    try:
        n0 = dict(gm.STATS)
        c, q = _ctx()
        gm.PREFILL_MODE = "auto"                   # CPU tensors: the attention patch stays off
        gm.run_instrumented(pipe, c, q, 4)
        assert gm.STATS == n0
    finally:
        gm.unchunk_mlps(pipe.model)


def test_prefix_cache_path_with_patch(tok):
    """Prefix caching runs its prefill in pieces (stable part, then the rest with a mask): still equivalent."""
    from scbench.llm import prefix_cache as pc
    pipe = _pipe(tok, "qwen2")
    gm.PREFILL_MODE = "always"
    prompt = lambda h: TEXT + h + "\n\n" + QUESTION_MARKER + "\n[1] a\n[2] b\nAnswer."
    pc.clear()
    for h in ["\nply 40: x", "\nply 40: x\nply 41: y"]:
        c, q, st = split_prompt([{"role": "user", "content": prompt(h)}], "SYS", len(TEXT))
        _, ca = pc.run_cached(pipe, c, q, 8, stable_chars=st, keep_logits=True)
        un = gm.run_instrumented(pipe, c, q, 8)
        r = pc.compare(ca, un)
        assert r["identical"] and r["max_logit_diff"] < 1e-4
    pc.clear()


def test_disable_switch(tok, monkeypatch):
    monkeypatch.setenv("SCBENCH_GPU_MEMORY", "0")
    pipe = _pipe(tok, "llama")
    gm.PREFILL_MODE = "always"
    n0 = dict(gm.STATS)
    c, q = _ctx()
    gm.run_instrumented(pipe, c, q, 4)
    assert gm.STATS == n0
    assert gm.prepare_model(pipe.model) == {"enabled": False}


def test_oom_retry_frees_memory(monkeypatch):
    from scbench.llm import client as C
    freed = []
    monkeypatch.setattr(gm, "free", lambda: freed.append(1))
    monkeypatch.setattr(C.time, "sleep", lambda s: None)
    calls = []

    def f():
        calls.append(1)
        if len(calls) == 1:
            raise RuntimeError("CUDA out of memory. Tried to allocate 660.00 MiB")
        return "ok"
    cl = C.client_from_dict({"provider": "mock", "model": "mock"})
    assert cl._with_retries(f) == "ok" and freed == [1] and len(calls) == 2
    calls.clear()
    freed.clear()

    def g():
        calls.append(1)
        if len(calls) == 1:
            raise ConnectionError("network")
        return "ok"
    assert cl._with_retries(g) == "ok" and freed == []


# ------------------------------------------------------------------ a crashing condition
def _boom(context, question, max_new_tokens, **kw):
    raise RuntimeError("CUDA out of memory. Tried to allocate 660.00 MiB (simulated)")


def _crash_cfg(tmp):
    bad = {"label": "bad", "agent": "llm", "llm": {"provider": "python", "model": "boom", "callable": f"{THIS}:_boom",
                                                    "cache_dir": str(tmp / "c"), "ledger": str(tmp / "l.jsonl")}}
    return {"name": "crash", "games": ["turning_point"], "opponents": ["random"], "n_games": 3, "processes": 1, "seed": 0,
            "conditions": [{"label": "random", "agent": "random"}, bad, {"label": "greedy", "agent": "greedy"}]}


def test_failed_condition_does_not_stop_the_run(tmp_path, monkeypatch):
    from scbench.experiment import failed_conditions, read_jsonl, run_experiment
    from scbench.llm.client import LLMClient
    monkeypatch.setattr(LLMClient, "_with_retries", lambda self, f, tries=4: f())
    out = run_experiment(_crash_cfg(tmp_path), ["turning_point"], out_root=str(tmp_path), processes=1)
    games = read_jsonl(out / "games.jsonl")
    assert sorted({g["condition"] for g in games}) == ["greedy", "random"]          # the next condition ran
    assert sum(g["condition"] == "greedy" for g in games) == 3
    f = failed_conditions(out)
    assert list(f) == ["bad"] and f["bad"]["oom"] and f["bad"]["skipped_jobs"] == 2 and "simulated" in f["bad"]["error"]
    prog = json.loads((out / "progress.json").read_text())
    assert prog["remaining_by_condition"]["bad"] == 3 and not prog["finished"]
    fl = read_jsonl(out / "failures.jsonl")
    assert len(fl) == 1 and fl[0]["condition"] == "bad" and "Traceback" in fl[0]["traceback"]
    # resume retries the failed condition (here it fails again), keeps the rest
    out = run_experiment(_crash_cfg(tmp_path), ["turning_point"], out_root=str(tmp_path), processes=1, resume=True)
    assert len(read_jsonl(out / "games.jsonl")) == 6 and list(failed_conditions(out)) == ["bad"]


def test_cli_exit_status_and_session_record(tmp_path, monkeypatch):
    import yaml
    from scbench import session
    from scbench.__main__ import main
    from scbench.llm.client import LLMClient
    monkeypatch.setattr(LLMClient, "_with_retries", lambda self, f, tries=4: f())
    monkeypatch.chdir(tmp_path)
    cfg = {"experiment": _crash_cfg(tmp_path)}
    (tmp_path / "c.yaml").write_text(yaml.safe_dump(cfg))
    with pytest.raises(SystemExit) as e:
        main(["experiment", "--config", "c.yaml", "--games", "turning_point"])
    assert e.value.code == 3

    class FakeProc:                 # the session's subprocesses; the experiment "ran" above
        def __init__(self, cmd, **kw):
            self.returncode = 3 if "experiment" in cmd else 0

        def poll(self):
            return self.returncode

        def wait(self, timeout=None):
            return self.returncode
    monkeypatch.setattr(session.subprocess, "Popen", FakeProc)
    monkeypatch.setattr(session.time, "sleep", lambda s: None)
    rc = session.run_session("c.yaml", 0.1, judge_hours=0, log=lambda *a: None)
    assert rc == 1
    rec = [json.loads(l) for l in (tmp_path / "results/experiments/crash/SESSIONS.jsonl").read_text().splitlines()]
    assert rec[-1]["experiment_exit"] == 3 and list(rec[-1]["failed_conditions"]) == ["bad"]


def test_make_session_check_stage(tmp_path):
    import importlib.util
    spec = importlib.util.spec_from_file_location("make_session_nb", "notebooks/kaggle_v02/make_session.py")
    ms = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ms)
    ms.main(["--session", "0", "--stage", "check", "--ref", "abc123", "--user", "u", "--out", str(tmp_path)])
    meta = json.loads((tmp_path / "kernel-metadata.json").read_text())
    assert meta["id"] == "u/scbench-v02-check" and meta["kernel_sources"] == [] and meta["enable_gpu"]
    nb = json.loads((tmp_path / "kaggle_v02.ipynb").read_text(encoding="utf-8"))
    params = "".join(next(c for c in nb["cells"] if c["cell_type"] == "code" and "STAGE =" in "".join(c["source"]))["source"])
    assert "STAGE = 'check'" in params and "REF = 'abc123'" in params
    code = "\n".join("".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code")
    assert "scripts/gpu_memory_check.py" in code and '"check": "configs/kaggle_v02_stage1.yaml"' in code
