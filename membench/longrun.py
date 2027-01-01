"""Matches for the v0.2 long games: mirrored pairs, timing, history length, forgetting errors, and the
full action record of every game (so every history can be replayed and any late position extracted).

    ./run.sh python -m membench.longrun --game firn_long_1 \
        --pair lfmcts:40:all:w8:t0.08:rel,lfmcts:40:k0:w8:t0.08:rel --n 12 --processes 5

Games 2i and 2i+1 share a seed (same deal) with seats swapped. One JSON line per game in
results/experiments/v02_long_games/raw/<game>__<A>__<B>.jsonl (resumable). Score = A's wins + 1/2 draws.

Per game it records: returns, decisions, agent seconds, history tokens (chars / 4 and the game's Qwen
estimate) for both players at the end, the lossless summary size, forgetting errors per seat (moves the
player's own log proves wrong, with the token distance to the fact; see the game's forgetting_options),
and the actions (chance outcomes included): ``state.replay(actions[:k])`` rebuilds any position.
"""

from __future__ import annotations

import argparse
import json
import os
import multiprocessing as mp
import time
from pathlib import Path

from scbench.play import load_game, play_game, wilson

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(os.environ.get("LONGRUN_OUT", ROOT / "results" / "experiments" / "v02_long_games" / "raw"))
BINS = ((0, 1000), (1000, 4000), (4000, 16000), (16000, 10 ** 9))      # Qwen tokens since the fact


def bin_of(d):
    for i, (lo, hi) in enumerate(BINS):
        if lo <= d < hi:
            return i
    return len(BINS) - 1


class _Timed:
    def __init__(self, agent):
        self.agent, self.name = agent, agent.name
        self.seconds, self.moves = 0.0, 0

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
    game_name, specs, seed, agent_seed = job
    from membench.agents import make_agent
    from membench.longmem import enable_fast_rollouts
    enable_fast_rollouts()                      # same decisions, log-free rollout states
    game = load_game(game_name)
    agents = [_Timed(make_agent(specs[i], game, seed=agent_seed * 2 + 1 + i)) for i in (0, 1)]
    # errors[seat][kind][bin] = [opportunities, errors, chance level (share of such moves among legal)]
    errs = [{}, {}]
    fin = {}

    def on_move(before, p, action, agent, rec):
        fo = getattr(before, "forgetting_options", None)
        if fo is None:
            return
        opts = fo(p)
        if not opts:
            return
        obs = before._obs[p]
        ratio = getattr(before, "TOK_RATIO", 1.0)
        n_legal = len(before.legal_actions())
        cum, i = 0.0, len(obs)
        dist = {}
        for li in sorted({v[1] for v in opts.values()}, reverse=True):
            while i > li + 1:
                i -= 1
                cum += (len(obs[i]) + 1) / 4.0
            dist[li] = cum * ratio
        kinds = {}
        for a, (kind, li) in opts.items():
            kinds.setdefault(kind, []).append((a, dist[li]))
        for kind, lst in kinds.items():
            d = min(x for _, x in lst)              # the most recent fact that makes such a move wrong
            b = bin_of(d)
            cell = errs[p].setdefault(kind, {}).setdefault(str(b), [0, 0, 0.0])
            cell[0] += 1
            cell[1] += int(any(a == action for a, _ in lst))
            cell[2] += len(lst) / n_legal

    def on_end(s):
        if hasattr(s, "history_tokens"):        # long games (short scbench games can be played too)
            fin["tok_chars4"] = [round(s.history_tokens(q)) for q in (0, 1)]
            ratio = getattr(s, "TOK_RATIO", 1.0)
            fin["tok_qwen_est"] = [round(s.history_tokens(q) * ratio) for q in (0, 1)]
            fin["entries"] = [len(s._obs[q]) for q in (0, 1)]
        if hasattr(s, "summary_size"):
            fin["summary_qwen_est"] = [round(s.summary_size(q)) for q in (0, 1)]
        fin["actions"] = s.history_actions()
        if hasattr(s, "score"):
            fin["score"] = list(s.score) if not callable(s.score) else None
        elif hasattr(s, "honey"):
            fin["score"] = list(s.honey)

    t0 = time.time()
    r = play_game(game, agents, seed, on_move=on_move, on_end=on_end)
    r.update(fin)
    r["game"] = game_name
    r["specs"] = list(specs)
    r["agent_seconds"] = [round(a.seconds, 1) for a in agents]
    r["agent_moves"] = [a.moves for a in agents]
    r["sampler"] = [getattr(a.agent, "stats", None) for a in agents]
    evs = [getattr(getattr(a.agent, "bot", None), "_evaluator", None) for a in agents]
    if any(getattr(e, "belief", False) for e in evs):       # belief leaves (:b): sync statistics
        r["belief"] = [dict(e.bstats) if getattr(e, "belief", False) else None for e in evs]
    r["errors"] = errs
    r["wall"] = round(time.time() - t0, 1)
    return r


def _fname(game, a, b):
    return OUT / f"{game}__{a.replace(':', '-')}__{b.replace(':', '-')}.jsonl"


def run_pair(game, a, b, n, base_seed=0, processes=2):
    OUT.mkdir(parents=True, exist_ok=True)
    path = _fname(game, a, b)
    done = set()
    if path.exists():
        for line in path.read_text().splitlines():
            done.add(json.loads(line)["job"])
    jobs = []
    for i in range(n):
        if i in done:
            continue
        seed = base_seed + i // 2
        specs = (a, b) if i % 2 == 0 else (b, a)
        jobs.append((i, (game, specs, seed, base_seed * 1000 + i)))
    if jobs:
        ctx = mp.get_context("fork")
        with ctx.Pool(max(1, min(processes, len(jobs))), maxtasksperchild=1) as pool, open(path, "a") as f:
            for (i, _), r in zip(jobs, pool.imap(_worker, [j for _, j in jobs], chunksize=1)):
                r["job"] = i
                f.write(json.dumps(r) + "\n")
                f.flush()
    return summarize(path, a, b)


def summarize(path, a, b):
    rows = [json.loads(l) for l in Path(path).read_text().splitlines()]
    s = n = 0.0
    first = 0.0
    secs, mv = {a: 0.0, b: 0.0}, {a: 0, b: 0}
    for r in rows:
        ret = r["returns"]
        first += 1.0 if ret[0] > 0 else (0.5 if ret[0] == 0 else 0.0)
        for seat, sp in enumerate(r["specs"]):
            secs[sp] += r["agent_seconds"][seat]
            mv[sp] += r["agent_moves"][seat]
            if sp == a:
                s += 1.0 if ret[seat] > 0 else (0.5 if ret[seat] == 0 else 0.0)
                n += 1
    p, lo, hi = wilson(s, n) if n else (float("nan"),) * 3
    toks = sorted(t for r in rows for t in r.get("tok_qwen_est", []))
    dec = sorted(r["num_moves"] for r in rows)
    med = lambda v: v[len(v) // 2] if v else None
    return {"game": rows[0]["game"] if rows else None, "A": a, "B": b, "n": int(n), "score_A": round(p, 3),
            "ci": [round(lo, 3), round(hi, 3)], "first_player_score": round(first / max(1, len(rows)), 3),
            "draws": sum(1 for r in rows if r["returns"][0] == 0),
            "median_decisions": med(dec), "median_tok_qwen_est": med(toks),
            "sec_per_move": {k: round(secs[k] / max(1, mv[k]), 3) for k in secs},
            "mean_game_minutes": round(sum(r["wall"] for r in rows) / max(1, len(rows)) / 60, 1)}


def _plan_jobs(plan_path):
    """Plan file: JSON list, in priority order, of {"game", "a", "b", "n", "seed"(opt)}. Re-read whenever
    a worker frees up, so jobs can be added while the driver runs. Mirrored games of one pair are
    scheduled in order, interleaved across pairs of the same priority block ("block" field)."""
    plan = json.loads(Path(plan_path).read_text())
    out = []
    for e in plan:
        seed = e.get("seed", 0)
        for i in range(e["n"]):
            specs = (e["a"], e["b"]) if i % 2 == 0 else (e["b"], e["a"])
            out.append((e.get("block", 0), i, e["game"], e["a"], e["b"],
                        (e["game"], specs, seed + i // 2, seed * 1000 + i)))
    out.sort(key=lambda x: (x[0], x[1]))
    return out


def drive(plan_path, processes):
    """Keep `processes` games running from the plan; results go to the per-pair raw files."""
    OUT.mkdir(parents=True, exist_ok=True)
    ctx = mp.get_context("fork")
    pool = ctx.Pool(processes, maxtasksperchild=1)
    running = {}
    failed = set()

    def done_jobs(game, a, b):
        p = _fname(game, a, b)
        return {json.loads(l)["job"] for l in p.read_text().splitlines()} if p.exists() else set()

    while True:
        for key, res in list(running.items()):
            if res.ready():
                game, a, b, i = key
                try:
                    r = res.get()
                except Exception as e:  # keep the other games going; do not retry this one
                    failed.add(key)
                    del running[key]
                    print(f"{time.strftime('%H:%M:%S')} FAILED {key}: {e!r}", flush=True)
                    continue
                r["job"] = i
                with open(_fname(game, a, b), "a") as f:
                    f.write(json.dumps(r) + "\n")
                del running[key]
                print(f"{time.strftime('%H:%M:%S')} done {game} {a} vs {b} job {i}: {r['returns']} "
                      f"{r['num_moves']} moves {r['wall']}s", flush=True)
        if len(running) < processes:
            cache = {}
            for _, i, game, a, b, job in _plan_jobs(plan_path):
                if len(running) >= processes:
                    break
                k = (game, a, b)
                if k not in cache:
                    cache[k] = done_jobs(*k)
                if i in cache[k] or (game, a, b, i) in running or (game, a, b, i) in failed:
                    continue
                running[(game, a, b, i)] = pool.apply_async(_worker, (job,))
        if not running:
            break
        time.sleep(5)
    pool.close()
    pool.join()


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--game")
    ap.add_argument("--pair", help='"A,B" (score reported for A)')
    ap.add_argument("--n", type=int, default=12)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--processes", type=int, default=2)
    ap.add_argument("--plan", help="run a plan file (see drive) instead of one pair")
    x = ap.parse_args(argv)
    if x.plan:
        return drive(x.plan, x.processes)
    a, b = x.pair.split(",")
    t = time.time()
    res = run_pair(x.game, a, b, x.n, x.seed, x.processes)
    res["wall_s"] = round(time.time() - t, 1)
    print(json.dumps(res), flush=True)
    with open(OUT.parent / "summary.jsonl", "a") as f:
        f.write(json.dumps(res) + "\n")


if __name__ == "__main__":
    main()
