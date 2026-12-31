"""Search players with a memory condition, for the v0.2 long games (membench/games/longbase.py).

    lfmcts:<sims>:<mode>[:w<worlds>][:t<tau>][:c<x>][:d<depth>][:rel]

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
        self.stats["known_facts"] += bin(self.known).count("1") if isinstance(self.known, int) else len(self.known)
        full = state.memory_view(player, None)
        self.stats["full_facts"] += bin(full).count("1") if isinstance(full, int) else len(full)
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
        else:
            raise ValueError(f"bad lfmcts option {o!r} in {spec!r}")
    return sims, mode, opts


def make_lfmcts(spec, game, seed=0):
    sims, mode, opts = parse_lfmcts(spec)
    return LongFMCTSAgent(game, sims, mode, seed=seed, name=spec, **opts)
