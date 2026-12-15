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
    (game_name, cond, opp_spec, seed, subject_seat) = job
    from scbench.agents import make_agent
    from scbench.harness.llm_player import LLMAgent
    game = load_game(game_name)
    if cond["agent"] == "llm":
        subject = LLMAgent(game, cond, seed=seed, label=cond["label"])
    else:
        subject = make_agent(cond["agent"], game, seed=seed)
        subject.name = cond["label"]
    opp = make_agent(opp_spec, game, seed=seed + 7919)
    agents = [None, None]
    agents[subject_seat] = subject
    agents[1 - subject_seat] = opp
    moves = []

    def on_move(before, p, action, agent, rec):
        if p != subject_seat:
            return
        m = {"game": game_name, "condition": cond["label"], "opponent": opp_spec, "seed": seed,
             "seat": subject_seat, "ply": before.move_number(), "action": int(action),
             "action_str": before.action_to_string(p, action),
             "legal": {str(a): before.action_to_string(p, a) for a in before.legal_actions()},
             "status": before.status_text(p),
             "history": before.observation_log(p)}
        m.update({k: v for k, v in agent.info().items() if k not in ("visits", "values")})
        m["history_actions"] = [int(x) for x in before.history_actions()]
        moves.append(m)

    t0 = time.time()
    r = play_game(game, agents, seed, on_move=on_move)
    g = {"game": game_name, "condition": cond["label"], "opponent": opp_spec, "seed": seed,
         "subject_seat": subject_seat, "subject_return": r["returns"][subject_seat],
         "num_moves": r["num_moves"], "seconds": round(time.time() - t0, 2),
         "cost_usd": round(sum(m.get("cost_usd", 0.0) for m in moves), 6),
         "fallbacks": sum(1 for m in moves if m.get("parse_ok") is False)}
    return g, moves


def run_experiment(cfg: dict, games: list, out_root: str = "results/experiments", processes=None) -> Path:
    name = cfg.get("name", "exp")
    out = Path(out_root) / name
    out.mkdir(parents=True, exist_ok=True)
    (out / "config.json").write_text(json.dumps({**cfg, "games_resolved": games}, indent=2, default=str))
    jobs = []
    base = int(cfg.get("seed", 0))
    for gi, game_name in enumerate(games):
        for ci, cond in enumerate(cfg["conditions"]):
            for oi, opp in enumerate(cfg["opponents"]):
                for i in range(int(cfg.get("n_games", 10))):
                    # identical deal seeds across conditions => paired comparison
                    seed = base + 100000 * gi + 1000 * oi + i
                    jobs.append((game_name, cond, opp, seed, i % 2))
    processes = processes or int(cfg.get("processes", max(1, (os.cpu_count() or 2) - 1)))
    done = 0
    with open(out / "games.jsonl", "w") as fg, open(out / "moves.jsonl", "w") as fm, \
            mp.get_context("fork").Pool(processes) as pool:
        for g, moves in pool.imap_unordered(_job, jobs):
            fg.write(json.dumps(g) + "\n")
            for m in moves:
                fm.write(json.dumps(m) + "\n")
            fg.flush(); fm.flush()
            done += 1
            if done % 10 == 0 or done == len(jobs):
                print(f"  [{name}] {done}/{len(jobs)} games", flush=True)
    return out
