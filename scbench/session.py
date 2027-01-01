"""One time-boxed, resumable work session of a staged experiment (Kaggle notebooks, 31 Dec 2026).

    python -m scbench session --config configs/kaggle_v02_stage1.yaml --hours 10
    python -m scbench session --config configs/kaggle_v02_stage2.yaml --hours 11 --conditions library32k

Free GPU sessions are limited (Kaggle: 12 h per session, ~30 GPU-hours a week), so a long experiment is run
in stages, each in one or more sessions. A session:

  1. prints the plan: the dry-run estimate per condition, with the hours still to run if results exist;
  2. runs the experiment (`--resume`: finished games are kept and skipped) in a subprocess until
     `hours - judge_hours`, then stops starting games (the game in progress is abandoned and replayed next
     time);
  3. meanwhile runs the novelty analysis (CPU only) on the moves written so far, in a second subprocess at
     low priority, so the CPU work overlaps the GPU work;
  4. after the experiment, runs the book judge (GPU, same model, one request at a time) on the conditions in
     `judge_conditions` (in that order) until the end of the session;
  5. writes the report card (REPORT.md) and SESSION.json (what is done and what is left) in the experiment
     directory.

Every step is resumable, so the next session (same or next stage config, same experiment name) continues
where this one stopped. Exit status 0 only if the experiment and judge subprocesses succeeded. A condition
that crashes (e.g. CUDA out of memory) does not stop the experiment: its remaining games are skipped, the next
condition runs, and the failure is in failures.jsonl, progress.json and this session's SESSIONS.jsonl line
(`failed_conditions`; experiment exit status 3).
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path


def _log_tail(path: Path, n: int = 15) -> str:
    try:
        return "\n".join(path.read_text(encoding="utf-8", errors="replace").splitlines()[-n:])
    except OSError:
        return ""


def coverage(exp: Path, cfg: dict) -> dict:
    """What is done in an experiment directory: games per condition (and still to play for this config),
    moves analysed for novelty, moves labelled by the judge."""
    from scbench.experiment import read_jsonl
    from scbench.harness.judge_book import move_key
    games = read_jsonl(exp / "games.jsonl")
    moves = [m for m in read_jsonl(exp / "moves.jsonl") if len(m.get("legal", {})) > 1]
    nov = {r["key"] for r in read_jsonl(exp / "novelty.jsonl") if "key" in r}
    lab = {r["key"] for r in read_jsonl(exp / "book_labels.jsonl") if "key" in r}
    out = {}
    for g in games:
        out.setdefault(g["condition"], {"games": 0, "moves": 0, "novelty": 0, "judged": 0})["games"] += 1
    for m in moves:
        c = out.setdefault(m["condition"], {"games": 0, "moves": 0, "novelty": 0, "judged": 0})
        c["moves"] += 1
        k = move_key(m)
        c["novelty"] += k in nov
        c["judged"] += k in lab
    prog = exp / "progress.json"
    if prog.exists():
        rem = json.loads(prog.read_text()).get("remaining_by_condition", {})
        for lab_, r in rem.items():
            out.setdefault(lab_, {"games": 0, "moves": 0, "novelty": 0, "judged": 0})["games_to_play"] = r
    return out


def coverage_table(cov: dict, judge_conditions=None) -> str:
    rows = ["| condition | games played | games to play (this stage) | moves | novelty analysed | judged |",
            "|---|---|---|---|---|---|"]
    for c, v in cov.items():
        j = f"{v['judged']}" if (judge_conditions is None or c in judge_conditions) else f"{v['judged']} (not judged)"
        rows.append(f"| {c} | {v['games']} | {v.get('games_to_play', '-')} | {v['moves']} | {v['novelty']} | {j} |")
    return "\n".join(rows)


def run_session(config: str, hours: float, conditions=None, judge_hours: float = 1.5,
                novelty_processes: int = None, final_reserve_min: float = 6.0, python: str = None,
                log=print) -> int:
    from scbench.__main__ import load_cfg
    from scbench.evaluate import report_card, run_eval, select_conditions
    py = python or sys.executable
    t0 = time.time()
    t_end = t0 + hours * 3600
    cfg = select_conditions(load_cfg(config), conditions)
    ex = cfg["experiment"]
    games = list(ex["games"])
    exp = Path("results/experiments") / ex.get("name", "exp")
    logs = exp / "logs"
    logs.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y%m%d-%H%M%S")
    judge_conds = cfg.get("judge_conditions")
    jl = cfg.get("judge_llm") or {}
    # the judge runs for a real judge model, or for the mock one when asked (plumbing tests)
    use_judge = bool(jl) and (jl.get("provider") not in (None, "mock") or bool(cfg.get("judge_with_mock")))
    t_exp = t_end - (judge_hours * 3600 if use_judge else 0) - final_reserve_min * 60
    t_final = t_end - final_reserve_min * 60
    log(f"== session: {config}, {hours:.2f} h (experiment until +{(t_exp - t0) / 3600:.2f} h, "
        f"judge/novelty until +{(t_final - t0) / 3600:.2f} h)")
    run_eval(cfg, games, resume=True, log=log)          # plan: estimate incl. remaining hours (no run)
    cond_args = ["--conditions", *[c["label"] for c in ex["conditions"]]] if conditions else []
    base = [py, "-m", "scbench"]

    nproc = novelty_processes or max(1, (os.cpu_count() or 2) - 1)
    stop_file = logs / f".novelty_stop_{stamp}"
    nov_log = logs / f"novelty_{stamp}.log"
    exp_log = logs / f"experiment_{stamp}.log"
    env = {**os.environ, "HF_HUB_DISABLE_PROGRESS_BARS": "1", "TRANSFORMERS_VERBOSITY": "error",
           "PYTHONUNBUFFERED": "1"}
    with open(exp_log, "a") as fe:
        p_exp = subprocess.Popen(base + ["experiment", "--config", config, "--resume", "--stop-at", f"{t_exp:.0f}"]
                                 + cond_args, stdout=fe, stderr=subprocess.STDOUT, env=env)
    time.sleep(2)
    with open(nov_log, "a") as fn:
        p_nov = subprocess.Popen(base + ["novelty", "--exp", str(exp), "--config", config, "--processes", str(nproc),
                                         "--stop-at", f"{t_final:.0f}", "--follow", str(stop_file), "--nice", "15"],
                                 stdout=fn, stderr=subprocess.STDOUT, env=env)
    last = 0.0
    while p_exp.poll() is None:
        time.sleep(15)
        if time.time() - last > 1800:            # a progress line every 30 minutes
            last = time.time()
            log(f"   [{(time.time() - t0) / 3600:.2f} h] " + (_log_tail(exp_log, 1) or "experiment running"))
    rc_exp = p_exp.returncode
    log(f"-- experiment finished (exit {rc_exp}) at +{(time.time() - t0) / 3600:.2f} h; last lines:\n"
        + _log_tail(exp_log))
    rc_judge = 0
    if use_judge and time.time() < t_final:
        j_log = logs / f"judge_{stamp}.log"
        with open(j_log, "a") as fj:
            rc_judge = subprocess.run(base + ["judge", "--exp", str(exp), "--config", config,
                                              "--stop-at", f"{t_final:.0f}"],
                                      stdout=fj, stderr=subprocess.STDOUT, env=env).returncode
        log(f"-- judge finished (exit {rc_judge}) at +{(time.time() - t0) / 3600:.2f} h:\n" + _log_tail(j_log, 5))
    stop_file.write_text("stop")
    try:
        p_nov.wait(timeout=max(60.0, t_end - time.time() - 120))
    except subprocess.TimeoutExpired:
        p_nov.kill()
        p_nov.wait()
    log(f"-- novelty finished (exit {p_nov.returncode}) at +{(time.time() - t0) / 3600:.2f} h:\n" + _log_tail(nov_log, 3))
    stop_file.unlink(missing_ok=True)
    full = load_cfg(config)                     # all conditions of the stage, for the coverage table
    cov = coverage(exp, full)
    card_ok = True
    try:
        card = report_card(str(exp), full["experiment"].get("baseline_condition", ex["conditions"][0]["label"]))
        (exp / "REPORT.md").write_text(card, encoding="utf-8")
        log(card)
    except Exception as e:                      # e.g. no games yet: the session summary is still written
        card_ok = False
        log(f"report card not written: {type(e).__name__}: {e}")
    from scbench.experiment import failed_conditions
    failed = failed_conditions(exp) if rc_exp != 0 else {}
    if failed:
        log("!! FAILED conditions in this session (the others ran; the next session retries them): "
            + "; ".join(f"{k}: {v.get('error', '')[:200]}" for k, v in failed.items()))
    summary = {"config": config, "conditions": [c["label"] for c in ex["conditions"]], "started": t0,
               "ended": time.time(), "hours": round((time.time() - t0) / 3600, 2), "experiment_exit": rc_exp,
               "judge_exit": rc_judge, "novelty_exit": p_nov.returncode, "report_card": card_ok,
               "failed_conditions": failed, "coverage": cov}
    hist = exp / "SESSIONS.jsonl"
    with open(hist, "a") as f:
        f.write(json.dumps(summary) + "\n")
    log("\n" + coverage_table(cov, judge_conds))
    return 0 if rc_exp == 0 and rc_judge == 0 else 1
