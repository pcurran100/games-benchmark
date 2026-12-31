"""Novelty v2: is a move both sound and unconventional? (replaces the v1 surprise metric)

Plain-language summary
----------------------
For one position and the move a player chose, we ask two questions:

1. **Was the move sound?**  We estimate how good every legal move is by *rollouts*.
   One rollout = guess the hidden information (sample one world consistent with
   what the mover knows), play the move, then play the game to the end with a
   fast, fixed playout policy (each side picks the move that looks best one step
   ahead by the game's scoring estimate, 15% of the time a random move) and
   record the outcome. A move's value is the average outcome over many rollouts.
   All moves are scored on the *same* sampled worlds and the *same* random seeds
   (common random numbers), so differences between moves are not drowned by the
   luck of the deal. The outcome signal is set by `signal` (see SIGNALS).
   A move is *sound* if its value is within `eps` of the best move's value.

2. **Was the move unconventional?**  A move is *conventional* if any reference
   player would have picked it in that position:
     * the best move by the rollout values ("engine top"),
     * the strong search agent's choice (`search_agent`, e.g. gmcts:1000),
     * the one-step greedy heuristic player's choice,
     * a move the strategy book recommends (from `scbench judge` labels, joined
       in the report).
   Otherwise it is *unconventional*.

Only *open* positions count: the choice must matter (the worst move is at
least `delta` worse than the best) and there must be at least two sound moves
(otherwise the only way to be different is to play worse).

    NOVEL = open position AND sound AND unconventional

For every open position we also record the *chance level*: the share of sound
moves that are unconventional. A player choosing at random among the sound
moves would be unconventional at exactly that rate, so a subject's
"unconventional-when-sound" rate is compared with it.

Budget (staged): every legal move gets budgets[0] rollouts; moves that could
still be within `eps` of the best (upper bound reaches best - eps), plus the
chosen and reference moves, are topped up to budgets[1], then screened again and
topped up to budgets[2]. Clearly bad moves only need enough rollouts to show
that they are bad. At 1024 rollouts the standard error of a difference between
two moves is about 0.015-0.03 (noise study, 13 Dec 2026).

Why v1 was dropped (see archive/superseded_2026-12-13/README.md): surprise came
from the analysis search's own visit counts. That was (i) confounded with the
number of legal moves and (ii) coupled to the value estimate of the same search.
"""

from __future__ import annotations

import json
import math
import multiprocessing as mp
import os
import random
import time
from pathlib import Path

import numpy as np

DEFAULTS = {
    "signal": "margin",      # result | margin | blend (see SIGNALS)
    "budgets": [64, 256, 1024],  # rollouts per move at each stage; after each stage only moves
                                 # that could still be within eps of the best go on
                                 # (the chosen and reference moves always go on)
    "max_moves": 40,         # cap on moves evaluated (random subset + chosen + references)
    "eps": 0.05,             # sound: regret <= eps (value units, see SIGNALS)
    "delta": 0.20,           # the choice matters: worst evaluated move regret >= delta
    "z": 2.0,                # screening: keep moves whose upper bound reaches best - eps
    "search_agent": "gmcts:1000",
    "greedy_agent": "greedy",
    "rollout_eps": 0.15,
    "margin_scale": {},      # per-game typical final margin (points); see configs/default.yaml
}

# Value signal of one finished rollout, from the mover's view, on [-1, 1]:
#   result: win 1 / draw 0 / loss -1
#   margin: final score margin (game.heuristic at the end) / margin_scale, clipped to [-1, 1]
#   blend : 0.5 * result + 0.5 * margin
SIGNALS = ("result", "margin", "blend")


def _signal(kind, result, margin, scale):
    m = max(-1.0, min(1.0, margin / scale)) if scale else 0.0
    if kind == "result":
        return result
    if kind == "margin":
        return m
    return 0.5 * result + 0.5 * m


def play_out(state, rng, eps=0.15):
    """Finish `state` with the epsilon-greedy one-step heuristic policy (in place)."""
    from scbench.agents import HeuristicRolloutEvaluator
    ev = HeuristicRolloutEvaluator(rng, eps=eps)
    s = state
    while not s.is_terminal():
        if s.is_chance_node():
            o, pr = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, pr)[0])
        else:
            s.apply_action(ev._pick(s))
    return s


class RolloutValues:
    """Common-random-number rollout values for the moves at one position."""

    def __init__(self, state, seed, signal="margin", scale=None, rollout_eps=0.15):
        self.state = state
        self.p = state.current_player()
        self.seed = seed
        self.signal = signal
        self.scale = scale
        self.rollout_eps = rollout_eps
        self.worlds = []
        self.samples = {}  # action -> list of signal values (index i = world i)
        self.raw = {}      # action -> list of (result, margin)

    def _world(self, i):
        while len(self.worlds) <= i:
            k = len(self.worlds)
            self.worlds.append(self.state.resample(self.p, random.Random(self.seed * 1_000_003 + k)))
        return self.worlds[i]

    def extend(self, a, n):
        xs = self.samples.setdefault(a, [])
        raw = self.raw.setdefault(a, [])
        for i in range(len(xs), n):
            c = self._world(i).clone()
            c.apply_action(a)
            end = play_out(c, random.Random(self.seed * 7_919 + 31 * i + 17), self.rollout_eps)
            r, m = end.returns()[self.p], end.heuristic(self.p)
            raw.append((r, m))
            xs.append(_signal(self.signal, r, m, self.scale))

    def mean(self, a):
        return float(np.mean(self.samples[a]))

    def diff(self, a, b):
        """Paired mean difference V(a) - V(b) and its standard error (shared worlds)."""
        n = min(len(self.samples[a]), len(self.samples[b]))
        d = np.asarray(self.samples[a][:n]) - np.asarray(self.samples[b][:n])
        se = float(d.std(ddof=1) / math.sqrt(n)) if n > 1 else float("inf")
        return float(d.mean()), se


def evaluate_position(state, chosen, cfg, seed, game_name=None, refs=None):
    """Values, soundness, references and novelty of `chosen` at `state` (mover's view).

    refs: optional precomputed {"search": a, "greedy": a}; computed here if missing.
    """
    from scbench.agents import make_agent
    cfg = {**DEFAULTS, **(cfg or {})}
    legal = state.legal_actions()
    t0 = time.time()
    refs = dict(refs or {})
    if "search" not in refs and cfg["search_agent"]:
        refs["search"] = int(make_agent(cfg["search_agent"], state.get_game(), seed=seed + 11).step(state.clone()))
    if "greedy" not in refs and cfg["greedy_agent"]:
        refs["greedy"] = int(make_agent(cfg["greedy_agent"], state.get_game(), seed=seed + 13).step(state.clone()))
    must = {chosen, *refs.values()}
    rng = random.Random(seed)
    if len(legal) > cfg["max_moves"]:
        rest = [a for a in legal if a not in must]
        moves = sorted(must | set(rng.sample(rest, max(0, cfg["max_moves"] - len(must)))))
    else:
        moves = list(legal)
    scale = (cfg.get("margin_scale") or {}).get(game_name) if game_name else None
    if cfg["signal"] != "result" and not scale:
        raise ValueError(f"no margin_scale for {game_name}; needed for signal={cfg['signal']}")
    rv = RolloutValues(state, seed, cfg["signal"], scale, cfg["rollout_eps"])
    contenders = set(moves)
    for n in cfg["budgets"]:
        for a in contenders:
            rv.extend(a, n)
        best = max(contenders, key=rv.mean)
        keep = set(must)
        for a in contenders:
            d, se = rv.diff(best, a)
            if d - cfg["z"] * se <= cfg["eps"]:
                keep.add(a)
        if n == cfg["budgets"][-1]:
            break
        contenders = keep
    full = cfg["budgets"][-1]
    contenders = {a for a in contenders if len(rv.samples[a]) >= full}
    best = max(contenders, key=rv.mean)  # all contenders have the full budget
    regret, se = {}, {}
    for a in moves:
        if a == best:
            regret[a], se[a] = 0.0, 0.0
        else:
            regret[a], se[a] = rv.diff(best, a)
    sound = sorted(a for a in contenders if regret[a] <= cfg["eps"])
    matters = max(regret.values()) >= cfg["delta"]
    open_ = matters and len(sound) >= 2
    conventional = {best, *refs.values()}
    unconv_sound = [a for a in sound if a not in conventional]
    return {
        "chosen": int(chosen), "n_legal": len(legal), "n_evaluated": len(moves),
        "values": {str(a): round(rv.mean(a), 4) for a in moves},
        "n_rollouts": {str(a): len(rv.samples[a]) for a in moves},
        "regret": {str(a): round(regret[a], 4) for a in moves},
        "se": {str(a): round(se[a], 4) for a in moves},
        "best": int(best), "refs": {k: int(v) for k, v in refs.items()},
        "sound_moves": [int(a) for a in sound],
        "matters": bool(matters), "open": bool(open_),
        "chosen_regret": round(regret[chosen], 4), "chosen_se": round(se[chosen], 4),
        "chosen_sound": chosen in sound,
        "chosen_conventional_engine": chosen in conventional,
        "chance_unconv_engine": (len(unconv_sound) / len(sound)) if sound else None,
        "unconv_sound_moves": [int(a) for a in unconv_sound],
        "seconds": round(time.time() - t0, 2),
        "cfg": {k: cfg[k] for k in ("signal", "budgets", "eps", "delta")},
    }


def finalize(rec, book_moves=None):
    """Apply book labels (if any) and compute the final novelty flags for one position."""
    conv_book = set(book_moves or [])
    sound = set(rec["sound_moves"])
    unconv = [a for a in rec["unconv_sound_moves"] if a not in conv_book]
    chosen = rec["chosen"]
    conventional = rec["chosen_conventional_engine"] or chosen in conv_book
    out = {
        "open": rec["open"], "sound": rec["chosen_sound"],
        "unconventional": not conventional,
        "novel": rec["open"] and rec["chosen_sound"] and not conventional,
        "chance_unconv": (len(unconv) / len(sound)) if sound else None,
        "regret": rec["chosen_regret"], "book_used": book_moves is not None,
    }
    return out


# ---------------- stage: analyse an experiment's subject moves ----------------

def _rebuild(game, actions):
    s = game.new_initial_state()
    for a in actions:
        s.apply_action(a)
    return s


def _job(args):
    m, cfg = args
    from scbench.play import load_game
    game = load_game(m["game"])
    state = _rebuild(game, m["history_actions"])
    seed = (m["seed"] * 1009 + m["ply"]) % (2 ** 31)
    rec = evaluate_position(state, m["action"], cfg, seed, game_name=m["game"])
    rec["key"] = f"{m['game']}|{m['condition']}|{m['opponent']}|{m['seed']}|{m['ply']}"
    rec.update({k: m[k] for k in ("game", "condition", "opponent", "seed", "ply")})
    return rec


def _nice(n):
    try:
        os.nice(n)
    except (AttributeError, OSError):
        pass


def analyse_experiment(exp_dir, cfg, processes=4, limit=None, stop_at=None, nice=0):
    """Write <exp>/novelty.jsonl: one record per subject move with >= 2 legal moves.
    Resumable: keys already in the file are skipped. Safe to run while the experiment is still writing
    moves.jsonl (a truncated last line is skipped; the next pass picks it up).
    stop_at: Unix time after which no further result is waited for (the rest is left for the next pass).
    nice: niceness of the worker processes (e.g. 10 when running next to a GPU experiment)."""
    from scbench.experiment import read_jsonl
    exp = Path(exp_dir)
    out = exp / "novelty.jsonl"
    done = {r["key"] for r in read_jsonl(out) if "key" in r}
    if out.exists() and out.stat().st_size:
        with open(out, "rb") as f:           # a killed pass can leave a line without its newline
            f.seek(-1, 2)
            if f.read(1) != b"\n":
                with open(out, "a") as g:
                    g.write("\n")
    jobs = []
    for m in read_jsonl(exp / "moves.jsonl"):
        if len(m["legal"]) < 2 or "history_actions" not in m:
            continue
        key = f"{m['game']}|{m['condition']}|{m['opponent']}|{m['seed']}|{m['ply']}"
        if key in done:
            continue
        done.add(key)
        jobs.append((m, cfg))
    if limit:
        jobs = jobs[:limit]
    print(f"  [novelty] {len(jobs)} positions to analyse ({len(done) - len(jobs)} already done)", flush=True)
    if not jobs or (stop_at is not None and time.time() >= stop_at):
        return out
    n = 0
    with open(out, "a") as f, mp.get_context("fork").Pool(processes, initializer=_nice, initargs=(nice,)) as pool:
        it = pool.imap_unordered(_job, jobs, chunksize=1)
        while n < len(jobs):
            try:
                rec = it.next(timeout=10)
            except mp.TimeoutError:
                if stop_at is not None and time.time() >= stop_at:
                    print(f"  [novelty] stopped at the deadline after {n}/{len(jobs)}", flush=True)
                    break
                continue
            n += 1
            f.write(json.dumps(rec) + "\n")
            f.flush()
            if n % 50 == 0 or n == len(jobs):
                print(f"  [novelty] {n}/{len(jobs)}", flush=True)
            if stop_at is not None and time.time() >= stop_at and n < len(jobs):
                print(f"  [novelty] stopped at the deadline after {n}/{len(jobs)}", flush=True)
                break
    return out


def follow_experiment(exp_dir, cfg, stop_file, processes=4, stop_at=None, nice=0, idle_s=60):
    """Novelty passes over an experiment that is still running: analyse the moves written so far, wait,
    repeat, until `stop_file` exists (then one last pass) or `stop_at` passes."""
    while True:
        final = Path(stop_file).exists()
        out = analyse_experiment(exp_dir, cfg, processes=processes, stop_at=stop_at, nice=nice)
        if final or (stop_at is not None and time.time() >= stop_at):
            return out
        for _ in range(int(idle_s)):
            if Path(stop_file).exists():
                break
            time.sleep(1)


# ---------------- filter (d): room for creativity ----------------

def _selfplay_positions(game_name, agent_spec, seed, every):
    from scbench.agents import make_agent
    from scbench.play import load_game
    game = load_game(game_name)
    rng = random.Random(seed)
    ag = [make_agent(agent_spec, game, seed=seed * 2 + 1), make_agent(agent_spec, game, seed=seed * 2 + 2)]
    s = game.new_initial_state()
    out = []
    k = 0
    while not s.is_terminal():
        if s.is_chance_node():
            o, pr = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, pr)[0])
            continue
        a = ag[s.current_player()].step(s)
        if len(s.legal_actions()) > 1:
            if k % every == seed % every:
                out.append((s.history_actions(), int(a)))
            k += 1
        s.apply_action(a)
    return out


def _room_job(args):
    game_name, hist, a, cfg, seed = args
    from scbench.play import load_game
    state = _rebuild(load_game(game_name), hist)
    # the self-play agent's own move is the search reference here
    return evaluate_position(state, a, {**cfg, "search_agent": None}, seed, game_name=game_name,
                             refs={"search": a})


def room_for_creativity(game_name, cfg, agent_spec="gmcts:200", n_games=6, every=3, processes=4, seed=9000):
    """Share of self-play positions that are open (choice matters, >= 2 sound moves),
    and how many sound alternatives an open position offers."""
    pos = []
    for g in range(n_games):
        pos += [(h, a, seed + g) for h, a in _selfplay_positions(game_name, agent_spec, seed + g, every)]
    jobs = [(game_name, h, a, cfg, s * 1000 + i) for i, (h, a, s) in enumerate(pos)]
    with mp.get_context("fork").Pool(processes) as pool:
        recs = pool.map(_room_job, jobs, chunksize=1)
    n = len(recs)
    open_ = [r for r in recs if r["open"]]
    return {
        "positions": n,
        "matters_rate": sum(r["matters"] for r in recs) / n if n else float("nan"),
        "open_rate": len(open_) / n if n else float("nan"),
        "mean_sound_when_open": float(np.mean([len(r["sound_moves"]) for r in open_])) if open_ else 0.0,
        "mean_unconv_sound_when_open": float(np.mean([len(r["unconv_sound_moves"]) for r in open_])) if open_ else 0.0,
        "mean_seconds_per_position": float(np.mean([r["seconds"] for r in recs])) if recs else 0.0,
        "records": recs,
    }


def estimate_margin_scale(game_name, n_games=2, positions_per_game=5, rollouts=64, seed=100):
    """Typical final score margin of a game (points): std of the end-of-game heuristic over
    rollouts from ismcts:50:h self-play positions. Same procedure as the 13 Dec noise study.
    Put the result in configs/default.yaml -> novelty.margin_scale."""
    from scbench.agents import make_agent
    from scbench.play import load_game
    game = load_game(game_name)
    margins = []
    for g in range(n_games):
        rng = random.Random(seed + g)
        ag = [make_agent("ismcts:50:h", game, seed=seed + g), make_agent("ismcts:50:h", game, seed=seed + g + 1)]
        s = game.new_initial_state()
        pos = []
        while not s.is_terminal():
            if s.is_chance_node():
                o, pr = zip(*s.chance_outcomes())
                s.apply_action(rng.choices(o, pr)[0])
                continue
            if len(s.legal_actions()) > 1:
                pos.append(s.clone())
            s.apply_action(ag[s.current_player()].step(s))
        for st in rng.sample(pos, min(positions_per_game, len(pos))):
            p = st.current_player()
            for i in range(rollouts):
                w = st.resample(p, random.Random(1000 + i))
                w.apply_action(rng.choice(w.legal_actions()))
                end = play_out(w, random.Random(5000 + i))
                margins.append(end.heuristic(p))
    return float(np.std(margins))
