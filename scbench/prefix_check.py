"""Equivalence check for prefix caching on real benchmark prompts (CLI: scripts/prefix_cache_check.py).

For each condition that asks for `prefix_cache`, real prompts are collected by playing whole games with the
condition's own prompt builder (LLMAgent.build_prompt: rules, book, library, carried records, history; the
subject's moves are chosen by the greedy agent so that no model is needed to collect them, and the agent's
end_game hook carries records between games exactly as in a match). A sample of those moves is then
answered twice by the condition's model, with and without the cached prefix, and compared token by token and
logit by logit (scbench/llm/prefix_cache.py: check_equivalence). One JSON record per condition is written
to results/prefix_cache_checks/; the experiment runner turns caching on for a condition only if a passing
record with the same condition label and model setting exists (and no failing one).
"""

from __future__ import annotations

import hashlib
import json
import platform
import time
from pathlib import Path
from typing import List, Optional

from scbench.llm import prefix_cache


def collect_calls(cond: dict, game_name: str, n_games: int = 1, opponent: str = "greedy", seed: int = 0,
                  per_game: Optional[int] = None) -> List[dict]:
    """Model calls (messages, system, prefix_chars) the condition would make, game after game of one match.
    per_game: keep that many evenly spaced moves of each game (all if None)."""
    from scbench.agents import Agent, make_agent
    from scbench.harness.llm_player import SYSTEM, LLMAgent
    from scbench.play import load_game, play_game
    game = load_game(game_name)
    agent = LLMAgent(game, cond, seed=seed, label=cond.get("label"))
    if not agent.prefix_cache:
        raise ValueError(f"condition {cond.get('label')!r} cannot use prefix caching: {agent.prefix_cache_reason}")
    out: List[dict] = []

    class Collector(Agent):
        def __init__(self, s):
            self.greedy = make_agent("greedy", game, seed=s)
            self.calls: List[dict] = []

        def reset(self):
            agent.reset()
            self.greedy.reset()

        def step(self, state):
            prompt = agent.build_prompt(state, state.current_player())
            self.calls.append({"messages": [{"role": "user", "content": prompt}], "system": SYSTEM,
                               "prefix_chars": agent._stable_chars})
            agent.move_index += 1
            return self.greedy.step(state)

    for k in range(n_games):
        s = seed + k
        col = Collector(s)
        seat = k % 2
        agents = [None, None]
        agents[seat] = col
        agents[1 - seat] = make_agent(opponent, game, seed=s + 7919)
        play_game(game, agents, s, on_end=lambda st, seat=seat: agent.end_game(st, seat))
        calls = col.calls
        if per_game and len(calls) > per_game:
            step = len(calls) / per_game
            calls = [calls[int(i * step)] for i in range(per_game)]
        for c in calls:
            c["game_index"] = k
        out += calls
    return out


def _gpu_info() -> dict:
    try:
        import torch
        if torch.cuda.is_available():
            return {"gpus": [torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())],
                    "max_memory_allocated_gb": [round(torch.cuda.max_memory_allocated(i) / 1e9, 2)
                                                for i in range(torch.cuda.device_count())]}
    except Exception:
        pass
    return {"gpus": []}


def _versions() -> dict:
    v = {"python": platform.python_version()}
    for m in ("torch", "transformers", "kvpress"):
        try:
            v[m] = __import__(m).__version__
        except Exception:
            v[m] = None
    return v


def check_condition(cfg_name: str, cond: dict, game_name: str, n_games: int = 1, per_game: int = 4,
                    max_new_tokens: Optional[int] = None, tolerance: Optional[float] = None,
                    out_dir: str = prefix_cache.CHECKS_DIR, opponent: str = "greedy",
                    verify_reference: bool = False, log=print) -> dict:
    """Collect calls, compare cached vs uncached, write and return the record."""
    from scbench.llm.client import client_from_dict
    st = prefix_cache.settings(cond)
    t0 = time.time()
    calls = collect_calls(cond, game_name, n_games=n_games, opponent=opponent, per_game=per_game)
    log(f"[{cond['label']}] {len(calls)} moves from {n_games} game(s) of {game_name}")
    client = client_from_dict(cond["llm"])
    tol = tolerance if tolerance is not None else st.get("tolerance")
    rep = prefix_cache.check_equivalence(client, calls, max_new_tokens=max_new_tokens, mode=st["mode"],
                                         tolerance=tol, verify_reference=verify_reference, log=log)
    rec = {"config": cfg_name, "condition": cond["label"], "signature": prefix_cache.signature(cond),
           "game": game_name, "n_games": n_games, "per_game": per_game, "date": time.strftime("%Y-%m-%d %H:%M"),
           "seconds": round(time.time() - t0, 1), "versions": _versions(), **_gpu_info(), **rep}
    sig = hashlib.sha256(json.dumps(rec["signature"], sort_keys=True).encode()).hexdigest()[:8]
    p = Path(out_dir) / f"{Path(cfg_name).stem}__{cond['label']}__{sig}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(rec, indent=1, default=str), encoding="utf-8")
    log(f"[{cond['label']}] {'PASSED' if rec['passed'] else 'FAILED'}: {rec['n_identical']}/{rec['n_moves']} moves "
        f"identical, max |dlogit| {rec['max_logit_diff']}, tolerance {rec['tolerance']}; prefix "
        f"{rec['prefix_bytes_per_token']} bytes/token (~{rec['prefix_gb_at_32k']} GB at 32k) -> {p}")
    return rec


def main(argv=None):
    import argparse
    import yaml
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--config", required=True)
    ap.add_argument("--condition", action="append", help="label (repeatable); default: every condition with "
                    "prefix_cache that is eligible")
    ap.add_argument("--game", help="default: the config's first game")
    ap.add_argument("--games", type=int, default=None, help="games of one match to play (default: 2 in match mode "
                    "so a carried record is included, else 1)")
    ap.add_argument("--moves", type=int, default=4, help="moves compared per game (evenly spaced)")
    ap.add_argument("--max-new-tokens", type=int, default=None, help="default: the condition's max_tokens")
    ap.add_argument("--tolerance", type=float, default=None, help="max |logit difference| (default by dtype: "
                    "float16 0.1, bfloat16 0.25, float32 1e-3)")
    ap.add_argument("--opponent", default="greedy")
    ap.add_argument("--out", default=prefix_cache.CHECKS_DIR)
    ap.add_argument("--verify-reference", action="store_true",
                    help="also run the unmodified kvpress pipeline (slower) and require the same text")
    ap.add_argument("--override", action="append", default=[], help="llm field override, e.g. device=cpu or "
                    "model=HuggingFaceTB/SmolLM2-135M-Instruct (the record then has that signature)")
    a = ap.parse_args(argv)
    cfg = yaml.safe_load(open(a.config, encoding="utf-8"))
    ex = cfg["experiment"]
    game = a.game or ex["games"][0]
    K = int(ex.get("match_length", 1))
    n_games = a.games or (2 if K > 1 else 1)
    conds = [c for c in ex["conditions"] if c.get("agent") == "llm" and prefix_cache.settings(c)]
    if a.condition:
        conds = [c for c in ex["conditions"] if c.get("label") in a.condition]
        missing = set(a.condition) - {c["label"] for c in conds}
        if missing:
            raise SystemExit(f"unknown condition(s): {sorted(missing)}")
    results = []
    for c in conds:
        c = dict(c)
        if a.override:
            c["llm"] = dict(c["llm"])
            for o in a.override:
                k, v = o.split("=", 1)
                c["llm"][k] = yaml.safe_load(v)
        ok, why = prefix_cache.eligibility(c)
        if not ok:
            print(f"[{c['label']}] skipped: {why}")
            continue
        results.append(check_condition(a.config, c, game, n_games=n_games, per_game=a.moves,
                                       max_new_tokens=a.max_new_tokens, tolerance=a.tolerance, out_dir=a.out,
                                       opponent=a.opponent, verify_reference=a.verify_reference))
        prefix_cache.clear()
    bad = [r["condition"] for r in results if not r["passed"]]
    print(f"{len(results) - len(bad)}/{len(results)} condition(s) passed" + (f"; FAILED: {bad}" if bad else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
