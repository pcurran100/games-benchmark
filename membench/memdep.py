"""Memory-dependence test: full-memory search vs the same search with forgetful determinization.

    ./run.sh python -m membench.memdep --games monsoon_ropewalk --pairs fmcts:100:kall,fmcts:100:k0 \
        --n 20 --processes 2

Each pair "A,B" plays n games; games come in mirrored pairs (same seed, so the same deal, with seats
swapped). Results are appended to membench/results/memdep/<game>__<A>__<B>.jsonl (one line per
game, resumable) and summarised as A's score (win 1, draw 0.5) with a Wilson 95% CI, plus timing.

Memory-dependence score (see docs/membench/SPEC.md):
    MD(K) = score of fmcts:N:kall against fmcts:N:kK   (0.5 = memory does not matter)
Control:  gmcts:N vs fmcts:N:kall  (should be about 0.5; checks the MCMC sampler itself).
--aids:   memory aids on (status text lists remembered facts); MD(0) should then fall towards 0.5
          in games that implement aids.
"""

from __future__ import annotations

import argparse
import json
import multiprocessing as mp
import time
from pathlib import Path

from scbench.play import load_game, play_game, wilson

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "results" / "memdep"


class _Timed:
    """Wraps an agent and accumulates its thinking time."""

    def __init__(self, agent):
        self.agent = agent
        self.name = agent.name
        self.seconds = 0.0
        self.moves = 0

    def reset(self):
        self.agent.reset()

    def step(self, state):
        t = time.time()
        a = self.agent.step(state)
        self.seconds += time.time() - t
        self.moves += 1
        return a

    def info(self):
        return self.agent.info()


def _worker(job):
    game_name, specs, seed, agent_seed, aids = job
    from membench.agents import make_agent
    from scbench.games.base import SCState
    SCState.memory_aids = bool(aids)  # aids on: status text lists remembered facts (control)
    game = load_game(game_name)
    agents = [_Timed(make_agent(specs[i], game, seed=agent_seed * 2 + 1 + i)) for i in (0, 1)]
    r = play_game(game, agents, seed)
    r["game"] = game_name
    r["specs"] = list(specs)
    r["agent_seconds"] = [round(a.seconds, 2) for a in agents]
    r["agent_moves"] = [a.moves for a in agents]
    r["sampler"] = [getattr(a.agent, "stats", None) for a in agents]
    r["aids"] = bool(aids)
    return r


def _fname(game, a, b, aids=False):
    return OUT / f"{game}__{a.replace(':', '-')}__{b.replace(':', '-')}{'__aids' if aids else ''}.jsonl"


def run_pair(game, a, b, n, base_seed=0, processes=2, aids=False):
    OUT.mkdir(parents=True, exist_ok=True)
    path = _fname(game, a, b, aids)
    done = set()
    if path.exists():
        for line in path.read_text().splitlines():
            r = json.loads(line)
            done.add(r["job"])
    jobs = []
    for i in range(n):
        if i in done:
            continue
        seed = base_seed + i // 2
        specs = (a, b) if i % 2 == 0 else (b, a)
        jobs.append((i, (game, specs, seed, base_seed * 1000 + i, aids)))
    if jobs:
        ctx = mp.get_context("fork")
        with ctx.Pool(max(1, min(processes, len(jobs)))) as pool, open(path, "a") as f:
            for (i, _), r in zip(jobs, pool.imap(_worker, [j for _, j in jobs], chunksize=1)):
                r["job"] = i
                f.write(json.dumps(r) + "\n")
                f.flush()
    out = summarize(path, a, b)
    out["aids"] = aids
    return out


def summarize(path, a, b):
    rows = [json.loads(l) for l in Path(path).read_text().splitlines()]
    s, n = 0.0, 0
    secs = {a: [], b: []}
    mv = {a: 0, b: 0}
    samp = {a: 0.0, b: 0.0}
    acc = {a: [0, 0], b: [0, 0]}
    fallback = {a: 0, b: 0}
    truth = {a: 0, b: 0}
    for r in rows:
        for seat, sp in enumerate(r["specs"]):
            secs[sp].append(r["agent_seconds"][seat])
            mv[sp] += r["agent_moves"][seat]
            st = r["sampler"][seat]
            if st:
                samp[sp] += st["seconds"]
                acc[sp][0] += st["accepted"]
                acc[sp][1] += st["proposals"]
                fallback[sp] += st["fallback_moves"]
                truth[sp] += st.get("truth_used", 0)
            if sp == a:
                ret = r["returns"][seat]
                s += 1.0 if ret > 0 else (0.5 if ret == 0 else 0.0)
                n += 1
    p, lo, hi = wilson(s, n)
    out = {"game": rows[0]["game"] if rows else None, "A": a, "B": b, "n": n, "score_A": round(p, 3),
           "ci": [round(lo, 3), round(hi, 3)],
           "draws": sum(1 for r in rows if r["returns"][0] == 0),
           "mean_decisions": round(sum(r["num_moves"] for r in rows) / max(1, len(rows)), 1),
           "sec_per_move": {k: round(sum(v) / max(1, mv[k]), 3) for k, v in secs.items()},
           "sampler_share": {k: round(samp[k] / max(1e-9, sum(secs[k])), 3) for k in secs if samp[k]},
           "accept": {k: round(v[0] / v[1], 3) for k, v in acc.items() if v[1]},
           "fallback_moves": fallback, "truth_used": truth}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--games", nargs="+", required=True)
    ap.add_argument("--pairs", nargs="+", required=True, help='"A,B" (score reported for A)')
    ap.add_argument("--n", type=int, default=20)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--processes", type=int, default=2)
    ap.add_argument("--aids", action="store_true", help="memory aids on in status texts (control)")
    a = ap.parse_args(argv)
    for g in a.games:
        for pr in a.pairs:
            x, y = pr.split(",")
            t = time.time()
            res = run_pair(g, x, y, a.n, a.seed, a.processes, a.aids)
            res["wall_s"] = round(time.time() - t, 1)
            print(json.dumps(res), flush=True)
            with open(OUT / "summary.jsonl", "a") as f:
                f.write(json.dumps(res) + "\n")


if __name__ == "__main__":
    main()
