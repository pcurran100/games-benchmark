"""Slag Ledger seat-balance diagnosis (v02-fixes, 31 Dec 2026).

    ./run.sh python results/experiments/v02_fixes/slag_diag.py --variant base --n 40 [--seed 70000]

Self-play with gmcts:200:w8:t0.08 (the (c) agent), logging final scores and the score after every turn, so
the size and the timing of the second player's edge can be read. Variants (diagnosis only, not rules):
  base   the current rules (Player 0 dealt 4, Player 1 dealt 5)
  deal44 Player 1 dealt 4 (the design's extra card for moving second removed)
Resumable: one JSON line per game in slag_diag_<variant>.jsonl; finished seeds are skipped.
"""
import argparse, json, os, sys, time
from pathlib import Path

from scbench.agents import make_agent
from scbench.games import slag_ledger as sl
from scbench.play import load_game

OUT = Path("results/experiments/v02_fixes/slag")


def patch(variant):
    if variant == "deal44":
        orig = sl.SlagState._setup

        def _setup(self):
            orig(self)
            self.pending = [0] * 4 + [1] * 4 + [sl.PD_MKT, sl.PD_MKT + 1, sl.PD_MKT + 2]
        sl.SlagState._setup = _setup


def play(seed, spec):
    import random
    game = load_game("slag_ledger")
    ag = [make_agent(spec, game, seed=seed * 2 + 1), make_agent(spec, game, seed=seed * 2 + 2)]
    rng = random.Random(seed)
    s = game.new_initial_state()
    for a in ag:
        a.reset()
    traj, last_turn = [], -1
    casts = [[0] * 44 for _ in range(2)]
    borrows = [0, 0]
    t0 = time.time()
    while not s.is_terminal():
        if s.is_chance_node():
            o, p = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, p)[0])
            continue
        p = s.current_player()
        a = ag[p].step(s)
        turn = s.turn
        if sl.A_CAST <= a < sl.A_BORROW:
            casts[p][turn] += 1
        if sl.A_BORROW <= a < sl.A_REPAY:
            borrows[p] += 1
        s.apply_action(a)
        if s.turn != turn:
            traj.append(list(s.score) if not s.over else None)
    return {"seed": seed, "spec": spec, "score": list(s.score), "returns": list(s.returns()),
            "traj": [t for t in traj if t is not None], "debts": [sum(s.debt[0]), sum(s.debt[1])],
            "furn": [sum(s.furn[0]), sum(s.furn[1])], "borrows": borrows,
            "last_turn_cast": [casts[0][42], casts[1][43]], "seconds": round(time.time() - t0, 1)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--variant", default="base")
    ap.add_argument("--n", type=int, default=40)
    ap.add_argument("--seed", type=int, default=70000)
    ap.add_argument("--spec", default="gmcts:200:w8:t0.08")
    a = ap.parse_args()
    patch(a.variant)
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"slag_diag_{a.variant}.jsonl"
    done = {json.loads(l)["seed"] for l in open(path)} if path.exists() else set()
    for i in range(a.n):
        sd = a.seed + i
        if sd in done:
            continue
        r = play(sd, a.spec)
        r["variant"] = a.variant
        with open(path, "a") as fh:
            fh.write(json.dumps(r) + "\n")
        print(sd, r["score"], r["seconds"], flush=True)


if __name__ == "__main__":
    main()
