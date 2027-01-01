"""Search players with a memory condition, for the v0.2 long games (membench/games/longbase.py).

    lfmcts:<sims>:<mode>[:w<worlds>][:t<tau>][:c<x>][:d<depth>][:rel][:b]

<mode> (see longbase.parse_mode):
    all      full memory (same determinization as the game's own sampler, i.e. gmcts)
    k0       only the present position (status text and legal moves)
    kK       the last K log entries
    rT       the most recent log entries that fit in T tokens (chars / 4)
    sB       a perfect summary of at most B tokens (chars / 4), Belady retention by the public schedule

The search itself is scbench's guided IS-MCTS (``gmcts``) with the forgetful tree keys of
membench/forgetful.py; only the determinization differs between modes. The memory view (which facts the
player still holds) is computed once per decision; every world is then drawn exactly and cheaply.
"""

from __future__ import annotations

import random
import time

from membench.forgetful import FMCTSAgent
from membench.games.longbase import parse_mode


def enable_fast_rollouts():
    """Rollouts and one-ply evaluations of long-game states run on log-free clones
    (LongState.nolog_clone). Decisions are unchanged (nothing in a rollout reads the logs); only the
    cost of copying long logs goes away. Applies to every guided search player in the process."""
    from scbench import agents as A
    if getattr(A.GuidedEvaluator, "_long_fast", False):
        return
    ev, op = A.GuidedEvaluator.evaluate, A.GuidedEvaluator._one_ply

    def evaluate(self, state):
        if getattr(self, "belief", False):       # belief leaves draw worlds from the logged state first
            return ev(self, state)
        nc = getattr(state, "nolog_clone", None)
        return ev(self, nc() if nc is not None and not state._nolog else state)

    def one_ply(self, state, legal):
        nc = getattr(state, "nolog_clone", None)
        return op(self, nc() if nc is not None and not state._nolog else state, legal)

    A.GuidedEvaluator.evaluate = evaluate
    A.GuidedEvaluator._one_ply = one_ply
    A.GuidedEvaluator._long_fast = True


def _size(view):
    """Number of facts in a memory view (a bitmask, or an object with .mask and .cons)."""
    if isinstance(view, int):
        return view.bit_count()
    return view.mask.bit_count() + len(view.cons)


class ViewSampler:
    def __init__(self, mode, rng):
        self.mode, self.rng = mode, rng
        self.stats = {"moves": 0, "proposals": 0, "accepted": 0, "fallback_moves": 0, "seconds": 0.0,
                      "truth_used": 0, "known_facts": 0, "full_facts": 0}

    def begin(self, state, player):
        t0 = time.time()
        self.s, self.p = state, player
        self.known = state.memory_view(player, self.mode)
        self.stats["moves"] += 1
        self.stats["known_facts"] += _size(self.known)
        self.stats["full_facts"] += len(getattr(state, "seen", [[], []])[player])
        self.stats["seconds"] += time.time() - t0

    def sample(self):
        t0 = time.time()
        w = self.s.world(self.p, self.rng, self.known)
        w._mb_root = [len(w._obs[0]), len(w._obs[1])]
        self.stats["seconds"] += time.time() - t0
        return w


class LongFMCTSAgent(FMCTSAgent):
    def __init__(self, game, sims, mode, seed=0, name=None, **opts):
        super().__init__(game, sims, 0, seed=seed, name=name, **opts)
        self.sampler = ViewSampler(mode, random.Random(seed + 2))
        self.mode = mode
        ev = self.bot._evaluator
        if ev.belief and mode is not None:
            # belief leaves (:b): the searching player's own belief world respects its memory condition
            # (what it holds at the leaf under the same mode). The opponent is modelled with full memory of
            # its log in the world; a forgetful world need not be consistent with the whole public log (the
            # forgotten part was redrawn), so if that draw fails the opponent's log is read under the same
            # memory condition as the searcher's (the searcher can only model what it remembers).
            ev.bstats["opp_mode_draws"] = 0

            def draw(s, q, _ev=ev):
                if q == self.bot.me:
                    return s.world(q, _ev.rng, s.memory_view(q, mode))
                try:
                    w = s._fast_resample(q, _ev.rng)
                except Exception:
                    w = None
                if w is None:
                    _ev.bstats["opp_mode_draws"] += 1
                    w = s.world(q, _ev.rng, s.memory_view(q, mode))
                return w
            ev.belief_draw = draw


def parse_lfmcts(spec: str):
    parts = spec.split(":")
    sims = int(parts[1])
    mode = parse_mode(parts[2])
    opts = {}
    for o in parts[3:]:
        if o.startswith("w"):
            opts["root_worlds"] = int(o[1:])
        elif o.startswith("t"):
            opts["tau"] = float(o[1:])
        elif o.startswith("c"):
            opts["c"] = float(o[1:])
        elif o.startswith("d"):
            opts["depth"] = int(o[1:])
        elif o == "rel":
            opts["relative"] = True
        elif o == "b":
            opts["belief"] = True
        else:
            raise ValueError(f"bad lfmcts option {o!r} in {spec!r}")
    return sims, mode, opts


def make_lfmcts(spec, game, seed=0):
    sims, mode, opts = parse_lfmcts(spec)
    return LongFMCTSAgent(game, sims, mode, seed=seed, name=spec, **opts)
