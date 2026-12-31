"""Measurements for the batch-4 memory games (branch v02-memgames-a): history length in exact Qwen2.5
tokens, decisions and search cost per move, from one self-play game (single process).

    ./run.sh python -m membench.memgames_measure --game seedline_1 --spec greedy --seed 0
    ./run.sh python -m membench.memgames_measure --game seedline_1 --spec lfmcts:20:all:w8:t0.08:rel \
        --max-decisions 150

Prints one JSON line: decisions, history tokens of both players at the stop (chars / 4, the game's
in-game Qwen estimate and the exact Qwen2.5 count), the complete fact summary (memory-aids text) in
Qwen tokens, the measured Qwen / (chars / 4) ratio, seconds per decision, and (with --max-decisions)
the cost of the last 50 decisions (search cost grows with the history in a naive implementation).
"""

from __future__ import annotations

import argparse
import glob
import json
import random
import time
from pathlib import Path

_TK = None


def qwen_tokens(text: str) -> int:
    """Exact Qwen2.5 token count (tokenizer cached under ~/.cache/huggingface; WSL venv)."""
    global _TK
    if _TK is None:
        from tokenizers import Tokenizer
        _TK = Tokenizer.from_file(glob.glob(str(Path.home() / ".cache/huggingface/hub/models--Qwen--Qwen2.5-0.5B-Instruct"
                                                              "/snapshots/*/tokenizer.json"))[0])
    return len(_TK.encode(text).ids)


def history_text(state, p: int) -> str:
    return "\n".join(state.observation_log(p))


def selfplay(game_name, spec, seed=0, max_decisions=None, spec_b=None):
    from membench.agents import make_agent
    from membench.longmem import enable_fast_rollouts
    from scbench.play import load_game
    enable_fast_rollouts()
    g = load_game(game_name)
    agents = [make_agent(spec, g, seed=2 * seed + 1), make_agent(spec_b or spec, g, seed=2 * seed + 2)]
    rng = random.Random(seed)
    s = g.new_initial_state()
    n, times = 0, []
    while not s.is_terminal():
        if s.is_chance_node():
            o, pr = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, pr)[0])
            continue
        if max_decisions and n >= max_decisions:
            break
        t = time.time()
        a = agents[s.current_player()].step(s)
        times.append(time.time() - t)
        s.apply_action(a)
        n += 1
    out = {"game": game_name, "spec": spec, "spec_b": spec_b, "seed": seed, "decisions": n,
           "terminal": s.is_terminal(), "returns": list(s.returns()) if s.is_terminal() else None,
           "sec_per_decision": round(sum(times) / max(1, n), 4),
           "sec_per_decision_last50": round(sum(times[-50:]) / max(1, len(times[-50:])), 4)}
    ratio = getattr(s, "TOK_RATIO", 1.0)
    out["tok_chars4"] = [round(s.history_tokens(q)) for q in (0, 1)]
    out["tok_qwen_est"] = [round(s.history_tokens(q) * ratio) for q in (0, 1)]
    q = [qwen_tokens(history_text(s, p)) for p in (0, 1)]
    out["tok_qwen"] = q
    c4 = [len(history_text(s, p)) / 4 for p in (0, 1)]
    out["qwen_per_chars4"] = round(sum(q) / max(1, sum(c4)), 3)
    if hasattr(s, "aids_text"):
        out["aids_qwen"] = [qwen_tokens(s.aids_text(p)) for p in (0, 1)]
    if hasattr(s, "summary_size"):
        out["summary_est"] = [round(s.summary_size(p)) for p in (0, 1)]
    out["actions"] = len(s.history_actions())
    return out, s


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--game", required=True)
    ap.add_argument("--spec", default="greedy")
    ap.add_argument("--spec-b")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--max-decisions", type=int)
    x = ap.parse_args(argv)
    out, _ = selfplay(x.game, x.spec, x.seed, x.max_decisions, x.spec_b)
    print(json.dumps(out), flush=True)


if __name__ == "__main__":
    main()
