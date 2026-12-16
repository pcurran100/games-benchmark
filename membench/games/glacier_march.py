"""Glacier March: a long membench game (v0.2), grown from scbench's Firn Line (cand_47).

Many rounds are played on ONE hidden glacier. Each round has a fresh board, but the ice underneath
keeps its grades, so a fact seen once in round 1 can decide a move in round 9. Between rounds,
announced quakes exchange two ice slabs, so old facts must be carried forward, not just looked up.

Load levels (class attributes; same rules, more to remember):
    level  grid  rounds  hidden pairs  hollow  quakes per break
      1    5x5      4        10           3          0
      2    7x7      6        32          10          1
      3    7x7     10        32          10          2
      4    9x9     12        62          20          3

Why it suits a memory benchmark
  * Fair by construction: an edge and its mirror image share a grade, camps and beacons are mirrored,
    and the first move alternates over an even number of rounds.
  * What a player knows is a set of hard facts about slabs, so full-memory and forgetful
    determinizations are EXACT and cheap (`resample`, `resample_forgetful`). No MCMC is needed, and
    the full-memory and forgetful searchers differ in nothing but what they remember.
  * `status_text` shows only the board of the current round. With memory_aids it also lists every
    slab grade the player has learned (the ceiling: a perfect memory).

Internals: a *position* is a numbered edge pair on the board; a *slab* is the piece of ice there.
Grades belong to slabs and never change; quakes exchange the slabs of two positions (public).
`slab[pos]` is public; `hol` is the bitmask of hollow slabs; `know[p]` the slabs p has learned.

Actions: 0..NE-1 rope edge e; NE..2NE-1 probe edge e-NE; 2NE pass. A turn is one decision. A player
whose only option is to pass is skipped automatically, so no decision is filler.
"""

from __future__ import annotations

import math
from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

CHANCE = pyspiel.PlayerId.CHANCE
INF = 99
VALUES = (4, 3, 2)       # mirrored beacon pairs
CENTRE = 5


class Geo:
    """Board geometry for an N x N grid (N odd)."""

    def __init__(self, N):
        self.N = N
        self.NS = NS = N * N
        self.ends = []
        for s in range(NS):
            if s % N < N - 1:
                self.ends.append((s, s + 1))
        for s in range(NS - N):
            self.ends.append((s, s + N))
        self.NE = len(self.ends)
        self.idx = {e: i for i, e in enumerate(self.ends)}
        self.mirror = [self.idx[(self.mir(b), self.mir(a))] for a, b in self.ends]
        m = N // 2
        # base stations: corners and side midpoints, in mirrored order
        self.bases = [0, NS - 1, N - 1, NS - N, m, NS - 1 - m, m * N, NS - 1 - m * N]
        bs = set(self.bases)
        self.pos_of = [-1] * self.NE
        self.pos_edges = []
        for e, (a, b) in enumerate(self.ends):
            if self.pos_of[e] >= 0 or a in bs or b in bs:
                continue
            k = len(self.pos_edges)
            self.pos_of[e] = self.pos_of[self.mirror[e]] = k
            self.pos_edges.append((e, self.mirror[e]))
        self.NP = len(self.pos_edges)
        self.adj = [[] for _ in range(NS)]        # station -> [(edge, other station)]
        for e, (a, b) in enumerate(self.ends):
            self.adj[a].append((e, b))
            self.adj[b].append((e, a))
        self.centre = NS // 2
        # bitmasks: a horizontal edge is the bit of its left station, a vertical edge of its upper one
        self.nh = N * (N - 1)                     # edges 0..nh-1 are horizontal
        self.allH = sum(1 << a for a, _ in self.ends[:self.nh])
        self.allV = sum(1 << a for a, _ in self.ends[self.nh:])
        self.H_at = {1 << a: e for e, (a, _) in enumerate(self.ends[:self.nh])}
        self.V_at = {1 << a: self.nh + e for e, (a, _) in enumerate(self.ends[self.nh:])}
        self.posH = [sum(1 << self.ends[e][0] for e in pe if e < self.nh) for pe in self.pos_edges]
        self.posV = [sum(1 << self.ends[e][0] for e in pe if e >= self.nh) for pe in self.pos_edges]
        # edges that do NOT touch a station (camps may not be touched by the opponent)
        self.offH = [self.allH & ~sum(1 << self.ends[e][0] for e, _ in self.adj[s] if e < self.nh) for s in range(NS)]
        self.offV = [self.allV & ~sum(1 << self.ends[e][0] for e, _ in self.adj[s] if e >= self.nh) for s in range(NS)]
        # stations that can carry a beacon: not a base, not the centre; one per mirrored pair
        self.sites = [s for s in range(NS // 2) if s not in bs]

    def mir(self, s):
        return self.NS - 1 - s

    def sname(self, s):
        return f"({s // self.N},{s % self.N})"

    def ename(self, e):
        a, b = self.ends[e]
        return f"{self.sname(a)}-{self.sname(b)}"

    def pname(self, k):
        a, b = self.pos_edges[k]
        return f"pair {k + 1} [{self.ename(a)} & {self.ename(b)}]"


_GEO = {}


def geo(N):
    if N not in _GEO:
        _GEO[N] = Geo(N)
    return _GEO[N]


class MarchState(SCState):
    # Clone is the hot path of the search. Everything not listed here is immutable or replaced, never
    # changed in place (slab, maps, camp, beacon are rebuilt when they change).
    _MUTABLE = ("_hist", "know", "score", "unused", "cq", "owner", "net", "rs", "rope", "probes", "_obs_str")
    _NESTED = ("_obs", "seen", "priv")

    def clone(self):
        new = self.__class__.__new__(self.__class__)
        pyspiel.State.__init__(new, self.get_game())
        nd = new.__dict__
        nd.update(self.__dict__)
        for k in self._MUTABLE:
            nd[k] = nd[k][:]
        for k in self._NESTED:
            a, b = nd[k]
            nd[k] = [a[:], b[:]]
        nd["flag"] = dict(nd["flag"])
        return new

    def _setup(self):
        self.C = g = type(self.get_game())     # level constants
        self.G = geo(g.N)                      # shared, immutable
        self.rnd = -1
        self.hol = 0
        self.slab = tuple(range(self.G.NP))
        self.maps = (self.slab,)              # maps[r]: slab map during round r (public)
        self.know = [0, 0]
        self.seen = [[], []]                  # per player: (index of the log entry, slab) for every fact
        self.priv = [[], []]                  # per player: (log index, hist index, round, kind, slab)
        self.score = [0, 0]
        self.unused = [0, 0]
        self.q1 = -1
        self.firmH = self.G.allH             # masks of the edges that are Firm at present
        self.firmV = self.G.allV
        self.cq = ["h"] * g.HOLLOW + ["s0"] * g.SURVEY0 + ["s1"] * g.SURVEY0
        self._clear_board()
        self._plan_round()

    def _clear_board(self):
        g = self.C
        self.owner = [-1] * self.G.NE        # -1 free, 0/1 claimed, 2 collapsed
        self.fH = self.G.allH                # masks of the free edges
        self.fV = self.G.allV
        self.net = [0, 0]                      # stations reached by each player (bitmask)
        self.camp = [-1, -1]
        self.beacon = {}
        self.flag = {}
        self.rs = [0, 0]
        self.rope = [g.ROPE, g.ROPE]
        self.probes = [g.PROBES, g.PROBES]
        self.passed = False
        self.to_move = -1
        self.tn = 0

    def _plan_round(self):
        """Queue the chance events that open the next round."""
        g = self.C
        if self.rnd >= 0:
            self.cq += ["q", "Q"] * g.QUAKES + ["s0"] * g.SURVEY + ["s1"] * g.SURVEY
        self.cq += ["c"] + [f"b{i}" for i in range(len(VALUES))]

    # ------------------------------------------------------------ structure
    def _cur_player(self):
        if self.cq:
            return CHANCE
        if self.rnd >= self.C.ROUNDS:
            return pyspiel.PlayerId.TERMINAL
        return self.to_move

    def _chance(self):
        t = self.cq[0]
        G = self.G
        if t == "h":
            o = [k for k in range(G.NP) if not (self.hol >> k) & 1]
        elif t == "c":
            o = range(len(G.bases))
        elif t[0] == "b":
            o = [i for i, s in enumerate(G.sites) if s not in self.beacon]
        elif t == "Q":
            o = [k for k in range(G.NP) if k != self.q1]
        else:
            o = range(G.NP)
        return [(a, 1.0 / len(o)) for a in o]

    def _visible(self, actor, action):
        if actor != CHANCE:
            return (True, True)
        t = self.cq[0]
        return (t not in ("h", "s1"), t not in ("h", "s0"))

    def _refresh_grades(self):
        G = self.G
        h, v, hol = G.allH, G.allV, self.hol
        for k, sl in enumerate(self.slab):
            if (hol >> sl) & 1:
                h &= ~G.posH[k]
                v &= ~G.posV[k]
        self.firmH, self.firmV = h, v

    def _take(self, e, who):
        G = self.G
        self.owner[e] = who
        if e < G.nh:
            self.fH &= ~(1 << G.ends[e][0])
        else:
            self.fV &= ~(1 << G.ends[e][0])

    def _frontier(self, p):
        """Masks of the free edges that leave p's network and do not touch the opponent's camp."""
        G = self.G
        n, oc = self.net[p], self.camp[1 - p]
        return ((n ^ (n >> 1)) & self.fH & G.offH[oc], (n ^ (n >> G.N)) & self.fV & G.offV[oc])

    def _ropeable(self, p):
        G = self.G
        h, v = self._frontier(p)
        out = []
        while h:
            b = h & -h
            out.append(G.H_at[b])
            h ^= b
        while v:
            b = v & -v
            out.append(G.V_at[b])
            v ^= b
        return out

    def _can_act(self, p):
        return self.rope[p] > 0 and any(self._frontier(p))

    def _options(self, p):
        if self.rope[p] <= 0:
            return []                          # no rope left: nothing to do this round
        G = self.G
        es = self._ropeable(p)
        out = list(es)
        if self.probes[p] > 0:
            out += [G.NE + e for e in es if G.pos_of[e] >= 0]
        return out

    def _legal(self, p):
        return self._options(p) + [2 * self.G.NE]

    # ------------------------------------------------------------ knowledge
    def _learn(self, p, slab):
        """Record that the NEXT log entry of p states this slab's grade."""
        self.know[p] |= 1 << slab
        self.seen[p].append((len(self._obs[p]), slab))

    def _grade(self, slab):
        return "Hollow" if (self.hol >> slab) & 1 else "Firm"

    def _survey_text(self, rnd, pos, slab):
        G = self.G
        return f"Survey before round {rnd + 2} (private to you): {G.pname(pos)} is {self._grade(slab)}."

    def _probe_text(self, tag, e, slab):
        G = self.G
        return f"{tag} You probe {G.ename(e)}: {G.pname(G.pos_of[e])} is {self._grade(slab)}."

    # ------------------------------------------------------------ dynamics
    def _do(self, actor, a):
        if actor == CHANCE:
            return self._do_chance(a)
        G = self.G
        p, opp = actor, 1 - actor
        self.tn += 1
        tag = f"R{self.rnd + 1} T{self.tn}:"
        if a == 2 * G.NE:
            self.emit(None, f"{tag} Player {p} passes.")
            if self.passed:
                return self._end_round("two consecutive passes")
            self.passed = True
            return self._next_turn(p)
        self.passed = False
        if a >= G.NE:
            e = a - G.NE
            sl = self.slab[G.pos_of[e]]
            self.probes[p] -= 1
            self.priv[p].append((len(self._obs[p]), -1, self.rnd, (tag, e), sl))
            self._learn(p, sl)
            self.emit(p, self._probe_text(tag, e, sl))
            self.emit(opp, f"{tag} Player {p} probes {G.ename(e)} (result private to them).")
            return self._next_turn(p)
        self.rope[p] -= 1
        k = G.pos_of[a]
        sl = self.slab[k] if k >= 0 else -1
        if sl >= 0:
            self._learn(0, sl)
            self._learn(1, sl)
        if sl >= 0 and (self.hol >> sl) & 1:
            m = G.mirror[a]                    # the mirror has the same grade, so nobody can own it
            self._take(a, 2)
            self._take(m, 2)
            self.emit(None, f"{tag} Player {p} ropes {G.ename(a)}: Hollow! It and its mirror {G.ename(m)} "
                            f"collapse for the rest of the round.")
            return self._next_turn(p)
        self._take(a, p)
        x, y = G.ends[a]
        new = y if (self.net[p] >> x) & 1 else x
        self.net[p] |= 1 << new
        txt = f"{tag} Player {p} ropes {G.ename(a)}: Firm."
        if new in self.beacon and new not in self.flag:
            self.flag[new] = p
            self.rs[p] += self.beacon[new]
            txt += f" Player {p} flags the beacon at {G.sname(new)} for {self.beacon[new]}."
        self.emit(None, txt)
        if len(self.flag) == len(self.beacon):
            return self._end_round("all beacons flagged")
        self._next_turn(p)

    def _next_turn(self, p):
        """Other player's turn; players with nothing left to do are skipped."""
        for q in (1 - p, p):
            if self._can_act(q):
                self.to_move = q
                return
        self._end_round("nobody can continue")

    def _do_chance(self, a):
        G = self.G
        t = self.cq.pop(0)
        if t == "h":
            self.hol |= 1 << a
            self._refresh_grades()
        elif t in ("s0", "s1"):
            p = int(t[1])
            sl = self.slab[a]
            self.priv[p].append((len(self._obs[p]), len(self._hist), self.rnd, "s", sl))
            self._learn(p, sl)
            self.emit(p, self._survey_text(self.rnd, a, sl))
        elif t == "q":
            self.q1 = a
        elif t == "Q":
            b = self.q1
            self.q1 = -1
            sl = list(self.slab)
            sl[a], sl[b] = sl[b], sl[a]
            self.slab = tuple(sl)
            self.maps = self.maps[:-1] + (self.slab,)
            self._refresh_grades()
            self.emit(None, f"Quake: {G.pname(min(a, b))} and {G.pname(max(a, b))} exchange their ice. "
                            f"Whatever grade one had, the other has now.")
        elif t == "c":
            self.rnd += 1
            c = G.bases[a]
            self.camp = [c, G.mir(c)]
            self.net = [1 << c, 1 << G.mir(c)]
            self.beacon = {G.centre: CENTRE}
        else:
            s = G.sites[a]
            v = VALUES[int(t[1])]
            self.beacon = {**self.beacon, s: v, G.mir(s): v}
            if not self.cq:
                self.to_move = self.rnd % 2
                bs = ", ".join(f"{G.sname(x)}={v}" for x, v in sorted(self.beacon.items(), key=lambda z: (-z[1], z[0])))
                self.emit(None, f"Round {self.rnd + 1} of {self.C.ROUNDS} begins on a cleared board. "
                                f"Camps: Player 0 {G.sname(self.camp[0])}, Player 1 {G.sname(self.camp[1])}. "
                                f"Beacons: {bs}. Player {self.to_move} moves first.")

    def _end_round(self, why):
        for p in (0, 1):
            self.score[p] += self.rs[p]
            self.unused[p] += self.rope[p]
        self.emit(None, f"Round {self.rnd + 1} ends ({why}): Player 0 scores {self.rs[0]}, Player 1 scores "
                        f"{self.rs[1]}. Total: {self.score[0]} - {self.score[1]}.")
        if self.rnd + 1 >= self.C.ROUNDS:
            self.rnd += 1
            return
        self._clear_board()
        self.maps += (self.slab,)
        self._plan_round()

    # ------------------------------------------------------------ scoring
    def _returns(self):
        d = self.score[0] - self.score[1] or self.unused[0] - self.unused[1]
        return [0.0, 0.0] if d == 0 else ([1.0, -1.0] if d > 0 else [-1.0, 1.0])

    def _dist(self, p):
        """Ropes needed to reach each unflagged beacon over firm free edges (true grades)."""
        G = self.G
        N, oc = G.N, self.camp[1 - p]
        H = self.fH & self.firmH & G.offH[oc]
        V = self.fV & self.firmV & G.offV[oc]
        need = 0
        for s in self.beacon:
            if s not in self.flag:
                need |= 1 << s
        out = {}
        F = self.net[p]
        for d in range(1, self.rope[p] + 1):
            n = F | ((F & H) << 1) | ((F >> 1) & H) | ((F & V) << N) | ((F >> N) & V)
            hit = n & ~F & need
            if n == F:
                break
            F = n
            while hit:
                b = hit & -hit
                out[b.bit_length() - 1] = d
                hit ^= b
            need &= ~F
            if not need:
                break
        return out

    def heuristic(self, player):
        g = self.C
        h = float(self.score[0] - self.score[1]) + 0.02 * (self.unused[0] - self.unused[1])
        if not self.cq and self.rnd < g.ROUNDS:
            h += self.rs[0] - self.rs[1]
            d0, d1 = self._dist(0), self._dist(1)
            tempo = 0.4 if self.to_move == 0 else -0.4
            for s, v in self.beacon.items():
                if s in self.flag:
                    continue
                a, b = d0.get(s, INF), d1.get(s, INF)
                if a < INF or b < INF:
                    h += 0.9 * v * math.tanh(0.8 * (b - a) + tempo)
            h += 0.02 * (self.rope[0] - self.rope[1]) + 0.04 * (self.probes[0] - self.probes[1])
        left = g.ROUNDS - 1 - self.rnd
        if left > 0:       # knowledge is worth something as long as rounds remain
            h += 0.05 * min(left, 3) * (bin(self.know[0]).count("1") - bin(self.know[1]).count("1"))
        return h if player == 0 else -h

    # ------------------------------------------------------------ presentation
    def _action_str(self, player, a):
        G = self.G
        if a == 2 * G.NE:
            return "Pass"
        e = a % G.NE
        k = G.pos_of[e]
        what = f"{G.ename(e)} ({'pair ' + str(k + 1) if k >= 0 else 'always Firm'})"
        if a >= G.NE:
            return f"Probe {what}"
        x, y = G.ends[e]
        new = y if (self.net[player] >> x) & 1 else x
        bea = f", reaches beacon worth {self.beacon[new]}" if new in self.beacon and new not in self.flag else ""
        return f"Rope {what}{bea}"

    def status_text(self, player):
        g = self.C
        G = self.G
        opp = 1 - player
        if self.rnd >= g.ROUNDS and not self.cq:
            return f"Game over. You are Player {player}. Final total: you {self.score[player]}, opponent {self.score[opp]}."
        if self.cq:
            return f"You are Player {player}. The next round is being prepared."
        L = [f"You are Player {player}. Round {self.rnd + 1} of {g.ROUNDS}. Total before this round: "
             f"you {self.score[player]}, opponent {self.score[opp]}. This round: you {self.rs[player]}, "
             f"opponent {self.rs[opp]}.",
             f"Left this round: you {self.rope[player]} rope, {self.probes[player]} probes; opponent "
             f"{self.rope[opp]} rope, {self.probes[opp]} probes.",
             "Your turn." if self.to_move == player else "Opponent's turn."]
        if self.passed:
            L.append("The last turn was a pass (another pass ends the round).")
        L.append("Board (station (r,c): row r from the top, column c). C0/C1 camps, Bv beacon worth v, v:k beacon "
                 "flagged by Player k, o station. Edges: --- or | free, =0=/0 and =1=/1 ropes, x collapsed.")
        N = G.N
        glyph = {-1: ("---", "|"), 0: ("=0=", "0"), 1: ("=1=", "1"), 2: (" x ", "x")}

        def tok(s):
            if s in self.camp:
                return f"C{self.camp.index(s)} "
            if s in self.beacon:
                return f"B{self.beacon[s]} " if s not in self.flag else f"{self.beacon[s]}:{self.flag[s]}"
            return " o "
        for r in range(N):
            row = f"r{r} "
            for c in range(N):
                s = r * N + c
                row += tok(s)
                if c < N - 1:
                    row += glyph[self.owner[G.idx[(s, s + 1)]]][0]
            L.append(row.rstrip())
            if r < N - 1:
                L.append(("    " + "     ".join(glyph[self.owner[G.idx[(r * N + c, r * N + c + N)]]][1]
                                                  for c in range(N))).rstrip())
        if self.memory_aids:
            f = [k + 1 for k in range(G.NP) if (self.know[player] >> self.slab[k]) & 1]
            ho = [k for k in f if (self.hol >> self.slab[k - 1]) & 1]
            fi = [k for k in f if k not in ho]
            L.append(f"Known to you now (quakes applied). Hollow pairs: {', '.join(map(str, ho)) or 'none'}. "
                     f"Firm pairs: {', '.join(map(str, fi)) or 'none'}.")
        return "\n".join(L)

    # ------------------------------------------------------------ determinization
    def _world(self, player, rng, known):
        """Clone with the hollow slabs outside `known` redrawn uniformly and the opponent's surveys
        redrawn; the opponent's private log lines and the recorded history are rewritten to match."""
        g = self.C
        NP = self.G.NP
        w = self.clone()
        fixed = [k for k in range(NP) if (known >> k) & 1 and (self.hol >> k) & 1]
        free = [k for k in range(NP) if not (known >> k) & 1]
        new = fixed + rng.sample(free, g.HOLLOW - len(fixed))
        w.hol = sum(1 << k for k in new)
        w._refresh_grades()
        rng.shuffle(new)
        for i, k in enumerate(new):
            w._hist[i] = (CHANCE, k, w._hist[i][2])
        o = 1 - player
        pv, moved = [], {}
        for li, hi, rnd, kind, sl in self.priv[o]:
            if kind == "s":
                pos = rng.randrange(NP)
                sl = self.maps[rnd + 1][pos]
                w._hist[hi] = (CHANCE, pos, w._hist[hi][2])
                w._obs[o][li] = w._survey_text(rnd, pos, sl)
                moved[li] = sl
            else:
                w._obs[o][li] = w._probe_text(kind[0], kind[1], sl)
            pv.append((li, hi, rnd, kind, sl))
        w.priv[o] = pv
        w.seen[o] = [(li, moved.get(li, sl)) for li, sl in self.seen[o]]
        kn = 0
        for _, sl in w.seen[o]:
            kn |= 1 << sl
        w.know[o] = kn
        w._obs_str[o] = "".join(x + "\n" for x in w._obs[o])
        return w

    def _fast_resample(self, player, rng):
        return self._world(player, rng, self.know[player])

    def remembered(self, player, k):
        """Slabs whose grade follows from the current board and the last k log entries (None = all)."""
        if k is None:
            return self.know[player]
        cut = len(self._obs[player]) - k
        known = 0
        for li, sl in self.seen[player]:
            if li >= cut:
                known |= 1 << sl
        G = self.G
        for e, ow in enumerate(self.owner):      # ropes are firm, collapsed edges are hollow
            if ow != -1 and G.pos_of[e] >= 0:
                known |= 1 << self.slab[G.pos_of[e]]
        return known

    def resample_forgetful(self, player, rng, k):
        """Exact determinization for a player who remembers the rules, the current board and the last k
        log entries. (It still knows how many surveys and probes the opponent has made.)"""
        return self._world(player, rng, self.remembered(player, k))


_RULES = (Path(__file__).parent / "rules" / "glacier_march.md").read_text(encoding="utf-8")


class MarchGame(SCGame):
    N = 5
    ROUNDS = 4
    HOLLOW = 3
    QUAKES = 0
    SURVEY0 = 2
    SURVEY = 1
    ROPE = 8
    PROBES = 2
    TYPICAL_DECISIONS = 66                     # measured in self-play (for cost estimates)
    STATE_CLS = MarchState

    @classmethod
    def finish(cls):
        G = geo(cls.N)
        cls.NUM_DISTINCT_ACTIONS = 2 * G.NE + 1
        cls.MAX_CHANCE_OUTCOMES = max(G.NP, len(G.sites), 8)
        # every rope or probe can be followed by at most one pass; two more passes end the round
        cls.MAX_GAME_LENGTH = cls.ROUNDS * (4 * (cls.ROPE + cls.PROBES) + 2)
        q = "There are no quakes at this level." if not cls.QUAKES else (
            f"{cls.QUAKES} quake{'s happen' if cls.QUAKES > 1 else ' happens'} before every round after the first.")
        cls.RULES = _RULES.format(N=cls.N, M=cls.N - 1, EDGES=G.NE, PAIRS=G.NP, HOLLOW=cls.HOLLOW,
                                  FIRM=G.NP - cls.HOLLOW, ROUNDS=cls.ROUNDS, S0=cls.SURVEY0, S1=cls.SURVEY,
                                  ROPE=cls.ROPE, PROBES=cls.PROBES, QUAKES=q, MID=cls.N // 2)
        return cls


def _level(lv, **kw):
    return type(f"MarchGame{lv}", (MarchGame,), {"SHORT_NAME": f"glacier_march_{lv}",
                                                  "LONG_NAME": f"Glacier March (load {lv})", **kw}).finish()


LEVELS = {
    1: _level(1),
    2: _level(2, N=7, ROUNDS=6, HOLLOW=10, QUAKES=1, SURVEY0=4, SURVEY=2, ROPE=11, TYPICAL_DECISIONS=133),
    3: _level(3, N=7, ROUNDS=10, HOLLOW=10, QUAKES=2, SURVEY0=4, SURVEY=2, ROPE=11, TYPICAL_DECISIONS=216),
    4: _level(4, N=9, ROUNDS=12, HOLLOW=20, QUAKES=3, SURVEY0=6, SURVEY=3, ROPE=14, PROBES=3,
              TYPICAL_DECISIONS=325),
}
