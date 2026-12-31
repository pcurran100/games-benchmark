"""Firn Line, long form (v0.2 memory track): many rounds over a glacier of many hidden sections.

Grown from scbench's Firn Line (cand_47) through Glacier March. The board, the turn (rope / probe /
pass), beacons and scoring are Glacier March's (7x7 stations, 32 numbered mirrored pairs, 10 Hollow).
What is new is the glacier: it has S **sections**, each with its own hidden layout. Round r is played
on section r mod S (a fixed public rotation), so each section comes back every S rounds, V times in
all. A grade learned about section F in round 3 is needed when F comes back in round 3 + S, and again
later. More load = more sections (more facts to hold) and longer gaps (later use), same rules.

Information per player: before the game a private survey of 2 pairs in every section; before every
later round a private survey of 2 pairs in one random section; every rope shows a grade to both
players; probes show a grade privately. The board is cleared after each round, and status_text shows
only the current round's board. With memory_aids it lists every grade the player has learned.

    load  sections  visits  rounds   history (Qwen2.5 tokens, search play)
      1      12        4      48     ~35k
      2      19        5      95     ~69k
      3      36        5     180     ~131k

Determinization is exact and cheap (grades are independent facts with a fixed number of Hollow pairs
per section): ``world(p, rng, known)`` keeps the known grades, redraws the rest, redraws the opponent's
surveys and rewrites the opponent's private log lines and the recorded chance outcomes to match.
"""

from __future__ import annotations

import bisect
import math
from pathlib import Path

import pyspiel

from membench.games.glacier_march import CENTRE, INF, VALUES, geo
from membench.games.longbase import Log, LongState
from scbench.games.base import SCGame

CHANCE = pyspiel.PlayerId.CHANCE
FACT_COST = 4.0           # Qwen2.5 tokens per grade in the compact summary (aids text), measured


def sec_name(x: int) -> str:
    s = ""
    x += 1
    while x:
        x, r = divmod(x - 1, 26)
        s = chr(65 + r) + s
    return s


class FirnLongState(LongState):
    _MUT = ("know", "score", "unused", "cq", "owner", "net", "rs", "rope", "probes", "hpos")
    _LOGS2 = ("seen", "priv", "rstart")
    _DICT = ("flag",)
    TOK_RATIO = 1.82          # Qwen2.5 tokens per chars/4 of the log (measured on a load-1 game)

    # ------------------------------------------------------------ setup
    def _setup(self):
        self.C = g = type(self.get_game())
        self.G = G = geo(g.N)
        self.NP = G.NP
        self.MASK = (1 << G.NP) - 1
        self.rnd = -1
        self.hol = 0                          # bit x*NP + k: pair k of section x is Hollow
        self.pubk = 0                         # grades shown to both players (ropes)
        self.know = [0, 0]
        self.seen = [Log(), Log()]            # (log index, fact id)
        self.priv = [Log(), Log()]            # private lines: (li, hist idx tuple, kind, data)
        self.rstart = [Log(), Log()]          # log index of each round's opening line, per player
        self.hpos = []                        # hist index of the first Hollow draw of each section
        self.score = [0, 0]
        self.unused = [0, 0]
        self.svx = -1                         # section of the survey being drawn
        self.svp = ()                         # pairs drawn so far for it
        self.svh = ()                         # their hist indices
        self.firmH = G.allH
        self.firmV = G.allV
        cq = []
        for x in range(g.SECTIONS):
            cq += [("h", x)] * g.HOLLOW
        for x in range(g.SECTIONS):
            for p in (0, 1):
                cq += [("p", p, x)] * g.SURVEY0
        self.cq = cq
        self._clear_board()
        self.cq += ["c"] + [("b", i) for i in range(len(VALUES))]

    def _clear_board(self):
        g = self.C
        self.owner = [-1] * self.G.NE
        self.fH = self.G.allH
        self.fV = self.G.allV
        self.net = [0, 0]
        self.camp = [-1, -1]
        self.beacon = {}
        self.flag = {}
        self.rs = [0, 0]
        self.rope = [g.ROPE, g.ROPE]
        self.probes = [g.PROBES, g.PROBES]
        self.passed = False
        self.to_move = -1
        self.tn = 0

    def section(self, r=None):
        r = self.rnd if r is None else r
        return max(r, 0) % self.C.SECTIONS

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
        if t == "c":
            o = range(len(G.bases))
        elif t[0] == "h":
            base = t[1] * self.NP
            o = [k for k in range(self.NP) if not (self.hol >> (base + k)) & 1]
        elif t[0] == "b":
            o = [i for i, s in enumerate(G.sites) if s not in self.beacon]
        elif t[0] == "x":
            o = range(self.C.SECTIONS)
        else:                                  # survey pair
            o = [k for k in range(self.NP) if k not in self.svp]
        return [(a, 1.0 / len(o)) for a in o]

    def _visible(self, actor, action):
        if actor != CHANCE:
            return (True, True)
        t = self.cq[0]
        if t == "c" or t[0] == "b":
            return (True, True)
        if t[0] == "h":
            return (False, False)
        return (t[1] == 0, t[1] == 1)

    def _refresh_grades(self):
        G = self.G
        h, v = G.allH, G.allV
        b = (self.hol >> (self.section() * self.NP)) & self.MASK
        while b:
            low = b & -b
            k = low.bit_length() - 1
            h &= ~G.posH[k]
            v &= ~G.posV[k]
            b ^= low
        self.firmH, self.firmV = h, v

    def _take(self, e, who):
        G = self.G
        self.owner[e] = who
        if e < G.nh:
            self.fH &= ~(1 << G.ends[e][0])
        else:
            self.fV &= ~(1 << G.ends[e][0])

    def _frontier(self, p):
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

    def _legal(self, p):
        if self.rope[p] <= 0:
            return [2 * self.G.NE]
        G = self.G
        es = self._ropeable(p)
        out = list(es)
        if self.probes[p] > 0:
            out += [G.NE + e for e in es if G.pos_of[e] >= 0]
        out.append(2 * G.NE)
        return out

    # ------------------------------------------------------------ knowledge
    def _fid(self, x, k):
        return x * self.NP + k

    def _learn(self, p, fid, li=None):
        self.know[p] |= 1 << fid
        self.seen[p].append((len(self._obs[p]) if li is None else li, fid))

    def _grade(self, fid):
        return "Hollow" if (self.hol >> fid) & 1 else "Firm"

    def _survey_data(self, label, x, pairs):
        return ("s", label, x, pairs, tuple((self.hol >> self._fid(x, k)) & 1 for k in pairs))

    def _probe_data(self, tag, e, fid):
        return ("p", tag, e, fid, (self.hol >> fid) & 1)

    def _render(self, d):
        if d[0] == "s":
            _, label, x, pairs, hb = d
            parts = ", ".join(f"pair {k + 1} is {'Hollow' if h else 'Firm'}" for k, h in zip(pairs, hb))
            return f"{label} (private): section {sec_name(x)}: {parts}."
        _, tag, e, fid, h = d
        G = self.G
        return f"{tag} You probe {G.ename(e)}: {G.pname(G.pos_of[e])} is {'Hollow' if h else 'Firm'}."

    # ------------------------------------------------------------ dynamics
    def _do(self, actor, a):
        if actor == CHANCE:
            return self._do_chance(a)
        G = self.G
        p, opp = actor, 1 - actor
        self.tn += 1
        tag = f"R{self.rnd + 1} T{self.tn}:"
        x = self.section()
        if a == 2 * G.NE:
            self.emit(None, f"{tag} Player {p} passes.")
            if self.passed:
                return self._end_round("two consecutive passes")
            self.passed = True
            return self._next_turn(p)
        self.passed = False
        if a >= G.NE:
            e = a - G.NE
            fid = self._fid(x, G.pos_of[e])
            self.probes[p] -= 1
            self.priv[p].append((len(self._obs[p]), (), "p", (tag, e, fid)))
            self._learn(p, fid)
            d = self._probe_data(tag, e, fid)
            self.emit(p, self._render(d), d)
            self.emit(opp, f"{tag} Player {p} probes {G.ename(e)} (result private to them).")
            return self._next_turn(p)
        self.rope[p] -= 1
        k = G.pos_of[a]
        fid = self._fid(x, k) if k >= 0 else -1
        if fid >= 0:
            self._learn(0, fid)
            self._learn(1, fid)
            self.pubk |= 1 << fid
        if fid >= 0 and (self.hol >> fid) & 1:
            m = G.mirror[a]
            self._take(a, 2)
            self._take(m, 2)
            self.emit(None, f"{tag} Player {p} ropes {G.ename(a)}: Hollow! It and its mirror {G.ename(m)} "
                            f"collapse for the rest of the round.")
            return self._next_turn(p)
        self._take(a, p)
        u, v = G.ends[a]
        new = v if (self.net[p] >> u) & 1 else u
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
        for q in (1 - p, p):
            if self._can_act(q):
                self.to_move = q
                return
        self._end_round("nobody can continue")

    def _do_chance(self, a):
        G = self.G
        t = self.cq.pop(0)
        hi = len(self._hist)                   # index this chance outcome will get in the history
        if t == "c":
            self.rnd += 1
            c = G.bases[a]
            self.camp = [c, G.mir(c)]
            self.net = [1 << c, 1 << G.mir(c)]
            self.beacon = {G.centre: CENTRE}
            self._refresh_grades()
        elif t[0] == "h":
            x = t[1]
            if len(self.hpos) == x:
                self.hpos.append(hi)
            self.hol |= 1 << self._fid(x, a)
        elif t[0] == "b":
            s = G.sites[a]
            v = VALUES[t[1]]
            self.beacon = {**self.beacon, s: v, G.mir(s): v}
        elif t[0] == "x":
            self.svx = a
            self.svh = (hi,)
        else:                                   # ("p", player, section or None)
            p = t[1]
            if t[2] is not None and not self.svp:
                self.svx = t[2]
                self.svh = (-1,)
            self.svp += (a,)
            self.svh += (hi,)
            if len(self.svp) == (self.C.SURVEY0 if t[2] is not None else self.C.SURVEY):
                x, pairs = self.svx, self.svp
                label = "Setup survey" if t[2] is not None else f"Survey before round {self.rnd + 2}"
                li = len(self._obs[p])
                self.priv[p].append((li, self.svh, "s", (label, x, pairs, t[2] is None)))
                for k in pairs:
                    self._learn(p, self._fid(x, k), li)
                d = self._survey_data(label, x, pairs)
                self.emit(p, self._render(d), d)
                self.svx, self.svp, self.svh = -1, (), ()
        if not self.cq and self.rnd >= 0 and self.to_move < 0:
            self.to_move = self.rnd % 2
            bs = ", ".join(f"{G.sname(s)}={v}" for s, v in sorted(self.beacon.items(), key=lambda z: (-z[1], z[0])))
            x = self.section()
            visit = self.rnd // self.C.SECTIONS + 1
            for p in (0, 1):
                self.rstart[p].append(len(self._obs[p]))
            self.emit(None, f"Round {self.rnd + 1} of {self.C.ROUNDS} begins on section {sec_name(x)} "
                            f"(visit {visit} of {self.C.VISITS}). Camps: Player 0 {G.sname(self.camp[0])}, "
                            f"Player 1 {G.sname(self.camp[1])}. Beacons: {bs}. Player {self.to_move} moves first.")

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
        g = self.C
        for p in (0, 1):
            self.cq += [("x", p)] + [("p", p, None)] * g.SURVEY
        self.cq += ["c"] + [("b", i) for i in range(len(VALUES))]

    # ------------------------------------------------------------ scoring
    def _returns(self):
        d = self.score[0] - self.score[1] or self.unused[0] - self.unused[1]
        return [0.0, 0.0] if d == 0 else ([1.0, -1.0] if d > 0 else [-1.0, 1.0])

    def _dist(self, p):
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
        if not self.cq and 0 <= self.rnd < g.ROUNDS:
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
        if self.rnd < g.ROUNDS - 1:       # knowledge is worth something while rounds remain
            h += 0.15 * (self.know[0].bit_count() - self.know[1].bit_count()) / g.VISITS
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
        u, v = G.ends[e]
        new = v if (self.net[player] >> u) & 1 else u
        bea = f", reaches beacon worth {self.beacon[new]}" if new in self.beacon and new not in self.flag else ""
        return f"Rope {what}{bea}"

    def aids_text(self, player):
        NP, S = self.NP, self.C.SECTIONS
        rows = []
        for i in range(S):
            x = (self.section() + i) % S
            kb = (self.know[player] >> (x * NP)) & self.MASK
            if not kb:
                continue
            hb = (self.hol >> (x * NP)) & self.MASK
            ho = [k + 1 for k in range(NP) if (kb & hb) >> k & 1]
            fi = [k + 1 for k in range(NP) if (kb & ~hb) >> k & 1]
            rows.append(f"{sec_name(x)}: Hollow {', '.join(map(str, ho)) or '-'}; Firm {', '.join(map(str, fi)) or '-'}")
        return "Grades known to you, by section (current first): " + (" | ".join(rows) or "none") + "."

    def status_text(self, player):
        g = self.C
        G = self.G
        opp = 1 - player
        if self.rnd >= g.ROUNDS and not self.cq:
            return f"Game over. You are Player {player}. Final total: you {self.score[player]}, opponent {self.score[opp]}."
        if self.cq or self.rnd < 0:
            return f"You are Player {player}. The next round is being prepared."
        x = self.section()
        L = [f"You are Player {player}. Round {self.rnd + 1} of {g.ROUNDS}, on section {sec_name(x)} (visit "
             f"{self.rnd // g.SECTIONS + 1} of {g.VISITS}; sections rotate A to {sec_name(g.SECTIONS - 1)}). "
             f"Total before this round: you {self.score[player]}, opponent {self.score[opp]}. This round: you "
             f"{self.rs[player]}, opponent {self.rs[opp]}.",
             f"Left this round: you {self.rope[player]} rope, {self.probes[player]} probes; opponent "
             f"{self.rope[opp]} rope, {self.probes[opp]} probes.",
             "Your turn." if self.to_move == player else "Opponent's turn."]
        if self.passed:
            L.append("The last turn was a pass (another pass ends the round).")
        L.append("Board (station (r,c): row r from the top, column c). C0/C1 camps, Bv beacon worth v, v:k beacon "
                 "flagged by Player k, o station. Edges: --- or | free, =0=/0 and =1=/1 ropes, x collapsed.")
        N = G.N
        glyph = {-1: ("---", "|"), 0: ("=0=", "0"), 1: ("=1=", "1"), 2: (" x ", "x")}

        def tk(s):
            if s in self.camp:
                return f"C{self.camp.index(s)} "
            if s in self.beacon:
                return f"B{self.beacon[s]} " if s not in self.flag else f"{self.beacon[s]}:{self.flag[s]}"
            return " o "
        for r in range(N):
            row = f"r{r} "
            for c in range(N):
                s = r * N + c
                row += tk(s)
                if c < N - 1:
                    row += glyph[self.owner[G.idx[(s, s + 1)]]][0]
            L.append(row.rstrip())
            if r < N - 1:
                L.append(("    " + "     ".join(glyph[self.owner[G.idx[(r * N + c, r * N + c + N)]]][1]
                                                  for c in range(N))).rstrip())
        if self.memory_aids:
            L.append(self.aids_text(player))
        return "\n".join(L)

    # ------------------------------------------------------------ memory views
    def facts(self, p):
        NP = self.NP
        return [(li, fid, FACT_COST, fid // NP) for li, fid in self.seen[p]]

    def fact_cost(self, fid):
        return FACT_COST

    def known_all(self, p):
        return self.know[p]

    def starts(self, p):
        return self.rstart[p].tolist()

    def next_use(self, item, t):
        return t + (item - t) % self.C.SECTIONS

    def board_facts(self):
        """Grades the current board shows (ropes are Firm, collapsed edges Hollow)."""
        G = self.G
        x = self.section()
        known = 0
        if self.rnd < 0 or self.rnd >= self.C.ROUNDS:
            return 0
        for e, ow in enumerate(self.owner):
            if ow != -1 and G.pos_of[e] >= 0:
                known |= 1 << self._fid(x, G.pos_of[e])
        return known

    def memory_view(self, p, mode):
        if mode is None:
            return self.know[p]
        if mode[0] == "s":
            fs = self.summary_facts(p, mode[1])
        else:
            cut = self._window_cut(p, mode)
            fs = [fid for li, fid in self.seen[p] if li >= cut]
        known = 0
        for f in fs:
            known |= 1 << f
        return known | self.board_facts()

    def forgetting_options(self, p):
        """{action: (kind, log index where the fact was last shown)} for the legal moves that p's own
        log proves wrong: roping an edge of a pair it has seen to be Hollow ("rope"), or probing a pair
        whose grade it already knows ("probe"). Grades the current board shows are excluded (no memory
        needed for them). A full-memory player can still choose such a move on purpose (rarely), so it
        gives the floor."""
        G = self.G
        if self.is_terminal() or self.cq or self.rnd < 0:
            return {}
        x = self.section()
        shown = self.board_facts()
        out = {}
        last = None
        for a in self.legal_actions():
            if a == 2 * G.NE:
                continue
            k = G.pos_of[a % G.NE]
            if k < 0:
                continue
            fid = self._fid(x, k)
            if not (self.know[p] >> fid) & 1 or (shown >> fid) & 1:
                continue
            kind = "probe" if a >= G.NE else ("rope" if (self.hol >> fid) & 1 else None)
            if kind:
                if last is None:
                    last = {f: li for li, f in self.seen[p]}
                out[a] = (kind, last[fid])
        return out

    def remembered(self, p, k):
        return self.memory_view(p, None if k is None else ("k", k))

    # ------------------------------------------------------------ determinization
    def _prepare(self, known):
        """Per section: (base, known Hollow pairs, unknown pairs, Hollow pairs still to place)."""
        c = self.__dict__.get("_prep")
        if c is not None and c[0] == known:
            return c[1]
        NP, H = self.NP, self.C.HOLLOW
        out = []
        for x in range(self.C.SECTIONS):
            base = x * NP
            kb = (known >> base) & self.MASK
            hb = (self.hol >> base) & self.MASK
            fixed = [k for k in range(NP) if (kb & hb) >> k & 1]
            free = [k for k in range(NP) if not (kb >> k) & 1]
            out.append((base, fixed, free, H - len(fixed)))
        self.__dict__["_prep"] = (known, out)
        return out

    def world(self, player, rng, known):
        """A world consistent with the current position and the grades in `known`. The opponent's
        surveys are redrawn and its private observations rewritten (texts re-rendered lazily); its
        fact list `seen` is left as it was (nothing in a search reads it; `know` is updated)."""
        NP, S = self.NP, self.C.SECTIONS
        w = self.clone()
        hsub = {}
        hol = 0
        hpos = self.hpos
        for x, (base, fixed, free, need) in enumerate(self._prepare(known)):
            new = fixed + rng.sample(free, need)
            rng.shuffle(new)
            h0 = hpos[x]
            for i, k in enumerate(new):
                hsub[h0 + i] = k
                hol |= 1 << (base + k)
        w.hol = hol
        w._refresh_grades()
        o = 1 - player
        pv, newd = [], {}
        kn = self.pubk
        for li, hidx, kind, data in self.priv[o]:
            if kind == "s":
                label, x, pairs, rx = data
                if rx:
                    x = rng.randrange(S)
                    hsub[hidx[0]] = x
                pairs = tuple(rng.sample(range(NP), len(pairs)))
                for hh, k in zip(hidx[1:], pairs):
                    hsub[hh] = k
                newd[li] = w._survey_data(label, x, pairs)
                for k in pairs:
                    kn |= 1 << (x * NP + k)
                pv.append((li, hidx, kind, (label, x, pairs, rx)))
            else:
                tag, e, fid = data
                newd[li] = w._probe_data(tag, e, fid)
                kn |= 1 << fid
                pv.append((li, hidx, kind, data))
        w.priv[o] = Log(tuple(pv))
        w.know[o] = kn
        w._rewrite_private(o, [(li, newd.get(li, d)) for li, d in self._pd[o]], hsub)
        return w

    def _fast_resample(self, player, rng):
        if self.rnd < 0 or not self.hpos or len(self.hpos) < self.C.SECTIONS:
            return None
        return self.world(player, rng, self.know[player])

    def resample_forgetful(self, player, rng, k):
        return self.world(player, rng, self.remembered(player, k))


_RULES = (Path(__file__).parent / "rules" / "firn_long.md").read_text(encoding="utf-8")


class FirnLongGame(SCGame):
    N = 7
    SECTIONS = 9
    VISITS = 4
    HOLLOW = 10
    SURVEY0 = 2
    SURVEY = 2
    ROPE = 11
    PROBES = 2
    STATE_CLS = FirnLongState

    @classmethod
    def finish(cls):
        G = geo(cls.N)
        cls.ROUNDS = cls.SECTIONS * cls.VISITS
        cls.NUM_DISTINCT_ACTIONS = 2 * G.NE + 1
        cls.MAX_CHANCE_OUTCOMES = max(G.NP, len(G.sites), 8, cls.SECTIONS)
        cls.MAX_GAME_LENGTH = cls.ROUNDS * (4 * (cls.ROPE + cls.PROBES) + 2)
        cls.RULES = _RULES.format(N=cls.N, M=cls.N - 1, EDGES=G.NE, PAIRS=G.NP, HOLLOW=cls.HOLLOW,
                                  FIRM=G.NP - cls.HOLLOW, ROUNDS=cls.ROUNDS, S0=cls.SURVEY0, S1=cls.SURVEY,
                                  ROPE=cls.ROPE, PROBES=cls.PROBES, MID=cls.N // 2, SECTIONS=cls.SECTIONS,
                                  LAST=sec_name(cls.SECTIONS - 1), VISITS=cls.VISITS)
        return cls


def _level(lv, **kw):
    return type(f"FirnLongGame{lv}", (FirnLongGame,), {"SHORT_NAME": f"firn_long_{lv}",
                                                        "LONG_NAME": f"Firn Line long form (load {lv})", **kw}).finish()


# Calibrated on search self-play (16 Dec probe: 36 rounds gave 745 decisions, 26.4k Qwen tokens):
# about 0.73k Qwen tokens and 21 decisions per round.
LEVELS = {
    1: _level(1, SECTIONS=12, VISITS=4),     # 48 rounds, ~35k tokens, ~1,000 decisions
    2: _level(2, SECTIONS=19, VISITS=5),     # 95 rounds, ~69k tokens, ~2,000 decisions
    3: _level(3, SECTIONS=36, VISITS=5),     # 180 rounds, ~131k tokens, ~3,800 decisions
}
