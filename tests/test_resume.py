"""Staged runs (Kaggle sessions): resume, deadline, condition filter, merged config, tolerant readers."""
import json
import time

import pytest

from scbench.evaluate import remaining_share, report_card, select_conditions
from scbench.experiment import build_jobs, read_jsonl, run_experiment


def _llm(tmp):
    return {"provider": "mock", "model": "mock", "cache_dir": str(tmp / "c"), "ledger": str(tmp / "l.jsonl")}


def _cfg(tmp, conds=("random", "llm_a"), n=3, **kw):
    all_c = {"random": {"label": "random", "agent": "random"},
             "greedy": {"label": "greedy", "agent": "greedy"},
             "llm_a": {"label": "llm_a", "agent": "llm", "llm": _llm(tmp)},
             "llm_b": {"label": "llm_b", "agent": "llm", "llm": _llm(tmp), "keep_notes": True}}
    return {"name": "r", "opponents": ["random"], "n_games": n, "processes": 1, "seed": 0,
            "conditions": [all_c[c] for c in conds], **kw}


def _keys(out):
    return sorted((g["condition"], g["seed"], g["subject_return"]) for g in read_jsonl(out / "games.jsonl"))


def test_resume_skips_done_and_matches_a_fresh_run(tmp_path):
    fresh = run_experiment(_cfg(tmp_path), ["turning_point"], out_root=str(tmp_path / "fresh"), processes=1)
    # stage A: one condition with fewer deals; stage B (resume): all conditions, all deals
    root = str(tmp_path / "staged")
    run_experiment(_cfg(tmp_path, conds=("llm_a",), n=2), ["turning_point"], out_root=root, processes=1)
    out = run_experiment(_cfg(tmp_path), ["turning_point"], out_root=root, processes=1, resume=True)
    assert _keys(out) == _keys(fresh)
    g = read_jsonl(out / "games.jsonl")
    assert len({(x["condition"], x["seed"]) for x in g}) == len(g) == 6     # nothing played twice
    moves = read_jsonl(out / "moves.jsonl")
    assert {(m["condition"], m["seed"]) for m in moves} == {(x["condition"], x["seed"]) for x in g}
    assert len(moves) == len(read_jsonl(fresh / "moves.jsonl"))
    prog = json.loads((out / "progress.json").read_text())
    assert prog["finished"] and prog["jobs_done"] == prog["jobs_total"] == 6


def test_resume_drops_unfinished_and_truncated_records(tmp_path):
    out = run_experiment(_cfg(tmp_path, conds=("llm_a",)), ["turning_point"], out_root=str(tmp_path), processes=1)
    games = read_jsonl(out / "games.jsonl")
    last = games[-1]
    # simulate a session killed mid-write: last game record gone, a half line at the end of both files
    with open(out / "games.jsonl", "w") as f:
        for g in games[:-1]:
            f.write(json.dumps(g) + "\n")
        f.write('{"game": "turning_po')
    with open(out / "moves.jsonl", "a") as f:
        f.write('{"game": "turn')
    n_moves_before = sum(1 for m in read_jsonl(out / "moves.jsonl") if m["seed"] == last["seed"])
    assert n_moves_before > 0
    out = run_experiment(_cfg(tmp_path, conds=("llm_a",)), ["turning_point"], out_root=str(tmp_path), processes=1,
                         resume=True)
    g2 = read_jsonl(out / "games.jsonl")
    assert len(g2) == 3 and sorted(x["seed"] for x in g2) == sorted(x["seed"] for x in games)
    # the replayed game's moves appear once, not twice
    assert sum(1 for m in read_jsonl(out / "moves.jsonl") if m["seed"] == last["seed"]) == n_moves_before
    for name in ("games.jsonl", "moves.jsonl"):
        assert all(line.strip() for line in open(out / name))   # file fully parseable again
        assert len(read_jsonl(out / name)) == sum(1 for _ in open(out / name))


def test_deadline_stops_and_resume_finishes(tmp_path):
    cfg = _cfg(tmp_path, conds=("llm_a", "random"))
    out = run_experiment(cfg, ["turning_point"], out_root=str(tmp_path), processes=1, resume=True,
                         stop_at=time.time() - 1)
    prog = json.loads((out / "progress.json").read_text())
    assert prog["stopped_at_deadline"] and prog["jobs_done"] == 0 and not read_jsonl(out / "games.jsonl")
    out = run_experiment(cfg, ["turning_point"], out_root=str(tmp_path), processes=1, resume=True)
    assert len(read_jsonl(out / "games.jsonl")) == 6


def test_jobs_are_condition_major():
    cfg = {"opponents": ["a", "b"], "n_games": 2, "conditions": [{"label": "x"}, {"label": "y"}]}
    labels = [j[1]["label"] for j in build_jobs(cfg, ["g1", "g2"])]
    assert labels == ["x"] * 8 + ["y"] * 8


def test_resume_refuses_incompatible_changes(tmp_path):
    run_experiment(_cfg(tmp_path, conds=("llm_a",), n=1), ["turning_point"], out_root=str(tmp_path), processes=1)
    changed = _cfg(tmp_path, conds=("llm_a",), n=1)
    changed["conditions"][0]["book"] = True
    with pytest.raises(ValueError, match="defined differently"):
        run_experiment(changed, ["turning_point"], out_root=str(tmp_path), processes=1, resume=True)
    with pytest.raises(ValueError, match="opponents"):
        run_experiment(_cfg(tmp_path, conds=("llm_a",), n=1, opponents=["greedy"]), ["turning_point"],
                       out_root=str(tmp_path), processes=1, resume=True)
    # a different cache path is not a different condition
    moved = _cfg(tmp_path, conds=("llm_a",), n=1)
    moved["conditions"][0]["llm"]["cache_dir"] = str(tmp_path / "elsewhere")
    run_experiment(moved, ["turning_point"], out_root=str(tmp_path), processes=1, resume=True)


def test_config_json_keeps_earlier_stage_conditions(tmp_path):
    run_experiment(_cfg(tmp_path, conds=("llm_a",), n=1), ["turning_point"], out_root=str(tmp_path), processes=1)
    out = run_experiment(_cfg(tmp_path, conds=("llm_b",), n=1), ["turning_point"], out_root=str(tmp_path),
                         processes=1, resume=True)
    c = json.loads((out / "config.json").read_text())
    assert [x["label"] for x in c["conditions"]] == ["llm_a", "llm_b"]
    assert {g["condition"] for g in read_jsonl(out / "games.jsonl")} == {"llm_a", "llm_b"}
    assert "llm_a" in report_card(str(out), "llm_b")


def test_remaining_share_and_condition_filter(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    run_experiment(_cfg(tmp_path, conds=("llm_a",), n=2), ["turning_point"], processes=1)
    full = {"experiment": _cfg(tmp_path, n=4)}
    rem = remaining_share(full, ["turning_point"])
    assert rem == {"random": 1.0, "llm_a": 0.5}
    sel = select_conditions(full, ["llm_a"])
    assert [c["label"] for c in sel["experiment"]["conditions"]] == ["llm_a"]
    assert [c["label"] for c in full["experiment"]["conditions"]] == ["random", "llm_a"]   # not modified
    with pytest.raises(ValueError, match="unknown"):
        select_conditions(full, ["nope"])


def test_judge_priority_and_deadline(tmp_path):
    from scbench.harness.judge_book import judge_moves
    out = run_experiment(_cfg(tmp_path, conds=("llm_a", "llm_b"), n=1), ["turning_point"], out_root=str(tmp_path),
                         processes=1)
    judge_moves(str(out), _llm(tmp_path), conditions=["llm_b"], stop_at=time.time() - 1)
    assert not read_jsonl(out / "book_labels.jsonl")
    judge_moves(str(out), _llm(tmp_path), conditions=["llm_b"])
    labs = read_jsonl(out / "book_labels.jsonl")
    assert labs and all(r["key"].split("|")[1] == "llm_b" for r in labs)
    with open(out / "book_labels.jsonl", "a") as f:
        f.write('{"key": "trunc')                      # killed mid-line
    judge_moves(str(out), _llm(tmp_path), conditions=["llm_b", "llm_a"])
    keys = [r["key"] for r in read_jsonl(out / "book_labels.jsonl")]
    assert len(keys) == len(set(keys)) and any("|llm_a|" in k for k in keys)


def test_release_local_models_clears_cache():
    import scbench.llm.client as C
    C._HF_PIPES["x"] = object()
    C.release_local_models()
    assert C._HF_PIPES == {}
