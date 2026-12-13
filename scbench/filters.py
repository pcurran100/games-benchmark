"""Stage 3: automatic filters.

(a) skill matters:   strong IS-MCTS beats weak IS-MCTS reliably
(b) heuristics lose: simple heuristic players score poorly vs a moderate searcher
(c) seat balance:    first-player score in self-play is within [lo, hi]
(+) sanity:          random-play legality/termination (also covered by tests)

Writes results/filters/<game>.json with the numbers and the pass/fail reasons.
"""

from __future__ import annotations

import json
import random
import time
from pathlib import Path

from scbench.play import load_game, run_matches, score_for, seat_score, wilson

DEFAULTS = {
    "skill": {"strong": "ismcts:400", "weak": "ismcts:20", "n": 60, "min_score": 0.65},
    "heuristic": {"opponent": "ismcts:400", "players": ["random", "first", "greedy"],
                  "n": 40, "max_score": 0.35},
    "balance": {"agent": "ismcts:100", "n": 120, "lo": 0.40, "hi": 0.60},
    "random_games": 200,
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
