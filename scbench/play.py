"""Match running (parallel, seeded), statistics and Elo."""

from __future__ import annotations

import math
import multiprocessing as mp
import os
import random
import time
from typing import Callable, Dict, List, Optional, Sequence, Tuple

import numpy as np
import pyspiel


def load_game(name: str):
    import scbench.games  # noqa: F401  (registers games)
    if name.split("(")[0] not in pyspiel.registered_names():
        try:
            import membench.games  # noqa: F401  (long memory games)
        except ImportError:
            pass
    return pyspiel.load_game(name)


def play_game(game, agents, seed: int, log_moves: bool = False, max_moves: int = 10_000,
              on_move: Optional[Callable] = None, on_end: Optional[Callable] = None) -> dict:
    """Play one game. agents[i] plays seat i. Returns a result record."""
    rng = random.Random(seed)
    state = game.new_initial_state()
    for a in agents:
        a.reset()
    moves = []
    t0 = time.time()
    n = 0
    while not state.is_terminal():
        if state.is_chance_node():
            outs, probs = zip(*state.chance_outcomes())
            action = rng.choices(outs, probs)[0]
            if log_moves:
                moves.append({"player": -1, "action": int(action)})
            state.apply_action(action)
            continue
        p = state.current_player()
        before = state.clone() if (on_move or log_moves) else None
        action = agents[p].step(state)
        if action not in state.legal_actions():
            raise RuntimeError(f"agent {agents[p].name} chose illegal action {action}")
        rec = None
        if log_moves:
            rec = {"player": p, "action": int(action),
                   "action_str": state.action_to_string(p, action), **agents[p].info()}
            moves.append(rec)
        if on_move:
            on_move(before, p, action, agents[p], rec)
        state.apply_action(action)
        n += 1
        if n > max_moves:
            raise RuntimeError("game exceeded max_moves")
    if on_end:
        on_end(state)
    return {
        "seed": seed,
        "agents": [a.name for a in agents],
        "returns": list(state.returns()),
        "num_moves": n,
        "seconds": round(time.time() - t0, 3),
        "moves": moves if log_moves else None,
    }


# ---------------- parallel matches -----------------

def _worker(job):
    game_name, spec0, spec1, seed, agent_kw = job
    from scbench.agents import make_agent
    game = load_game(game_name)
    a0 = make_agent(spec0, game, seed=seed * 2 + 1, **agent_kw.get(spec0, {}))
    a1 = make_agent(spec1, game, seed=seed * 2 + 2, **agent_kw.get(spec1, {}))
    r = play_game(game, [a0, a1], seed)
    r["game"] = game_name
    r["specs"] = [spec0, spec1]
    return r


def run_matches(game_name: str, spec_a: str, spec_b: str, n_games: int, base_seed: int = 0,
                processes: Optional[int] = None, agent_kw: Optional[dict] = None) -> List[dict]:
    """Play n_games between spec_a and spec_b, alternating seats."""
    agent_kw = agent_kw or {}
    jobs = []
    for i in range(n_games):
        seed = base_seed + i
        if i % 2 == 0:
            jobs.append((game_name, spec_a, spec_b, seed, agent_kw))
        else:
            jobs.append((game_name, spec_b, spec_a, seed, agent_kw))
    return run_jobs(jobs, processes)


def run_jobs(jobs, processes=None):
    processes = processes or max(1, (os.cpu_count() or 2) - 1)
    if processes == 1 or len(jobs) == 1:
        return [_worker(j) for j in jobs]
    ctx = mp.get_context("fork")
    with ctx.Pool(processes) as pool:
        return list(pool.imap(_worker, jobs, chunksize=1))


def score_for(results: List[dict], spec: str) -> Tuple[float, int]:
    """Total score (win=1, draw=.5) of `spec` across results, and n games."""
    s, n = 0.0, 0
    for r in results:
        for seat, sp in enumerate(r["specs"]):
            if sp == spec and r["specs"][1 - seat] != spec:
                ret = r["returns"][seat]
                s += 1.0 if ret > 0 else (0.5 if ret == 0 else 0.0)
                n += 1
    return s, n


def seat_score(results: List[dict]) -> Tuple[float, int]:
    """Score of the first player (seat 0)."""
    s = sum(1.0 if r["returns"][0] > 0 else (0.5 if r["returns"][0] == 0 else 0.0) for r in results)
    return s, len(results)


def wilson(k: float, n: int, z: float = 1.96) -> Tuple[float, float, float]:
    if n == 0:
        return (float("nan"),) * 3
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return p, max(0.0, c - h), min(1.0, c + h)


# ---------------- Elo (Bradley-Terry MLE) -----------------

def elo_from_pairwise(names: Sequence[str], wins: np.ndarray, anchor: Optional[str] = None,
                      iters: int = 2000, prior_games: float = 0.5) -> Dict[str, float]:
    """wins[i, j] = score of i against j (draws count .5).

    A tiny symmetric prior (prior_games of 50% results against every
    opponent) keeps ratings finite when one player wins every game.
    """
    n = len(names)
    W = wins.astype(float) + prior_games * (1 - np.eye(n)) * 0.5
    N = W + W.T
    r = np.zeros(n)
    for _ in range(iters):
        p = 1 / (1 + np.exp(-(r[:, None] - r[None, :])))
        grad = (W - N * p).sum(1)
        hess = (N * p * (1 - p)).sum(1) + 1e-9
        r = r + grad / hess * 0.5
        r -= r.mean()
    elo = r * 400 / math.log(10)
    if anchor is not None:
        elo -= elo[list(names).index(anchor)]
    return {nm: float(e) for nm, e in zip(names, elo)}
