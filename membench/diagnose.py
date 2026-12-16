"""Sampler diagnostics: speed, acceptance and how much the forgetful sampler actually forgets.

For positions from a self-play game (greedy vs greedy, for speed), runs the ForgetfulSampler for
several K and reports, per K: seconds per begin() (burn-in), seconds per sample, acceptance rate,
and **agreement**: on the chance sites a K=0 player may redraw, the share of sampled worlds whose
outcome equals the truth. Full memory pins the outcomes the player learned (peeks, reveals), so its
agreement is higher; a sampler that really forgets falls towards the prior level.

    ./run.sh python -m membench.diagnose --games lamplight_ledger monsoon_ropewalk --positions 6
"""

from __future__ import annotations

import argparse
import json
import random
import time

from membench.forgetful import ForgetfulSampler
from scbench.agents import make_agent
from scbench.play import load_game


def positions(game, n_pos, seed, agent="greedy"):
    rng = random.Random(seed)
    st = game.new_initial_state()
    ags = [make_agent(agent, game, seed=seed * 2 + 1), make_agent(agent, game, seed=seed * 2 + 2)]
    snaps = []
    while not st.is_terminal():
        if st.is_chance_node():
            o, p = zip(*st.chance_outcomes())
            st.apply_action(rng.choices(o, p)[0])
            continue
        if len(st.legal_actions()) > 1:
            snaps.append(st.clone())
        st.apply_action(ags[st.current_player()].step(st))
    if len(snaps) <= n_pos:
        return snaps
    idx = [int((i + 1) * len(snaps) / (n_pos + 1)) for i in range(n_pos)]
    return [snaps[i] for i in idx]


def run(game_name, n_pos, ks, samples, seed, skw=None):
    game = load_game(game_name)
    out = []
    for pi, st in enumerate(positions(game, n_pos, seed)):
        p = st.current_player()
        truth = st.history_actions()
        ref = ForgetfulSampler(0, random.Random(0))
        ref.begin(st, p)
        # all chance sites a K=0 player is free to redraw (hidden deals, peeked cards, draws, ...)
        sites = ref.mut_chance
        row = {"game": game_name, "pos": pi, "move": len(truth), "log_entries": len(st._obs[p]),
               "chance_sites_k0": len(sites)}
        for k in ks:
            s = ForgetfulSampler(k, random.Random(seed + 7), **(skw or {}))
            t0 = time.time()
            s.begin(st, p)
            tb = time.time() - t0
            agree, t1 = [], time.time()
            for _ in range(samples):
                w = s.sample()
                if sites:
                    wa = w.history_actions()
                    agree.append(sum(wa[j] == truth[j] for j in sites) / len(sites))
            ts = (time.time() - t1) / samples
            st_ = s.stats
            tag = "all" if k is None else str(k)
            row[f"k{tag}"] = {
                "burn_s": round(tb, 3), "sample_ms": round(ts * 1000, 2),
                "accept": round(st_["accepted"] / max(1, st_["proposals"]), 3),
                "mutable": len(s.mut_sites), "fallback": st_["fallback_moves"],
                "agree": round(sum(agree) / len(agree), 3) if agree else None}
        out.append(row)
        print(json.dumps(row), flush=True)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--games", nargs="+", required=True)
    ap.add_argument("--positions", type=int, default=6)
    ap.add_argument("--ks", nargs="+", default=["all", "16", "0"])
    ap.add_argument("--samples", type=int, default=100)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", default=None)
    ap.add_argument("--burn", type=float, default=None, help="burn-in proposals per mutable site")
    ap.add_argument("--max-burn", type=int, default=None)
    ap.add_argument("--burn-seconds", type=float, default=None)
    a = ap.parse_args(argv)
    ks = [None if k == "all" else int(k) for k in a.ks]
    rows = []
    for g in a.games:
        skw = {k: v for k, v in (("burn", a.burn), ("max_burn", a.max_burn),
                                  ("burn_seconds", a.burn_seconds)) if v is not None}
        rows += run(g, a.positions, ks, a.samples, a.seed, skw)
    if a.out:
        with open(a.out, "w") as f:
            for r in rows:
                f.write(json.dumps(r) + "\n")


if __name__ == "__main__":
    main()
