"""Stage 3: automatic filters.

(a) skill matters:   strong IS-MCTS beats weak IS-MCTS reliably
(b) heuristics lose: simple heuristic players score poorly vs a moderate searcher
(c) seat balance:    first-player score in self-play is within [lo, hi]
(+) sanity:          random-play legality/termination (also covered by tests)

Relevance filters (added 13 Dec 2026; thresholds fixed before any data was seen):
(d) room for creativity: in strong self-play, enough positions are "open" (the
                     choice matters AND there are >= 2 sound moves, per novelty v2).
                     Without such positions there is nothing for novelty to measure.
(e) hidden info matters: a searcher that sees the hidden information beats the
                     same searcher that has to guess it. Otherwise the game is
                     effectively perfect-information and "reading the opponent"
                     is empty.
(f) skill depth:     ladder Elo gap from random to the strongest level is large
                     (checked from results/ladder/<game>.json, see ladder_depth()).

Writes results/filters/<game>.json with the numbers and the pass/fail reasons.
"""

from __future__ import annotations

import json
import random
import time
from pathlib import Path

from scbench.play import load_game, run_matches, score_for, seat_score, wilson

DEFAULTS = {
    "skill": {"strong": "gmcts:1000", "weak": "gmcts:10", "n": 40, "min_score": 0.65},
    "heuristic": {"opponent": "gmcts:1000", "players": ["random", "first", "greedy"],
                  "n": 40, "max_score": 0.35},
    "balance": {"agent": "gmcts:200", "n": 80, "lo": 0.40, "hi": 0.60},
    "random_games": 200,
    "creativity": {"agent": "gmcts:200", "n_games": 6, "every": 3, "min_open_rate": 0.20},
    "hidden_info": {"cheat": "gcheat:200", "honest": "gmcts:200", "n": 40, "min_score": 0.60},
    "depth": {"min_elo_gap": 400},
}


def random_sanity(game_name: str, n: int, seed: int = 0) -> dict:
    game = load_game(game_name)
    rng = random.Random(seed)
    lengths, outcomes = [], {1: 0, 0: 0, -1: 0}
    for _ in range(n):
        s = game.new_initial_state()
        k = 0
        while not s.is_terminal():
            if s.is_chance_node():
                o, p = zip(*s.chance_outcomes())
                s.apply_action(rng.choices(o, p)[0])
            else:
                legal = s.legal_actions()
                assert legal, "decision node without legal actions"
                s.apply_action(rng.choice(legal))
                k += 1
            assert k <= game.max_game_length(), "exceeded max_game_length"
        r = s.returns()
        assert abs(sum(r)) < 1e-9, "not zero-sum"
        outcomes[int(r[0])] += 1
        lengths.append(k)
    return {"n": n, "mean_decisions": sum(lengths) / n, "max_decisions": max(lengths),
            "p0_wins": outcomes[1], "draws": outcomes[0], "p1_wins": outcomes[-1]}


def run_filters(game_name: str, cfg: dict | None = None, out_dir: str = "results/filters",
                processes=None, seed: int = 1000) -> dict:
    cfg = {**DEFAULTS, **(cfg or {})}
    t0 = time.time()
    rep = {"game": game_name, "config": cfg, "checks": {}, "reasons": []}

    rep["checks"]["random"] = random_sanity(game_name, cfg["random_games"])

    sk = cfg["skill"]
    res = run_matches(game_name, sk["strong"], sk["weak"], sk["n"], base_seed=seed, processes=processes)
    s, n = score_for(res, sk["strong"])
    p, lo, hi = wilson(s, n)
    ok_a = p >= sk["min_score"] and lo > 0.5
    rep["checks"]["skill"] = {"strong": sk["strong"], "weak": sk["weak"], "score": p, "ci": [lo, hi],
                              "n": n, "pass": ok_a}
    rep["reasons"].append(f"(a) {sk['strong']} vs {sk['weak']}: score {p:.2f} [{lo:.2f},{hi:.2f}] "
                          f"-> {'PASS' if ok_a else 'FAIL'} (need >= {sk['min_score']} and CI above .5)")

    he = cfg["heuristic"]
    ok_b = True
    rep["checks"]["heuristic"] = {}
    for h in he["players"]:
        res = run_matches(game_name, h, he["opponent"], he["n"], base_seed=seed + 100, processes=processes)
        s, n = score_for(res, h)
        p, lo, hi = wilson(s, n)
        ok = p <= he["max_score"]
        ok_b &= ok
        rep["checks"]["heuristic"][h] = {"score": p, "ci": [lo, hi], "n": n, "pass": ok}
        rep["reasons"].append(f"(b) {h} vs {he['opponent']}: score {p:.2f} [{lo:.2f},{hi:.2f}] "
                              f"-> {'PASS' if ok else 'FAIL'} (need <= {he['max_score']})")

    ba = cfg["balance"]
    res = run_matches(game_name, ba["agent"], ba["agent"], ba["n"], base_seed=seed + 200, processes=processes)
    s, n = seat_score(res)
    p, lo, hi = wilson(s, n)
    draws = sum(1 for r in res if r["returns"][0] == 0)
    ok_c = ba["lo"] <= p <= ba["hi"]
    rep["checks"]["balance"] = {"agent": ba["agent"], "p0_score": p, "ci": [lo, hi], "n": n,
                                "draw_rate": draws / n, "pass": ok_c,
                                "mean_moves": sum(r["num_moves"] for r in res) / n,
                                "mean_seconds": sum(r["seconds"] for r in res) / n}
    rep["reasons"].append(f"(c) first-player score {p:.2f} [{lo:.2f},{hi:.2f}] in self-play "
                          f"({ba['agent']}), draws {draws}/{n} -> {'PASS' if ok_c else 'FAIL'} "
                          f"(need {ba['lo']}-{ba['hi']})")

    rep["pass"] = bool(ok_a and ok_b and ok_c)
    rep["seconds"] = round(time.time() - t0, 1)
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    Path(out_dir, f"{game_name}.json").write_text(json.dumps(rep, indent=2))
    return rep


def confirm_heuristic(game_name: str, cfg: dict | None = None, extra_n: int = 30, out_dir: str = "results/filters",
                      processes=None, seed: int = 31000) -> dict:
    """Near-miss confirmation for check (b): play `extra_n` more games per heuristic
    player with fresh seeds, pool them with the original games, and re-decide (b)
    with the same threshold. Recorded under rep["checks"]["heuristic_confirm"]."""
    cfg = {**DEFAULTS, **(cfg or {})}
    he = cfg["heuristic"]
    path = Path(out_dir, f"{game_name}.json")
    rep = json.loads(path.read_text())
    conf = {}
    ok_b = True
    for h in he["players"]:
        old = rep["checks"]["heuristic"][h]
        res = run_matches(game_name, h, he["opponent"], extra_n, base_seed=seed, processes=processes)
        s, n = score_for(res, h)
        tot_s, tot_n = s + old["score"] * old["n"], n + old["n"]
        p, lo, hi = wilson(tot_s, tot_n)
        ok = p <= he["max_score"]
        ok_b &= ok
        conf[h] = {"score": p, "ci": [lo, hi], "n": tot_n, "pass": ok, "extra_score": s / n}
        rep["reasons"].append(f"(b-confirm) {h} vs {he['opponent']} pooled n={tot_n}: score {p:.2f} "
                              f"[{lo:.2f},{hi:.2f}] -> {'PASS' if ok else 'FAIL'}")
    rep["checks"]["heuristic_confirm"] = conf
    c = rep["checks"]
    rep["pass"] = bool(c["skill"]["pass"] and ok_b and c["balance"]["pass"])
    path.write_text(json.dumps(rep, indent=2))
    return rep


def run_relevance(game_name: str, cfg: dict | None = None, novelty_cfg: dict | None = None,
                  out_dir: str = "results/filters", processes=None, seed: int = 41000) -> dict:
    """Filters (d) and (e). Adds them to results/filters/<game>.json; the game's
    overall verdict becomes pass_all = (a,b,c) and (d) and (e) (and (f) in the report)."""
    from scbench.novelty import room_for_creativity
    cfg = {**DEFAULTS, **(cfg or {})}
    path = Path(out_dir, f"{game_name}.json")
    rep = json.loads(path.read_text())
    rep["reasons"] = [r for r in rep["reasons"] if not r.startswith(("(d)", "(e)"))]
    t0 = time.time()

    cr = cfg["creativity"]
    room = room_for_creativity(game_name, novelty_cfg or {}, agent_spec=cr["agent"], n_games=cr["n_games"],
                               every=cr["every"], processes=processes or 4, seed=seed)
    ok_d = room["open_rate"] >= cr["min_open_rate"]
    recs = room.pop("records")
    Path(out_dir, "creativity_positions").mkdir(parents=True, exist_ok=True)
    Path(out_dir, "creativity_positions", f"{game_name}.json").write_text(json.dumps(recs))
    rep["checks"]["creativity"] = {**room, "min_open_rate": cr["min_open_rate"], "pass": ok_d}
    rep["reasons"].append(
        f"(d) open positions {room['open_rate']:.2f} of {room['positions']} "
        f"(choice matters {room['matters_rate']:.2f}; sound moves when open {room['mean_sound_when_open']:.1f}) "
        f"-> {'PASS' if ok_d else 'FAIL'} (need >= {cr['min_open_rate']})")

    hi = cfg["hidden_info"]
    dec_e = lambda p, lo, h_: True if lo >= hi["min_score"] else (False if h_ < hi["min_score"] else None)
    res, s_, n = _seq_matches(game_name, hi["cheat"], hi["honest"], hi["n"], seed + 500, dec_e, processes)
    p, lo, hi_ = wilson(s_, n)
    ok_e = p >= hi["min_score"] and lo > 0.5
    rep["checks"]["hidden_info"] = {"cheat": hi["cheat"], "honest": hi["honest"], "score": p, "ci": [lo, hi_],
                                    "n": n, "pass": ok_e}
    rep["reasons"].append(f"(e) {hi['cheat']} (sees hidden info) vs {hi['honest']}: score {p:.2f} "
                          f"[{lo:.2f},{hi_:.2f}] -> {'PASS' if ok_e else 'FAIL'} "
                          f"(need >= {hi['min_score']} and CI above .5)")
    rep["pass_relevance"] = bool(ok_d and ok_e)
    rep["pass_all"] = bool(rep["pass"] and ok_d and ok_e)
    rep["relevance_seconds"] = round(time.time() - t0, 1)
    path.write_text(json.dumps(rep, indent=2))
    return rep


def ladder_depth(game_name: str, cfg: dict | None = None, ladder_dir: str = "results/ladder"):
    """Filter (f): Elo gap between random and the strongest ladder level. None if no ladder yet."""
    cfg = {**DEFAULTS, **(cfg or {})}
    path = Path(ladder_dir, f"{game_name}.json")
    if not path.exists():
        return None
    lad = json.loads(path.read_text())
    gap = lad["elo"][lad["levels"][-1]] - lad["elo"][lad["levels"][0]]
    return {"elo_gap": gap, "min_elo_gap": cfg["depth"]["min_elo_gap"],
            "pass": gap >= cfg["depth"]["min_elo_gap"]}


def confirm_creativity(game_name: str, cfg: dict | None = None, novelty_cfg: dict | None = None,
                       out_dir: str = "results/filters", processes=None, seed: int = 47000, band: float = 0.05):
    """Near-miss rule for (d), mirroring the (b) confirmation: if the open-position rate is
    within `band` of the threshold (either side), analyse the same number of fresh self-play
    games again, pool the positions, and re-decide with the same threshold.
    (Rule added 13 Dec 2026 after Lamplight Ledger came in at 0.19; applied to every game.)"""
    from scbench.novelty import room_for_creativity
    cfg = {**DEFAULTS, **(cfg or {})}
    cr = cfg["creativity"]
    path = Path(out_dir, f"{game_name}.json")
    rep = json.loads(path.read_text())
    old = rep["checks"]["creativity"]
    if abs(old["open_rate"] - cr["min_open_rate"]) > band:
        return rep, False
    room = room_for_creativity(game_name, novelty_cfg or {}, agent_spec=cr["agent"], n_games=cr["n_games"],
                               every=cr["every"], processes=processes or 4, seed=seed)
    pos_path = Path(out_dir, "creativity_positions", f"{game_name}.json")
    recs = json.loads(pos_path.read_text()) + room.pop("records")
    pos_path.write_text(json.dumps(recs))
    n = len(recs)
    op = [r for r in recs if r["open"]]
    rate = len(op) / n
    ok = rate >= cr["min_open_rate"]
    rep["checks"]["creativity_confirm"] = {"positions": n, "open_rate": rate,
                                           "matters_rate": sum(r["matters"] for r in recs) / n,
                                           "extra_open_rate": room["open_rate"], "pass": ok}
    rep["checks"]["creativity"]["pass"] = ok
    rep["reasons"].append(f"(d-confirm) pooled {n} positions: open {rate:.2f} -> {'PASS' if ok else 'FAIL'}")
    rep["pass_relevance"] = bool(ok and rep["checks"]["hidden_info"]["pass"])
    rep["pass_all"] = bool(rep["pass"] and rep["pass_relevance"])
    path.write_text(json.dumps(rep, indent=2))
    return rep, True


def confirm_hidden_info(game_name: str, cfg: dict | None = None, out_dir: str = "results/filters",
                        processes=None, seed: int = 53000, band: float = 0.05):
    """Near-miss rule for (e), same as for (d): if the score is within `band` of the threshold
    or its CI touches 0.5, play the same number of fresh games again, pool, re-decide."""
    cfg = {**DEFAULTS, **(cfg or {})}
    hi = cfg["hidden_info"]
    path = Path(out_dir, f"{game_name}.json")
    rep = json.loads(path.read_text())
    old = rep["checks"]["hidden_info"]
    if abs(old["score"] - hi["min_score"]) > band and (old["pass"] or old["score"] < hi["min_score"] - band):
        return rep, False
    res = run_matches(game_name, hi["cheat"], hi["honest"], hi["n"], base_seed=seed, processes=processes)
    s, n = score_for(res, hi["cheat"])
    tot_s, tot_n = s + old["score"] * old["n"], n + old["n"]
    p, lo, hi_ = wilson(tot_s, tot_n)
    ok = p >= hi["min_score"] and lo > 0.5
    rep["checks"]["hidden_info_confirm"] = {"score": p, "ci": [lo, hi_], "n": tot_n, "extra_score": s / n, "pass": ok}
    rep["checks"]["hidden_info"]["pass"] = ok
    rep["reasons"].append(f"(e-confirm) pooled n={tot_n}: score {p:.2f} [{lo:.2f},{hi_:.2f}] -> {'PASS' if ok else 'FAIL'}")
    rep["pass_relevance"] = bool(ok and rep["checks"]["creativity"]["pass"])
    rep["pass_all"] = bool(rep["pass"] and rep["pass_relevance"])
    path.write_text(json.dumps(rep, indent=2))
    return rep, True


def rerun_skill_check(game_name: str, cfg: dict | None = None, out_dir: str = "results/filters",
                      processes=None, seed: int = 1000) -> dict:
    """Re-run only check (a) (e.g. after its weak agent changed) and re-decide the (a-c) verdict.
    Keeps (b), (c) and any relevance results; the previous (a) result is kept under skill_previous."""
    cfg = {**DEFAULTS, **(cfg or {})}
    path = Path(out_dir, f"{game_name}.json")
    rep = json.loads(path.read_text())
    sk = cfg["skill"]
    res = run_matches(game_name, sk["strong"], sk["weak"], sk["n"], base_seed=seed, processes=processes)
    s, n = score_for(res, sk["strong"])
    p, lo, hi = wilson(s, n)
    ok_a = p >= sk["min_score"] and lo > 0.5
    rep["checks"]["skill_previous"] = rep["checks"]["skill"]
    rep["checks"]["skill"] = {"strong": sk["strong"], "weak": sk["weak"], "score": p, "ci": [lo, hi], "n": n, "pass": ok_a}
    rep["config"]["skill"] = sk
    rep["reasons"] = [r for r in rep["reasons"] if not r.startswith("(a)")]
    rep["reasons"].insert(0, f"(a) {sk['strong']} vs {sk['weak']}: score {p:.2f} [{lo:.2f},{hi:.2f}] "
                             f"-> {'PASS' if ok_a else 'FAIL'} (need >= {sk['min_score']} and CI above .5)")
    c = rep["checks"]
    hv = c.get("heuristic_confirm") or c["heuristic"]
    rep["pass"] = bool(ok_a and all(v["pass"] for v in hv.values()) and c["balance"]["pass"])
    if "pass_relevance" in rep:
        rep["pass_all"] = bool(rep["pass"] and rep["pass_relevance"])
    path.write_text(json.dumps(rep, indent=2))
    return rep


def confirm_skill_balance(game_name: str, cfg: dict | None = None, out_dir: str = "results/filters",
                          processes=None, band: float = 0.05):
    """Near-miss rule for (a) and (c) (extended 14 Dec 2026 after Silt & Stargazers came in at 0.62 on (a);
    applied to every game, either side of the line): if a score is within `band` of its threshold,
    play the same number of games again with fresh seeds, pool, re-decide. Returns (rep, ran)."""
    cfg = {**DEFAULTS, **(cfg or {})}
    path = Path(out_dir, f"{game_name}.json")
    rep = json.loads(path.read_text())
    c = rep["checks"]
    ran = False
    sk, ba = cfg["skill"], cfg["balance"]
    if "skill_confirm" not in c and abs(c["skill"]["score"] - sk["min_score"]) <= band:
        res = run_matches(game_name, sk["strong"], sk["weak"], sk["n"], base_seed=61000, processes=processes)
        s, n = score_for(res, sk["strong"])
        tot_s, tot_n = s + c["skill"]["score"] * c["skill"]["n"], n + c["skill"]["n"]
        p, lo, hi = wilson(tot_s, tot_n)
        ok = p >= sk["min_score"] and lo > 0.5
        c["skill_confirm"] = {"score": p, "ci": [lo, hi], "n": tot_n, "pass": ok}
        c["skill"]["pass"] = ok
        rep["reasons"].append(f"(a-confirm) pooled n={tot_n}: score {p:.2f} [{lo:.2f},{hi:.2f}] -> {'PASS' if ok else 'FAIL'}")
        ran = True
    b = c["balance"]
    if "balance_confirm" not in c and (abs(b["p0_score"] - ba["lo"]) <= band or abs(b["p0_score"] - ba["hi"]) <= band):
        res = run_matches(game_name, ba["agent"], ba["agent"], ba["n"], base_seed=62000, processes=processes)
        s, n = seat_score(res)
        tot_s, tot_n = s + b["p0_score"] * b["n"], n + b["n"]
        p, lo, hi = wilson(tot_s, tot_n)
        ok = ba["lo"] <= p <= ba["hi"]
        c["balance_confirm"] = {"p0_score": p, "ci": [lo, hi], "n": tot_n, "pass": ok}
        c["balance"]["pass"] = ok
        rep["reasons"].append(f"(c-confirm) pooled n={tot_n}: first-player score {p:.2f} [{lo:.2f},{hi:.2f}] -> {'PASS' if ok else 'FAIL'}")
        ran = True
    if ran:
        hv = c.get("heuristic_confirm") or c["heuristic"]
        rep["pass"] = bool(c["skill"]["pass"] and all(v["pass"] for v in hv.values()) and c["balance"]["pass"])
        if "pass_relevance" in rep:
            rep["pass_all"] = bool(rep["pass"] and rep["pass_relevance"])
        path.write_text(json.dumps(rep, indent=2))
    return rep, ran


# ---------------- fast filters (15 Dec 2026): early stopping + stop at first failure ----------------
# Same tests and thresholds as run_filters; only the number of games changes. Games are played in blocks
# with the same seeds run_matches would use; after each block a check stops when its 95% Wilson interval
# is clearly on one side of the threshold. A game's remaining (a-c) checks are skipped after the first
# clear failure. Disclosed in docs/DECISIONS.md.

def _seq_matches(game, a, b, n_max, base_seed, decide, processes, block=10, score_seat0=False):
    """Play up to n_max games in blocks; decide(p, lo, hi) -> True (pass) / False (fail) / None (go on)."""
    res = []
    while len(res) < n_max:
        k = min(block, n_max - len(res))
        res += run_matches(game, a, b, k, base_seed=base_seed + len(res), processes=processes)
        s, n = seat_score(res) if score_seat0 else score_for(res, a)
        p, lo, hi = wilson(s, n)
        if decide(p, lo, hi) is not None:
            break
    s, n = seat_score(res) if score_seat0 else score_for(res, a)
    return res, s, n


def _skipped(note="skipped after an earlier clear failure"):
    return {"score": float("nan"), "ci": [float("nan"), float("nan")], "n": 0, "pass": False, "skipped": note}


def run_filters_fast(game_name: str, cfg: dict | None = None, out_dir: str = "results/filters",
                     processes=None, seed: int = 1000) -> dict:
    cfg = {**DEFAULTS, **(cfg or {})}
    t0 = time.time()
    rep = {"game": game_name, "config": cfg, "checks": {}, "reasons": [], "mode": "fast (early stopping)"}
    rep["checks"]["random"] = random_sanity(game_name, cfg["random_games"])
    sk, he, ba = cfg["skill"], cfg["heuristic"], cfg["balance"]
    failed = False

    # (c) balance first: cheapest (gmcts:200) and a common failure
    def dec_c(p, lo, hi):
        if lo >= ba["lo"] and hi <= ba["hi"]:
            return True
        if lo > ba["hi"] or hi < ba["lo"]:
            return False
        return None
    res, s, n = _seq_matches(game_name, ba["agent"], ba["agent"], ba["n"], seed + 200, dec_c, processes,
                             block=20, score_seat0=True)
    p, lo, hi = wilson(s, n)
    draws = sum(1 for r in res if r["returns"][0] == 0)
    ok_c = ba["lo"] <= p <= ba["hi"]
    rep["checks"]["balance"] = {"agent": ba["agent"], "p0_score": p, "ci": [lo, hi], "n": n,
                                "draw_rate": draws / n, "pass": ok_c,
                                "mean_moves": sum(r["num_moves"] for r in res) / n,
                                "mean_seconds": sum(r["seconds"] for r in res) / n}
    rep["reasons"].append(f"(c) first-player score {p:.2f} [{lo:.2f},{hi:.2f}] in self-play ({ba['agent']}), "
                          f"draws {draws}/{n} -> {'PASS' if ok_c else 'FAIL'} (need {ba['lo']}-{ba['hi']})")
    near = lambda x, t: abs(x - t) <= 0.05
    failed = not ok_c and not (near(p, ba["lo"]) or near(p, ba["hi"]))  # near misses are confirmed later

    # (b) greedy first (the usual failure), then random / first
    rep["checks"]["heuristic"] = {}
    order = [h for h in he["players"] if h == "greedy"] + [h for h in he["players"] if h != "greedy"]
    for h in order:
        if failed:
            rep["checks"]["heuristic"][h] = _skipped()
            continue
        dec_b = lambda p, lo, hi: True if hi <= he["max_score"] else (False if lo > he["max_score"] else None)
        res, s, n = _seq_matches(game_name, h, he["opponent"], he["n"], seed + 100, dec_b, processes)
        p, lo, hi = wilson(s, n)
        ok = p <= he["max_score"]
        rep["checks"]["heuristic"][h] = {"score": p, "ci": [lo, hi], "n": n, "pass": ok}
        rep["reasons"].append(f"(b) {h} vs {he['opponent']}: score {p:.2f} [{lo:.2f},{hi:.2f}] -> "
                              f"{'PASS' if ok else 'FAIL'} (need <= {he['max_score']}; n={n})")
        failed = failed or (not ok and not near(p, he["max_score"]))

    # (a) skill
    if failed:
        rep["checks"]["skill"] = {**_skipped(), "strong": sk["strong"], "weak": sk["weak"]}
    else:
        dec_a = lambda p, lo, hi: True if lo >= sk["min_score"] else (False if hi < sk["min_score"] else None)
        res, s, n = _seq_matches(game_name, sk["strong"], sk["weak"], sk["n"], seed, dec_a, processes)
        p, lo, hi = wilson(s, n)
        ok_a = p >= sk["min_score"] and lo > 0.5
        rep["checks"]["skill"] = {"strong": sk["strong"], "weak": sk["weak"], "score": p, "ci": [lo, hi], "n": n, "pass": ok_a}
        rep["reasons"].insert(0, f"(a) {sk['strong']} vs {sk['weak']}: score {p:.2f} [{lo:.2f},{hi:.2f}] -> "
                                 f"{'PASS' if ok_a else 'FAIL'} (need >= {sk['min_score']} and CI above .5; n={n})")
        failed = not ok_a
    c = rep["checks"]
    rep["pass"] = bool(c["skill"]["pass"] and all(v["pass"] for v in c["heuristic"].values()) and c["balance"]["pass"])
    rep["seconds"] = round(time.time() - t0, 1)
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    Path(out_dir, f"{game_name}.json").write_text(json.dumps(rep, indent=2))
    return rep



def complete_skipped(game_name: str, cfg: dict | None = None, out_dir: str = "results/filters",
                     processes=None, seed: int = 1000):
    """Run (a)/(b) checks that run_filters_fast skipped, if no remaining check has failed
    (e.g. a near-miss confirmation overturned the failure that caused the skip). Returns (rep, ran)."""
    cfg = {**DEFAULTS, **(cfg or {})}
    path = Path(out_dir, f"{game_name}.json")
    rep = json.loads(path.read_text())
    c = rep["checks"]
    skipped = [h for h, v in c["heuristic"].items() if v.get("skipped")] + (["skill"] if c["skill"].get("skipped") else [])
    live_fail = (not c["balance"]["pass"]) or any(not v["pass"] for v in c["heuristic"].values() if not v.get("skipped"))
    if not skipped or live_fail:
        return rep, False
    sk, he = cfg["skill"], cfg["heuristic"]
    for h in [x for x in skipped if x != "skill"]:
        dec_b = lambda p, lo, hi: True if hi <= he["max_score"] else (False if lo > he["max_score"] else None)
        res, s_, n = _seq_matches(game_name, h, he["opponent"], he["n"], seed + 100, dec_b, processes)
        p, lo, hi = wilson(s_, n)
        c["heuristic"][h] = {"score": p, "ci": [lo, hi], "n": n, "pass": p <= he["max_score"]}
        rep["reasons"].append(f"(b) {h} vs {he['opponent']}: score {p:.2f} [{lo:.2f},{hi:.2f}] -> "
                              f"{'PASS' if p <= he['max_score'] else 'FAIL'} (need <= {he['max_score']}; n={n}; run after confirmation)")
    if "skill" in skipped:
        dec_a = lambda p, lo, hi: True if lo >= sk["min_score"] else (False if hi < sk["min_score"] else None)
        res, s_, n = _seq_matches(game_name, sk["strong"], sk["weak"], sk["n"], seed, dec_a, processes)
        p, lo, hi = wilson(s_, n)
        ok_a = p >= sk["min_score"] and lo > 0.5
        c["skill"] = {"strong": sk["strong"], "weak": sk["weak"], "score": p, "ci": [lo, hi], "n": n, "pass": ok_a}
        rep["reasons"].insert(0, f"(a) {sk['strong']} vs {sk['weak']}: score {p:.2f} [{lo:.2f},{hi:.2f}] -> "
                                 f"{'PASS' if ok_a else 'FAIL'} (need >= {sk['min_score']} and CI above .5; n={n}; run after confirmation)")
    hv = c.get("heuristic_confirm") or c["heuristic"]
    rep["pass"] = bool(c["skill"]["pass"] and all(v["pass"] for v in hv.values()) and c["balance"]["pass"])
    path.write_text(json.dumps(rep, indent=2))
    return rep, True
