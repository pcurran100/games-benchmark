"""Per-game evaluation pipeline (14 Dec 2026): filters (a-c) -> near-miss confirmation of (b)
-> relevance (d, e) with their near-miss confirmations -> ladder (f).

Resumable: every step is skipped if its result already exists and was produced with the
current reference agents (configs/default.yaml -> filters / ladder). Safe to re-run after a
crash: `python -m scbench pipeline --games g1 g2 ...`.
"""

from __future__ import annotations

import json
from pathlib import Path

from scbench.filters import (DEFAULTS, confirm_creativity, confirm_heuristic, confirm_hidden_info,
                             complete_skipped, confirm_skill_balance, rerun_skill_check, run_filters, run_filters_fast, run_relevance)
from scbench.ladder import run_ladder


def _load(path):
    p = Path(path)
    return json.loads(p.read_text()) if p.exists() else None


def _current(rep, fcfg):
    """Was this filter report produced with the current reference agents?"""
    if rep is None:
        return False
    c = rep.get("config", {})
    return (c.get("skill", {}).get("strong") == fcfg["skill"]["strong"]
            and c.get("balance", {}).get("agent") == fcfg["balance"]["agent"])


def run_game_pipeline(game, cfg, processes=None, log=print):
    fcfg = {**DEFAULTS, **(cfg.get("filters") or {})}
    ncfg = cfg.get("novelty") or {}
    lcfg = cfg.get("ladder") or {}
    path = Path("results/filters", f"{game}.json")
    rep = _load(path)
    if not _current(rep, fcfg):
        log(f"[{game}] filters (a-c)")
        rep = run_filters_fast(game, fcfg, processes=processes)
    elif rep["checks"]["skill"].get("weak") != fcfg["skill"]["weak"]:
        log(f"[{game}] (a) re-run with weak agent {fcfg['skill']['weak']}")
        rep = rerun_skill_check(game, fcfg, processes=processes)
    # near-miss rule for (b): within 0.05 of the threshold on either side -> pool more games
    he = fcfg["heuristic"]
    if "heuristic_confirm" not in rep["checks"]:
        near = any(abs(v["score"] - he["max_score"]) <= 0.05 for v in rep["checks"]["heuristic"].values())
        if near:
            log(f"[{game}] (b) near miss -> confirmation")
            rep = confirm_heuristic(game, fcfg, extra_n=he["n"], processes=processes)
    rep, ran = confirm_skill_balance(game, fcfg, processes=processes)
    if ran:
        log(f"[{game}] (a)/(c) near miss -> confirmation")
    rep, ran = complete_skipped(game, fcfg, processes=processes)
    if ran:
        log(f"[{game}] checks skipped earlier now run (a confirmation overturned a failure)")
        rep, _ = confirm_skill_balance(game, fcfg, processes=processes)
    log(f"[{game}] (a-c) {'PASS' if rep['pass'] else 'FAIL'}")
    if not rep["pass"]:
        return rep
    if "pass_relevance" not in rep:
        log(f"[{game}] relevance (d, e)")
        rep = run_relevance(game, fcfg, ncfg, processes=processes)
    if "creativity_confirm" not in rep["checks"]:
        rep, _ = confirm_creativity(game, fcfg, ncfg, processes=processes)
    if "hidden_info_confirm" not in rep["checks"]:
        rep, _ = confirm_hidden_info(game, fcfg, processes=processes)
    log(f"[{game}] (d, e) {'PASS' if rep['pass_relevance'] else 'FAIL'}")
    levels = lcfg.get("levels")
    lad = _load(Path("results/ladder", f"{game}.json"))
    if rep["pass_relevance"] or game in (fcfg.get("keep_with_flags") or {}):
        if lad is None or lad.get("levels") != levels:
            log(f"[{game}] ladder (f)")
            lad = run_ladder(game, levels, lcfg.get("n_per_pair", 20), processes=processes,
                             pairs=lcfg.get("pairs", "all"))
        gap = lad["elo"][lad["levels"][-1]] - lad["elo"][lad["levels"][0]]
        log(f"[{game}] (f) Elo gap {gap:.0f}")
    return rep
