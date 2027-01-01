"""Stage 8: subject (LLM condition or baseline) vs ladder opponents.

For every subject move we log the chosen move (+ LLM reason, parse status,
tokens, cost), the legal moves, the mover's view, and the full action history
(chance outcomes included) so the exact position can be rebuilt later.

Move analysis is a separate stage, so it can be re-run with better settings
without replaying (and paying for) the games:
  * `scbench novelty --exp DIR`  -> DIR/novelty.jsonl  (scbench/novelty.py)
  * `scbench judge --exp DIR`    -> DIR/book_labels.jsonl (book adherence)

Config (YAML):
  name: exp1
  games: [all_passed] | [game, ...]
  opponents: [ismcts:50, ismcts:200]
  n_games: 20                      # per (condition, opponent, game); seats alternate
  conditions:
    - {label: random, agent: random}
    - {label: llm_nobook, agent: llm, llm: {...}, book: false, cot: false}
    - {label: llm_book,   agent: llm, llm: {...}, book: true}
    - {label: llm_strict, agent: llm, llm: {...}, book: true, strict_book: true}

Match mode (learning rate, v0.2): `match_length: K` plays matches of K consecutive games against the
same opponent, seats alternating; `n_games` then counts matches. An LLM condition with
`carry_games: true` sees the records of the earlier games of the match; the same condition without it
is the control. Deals depend only on (match, game index), so conditions stay paired game by game.
Opponent "rotate:A|B|..." (learning track, 31 Dec 2026): game k of a match is played against
opponents[k % n], so what carries over is mostly about the game, not about one opponent. Game records
keep the rotation spec as `opponent` (pairing key) and the actual one as `game_opponent`.
Every game record sums the subject's model tokens (prompt, output, memory-method overhead, own-notes calls
between games), so scbench/learning.py can report tokens needed to reach a level.
Analysis: scbench/learning.py.
Prefix caching (condition flag `prefix_cache`, hf provider): resolved here before any game; a condition that
is not eligible or has no passing equivalence check runs uncached, and config.json records the status of
every condition that asked for it (scbench/llm/prefix_cache.py).
"""

from __future__ import annotations

import json
import multiprocessing as mp
import os
import random
import time
from pathlib import Path

from scbench.play import load_game, play_game


def _job(job):
    """One match (a single game unless match_length > 1). Returns a list of (game record, moves)."""
    (game_name, cond, opp_spec, seeds, first_seat) = job
    from scbench.harness.llm_player import LLMAgent
    if "fmcts:" in cond["agent"] + opp_spec:
        from membench.agents import make_agent      # forgetful search players
    else:
        from scbench.agents import make_agent
    game = load_game(game_name)
    if cond["agent"] == "llm":
        subject = LLMAgent(game, cond, seed=seeds[0], label=cond["label"])
    else:
        subject = make_agent(cond["agent"], game, seed=seeds[0])
        subject.name = cond["label"]
    out = []
    for k, seed in enumerate(seeds):
        spec_k = opponent_for(opp_spec, k)
        opp = make_agent(spec_k, game, seed=seed + 7919)
        extra = {"match": seeds[0], "game_index": k} if len(seeds) > 1 else {}
        if spec_k != opp_spec:
            extra["game_opponent"] = spec_k
        out.append(_play_one(game, game_name, cond, subject, opp, opp_spec, seed, (first_seat + k) % 2, extra))
    return out


def opponent_for(opp_spec: str, k: int) -> str:
    """Opponent of game k of a match: the spec itself, or the k-th of a 'rotate:A|B|...' spec."""
    if opp_spec.startswith("rotate:"):
        specs = opp_spec[len("rotate:"):].split("|")
        return specs[k % len(specs)]
    return opp_spec


def _play_one(game, game_name, cond, subject, opp, opp_spec, seed, subject_seat, extra):
    agents = [None, None]
    agents[subject_seat] = subject
    agents[1 - subject_seat] = opp
    moves = []

    def on_move(before, p, action, agent, rec):
        if p != subject_seat:
            return
        m = {"game": game_name, "condition": cond["label"], "opponent": opp_spec, "seed": seed,
             "seat": subject_seat, "ply": before.move_number(), "action": int(action), **extra,
             "action_str": before.action_to_string(p, action),
             "legal": {str(a): before.action_to_string(p, a) for a in before.legal_actions()},
             "status": before.status_text(p),
             "history": before.observation_log(p)}
        m.update({k: v for k, v in agent.info().items() if k not in ("visits", "values")})
        m["history_actions"] = [int(x) for x in before.history_actions()]
        moves.append(m)

    def on_end(state):
        if hasattr(subject, "end_game"):
            subject.end_game(state, subject_seat)

    t0 = time.time()
    r = play_game(game, agents, seed, on_move=on_move, on_end=on_end)
    g = {"game": game_name, "condition": cond["label"], "opponent": opp_spec, "seed": seed, **extra,
         "subject_seat": subject_seat, "subject_return": r["returns"][subject_seat],
         "num_moves": r["num_moves"], "seconds": round(time.time() - t0, 2),
         "cost_usd": round(sum(m.get("cost_usd", 0.0) for m in moves), 6),
         "fallbacks": sum(1 for m in moves if m.get("parse_ok") is False)}
    if moves and "in_tokens" in moves[0]:
        bg = getattr(subject, "between_game_tokens", (0, 0))
        g.update({"subject_in_tokens": sum(m.get("in_tokens", 0) for m in moves),
                  "subject_out_tokens": sum(m.get("out_tokens", 0) for m in moves),
                  "memory_in_tokens": sum(m.get("memory_in_tokens", 0) for m in moves),
                  "memory_out_tokens": sum(m.get("memory_out_tokens", 0) for m in moves),
                  "between_game_in_tokens": bg[0], "between_game_out_tokens": bg[1],
                  "max_context_tokens": max(m.get("context_tokens_after_memory", 0) for m in moves)})
    return g, moves


def deal_seed(cfg: dict, gi: int, oi: int, i: int) -> int:
    """First deal seed of match i against opponent oi in game gi (identical across conditions)."""
    return int(cfg.get("seed", 0)) + 100000 * gi + 1000 * oi + i * int(cfg.get("match_length", 1))


def eval_seeds(cfg: dict, games: list) -> dict:
    """{game: set of every deal seed the experiment plays}."""
    K = int(cfg.get("match_length", 1))
    return {g: {deal_seed(cfg, gi, oi, i) + k for oi in range(len(cfg["opponents"]))
                for i in range(int(cfg.get("n_games", 10))) for k in range(K)}
            for gi, g in enumerate(games)}


def check_libraries(cfg: dict, games: list) -> None:
    """Context setup D: no library game may use an evaluation deal (raises ValueError)."""
    from scbench.library import check_no_leak
    seeds = eval_seeds(cfg, games)
    for cond in cfg["conditions"]:
        if cond.get("agent") == "llm" and cond.get("library"):
            for g in games:
                check_no_leak(g, cond["library"], seeds[g])


def run_experiment(cfg: dict, games: list, out_root: str = "results/experiments", processes=None) -> Path:
    name = cfg.get("name", "exp")
    check_libraries(cfg, games)
    out = Path(out_root) / name
    out.mkdir(parents=True, exist_ok=True)
    # prefix caching (scbench/llm/prefix_cache.py): refused conditions run uncached; the status is recorded
    from scbench.llm.prefix_cache import resolve_conditions
    conds, pc_status = resolve_conditions(cfg["conditions"])
    for label, st in pc_status.items():
        print(f"  [{name}] prefix cache {label}: {'ON' if st['enabled'] else 'off'} ({st['reason']})", flush=True)
    cfg = {**cfg, "conditions": conds}
    (out / "config.json").write_text(json.dumps({**cfg, "games_resolved": games, "prefix_cache": pc_status},
                                                indent=2, default=str))
    jobs = []
    K = int(cfg.get("match_length", 1))
    if int(cfg.get("n_games", 10)) * K > 1000:
        raise ValueError("n_games * match_length must be <= 1000 (deal seeds would overlap between opponents)")
    for gi, game_name in enumerate(games):
        for ci, cond in enumerate(cfg["conditions"]):
            for oi, opp in enumerate(cfg["opponents"]):
                for i in range(int(cfg.get("n_games", 10))):
                    # identical deal seeds across conditions => paired comparison
                    seed = deal_seed(cfg, gi, oi, i)
                    jobs.append((game_name, cond, opp, list(range(seed, seed + K)), i % 2))
    processes = processes or int(cfg.get("processes", max(1, (os.cpu_count() or 2) - 1)))
    done = 0
    with open(out / "games.jsonl", "w") as fg, open(out / "moves.jsonl", "w") as fm, \
            mp.get_context("fork").Pool(processes) as pool:
        for played in pool.imap_unordered(_job, jobs):
            for g, moves in played:
                fg.write(json.dumps(g) + "\n")
                for m in moves:
                    fm.write(json.dumps(m) + "\n")
            fg.flush(); fm.flush()
            done += 1
            if done % 10 == 0 or done == len(jobs):
                print(f"  [{name}] {done}/{len(jobs)} {'matches' if K > 1 else 'games'}", flush=True)
    return out
