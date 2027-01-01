"""Hearsay Hustings (batch-4 memory design cand4_17), v0.2 long game.

Two candidates for mayor plant secret tales and slurs in a village. Rumours relay neighbour to neighbour
by a recency rule, each villager's vote depends on which tales it heard from how many trusted tellers,
and a slur gives its hearer a grudge that cuts every telling by the slurred neighbour. Village matters
come back into the air season after season. See rules/hearsay_hustings.md.

Judge's revision (the one documented revision): a planted tale's content (matter and weight) is no
longer revealed at the end of its season; it stays hidden until its matter is next in the air, and is
revealed at the start of that season (when the matters are drawn, before anybody moves). Slurs have no
matter: they are still revealed at the end of their season (a slur's grudge acts on every later
election, so hiding its target for long would leave every later vote depending on it; see below).
Fate noise is reduced: one Fate meeting after every second turn (the design had one after every turn).

Changes needed for the long form / the framework (not the core):
* The card type is public: plant lines say "tale R3b" or "slur R3x" (the design hides matter, weight
  and target; its hidden-information list does not hide the type). Tale plants are action ids that
  name the card (matter slot, weight); slurs are planted by deal slot.
* First impression: the villager's earliest trusted telling among all tales on in-air matters counts
  once more (the design: earliest per matter). With this rule an election depends on the current
  season's tales only through their weights, so the votes (announced while those tales stay hidden)
  constrain only a weight vector, which the full-memory sampler enumerates exactly (<= 3^6 vectors).
* Start square (design-stage seat-balance change, 1 Jan 2027): both agents start on the same villager,
  the first villager of highest degree (a hub). The design put Red on villager 1 and Blue on villager V;
  the first build used villager 1 and the middle villager; with those the first player scored 0.75 at
  load 0 in the screen. A shared start leaves move order (alternating by season) and komi as the only
  asymmetries. Self-play with the shared start (seat 0 score): load 0, gmcts:50, 0.43 (n 70, two seed
  blocks 0.30 and 0.60); load 1, lfmcts:20:all, 0.50 (n 12). Komi left at 1 (season margins swing by
  tens of votes at load 0 and ~150 at load 1, so komi is not the lever). One published map per load (generated with a fixed seed).
* Seasons, turns, villagers and matters recalibrated per load to 32k / 64k / 128k Qwen tokens.

Memory model (coordinator's options; option (b) chosen)
-------------------------------------------------------
(a) Forgetful worlds rebuild heard lists / grudges from the tellings the player still remembers.
    Rejected: a world that drops forgotten tellings is not a draw from any sensible posterior (it
    believes forgotten villagers heard nothing, so search plans against a village that does not
    exist), its summary would have to hold thousands of telling facts in a language that cannot express
    the aggregates a real note would keep (stance per villager), and rebuilding relay stacks per view
    costs O(all tellings).
(b) Only hidden values are facts (chosen): tale contents (matter, weight) and slur targets, which are
    chance outcomes (deals), plus the constraints a Listen report or a season-start airing puts on
    them. Worlds keep the public telling structure under every condition and redraw every content
    the player does not hold, so a k0 world knows who told which id to whom and in what order, but
    not what any id says or whom any slur names: it cannot tell which old tellings count now (that
    depends on the matters of old tales), how much they weigh, or where the grudges are (they depend
    on slur targets; grudges are recomputed from the drawn targets). Honest and exact; the measured
    memory dependence is a LOWER BOUND on what a reader of the text log needs (it must also remember
    the tellings, the in-air history and the vote record, which k0 worlds keep).

Facts (per player): content of id X (own plant line; reveal at the matter's next airing; slur reveal at
season end; a Listen report naming X); ("x", X, m): tale X is not on matter m (a Listen report: tales
heard before the named one, or all if "none"); ("a", s): the airing at the start of season s (every
older tale not revealed then is not on a newly aired matter; exact: matter not in air(s) minus the
matters aired in between); ("g", v, t, g, s): a Listen's grudge report.
Not facts (worlds keep them): every walk, plant id, meeting, Fate draw, household, the in-air history,
votes and scores.

Samplers
--------
Tales, per (season, owner) deck of 9 cards (3 in-air matters x weights 1-3): unknown planted tales get
distinct cards, each from its allowed matters; cards of known tales of the group (and the player's
own hand, in the current season) are occupied. Full memory also enforces the season's votes: the
opponent's weight vector must reproduce every villager's vote given everything else (exact, numpy over
<= 729 vectors, computed from linear rows recorded at the election). Exact uniform sampling: weight
vectors weighted by their number of matter assignments (product over weight values of small injective
counts). The opponent's unplanted hand (current season) and discarded cards (past seasons) are drawn
uniformly from the remaining cards.
Slurs: the opponent's planted slurs of the current season are enumerated jointly (<= V*(V-1)) under the
held grudge reports of this season (replaying the slur hearings at the listened villager). Forgetful
views: a grudge report is enforced only if every other slur heard there before it has a held target;
otherwise it is dropped (documented approximation: the forgetful player loses such a report), and
grudge reports of past seasons are never enforced (under full memory they are implied by the revealed
targets). Votes are not facts of forgetful views (forgetful worlds need not reproduce past elections).
Every other unknown slur target is uniform (distinct within its deal, not the villager it was planted
at). Full-memory worlds are real game histories: the opponent's deals (chance outcomes), tale plant
action ids and private lines (deal, plants, Listen reports, recomputed from snapshots) are rewritten.
Forgetful worlds rewrite the opponent's deals, plants and this season's Listen lines, and keep its
Listen lines of past seasons as they were (they only enter the opponent's information-state key).

next_use (summary): no public schedule exists (matters are drawn by chance). Proxy: facts about a matter
in the air now are needed now, others later (all off-air matters are alike); slur targets always now;
a season's airing fact now in that season, later after; grudge reports only in their season. Ties
oldest first.

Action ids: 0-4 walk to neighbour slot j; 5-13 plant tale card c (c = 3 * matter slot + weight - 1,
matter slots in the season's in-air order); 14-15 plant slur of deal slot k; 16 Gather; 17 Listen.
Chance: households (3), in-air matters (index into the remaining matters), tale deal (index into the
remaining deck), slur target (index into the remaining villagers), Fate villager (V), Fate neighbour
slot (degree).
"""

from __future__ import annotations

import bisect
import heapq
import itertools
import random
from pathlib import Path

import numpy as np
import pyspiel

from membench.games.longbase import Log, LongState
from scbench.games.base import SCGame

CHANCE = pyspiel.PlayerId.CHANCE
WALK0, TALE0, SLUR0, GATHER, LISTEN = 0, 5, 14, 16, 17
NUM_ACTIONS = 18
TALES, SLURS = 6, 2
SIDE = ("Red", "Blue")
LET = "abcdefgh"
INF = 1 << 60
# Qwen2.5 tokens per fact in a compact summary (measured on strings like "R3b=Mill2, ").
COST_T, COST_S, COST_X, COST_A, COST_G = 6.0, 5.0, 6.0, 5.0, 7.0

VNAMES = ("Ada", "Ben", "Cal", "Dot", "Eli", "Fay", "Gus", "Hal", "Ivy", "Jon", "Kit", "Lou",
          "Max", "Ned", "Ora", "Pam", "Roy", "Sue", "Tom", "Una", "Vic", "Wes", "Yan", "Zoe")
MNAMES = ("Well", "Mill", "Bridge", "School", "Fair", "Toll", "Ferry", "Bell", "Orchard", "Graves")

_CACHE = {}


def _cached(key, fn):
    v = _CACHE.get(key)
    if v is None:
        if len(_CACHE) > 40000:
            _CACHE.clear()
        v = _CACHE[key] = fn()
    return v


def make_map(V, seed):
    """Published village map: a ring plus chords, degrees 2-5, four hubs of degree 5."""
    rng = random.Random(seed)
    adj = [set() for _ in range(V)]
    for i in range(V):
        adj[i].add((i + 1) % V)
        adj[(i + 1) % V].add(i)
    hubs = [(V * k) // 8 + 1 for k in (0, 2, 4, 6)]
    cap = [5 if v in hubs else rng.choice((3, 3, 4)) for v in range(V)]
    for h in hubs:
        cands = [v for v in range(V) if v != h and v not in adj[h]]
        rng.shuffle(cands)
        for v in cands:
            if len(adj[h]) >= cap[h]:
                break
            if len(adj[v]) < cap[v]:
                adj[h].add(v)
                adj[v].add(h)
    pairs = [(u, v) for u in range(V) for v in range(u + 1, V) if v not in adj[u]]
    rng.shuffle(pairs)
    for u, v in pairs:
        if len(adj[u]) < cap[u] and len(adj[v]) < cap[v] and rng.random() < 0.5:
            adj[u].add(v)
            adj[v].add(u)
    return tuple(tuple(sorted(a)) for a in adj)


def _valid_weights(ids, rows):
    """Weight vectors (1-3 per id) that reproduce every villager's vote sign (rows: (c, a, sign))."""
    k = len(ids)
    if k == 0:
        return frozenset([()])
    W = np.array(list(itertools.product((1, 2, 3), repeat=k)), dtype=np.int64)
    ok = np.ones(len(W), dtype=bool)
    for x in (1, 2, 3):
        ok &= (W == x).sum(1) <= 3
    if rows:
        A = np.array([r[1] for r in rows], dtype=np.int64).T          # k x V
        c = np.array([r[0] for r in rows], dtype=np.int64)
        sg = np.array([r[2] for r in rows], dtype=np.int64)
        ok &= (np.sign(W @ A + c) == sg).all(1)
    return frozenset(map(tuple, W[ok].tolist()))


def _group_table(nu, allowed, occupied, wsets):
    """Exact table for one deck group. nu unknown tales, allowed[i] = matter slots allowed, occupied =
    frozenset of cells taken, wsets = iterable of weight vectors (len nu). Returns (cum counts, entries)
    with entries (wvec, per-weight option lists)."""
    memo = {}

    def options(x, idxs):
        key = (x, idxs)
        r = memo.get(key)
        if r is None:
            r = []
            for perm in itertools.permutations(range(3), len(idxs)):
                if all(perm[j] in allowed[i] and perm[j] * 3 + x - 1 not in occupied for j, i in enumerate(idxs)):
                    r.append(perm)
            memo[key] = r
        return r

    cum, ents, tot = [], [], 0
    for wv in wsets:
        groups = []
        cnt = 1
        for x in (1, 2, 3):
            idxs = tuple(i for i in range(nu) if wv[i] == x)
            if idxs:
                op = options(x, idxs)
                cnt *= len(op)
                if not cnt:
                    break
                groups.append((x, idxs, op))
        if cnt:
            tot += cnt
            cum.append(tot)
            ents.append((wv, groups))
    return cum, ents


class View:
    """What a player holds under a memory condition, prepared for fast world drawing."""

    __slots__ = ("mask", "cons", "full", "groups", "slur_enum", "slur_free", "p", "otales", "slurs")

    def __init__(self, mask, cons, full, p):
        self.mask = mask
        self.cons = frozenset(cons)
        self.full = full
        self.p = p
        self.groups = []
        self.slur_enum = None
        self.slur_free = []
        self.otales = {}           # season -> the opponent's planted tales
        self.slurs = {}            # (season, owner) -> planted slurs


class HearsayState(LongState):
    _MUT = ("cq", "pos", "score", "hand_t", "hand_s", "rec", "tel", "sh", "grudge", "st", "fi", "done",
            "lasthear")
    _LOGS = ("cons",)
    _LOGS2 = ("seen", "priv", "sstart")
    TOK_RATIO = 1.0

    # ------------------------------------------------------------ setup
    def _setup(self):
        self.C = g = type(self.get_game())
        self.TOK_RATIO = g.TOK_RATIO_G
        V = g.V
        self.hh = ()
        self.season = -1
        self.turn = 0
        self.mover = 0
        self.inair = ()
        self.airs = ()
        self.airp = ()
        self.rv_at = ()
        self.pos = [g.START[0], g.START[1]]
        self.score = [0, 0]
        self.hand_t = [(), ()]
        self.hand_s = [(), ()]
        self.dk = ()
        self.dh = ()
        self.dtg = ()
        self.cards = ()          # (owner, season, kind 0 tale / 1 slur, slot or cell, villager, label, hist idx)
        self.cont = ()           # tale: matter * 4 + weight; slur: target
        self.revealed = 0
        self.counted = ()
        self.cval = ()             # (id, signed weight) of the counted tales
        self.nplant = (0, 0)
        self.rec = [()] * V      # ids by recency (most recent first)
        self.tel = [{}] * V      # id -> ((time, teller), ...); dicts are never changed in place
        self.sh = [()] * V       # slur hearings (time, id, teller)
        self.grudge = [-1] * V
        self.st = [0] * V
        self.fi = [False] * V
        self.done = [0] * g.NE   # per edge: bitmask of ids that crossed it
        self.lasthear = [-1] * V
        self.clk = 0
        self.fatev = -1
        self.elog = ()
        self.cons = Log()
        self.seen = [Log(), Log()]
        self.priv = [Log(), Log()]
        self.sstart = [Log(), Log()]
        self.cq = [("h",)] * V
        # memo of sorted Listen snapshots, keyed by log index; shared by every clone of this
        # history on purpose (it is derived from public telling data only, never game state)
        self._lmemo = {}
        self._own = set()          # villagers whose tel dict this state may change in place

    def clone(self):
        new = LongState.clone(self)
        new._own = set()
        self._own = set()          # the dicts are shared with the clone from now on
        return new

    # ------------------------------------------------------------ helpers
    def vn(self, v):
        return self.C.VN[v]

    def label(self, X):
        return self.cards[X][5]

    def cell_text(self, s, c):
        return f"{MNAMES[self.airs[s][c // 3]]} {c % 3 + 1}"

    def content_text(self, X):
        c = self.cont[X]
        if self.cards[X][2] == 0:
            return f"{MNAMES[c >> 2]} {c & 3}"
        return f"naming {self.vn(c)}"

    # ------------------------------------------------------------ structure
    def _cur_player(self):
        if self.cq:
            return CHANCE
        if self.season >= self.C.S:
            return pyspiel.PlayerId.TERMINAL
        return self.mover

    def _chance(self):
        k = self.cq[0][0]
        g = self.C
        if k == "h":
            n = 3
        elif k == "m":
            n = g.M - len(self.airp)
        elif k == "t":
            n = len(self.dk)
        elif k == "s":
            n = g.V - len(self.dtg)
        elif k == "f":
            n = g.V
        else:
            n = len(g.NB[self.fatev])
        p = 1.0 / n
        return [(a, p) for a in range(n)]

    def _visible(self, actor, action):
        if actor == CHANCE:
            t = self.cq[0]
            if t[0] in ("t", "s"):
                return (t[1] == 0, t[1] == 1)
            return (True, True)
        if TALE0 <= action < SLUR0:
            return (actor == 0, actor == 1)
        return (True, True)

    def _legal(self, p):
        v = self.pos[p]
        acts = [WALK0 + j for j in range(len(self.C.NB[v]))]
        acts += [TALE0 + c for c in self.hand_t[p]]
        acts += [SLUR0 + k for k, tg in self.hand_s[p] if tg != v]
        acts += [GATHER, LISTEN]
        return acts

    # ------------------------------------------------------------ hearing
    def _hear(self, v, X, teller):
        t = self.clk
        self.clk = t + 1
        d = self.tel[v]
        prev = d.get(X, ())
        if v not in self._own:             # copy-on-write: this state's dicts since its last clone
            d = dict(d)
            self.tel[v] = d
            self._own.add(v)
        d[X] = prev + ((t, teller),)
        r = self.rec[v]
        if prev:
            i = r.index(X)
            self.rec[v] = (X,) + r[:i] + r[i + 1:]
        else:
            self.rec[v] = (X,) + r
        self.lasthear[v] = t
        card = self.cards[X]
        g = self.grudge[v]
        if card[2] == 1:
            self.sh[v] = self.sh[v] + ((t, X, teller),)
            tg = self.cont[X]
            if teller != g and tg != v and tg != g:
                self.grudge[v] = tg
                self._restance(v)
        elif teller != g:
            c = self.cont[X]
            if (c >> 2) in self.inair:
                val = (c & 3) * (1 - 2 * card[0])
                n = 0
                for _, te in prev:
                    if te != g:
                        n += 1
                if n < 3:
                    self.st[v] += val
                if not self.fi[v]:
                    self.fi[v] = True
                    self.st[v] += val

    def _restance(self, v):
        g = self.grudge[v]
        get = self.tel[v].get
        s, ft, fv = 0, INF, 0
        for X, val in self.cval:
            tl = get(X)
            if tl is None:
                continue
            if g < 0:
                n, f = len(tl), tl[0][0]
            else:
                n, f = 0, INF
                for t, te in tl:
                    if te != g:
                        if not n:
                            f = t
                        n += 1
            if n:
                s += val * (3 if n > 3 else n)
                if f < ft:
                    ft, fv = f, val
        self.st[v] = s + fv
        self.fi[v] = ft < INF

    def _set_cval(self):
        self.cval = tuple((X, (self.cont[X] & 3) * (1 - 2 * self.cards[X][0])) for X in self.counted)

    def _pick(self, a, d):
        for X in self.rec[a]:
            if not (d >> X) & 1:
                return X
        return -1

    def _meet(self, u, w):
        """u and w meet; returns the text of what each heard."""
        e = self.C.E[(u, w) if u < w else (w, u)]
        d = self.done[e]
        x = self._pick(u, d)
        y = self._pick(w, d)
        parts = []
        if x >= 0:
            self._hear(w, x, u)
            d |= 1 << x
            if not self._nolog:
                parts.append(f"{self.vn(w)} hears {self.label(x)}")
        if y >= 0:
            self._hear(u, y, w)
            d |= 1 << y
            if not self._nolog:
                parts.append(f"{self.vn(u)} hears {self.label(y)}")
        self.done[e] = d
        if self._nolog:
            return ""
        return ", ".join(parts) if parts else "nothing"

    # ------------------------------------------------------------ rendering
    def _render(self, d):
        k = d[0]
        if k == "D":
            _, s, cells, tgs = d
            return (f"Your deal for season {s + 1} (private): tales "
                    + ", ".join(self.cell_text(s, c) for c in cells)
                    + "; slurs naming " + ", ".join(self.vn(t) for t in tgs) + ".")
        if k == "PT":
            _, turn, X, m, w, v = d
            return f"T{turn} You plant tale {self.label(X)} ({MNAMES[m]} {w}) at {self.vn(v)}."
        if k == "PS":
            _, turn, X, tg, v = d
            return f"T{turn} You plant slur {self.label(X)} (naming {self.vn(tg)}) at {self.vn(v)}."
        _, turn, v, rep, g = d
        parts = [f"{MNAMES[m]} " + (f"{self.label(X)} weight {w}" if X >= 0 else "none") for m, X, w in rep]
        gr = f"grudge {self.vn(g)}" if g >= 0 else "no grudge"
        return f"T{turn} You listen at {self.vn(v)}: " + "; ".join(parts) + f"; {gr}."

    # ------------------------------------------------------------ dynamics
    def _do(self, actor, a):
        if actor == CHANCE:
            return self._do_chance(a)
        p, o = actor, 1 - actor
        g = self.C
        v = self.pos[p]
        tag = f"T{self.turn}"
        if a < TALE0:
            w = g.NB[v][a - WALK0]
            self.pos[p] = w
            self.emit(None, f"{tag} {SIDE[p]} walks to {self.vn(w)}.")
        elif a < GATHER:
            self._plant(p, a, v, tag)
        elif a == GATHER:
            parts = []
            for w in g.NB[v]:
                txt = self._meet(v, w)
                parts.append(f"{self.vn(w)}: {txt}")
            if not self._nolog:
                self.emit(None, f"{tag} {SIDE[p]} gathers at {self.vn(v)}: " + "; ".join(parts) + ".")
        else:
            self._listen(p, v, tag)
        self.turn += 1
        self.mover = o
        if (self.turn - 1) % 2 == 0:
            self.cq.append(("f",))
        else:
            self._check_end()

    def _plant(self, p, a, v, tag):
        s = self.season
        k = self.nplant[p]
        lab = f"{'RB'[p]}{s + 1}{LET[k]}"
        X = len(self.cards)
        hi = len(self._hist)
        if a < SLUR0:
            c = a - TALE0
            m, w = self.inair[c // 3], c % 3 + 1
            self.cont = self.cont + (m * 4 + w,)
            self.cards = self.cards + ((p, s, 0, c, v, lab, hi),)
            ht = list(self.hand_t[p])
            ht.remove(c)
            self.hand_t[p] = tuple(ht)
            self.counted = self.counted + (X,)
            self.cval = self.cval + ((X, w * (1 - 2 * p)),)
            d = ("PT", self.turn, X, m, w, v)
            kind = "tale"
        else:
            slot = a - SLUR0
            tg = dict(self.hand_s[p])[slot]
            self.cont = self.cont + (tg,)
            self.cards = self.cards + ((p, s, 1, slot, v, lab, hi),)
            self.hand_s[p] = tuple(x for x in self.hand_s[p] if x[0] != slot)
            d = ("PS", self.turn, X, tg, v)
            kind = "slur"
        np_ = list(self.nplant)
        np_[p] += 1
        self.nplant = tuple(np_)
        self._hear(v, X, self.C.V + p)
        if self._nolog:
            return
        self.emit(1 - p, f"{tag} {SIDE[p]} plants {kind} {lab} at {self.vn(v)}.")
        li = len(self._obs[p])
        self.priv[p].append((li, d[0], (self.turn, X, v), hi))
        self.seen[p].append((li, X))
        self.emit(p, self._render(d), d)

    def _first_trusted(self, tl, g):
        for t, te in tl:
            if te != g:
                return t
        return INF

    def _listen(self, p, v, tag):
        if self._nolog:
            return
        g = self.grudge[v]
        s = self.season
        best = {m: (INF, -1) for m in self.inair}
        snap = []
        heard = []
        for X, tl in self.tel[v].items():
            card = self.cards[X]
            if card[2] != 0:
                continue
            m = self.cont[X] >> 2
            if card[1] == s or m in self.inair:
                snap.append((X, tl))
            f = self._first_trusted(tl, g)
            if f < INF:
                heard.append((f, X))
                if m in self.inair and f < best[m][0]:
                    best[m] = (f, X)
        rep = tuple((m, best[m][1], (self.cont[best[m][1]] & 3) if best[m][1] >= 0 else 0) for m in self.inair)
        d = ("L", self.turn, v, rep, g)
        self.emit(1 - p, f"{tag} {SIDE[p]} listens at {self.vn(v)}.")
        li = len(self._obs[p])
        self.priv[p].append((li, "L", (self.turn, v, self.clk, s, tuple(snap)), None))
        o = 1 - p
        for m, X, _ in rep:
            if X >= 0:
                self.seen[p].append((li, X))
            fx = best[m][0]
            for f, Y in heard:
                cy = self.cards[Y]
                if f < fx and cy[0] == o and cy[1] == s and Y != X:
                    self._add_cons(p, li, ("x", Y, m))
        self._add_cons(p, li, ("g", v, self.clk, g, s))
        self.emit(p, self._render(d), d)

    def _add_cons(self, p, li, c):
        idx = len(self.cons)
        self.cons.append(c)
        self.seen[p].append((li, self.C.MAXID + idx))

    def _check_end(self):
        if self.turn > self.C.T:
            self._election()
            self._start_season()

    def _do_chance(self, a):
        t = self.cq.pop(0)
        k = t[0]
        g = self.C
        hi = len(self._hist)
        if k == "h":
            self.hh = self.hh + (a + 1,)
            if not self.cq:
                self.emit(None, "Households: " + ", ".join(f"{self.vn(v)} {h}" for v, h in enumerate(self.hh)) + ".")
                self._start_season()
        elif k == "m":
            rem = [m for m in range(g.M) if m not in self.airp]
            self.airp = self.airp + (rem[a],)
            if len(self.airp) == 3:
                self._air()
        elif k == "t":
            q = t[1]
            c = self.dk[a]
            self.dk = self.dk[:a] + self.dk[a + 1:]
            self.hand_t[q] = tuple(sorted(self.hand_t[q] + (c,)))
            self.dh = self.dh + (hi,)
        elif k == "s":
            q = t[1]
            rem = [v for v in range(g.V) if v not in self.dtg]
            self.dtg = self.dtg + (rem[a],)
            self.dh = self.dh + (hi,)
            if len(self.dtg) == SLURS:
                self.hand_s[q] = ((0, self.dtg[0]), (1, self.dtg[1]))
                if not self._nolog:
                    d = ("D", self.season, self.hand_t[q], self.dtg)
                    li = len(self._obs[q])
                    self.priv[q].append((li, "D", (self.season,), self.dh))
                    self.emit(q, self._render(d), d)
                self.dk = tuple(range(9))
                self.dh = ()
                self.dtg = ()
                if q == 1:
                    self.turn = 1
                    self.mover = self.season % 2
        elif k == "f":
            self.fatev = a
            self.cq.insert(0, ("g",))
        else:
            u = self.fatev
            w = g.NB[u][a]
            self.fatev = -1
            txt = self._meet(u, w)
            if not self._nolog:
                self.emit(None, f"Fate: {self.vn(u)} meets {self.vn(w)}: {txt}.")
            self._check_end()

    def _start_season(self):
        self.season += 1
        if self.season >= self.C.S:
            self.season = self.C.S
            return
        self.airp = ()
        self.dk = tuple(range(9))
        self.dh = ()
        self.dtg = ()
        self.hand_t = [(), ()]
        self.hand_s = [(), ()]
        self.nplant = (0, 0)
        self.cq += [("m",)] * 3 + [("t", 0)] * TALES + [("s", 0)] * SLURS + [("t", 1)] * TALES + [("s", 1)] * SLURS

    def _air(self):
        s = self.season
        self.inair = air = tuple(sorted(self.airp))
        self.airs = self.airs + (air,)
        rv = []
        old = False
        for X, card in enumerate(self.cards):
            if card[2] == 0:
                old = True
                if not (self.revealed >> X) & 1 and (self.cont[X] >> 2) in air:
                    rv.append(X)
                    self.revealed |= 1 << X
        self.rv_at = self.rv_at + (frozenset(rv),)
        self.counted = tuple(X for X, card in enumerate(self.cards) if card[2] == 0 and (self.cont[X] >> 2) in air)
        self._set_cval()
        for v in range(self.C.V):
            self._restance(v)
        if self._nolog:
            return
        first = s % 2
        txt = (f"Season {s + 1} of {self.C.S}: in the air " + ", ".join(MNAMES[m] for m in air)
               + f"; {SIDE[first]} moves first.")
        if old:
            txt += " Revealed: " + (", ".join(f"{self.label(X)} {self.content_text(X)}" for X in rv) if rv else "none") + "."
        for x in (0, 1):
            li = len(self._obs[x])
            self.sstart[x].append(li)
            for X in rv:
                self.seen[x].append((li, X))
        if old:
            idx = len(self.cons)
            self.cons.append(("a", s))
            for x in (0, 1):
                self.seen[x].append((len(self._obs[x]), self.C.MAXID + idx))
        self.emit(None, txt)

    def _election(self):
        g = self.C
        s = self.season
        second = 1 - s % 2
        gain = [0, 0]
        won = ([], [], [])
        for v in range(g.V):
            x = self.st[v]
            side = 0 if x > 0 else (1 if x < 0 else 2)
            won[side].append(v)
            if side < 2:
                gain[side] += self.hh[v]
        gain[second] += g.KOMI
        self.score[0] += gain[0]
        self.score[1] += gain[1]
        if self._nolog:
            return
        self.elog = self.elog + ((s, self._vote_rows(0), self._vote_rows(1)),)
        sl = [X for X, c in enumerate(self.cards) if c[1] == s and c[2] == 1]

        def names(vs):
            return ", ".join(self.vn(v) for v in vs) if vs else "nobody"
        txt = (f"Election, season {s + 1}: Red wins {names(won[0])}; Blue wins {names(won[1])}; undecided "
               f"{names(won[2])}. Red +{gain[0]}, Blue +{gain[1]} (komi {g.KOMI} to {SIDE[second]}). "
               f"Totals: Red {self.score[0]}, Blue {self.score[1]}.")
        if sl:
            txt += " Slurs revealed: " + ", ".join(f"{self.label(X)} named {self.vn(self.cont[X])}" for X in sl) + "."
        for X in sl:
            self.revealed |= 1 << X
        for x in (0, 1):
            li = len(self._obs[x])
            for X in sl:
                self.seen[x].append((li, X))
        self.emit(None, txt)

    def _vote_rows(self, q):
        """Linear vote rows for observer q: the opponent's tales of this season are the unknowns."""
        o = 1 - q
        s = self.season
        ids = tuple(X for X in self.counted if self.cards[X][0] == o and self.cards[X][1] == s)
        idx = {X: i for i, X in enumerate(ids)}
        rows = []
        for v in range(self.C.V):
            gr = self.grudge[v]
            d = self.tel[v]
            c = 0
            a = [0] * len(ids)
            ft, fx = INF, -1
            for X in self.counted:
                tl = d.get(X)
                if tl is None:
                    continue
                n, f = 0, INF
                for t, te in tl:
                    if te != gr:
                        if not n:
                            f = t
                        n += 1
                if not n:
                    continue
                sg = 1 - 2 * self.cards[X][0]
                mult = 3 if n > 3 else n
                if X in idx:
                    a[idx[X]] += sg * mult
                else:
                    c += sg * mult * (self.cont[X] & 3)
                if f < ft:
                    ft, fx = f, X
            if fx >= 0:
                sg = 1 - 2 * self.cards[fx][0]
                if fx in idx:
                    a[idx[fx]] += sg
                else:
                    c += sg * (self.cont[fx] & 3)
            x = self.st[v]
            rows.append((c, tuple(a), (x > 0) - (x < 0)))
        return ids, tuple(rows)

    # ------------------------------------------------------------ scoring
    def _returns(self):
        sc = self.score
        if sc[0] == sc[1]:
            w = 1 - (self.C.S - 1) % 2           # second mover of the last season
            return [1.0, -1.0] if w == 0 else [-1.0, 1.0]
        return [1.0, -1.0] if sc[0] > sc[1] else [-1.0, 1.0]

    def heuristic(self, player):
        o = 1 - player
        d = float(self.score[player] - self.score[o])
        if self.cq or self.season < 0 or self.season >= self.C.S:
            return d
        sg = 1 - 2 * player
        hh = self.hh
        proj = 0.0
        for v, x in enumerate(self.st):
            x *= sg
            proj += hh[v] * (1.0 if x >= 2 else (-1.0 if x <= -2 else x * 0.5))
        second = 1 - self.season % 2
        return d + proj + (self.C.KOMI if second == player else -self.C.KOMI)

    # ------------------------------------------------------------ presentation
    def _action_str(self, player, a):
        v = self.pos[player]
        if a < TALE0:
            return f"Walk to {self.vn(self.C.NB[v][a - WALK0])}"
        if a < SLUR0:
            c = a - TALE0
            return f"Plant tale {MNAMES[self.inair[c // 3]] if self.inair else '?'} {c % 3 + 1} at {self.vn(v)}"
        if a < GATHER:
            tg = dict(self.hand_s[player]).get(a - SLUR0, -1)
            return f"Plant slur naming {self.vn(tg) if tg >= 0 else '?'} at {self.vn(v)}"
        if a == GATHER:
            return f"Gather at {self.vn(v)}"
        return f"Listen at {self.vn(v)}"

    def status_text(self, player):
        g = self.C
        o = 1 - player
        if self.season >= g.S:
            return f"Game over. You are {SIDE[player]}. Votes: you {self.score[player]}, opponent {self.score[o]}."
        if self.cq or self.season < 0:
            return f"You are {SIDE[player]}. The next season is being prepared."
        second = 1 - self.season % 2
        L = [f"You are {SIDE[player]}. Season {self.season + 1} of {g.S}, turn {self.turn} of {g.T}; "
             + ("your move." if self.mover == player else "opponent to move.")]
        L.append("In the air: " + ", ".join(MNAMES[m] for m in self.inair) + ".")
        L.append(f"Agents: you at {self.vn(self.pos[player])}, opponent at {self.vn(self.pos[o])}.")
        L.append(f"Votes so far: you {self.score[player]}, opponent {self.score[o]}; komi {g.KOMI} this season "
                 f"to {'you' if second == player else 'the opponent'}.")
        tales = ", ".join(self.cell_text(self.season, c) for c in self.hand_t[player]) or "none"
        slurs = ", ".join(self.vn(t) for _, t in self.hand_s[player]) or "none"
        L.append(f"Your hand: tales {tales}; slurs naming {slurs}.")
        L.append("Households: " + ", ".join(f"{self.vn(v)} {h}" for v, h in enumerate(self.hh)) + ".")
        if self.memory_aids:
            L.append(self.aids_text(player))
        return "\n".join(L)

    def aids_text(self, player):
        """The complete fact summary (memory aids): every content the player holds, the allowed
        matters of every other planted tale, and this season's grudge reports."""
        view = self._held(player, None)
        s0 = min(max(self.season, 0), len(self.airs) - 1)
        air = set(self.airs[s0]) if self.airs else set()
        known = [X for X in range(len(self.cards)) if (view.mask >> X) & 1]
        tk = [X for X in known if self.cards[X][2] == 0]
        tk.sort(key=lambda X: (0 if (self.cont[X] >> 2) in air else 1, X))
        sk = [X for X in known if self.cards[X][2] == 1]
        excl = self._exclusions(view.cons)
        hid = []
        for X, card in enumerate(self.cards):
            if card[2] == 0 and not (view.mask >> X) & 1:
                ok = [MNAMES[m] for m in self.airs[card[1]] if m not in excl.get(X, ())]
                hid.append(f"{self.label(X)} " + "/".join(ok))
        gr = [f"{self.vn(c[1])} {self.vn(c[3]) if c[3] >= 0 else 'none'}" for c in view.cons
              if c[0] == "g" and c[4] == self.season]
        return ("Memory aid. Tale contents (in the air first): " + (", ".join(f"{self.label(X)} {self.content_text(X)}" for X in tk) or "none")
                + ". Slur targets: " + (", ".join(f"{self.label(X)} {self.vn(self.cont[X])}" for X in sk) or "none")
                + ". Hidden tales, possible matters: " + (", ".join(hid) or "none")
                + ". Grudges heard this season: " + (", ".join(gr) or "none") + ".")

    # ------------------------------------------------------------ facts and memory views
    def facts(self, p):
        out = []
        M = self.C.MAXID
        for li, fid in self.seen[p]:
            if fid < M:
                if self.cards[fid][2] == 0:
                    out.append((li, fid, COST_T, self.cont[fid] >> 2))
                else:
                    out.append((li, fid, COST_S, "G"))
            else:
                c = self.cons[fid - M]
                if c[0] == "x":
                    out.append((li, fid, COST_X, c[2]))
                elif c[0] == "a":
                    out.append((li, fid, COST_A, ("air", c[1])))
                else:
                    out.append((li, fid, COST_G, ("g", c[4])))
        return out

    def fact_cost(self, fid):
        M = self.C.MAXID
        if fid < M:
            return COST_T if self.cards[fid][2] == 0 else COST_S
        return {"x": COST_X, "a": COST_A, "g": COST_G}[self.cons[fid - M][0]]

    def known_all(self, p):
        m = 0
        for _, fid in self.seen[p]:
            if fid < self.C.MAXID:
                m |= 1 << fid
        return m

    def starts(self, p):
        return self.sstart[p].tolist()

    def next_use(self, item, t):
        if item == "G":
            return t
        if isinstance(item, tuple):
            if item[0] == "air":
                return t if item[1] == t else t + 1
            return t if item[1] == t else 10 ** 6
        return t if t < len(self.airs) and item in self.airs[t] else t + 1

    def summary_size(self, p):
        v = self._held(p, None)
        n = 0.0
        for X in range(len(self.cards)):
            if (v.mask >> X) & 1:
                n += COST_T if self.cards[X][2] == 0 else COST_S
        for c in v.cons:
            if c[0] == "x" and not (v.mask >> c[1]) & 1:
                n += COST_X
            elif c[0] == "a":
                n += COST_A
            elif c[0] == "g" and c[4] == self.season:
                n += COST_G
        return n

    def summary_facts(self, p, budget):
        """Belady summary (longbase) with the bookkeeping a perfect summariser would do: an exclusion
        about a tale whose content is held is dropped (and never added)."""
        M = self.C.MAXID
        held = {}
        total = 0.0
        heap, last_t = [], None
        t_of = self._clock(p)
        xby = {}
        for li, fid, cost, item in self.facts(p):
            if fid in held:
                continue
            t = t_of(li)
            if t != last_t:
                last_t = t
                heap = [(-self.next_use(it, t), l0, f) for f, (_, it, l0) in held.items()]
                heapq.heapify(heap)
            if fid >= M:
                c = self.cons[fid - M]
                if c[0] == "x":
                    if c[1] in held:
                        continue
                    xby.setdefault(c[1], set()).add(fid)
            else:
                for f in xby.pop(fid, ()):
                    if f in held:
                        total -= held.pop(f)[0]
            held[fid] = (cost, item, li)
            total += cost
            heapq.heappush(heap, (-self.next_use(item, t), li, fid))
            while total > budget and heap:
                _, _, f = heapq.heappop(heap)
                if f in held:
                    total -= held.pop(f)[0]
        return set(held)

    def memory_view(self, p, mode):
        view = self._held(p, mode)
        if self.season < 0 or self.season >= self.C.S or self.cq:
            return view
        self._prepare(view)
        return view

    def _held(self, p, mode):
        allf = [fid for _, fid in self.seen[p]]
        if mode is None:
            fs = set(allf)
        elif mode[0] == "s":
            fs = self.summary_facts(p, mode[1])
        else:
            cut = self._window_cut(p, mode)
            fs = {fid for li, fid in self.seen[p] if li >= cut}
        full = len(fs) == len(set(allf))
        M = self.C.MAXID
        mask = 0
        cons = []
        for f in fs:
            if f < M:
                mask |= 1 << f
            else:
                cons.append(self.cons[f - M])
        return View(mask, cons, full, p)

    def _exclusions(self, cons):
        excl = {}
        airing = sorted(c[1] for c in cons if c[0] == "a")
        for c in cons:
            if c[0] == "x":
                excl.setdefault(c[1], set()).add(c[2])
        if airing:
            for X, card in enumerate(self.cards):
                if card[2] != 0:
                    continue
                s0 = card[1]
                for s in airing:
                    if s <= s0 or X in self.rv_at[s]:
                        continue
                    U = set()
                    for s2 in range(s0 + 1, s):
                        U.update(self.airs[s2])
                    e = set(self.airs[s]) - U
                    if e:
                        excl.setdefault(X, set()).update(e)
        return excl

    def _prepare(self, view):
        p, o = view.p, 1 - view.p
        cur = self.season
        mask = view.mask
        excl = self._exclusions(view.cons)
        groups = {}
        for X, card in enumerate(self.cards):
            if card[2] == 0:
                groups.setdefault((card[1], card[0]), []).append(X)
                if card[0] == o:
                    view.otales.setdefault(card[1], []).append(X)
            else:
                view.slurs.setdefault((card[1], card[0]), []).append(X)
        elog = {e[0]: e for e in self.elog}
        keys = set(groups) | {(s, o) for s in range(cur + 1)} | ({(cur, p)} if not view.full else set())
        for s, q in sorted(keys):
            ids = groups.get((s, q), [])
            unk = tuple(X for X in ids if not (mask >> X) & 1)
            if not unk and q == p:
                continue
            air = self.airs[s]
            occ = set()
            fixedw = {}
            for X in ids:
                if (mask >> X) & 1:
                    c = self.cont[X]
                    occ.add(air.index(c >> 2) * 3 + (c & 3) - 1)
                    fixedw[X] = c & 3
            if q == p and s == cur:
                occ.update(self.hand_t[p])
            allowed = tuple(frozenset(i for i in range(3) if air[i] not in excl.get(X, ())) for X in unk)
            occ = frozenset(occ)
            vote = None
            if view.full and q == o and s in elog:
                vids, rows = elog[s][1 + p]
                vote = (vids, rows, tuple(fixedw.get(X, 0) for X in vids))
            key = ("grp", len(unk), allowed, occ, vote, tuple(unk) if vote else None)
            table = _cached(key, lambda: self._build_table(unk, allowed, occ, vote))
            nhand = 0
            if q == o:
                nhand = TALES - len(ids)
            view.groups.append((s, q, unk, table, nhand))
        self._prepare_slurs(view)

    @staticmethod
    def _build_table(unk, allowed, occ, vote):
        nu = len(unk)
        if vote is None:
            wsets = itertools.product((1, 2, 3), repeat=nu)
        else:
            vids, rows, fixed = vote
            valid = _cached(("votes", vids, rows), lambda: _valid_weights(vids, rows))
            pos = {X: i for i, X in enumerate(vids)}
            ui = [pos[X] for X in unk]
            seen = set()
            wsets = []
            for wv in valid:
                if all(fixed[i] == 0 or wv[i] == fixed[i] for i in range(len(vids))):
                    t = tuple(wv[i] for i in ui)
                    if t not in seen:
                        seen.add(t)
                        wsets.append(t)
            wsets.sort()
        return _group_table(nu, allowed, occ, wsets)

    def _slur_hearings_before(self, v, t):
        return [(sid, te) for tt, sid, te in self.sh[v] if tt < t]

    def _prepare_slurs(self, view):
        p, o = view.p, 1 - view.p
        cur = self.season
        mask = view.mask
        unk_cur = [X for X, c in enumerate(self.cards) if c[2] == 1 and c[0] == o and c[1] == cur
                   and not (mask >> X) & 1]
        # kept grudge reports of this season
        reps = []
        uset = set(unk_cur)
        for c in view.cons:
            if c[0] != "g" or c[4] != cur:
                continue
            _, v, t, grd, _ = c
            seq = self._slur_hearings_before(v, t)
            if not any(sid in uset for sid, _ in seq):
                continue
            if all(sid in uset or (mask >> sid) & 1 for sid, _ in seq):
                reps.append((v, grd, tuple((sid, te, -1 if sid in uset else self.cont[sid]) for sid, te in seq)))
        if unk_cur:
            doms = tuple(tuple(x for x in range(self.C.V) if x != self.cards[X][4]) for X in unk_cur)
            key = ("slur", tuple(unk_cur), doms, tuple(sorted(reps)))
            view.slur_enum = (tuple(unk_cur), _cached(key, lambda: self._enum_slurs(unk_cur, doms, reps)))
        # every other unknown slur target (forgetful views), by deal
        free = {}
        for X, c in enumerate(self.cards):
            if c[2] == 1 and not (mask >> X) & 1 and X not in uset:
                free.setdefault((c[1], c[0]), []).append(X)
        view.slur_free = sorted(free.items())

    @staticmethod
    def _enum_slurs(unk, doms, reps):
        out = []
        pos = {X: i for i, X in enumerate(unk)}
        for combo in itertools.product(*doms):
            if len(combo) == 2 and combo[0] == combo[1]:
                continue
            ok = True
            for v, grd, seq in reps:
                g = -1
                for sid, te, tg in seq:
                    if tg < 0:
                        tg = combo[pos[sid]]
                    if te != g and tg != v:
                        g = tg
                if g != grd:
                    ok = False
                    break
            if ok:
                out.append(combo)
        return tuple(out)

    # ------------------------------------------------------------ determinization
    def world(self, player, rng, view):
        p, o = player, 1 - player
        g = self.C
        cur = self.season
        w = self.clone()
        cont = list(self.cont)
        cards = self.cards
        deals = {}                          # opponent: season -> dealt cells
        for s, q, unk, (cum, ents), nhand in view.groups:
            air = self.airs[s]
            if unk:
                r = rng.random() * cum[-1]
                wv, grp = ents[bisect.bisect_right(cum, r)]
                for x, idxs, opts in grp:
                    perm = opts[rng.randrange(len(opts))]
                    for j, i in enumerate(idxs):
                        cont[unk[i]] = air[perm[j]] * 4 + x
            if q == o:
                planted = view.otales.get(s, ())
                pc = [air.index(cont[X] >> 2) * 3 + (cont[X] & 3) - 1 for X in planted]
                rest = [c for c in range(9) if c not in pc]
                extra = rng.sample(rest, nhand)
                deals[s] = (tuple(sorted(pc + extra)), extra)
        # slurs
        if view.slur_enum is not None:
            ids, combos = view.slur_enum
            combo = combos[rng.randrange(len(combos))]
            for X, tg in zip(ids, combo):
                cont[X] = tg
        for (s, q), xs in view.slur_free:
            known = {cards[Y][3]: cont[Y] for Y in view.slurs.get((s, q), ()) if Y not in xs}
            if q == p and s == cur:
                known.update(dict(self.hand_s[p]))
            while True:
                tg = [rng.choice([v for v in range(g.V) if v != cards[X][4]]) for X in xs]
                vals = list(known.values()) + tg
                if len(set(vals)) == len(vals):
                    break
            for X, t in zip(xs, tg):
                cont[X] = t
        w.cont = tuple(cont)
        # opponent's slur deals (targets by slot)
        stg = {}
        for s in range(cur + 1):
            sl = {cards[Y][3]: cont[Y] for Y in view.slurs.get((s, o), ())}
            if len(sl) < SLURS:               # unplanted slots (hand or discarded): redraw
                free = [k for k in range(SLURS) if k not in sl]
                while True:
                    tg = [rng.randrange(g.V) for _ in free]
                    vals = list(sl.values()) + tg
                    if len(set(vals)) == len(vals):
                        break
                sl.update(zip(free, tg))
            stg[s] = (sl[0], sl[1])
        if cur in deals:
            w.hand_t[o] = tuple(sorted(deals[cur][1]))
        planted_slots = {cards[Y][3] for Y in view.slurs.get((cur, o), ())}
        w.hand_s[o] = tuple((k, stg[cur][k]) for k in range(SLURS) if k not in planted_slots)
        w._rederive()
        self._rewrite_opponent(w, o, deals, stg, view.full)
        return w

    def _rederive(self):
        """Recompute grudges, reveals, the counted set and stances from the contents."""
        g = self.C
        cont, cards = self.cont, self.cards
        for v in range(g.V):
            gr = -1
            for _, sid, te in self.sh[v]:
                tg = cont[sid]
                if te != gr and tg != v:
                    gr = tg
            self.grudge[v] = gr
        rev = 0
        cur = self.season
        since = [()] * (cur + 1)           # since[s]: matters aired in seasons s+1 .. cur
        acc = frozenset()
        for s in range(cur, -1, -1):
            since[s] = acc
            acc = acc | frozenset(self.airs[s])
        for X, c in enumerate(cards):
            if c[2] == 1:
                if c[1] < cur:
                    rev |= 1 << X
            elif (cont[X] >> 2) in since[c[1]]:
                rev |= 1 << X
        self.revealed = rev
        air = self.inair
        self.counted = tuple(X for X, c in enumerate(cards) if c[2] == 0 and (cont[X] >> 2) in air)
        self._set_cval()
        for v in range(g.V):
            self._restance(v)

    def _grudge_at(self, v, t):
        gr = -1
        for tt, sid, te in self.sh[v]:
            if tt >= t:
                break
            tg = self.cont[sid]
            if te != gr and tg != v:
                gr = tg
        return gr

    def _rewrite_opponent(self, w, o, deals, stg, full):
        """The opponent's private lines and hidden chance outcomes / action ids in world w. Forgetful
        worlds (not real histories) keep the opponent's Listen lines of past seasons as they were: they
        only enter the opponent's information-state key, and recomputing them dominated the cost."""
        g = self.C
        hsub = {}
        pd = []
        cur = self.season
        for (li, kind, data, hidx), (li2, old) in zip(self.priv[o], self._pd[o]):
            if kind == "D":
                s = data[0]
                cells = deals[s][0]
                tg = stg[s]
                deck = list(range(9))
                for i, c in enumerate(cells):
                    j = deck.index(c)
                    hsub[hidx[i]] = j
                    deck.pop(j)
                rem = list(range(g.V))
                j = rem.index(tg[0])
                hsub[hidx[TALES]] = j
                rem.pop(j)
                hsub[hidx[TALES + 1]] = rem.index(tg[1])
                pd.append((li, ("D", s, cells, tg)))
            elif kind == "PT":
                turn, X, v = data
                c = w.cont[X]
                air = self.airs[self.cards[X][1]]
                hsub[hidx] = TALE0 + air.index(c >> 2) * 3 + (c & 3) - 1
                pd.append((li, ("PT", turn, X, c >> 2, c & 3, v)))
            elif kind == "PS":
                turn, X, v = data
                pd.append((li, ("PS", turn, X, w.cont[X], v)))
            else:
                turn, v, t, s, snap = data
                if not full and s < cur:
                    pd.append((li, old))
                    continue
                if s < cur:                # full memory: every slur target before this season is held
                    gr = self._lmemo.get(("g", li))
                    if gr is None:
                        gr = self._lmemo[("g", li)] = self._grudge_at(v, t)
                else:
                    gr = w._grudge_at(v, t)
                air = self.airs[s]
                lst = self._lmemo.get((li, gr))
                if lst is None:            # trusted snapshot tales by first trusted telling
                    lst = []
                    for X, tl in snap:
                        f = self._first_trusted(tl, gr)
                        if f < INF:
                            lst.append((f, X))
                    lst.sort()
                    lst = tuple(X for _, X in lst)
                    self._lmemo[(li, gr)] = lst
                best = {}
                wc = w.cont
                for X in lst:
                    m = wc[X] >> 2
                    if m in air and m not in best:
                        best[m] = X
                        if len(best) == 3:
                            break
                rep = tuple((m, best[m], wc[best[m]] & 3) if m in best else (m, -1, 0) for m in air)
                pd.append((li, ("L", turn, v, rep, gr)))
        w._rewrite_private(o, pd, hsub)

    def _fast_resample(self, player, rng):
        if self.cq or self.season < 0 or self.season >= self.C.S:
            return None
        return self.world(player, rng, self.memory_view(player, None))

    def resample_forgetful(self, player, rng, k):
        return self.world(player, rng, self.memory_view(player, None if k is None else ("k", k)))

    def forgetting_options(self, p):
        """{LISTEN: ("listen", log index)} when p already listened at this villager and the villager
        has heard nothing since: the report would repeat what p's own log states."""
        if self.is_terminal() or self.cq or self.season < 0 or self.current_player() != p:
            return {}
        v = self.pos[p]
        for li, kind, data, _ in reversed(self.priv[p].tolist()):
            if kind == "L" and data[1] == v:
                if self.lasthear[v] < data[2]:
                    return {LISTEN: ("listen", li)}
                return {}
        return {}


_RULES = (Path(__file__).parent / "rules" / "hearsay_hustings.md").read_text(encoding="utf-8")


class HearsayGame(SCGame):
    STATE_CLS = HearsayState
    NUM_DISTINCT_ACTIONS = NUM_ACTIONS
    TOK_RATIO_G = 1.0
    S, T, V, M, KOMI, SEED = 4, 80, 16, 6, 1, 17

    @classmethod
    def finish(cls):
        V = cls.V
        cls.NB = make_map(V, cls.SEED + V)
        cls.VN = VNAMES[:V]
        E = {}
        for u in range(V):
            for w in cls.NB[u]:
                if u < w:
                    E[(u, w)] = len(E)
        cls.E = E
        cls.NE = len(E)
        hub = max(range(V), key=lambda u: (len(cls.NB[u]), -u))
        cls.START = (hub, hub)
        cls.MAXID = cls.S * 2 * (TALES + SLURS)
        cls.MAX_CHANCE_OUTCOMES = max(V, cls.M, 9, 3)
        cls.MAX_GAME_LENGTH = cls.S * cls.T
        mp = "\n".join(f"- {cls.VN[u]}: " + ", ".join(cls.VN[w] for w in cls.NB[u]) for u in range(V))
        cls.RULES = _RULES.format(S=cls.S, T=cls.T, V=V, M=cls.M, KOMI=cls.KOMI, MAP=mp,
                                  MATTERS=", ".join(MNAMES[:cls.M]), RED=cls.VN[cls.START[0]], BLUE=cls.VN[cls.START[1]],
                                  NE=cls.NE)
        return cls


def _level(lv, **kw):
    return type(f"HearsayGame{lv}", (HearsayGame,), {"SHORT_NAME": f"hearsay_hustings_{lv}",
                                                     "LONG_NAME": f"Hearsay Hustings (load {lv})",
                                                     **kw}).finish()


LEVELS = {
    0: _level(0, S=2, T=60, V=12, M=4, TOK_RATIO_G=1.44),       # 120 decisions, screening
    1: _level(1, S=8, T=120, V=16, M=6, TOK_RATIO_G=1.53),      # 960 decisions, ~32k Qwen tokens (search play)
    2: _level(2, S=14, T=120, V=20, M=8, TOK_RATIO_G=1.55),     # 1,680 decisions, ~64k
    3: _level(3, S=26, T=120, V=24, M=10, TOK_RATIO_G=1.58),    # 3,120 decisions, ~120k
}
