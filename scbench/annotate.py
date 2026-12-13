"""Stage 5: annotated self-play of the strongest agent.

Per move we log: player, the information-state (as the readable observation
log + status), the action, the root value estimate, visit counts and value
estimates of every alternative, and flag value swings above a threshold
(change of the mover's value estimate vs. the same player's previous estimate,
and change vs. the opponent's last estimate seen from this player's side).

Output: results/annotated/<game>.jsonl (one game per line) and a compact
text digest (results/annotated/<game>_digest.md) used as input for the book
writer.
"""

from __future__ import annotations

import json
import multiprocessing as mp
import os
from collections import Counter, defaultdict
from pathlib import Path

from scbench.play import load_game


def _annotate_one(job):
    game_name, spec, seed, swing = job
    from scbench.agents import make_agent
    import random as _r
    game = load_game(game_name)
    agents = [make_agent(spec, game, seed=seed * 2 + 1), make_agent(spec, game, seed=seed * 2 + 2)]
    rng = _r.Random(seed)
    state = game.new_initial_state()
    moves = []
    last_v = {0: None, 1: None}
    while not state.is_terminal():
        if state.is_chance_node():
            o, p = zip(*state.chance_outcomes())
            state.apply_action(rng.choices(o, p)[0])
            continue
        pl = state.current_player()
        ag = agents[pl]
        a = ag.step(state)
        r = ag._last
        v = r["root_value"]
        legal = state.legal_actions()
        rec = {
            "ply": len(moves), "player": pl,
            "status": state.status_text(pl),
            "infostate_tail": state.observation_log(pl)[-6:],
            "action": int(a), "action_str": state.action_to_string(pl, a),
            "root_value": None if v != v else round(v, 3),
            "alternatives": sorted(
                [{"action": int(x), "action_str": state.action_to_string(pl, x),
                  "visits": r["visits"][x],
                  "value": None if r["values"][x] != r["values"][x] else round(r["values"][x], 3)}
                 for x in legal], key=lambda d: -d["visits"]),
        }
        prev_self = last_v[pl]
        prev_opp = last_v[1 - pl]
        sw = []
        if v == v and prev_self is not None:
            if abs(v - prev_self) >= swing:
                sw.append({"type": "self", "delta": round(v - prev_self, 3)})
        if v == v and prev_opp is not None:
            d = v - (-prev_opp)
            if abs(d) >= swing:
                sw.append({"type": "vs_opponent_view", "delta": round(d, 3)})
        rec["swings"] = sw
        if v == v:
            last_v[pl] = v
        moves.append(rec)
        state.apply_action(a)
    return {"game": game_name, "seed": seed, "agent": spec, "returns": state.returns(),
            "final": state.debug_string(), "moves": moves}


def run_annotate(game_name: str, spec: str = "ismcts:1000:h", n_games: int = 20, swing: float = 0.3,
                 out_dir: str = "results/annotated", processes=None, seed: int = 9000) -> list:
    jobs = [(game_name, spec, seed + i, swing) for i in range(n_games)]
    processes = processes or max(1, (os.cpu_count() or 2) - 1)
    with mp.get_context("fork").Pool(processes) as pool:
        games = list(pool.imap(_annotate_one, jobs))
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    with open(Path(out_dir, f"{game_name}.jsonl"), "w") as f:
        for g in games:
            f.write(json.dumps(g) + "\n")
    Path(out_dir, f"{game_name}_digest.md").write_text(make_digest(game_name, games))
    return games


def make_digest(game_name: str, games: list, max_swings: int = 25, max_examples: int = 3) -> str:
    """Compact, LLM-readable summary of annotated games (input to the book writer)."""
    n = len(games)
    p0 = sum(1 for g in games if g["returns"][0] > 0)
    draws = sum(1 for g in games if g["returns"][0] == 0)
    by_phase = defaultdict(Counter)
    lengths = [len(g["moves"]) for g in games]
    L = max(lengths) if lengths else 1
    for g in games:
        for m in g["moves"]:
            phase = "opening" if m["ply"] < L / 3 else ("middlegame" if m["ply"] < 2 * L / 3 else "endgame")
            # strip ids/positions to get an action "type"
            by_phase[phase][m["action_str"]] += 1
    lines = [f"# Annotated self-play digest: {game_name}",
             f"{n} games of the strongest agent against itself. Seat-0 wins {p0}, draws {draws}, "
             f"seat-1 wins {n - p0 - draws}. Mean decisions per game: {sum(lengths) / max(1, n):.1f}.", ""]
    lines.append("## Most frequent moves by phase (move description: count)")
    for ph in ["opening", "middlegame", "endgame"]:
        common = ", ".join(f"{a}: {c}" for a, c in by_phase[ph].most_common(12))
        lines.append(f"- {ph}: {common}")
    lines.append("")
    lines.append("## Critical moments (largest value swings), with the mover's view")
    sw = []
    for g in games:
        for m in g["moves"]:
            for s in m["swings"]:
                sw.append((abs(s["delta"]), g["seed"], m, s))
    sw.sort(key=lambda t: -t[0])
    for _, seed, m, s in sw[:max_swings]:
        alts = "; ".join(f"{a['action_str']} (v={a['value']}, n={a['visits']})" for a in m["alternatives"][:4])
        lines.append(f"### game {seed}, ply {m['ply']}, player {m['player']}: swing {s['delta']:+.2f} ({s['type']})")
        lines.append("Situation:\n" + m["status"].strip())
        lines.append(f"Chosen: {m['action_str']} (root value {m['root_value']}). Top alternatives: {alts}")
        lines.append("")
    lines.append("## Example complete games (move list with values)")
    for g in games[:max_examples]:
        lines.append(f"### game {g['seed']} result {g['returns']}")
        for m in g["moves"]:
            lines.append(f"{m['ply']:>2} P{m['player']}: {m['action_str']}  (v={m['root_value']})")
        lines.append("Final position:\n" + g["final"])
        lines.append("")
    return "\n".join(lines)
