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


_FAILED_IN_WORKER: dict = {}    # condition label -> first failure, in this worker process


def _job(job):
    """One match, with failures contained: returns the list of (game record, moves), or a failure record
    {"failed": True, ...} if the match raised (the condition's later matches in this worker are then skipped
    with {"skipped": True, ...}, so a session moves on to the next condition instead of dying)."""
    label = job[1]["label"]
    if label in _FAILED_IN_WORKER:
        return {"skipped": True, "condition": label, "keys": _job_keys(job)}
    failure = None
    try:
        return _run_job(job)
    except Exception as e:                  # not KeyboardInterrupt / SystemExit
        import traceback
        from scbench.llm.gpu_memory import is_oom
        failure = {"failed": True, "condition": label, "keys": _job_keys(job), "error": f"{type(e).__name__}: {e}",
                   "oom": is_oom(e), "traceback": traceback.format_exc()[-4000:], "time": time.time()}
    # outside the except block, so the traceback no longer holds GPU tensors: free them for the next condition
    _FAILED_IN_WORKER[label] = failure
    try:
        from scbench.llm import gpu_memory, prefix_cache
        prefix_cache.clear()
        gpu_memory.free()
    except Exception:
        pass
    return failure


def _run_job(job):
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


# Fields that do not change what a condition plays (paths, devices, budgets): ignored when a resumed run checks
# that a condition with the same label is still the same condition.
_NEUTRAL_KEYS = {"cache_dir", "ledger", "budget_usd", "device", "prefix_cache"}   # caching is only enabled where verified identical


def _canon(x):
    if isinstance(x, dict):
        return {k: _canon(v) for k, v in sorted(x.items()) if k not in _NEUTRAL_KEYS}
    if isinstance(x, list):
        return [_canon(v) for v in x]
    return x


def read_jsonl(path) -> list:
    """Records of a JSONL file. Blank lines and a truncated line (a run killed while writing) are skipped."""
    path = Path(path)
    out = []
    if not path.exists():
        return out
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return out


def game_key(r: dict) -> tuple:
    """(game, condition, opponent, seed): identifies one played game in games.jsonl and its moves."""
    return (r["game"], r["condition"], r["opponent"], int(r["seed"]))


def build_jobs(cfg: dict, games: list) -> list:
    """Every match of the experiment, condition by condition (a run stopped at a deadline leaves whole
    conditions done, and the model is switched only between conditions). Deal seeds do not depend on the
    order, so conditions stay paired."""
    K = int(cfg.get("match_length", 1))
    if int(cfg.get("n_games", 10)) * K > 1000:
        raise ValueError("n_games * match_length must be <= 1000 (deal seeds would overlap between opponents)")
    jobs = []
    for cond in cfg["conditions"]:
        for gi, game_name in enumerate(games):
            for oi, opp in enumerate(cfg["opponents"]):
                for i in range(int(cfg.get("n_games", 10))):
                    # identical deal seeds across conditions => paired comparison
                    seed = deal_seed(cfg, gi, oi, i)
                    jobs.append((game_name, cond, opp, list(range(seed, seed + K)), i % 2))
    return jobs


def _job_keys(job):
    game_name, cond, opp, seeds, _ = job
    return [(game_name, cond["label"], opp, s) for s in seeds]


def _check_compatible(old: dict, cfg: dict, games: list):
    """A resumed run must play the same deals: same seed, opponents, match length and game positions
    (the deal seed depends on the game's index), and a condition label must still mean the same thing."""
    for k in ("seed", "match_length", "opponents"):
        if old.get(k, {"seed": 0, "match_length": 1}.get(k)) != cfg.get(k, {"seed": 0, "match_length": 1}.get(k)):
            raise ValueError(f"resume: '{k}' differs from the existing experiment ({old.get(k)!r} vs {cfg.get(k)!r}); "
                             "use a new experiment name")
    og = old.get("games_resolved") or []
    for i, g in enumerate(games):
        if g in og and og.index(g) != i:
            raise ValueError(f"resume: game {g} is at position {og.index(g)} in the existing experiment and {i} now "
                             f"(deal seeds depend on it); keep the order {og}")
    oc = {c["label"]: c for c in old.get("conditions", [])}
    for c in cfg["conditions"]:
        if c["label"] in oc and _canon(oc[c["label"]]) != _canon(c):
            raise ValueError(f"resume: condition '{c['label']}' is defined differently in the existing experiment; "
                             "rename it or use a new experiment name")


def _merged_config(old: dict, cfg: dict, games: list) -> dict:
    """config.json after a resumed run: conditions of earlier stages are kept (the judge reads each
    condition's book variant there), the current stage's definitions are added."""
    if not old:
        return {**cfg, "games_resolved": games}
    labels = [c["label"] for c in cfg["conditions"]]
    conds = [c for c in old.get("conditions", []) if c["label"] not in labels] + list(cfg["conditions"])
    og = list(old.get("games_resolved") or [])
    merged_games = og + [g for g in games if g not in og] if all(
        g not in og or og.index(g) == i for i, g in enumerate(games)) else games
    return {**old, **cfg, "conditions": conds, "games_resolved": merged_games,
            "n_games": max(int(old.get("n_games", 10)), int(cfg.get("n_games", 10)))}


def _resume_state(out: Path, jobs: list):
    """Completed game keys and the jobs still to play. Games of an unfinished match and moves without a
    game record (a run killed mid-game) are dropped from the files, so the job is replayed cleanly."""
    games = read_jsonl(out / "games.jsonl")
    have = {}
    for g in games:
        have.setdefault(game_key(g), g)
    complete = set()
    todo = []
    for job in jobs:
        ks = _job_keys(job)
        if all(k in have for k in ks):
            complete.update(ks)
        else:
            todo.append(job)
    # keep records of complete jobs, and of games outside this stage's job list (earlier stages)
    stage_keys = {k for job in jobs for k in _job_keys(job)}
    keep = {k for k in have if k in complete or k not in stage_keys}
    moves = read_jsonl(out / "moves.jsonl")
    kept_games = [have[k] for k in have if k in keep]
    kept_moves = [m for m in moves if game_key(m) in keep]
    if len(kept_games) != len(games) or len(kept_moves) != len(moves) or _has_bad_lines(out):
        for name, recs in (("games.jsonl", kept_games), ("moves.jsonl", kept_moves)):
            tmp = out / (name + ".tmp")
            with open(tmp, "w", encoding="utf-8") as f:
                for r in recs:
                    f.write(json.dumps(r) + "\n")
            os.replace(tmp, out / name)
    return complete, todo, len(games) - len(kept_games), len(moves) - len(kept_moves)


def _has_bad_lines(out: Path) -> bool:
    for name in ("games.jsonl", "moves.jsonl"):
        p = out / name
        if p.exists() and p.stat().st_size:
            with open(p, "rb") as f:
                f.seek(-1, 2)
                if f.read(1) != b"\n":
                    return True
    return False


def run_experiment(cfg: dict, games: list, out_root: str = "results/experiments", processes=None,
                   resume: bool = False, stop_at: float = None) -> Path:
    """Play every job of the experiment; results are appended to <out>/games.jsonl and moves.jsonl as each
    game ends (moves first, then the game record, so a game record means its moves are complete).

    resume: keep the existing results and play only the jobs not yet complete (matched on game, condition,
    opponent and deal seed); the stored config must be compatible (same deals; same definition for a label
    that is in both). Without resume the files are overwritten, as before.
    stop_at: Unix time; no new job is started after it, and the job in progress is abandoned (it is
    replayed on the next resumed run). <out>/progress.json says how far the run got."""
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
    jobs = build_jobs(cfg, games)
    K = int(cfg.get("match_length", 1))
    old = {}
    if resume and (out / "config.json").exists():
        old = json.loads((out / "config.json").read_text(encoding="utf-8"))
        _check_compatible(old, cfg, games)
    if resume:
        complete, todo, dropped_g, dropped_m = _resume_state(out, jobs)
        print(f"  [{name}] resume: {len(jobs) - len(todo)}/{len(jobs)} {'matches' if K > 1 else 'games'} already done"
              + (f"; dropped {dropped_g} games / {dropped_m} moves of unfinished jobs" if dropped_g or dropped_m else ""),
              flush=True)
        mode = "a"
    else:
        todo, mode = jobs, "w"
    (out / "config.json").write_text(json.dumps({**_merged_config(old, cfg, games), "prefix_cache": pc_status},
                                                indent=2, default=str))
    processes = processes or int(cfg.get("processes", max(1, (os.cpu_count() or 2) - 1)))
    done, stopped = len(jobs) - len(todo), False
    failed = {}                 # condition label -> {error, oom, first failed game, skipped jobs}

    def progress(finished):
        (out / "progress.json").write_text(json.dumps({
            "jobs_total": len(jobs), "jobs_done": done, "finished": finished, "stopped_at_deadline": stopped,
            "remaining_by_condition": _remaining(jobs, out), "failed_conditions": failed,
            "time": time.time()}, indent=2))

    def record_failure(r):
        lab = r["condition"]
        if r.get("skipped"):
            if lab in failed:
                failed[lab]["skipped_jobs"] += 1
            return
        if lab in failed:               # another worker (processes > 1) failed on the same condition
            failed[lab]["failed_jobs"] += 1
        else:
            failed[lab] = {"error": r["error"], "oom": r["oom"], "game": list(r["keys"][0]), "failed_jobs": 1,
                           "skipped_jobs": 0, "time": r["time"]}
        with open(out / "failures.jsonl", "a", encoding="utf-8") as ff:
            ff.write(json.dumps({k: v for k, v in r.items() if k != "failed"}, default=str) + "\n")
        print(f"  [{name}] CONDITION FAILED: {lab} at {r['keys'][0]}: {r['error']}\n"
              f"  [{name}] its remaining games are skipped in this run (resume retries them); continuing with "
              f"the next condition. Traceback tail:\n" + "\n".join(r["traceback"].splitlines()[-8:]), flush=True)

    if stop_at is not None and time.time() >= stop_at:
        stopped = True
        progress(False)
        print(f"  [{name}] deadline already passed; nothing started", flush=True)
        return out
    with open(out / "games.jsonl", mode) as fg, open(out / "moves.jsonl", mode) as fm:
        if todo:
            with mp.get_context("fork").Pool(processes) as pool:
                it = pool.imap_unordered(_job, todo)
                n = 0
                while n < len(todo):
                    try:
                        played = it.next(timeout=20)
                    except mp.TimeoutError:
                        if stop_at is not None and time.time() >= stop_at:
                            stopped = True
                            break
                        continue
                    n += 1
                    if isinstance(played, dict):        # failed or skipped match: nothing is written
                        record_failure(played)
                        progress(False)
                        continue
                    for g, moves in played:
                        for m in moves:
                            fm.write(json.dumps(m) + "\n")
                        fm.flush()
                        fg.write(json.dumps(g) + "\n")
                        fg.flush()
                    done += 1
                    if done % 10 == 0 or n == len(todo):
                        print(f"  [{name}] {done}/{len(jobs)} {'matches' if K > 1 else 'games'}", flush=True)
                    if stop_at is not None and time.time() >= stop_at and n < len(todo):
                        stopped = True
                        break
                # leaving the with-block terminates the pool: a job in progress is abandoned
    if stopped:
        print(f"  [{name}] stopped at the deadline: {done}/{len(jobs)} done; resume to continue", flush=True)
    if failed:
        print(f"  [{name}] FAILED conditions (see failures.jsonl; resume retries them): "
              + ", ".join(f"{k} ({v['error'][:120]})" for k, v in failed.items()), flush=True)
    progress(done == len(jobs))
    return out


def failed_conditions(out) -> dict:
    """Conditions that failed in the last run of the experiment in `out` (from progress.json)."""
    p = Path(out) / "progress.json"
    try:
        return json.loads(p.read_text(encoding="utf-8")).get("failed_conditions") or {}
    except (OSError, ValueError):
        return {}


def _remaining(jobs, out):
    have = {game_key(g) for g in read_jsonl(out / "games.jsonl")}
    rem = {}
    for job in jobs:
        lab = job[1]["label"]
        rem.setdefault(lab, 0)
        if not all(k in have for k in _job_keys(job)):
            rem[lab] += 1
    return rem
