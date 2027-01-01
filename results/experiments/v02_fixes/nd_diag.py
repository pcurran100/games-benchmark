"""Night Dial diagnosis (v02-fixes, 31 Dec 2026): where do the points come from, and what does greedy do
differently from the search?

    ./run.sh python results/experiments/v02_fixes/nd_diag.py --a greedy --b gmcts:200:w8:t0.08 --n 8 --tag gs200

Plays n games (seats alternate) and logs, per player: final score breakdown (patrons incl. komi, chairs,
observations, unclaimed-patron majorities), patrons claimed, and counts of mounts / logs / commissions and
deck / Horizon draws. One JSON line per game in night_dial/diag_<tag>.jsonl; resumable.
"""
import argparse, json, random, time
from pathlib import Path

from scbench.agents import make_agent
from scbench.games import night_dial as nd
from scbench.play import load_game

OUT = Path("results/experiments/v02_fixes/night_dial")


def play(seed, specs):
    game = load_game("night_dial")
    ag = [make_agent(specs[0], game, seed=seed * 2 + 1), make_agent(specs[1], game, seed=seed * 2 + 2)]
    rng = random.Random(seed)
    s = game.new_initial_state()
    for a in ag:
        a.reset()
    cnt = [{"mount": 0, "log": 0, "comm": 0, "deck": 0, "horizon": 0} for _ in range(2)]
    t0 = time.time()
    while not s.is_terminal():
        if s.is_chance_node():
            o, p = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, p)[0])
            continue
        p = s.current_player()
        a = ag[p].step(s)
        if s.phase == 0:
            cnt[p]["deck" if a == nd.A_DECK else "horizon"] += 1
        elif s.phase == 2:
            cnt[p]["mount" if a == nd.A_MOUNT else "log" if a == nd.A_LOG else "comm"] += 1
        s.apply_action(a)
    pat, chairs, obs, unc = s.breakdown()
    return {"seed": seed, "specs": specs, "returns": list(s.returns()), "final": s.final_scores(),
            "patrons": pat, "chairs": chairs, "obs": obs, "unclaimed": unc, "claims": list(s.nclaims),
            "counts": cnt, "seconds": round(time.time() - t0, 1)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", required=True)
    ap.add_argument("--b", required=True)
    ap.add_argument("--n", type=int, default=8)
    ap.add_argument("--seed", type=int, default=80000)
    ap.add_argument("--tag", required=True)
    x = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"diag_{x.tag}.jsonl"
    done = {json.loads(l)["seed"] for l in open(path)} if path.exists() else set()
    for i in range(x.n):
        sd = x.seed + i
        if sd in done:
            continue
        specs = [x.a, x.b] if i % 2 == 0 else [x.b, x.a]
        r = play(sd, specs)
        with open(path, "a") as fh:
            fh.write(json.dumps(r) + "\n")
        print(sd, specs, r["final"], r["claims"], flush=True)


if __name__ == "__main__":
    main()
