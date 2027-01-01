"""Harbour Cant (batch-4 memory design cand4_22), v0.2 long game.

Two traders work a foreign port whose pidgin words name goods they cannot see. Stalls show two words
and accept a good iff it is the current meaning of either word. Players learn the drifting lexicon from
public market visits, private gossip, their own sound-outs and everybody's deliveries, and they ship
hidden crates whose per-good majorities score a large bonus at the end. See rules/harbour_cant.md.

Judge's revision (the one documented revision): 2 public visits per tide at every load (the design had
3-4), and the drift cycle is Rebirth, Rebirth, Swap (the design alternated Swap, Rebirth), so rebirths
are twice as frequent as swaps and old-epoch clauses keep mattering.

Changes needed for the long form / the framework (not rule changes): a "Wait" move exists only when a
player would otherwise have fewer than 2 legal moves (no open stall and one kind of good in a 4-5 card
hand; very rare), so no decision is forced; customs picks a crate with one chance node if the player has
at most 24 face-down crates, otherwise a block node (weighted by block size) then an index node;
customs picks among face-down crates only; drift and customs are skipped on the last tide; the status
shows own crates as counts per good (plus the face-up lists), not as a numbered list.

Hidden values and facts
-----------------------
* Lexicon: epoch variables. Each word starts with one variable (a chance node); a rebirth gives the word
  a new variable (a chance node); a swap exchanges the two words' current variables (public
  bookkeeping, no new variable). Facts are about variables, so swaps are applied exactly.
  Facts: "n" (var != good: refusals, refused visits/gossip, negative sound-outs), "e" (var = good:
  positive sound-outs), "c" (var a = g or var b = g: accepted visits, gossip, own deliveries, and a
  remembered opponent delivery whose crate customs opened), "k" (opponent crate d was shipped to a stall
  whose words carried vars a, b: crate d is m(a) or m(b)).
* Opponent hand flow: the cards that entered the opponent's hand (blind draws: hidden chance; quay
  takes: public) and left it (deliveries: accepted good hidden, refused good shown); opponent
  sound-outs use a hidden card. These are kept per player as a public event list (``hev``).
* Hidden parts of opponent actions (accepted delivery good, sound-out card) are encoded in the action
  ids and rewritten in full-memory worlds through ``_hsub``; the opponent's private lines (starting
  hand, blind draws, gossip, sound-outs, own deliveries) are rewritten through ``_rewrite_private``.

Sampler (``world``)
-------------------
Target (full memory): the posterior given everything the player saw, with uniform chance outcomes and an
opponent who plays a uniformly chosen card among those consistent with its public action (so a known
quay card of an allowed good weighs 1 and a blind card 1/6 per allowed value). Hidden values: every
meaning variable, the opponent's blind cards, which card each opponent delivery used (hence each
face-down opponent crate), the opponent's sound-out cards and gossip goods.
1. Initial state of a chain: a lexicon drawn exactly from the held facts, then a forward pass in which
   every opponent delivery picks a card (and a blind card's value) with the weights above given that
   lexicon. If the pass dead-ends (e.g. a delivery from an all-known hand that this lexicon cannot
   explain), a backtracking pass (``_xpass``: known cards whose good is still possible) and a lexicon
   drawn given its known-card clauses are used instead (``stats["fallback"]``).
2. Gibbs sweeps over the two blocks: (a) card choices given the lexicon, delivery by delivery, jointly for
   two consecutive deliveries when their cards could swap (exact conditionals given the other choices);
   (b) the lexicon given the card choices: each delivery that used a card of value v adds the clause
   (m(a) = v or m(b) = v); the lexicon is drawn exactly (uniformly) from all assignments satisfying the
   held facts and these clauses (unit propagation, then each connected group of unresolved clauses is
   enumerated; rejection sampling if a group has more than 4,000 solutions, randomised DFS as a last
   resort; counted in ``stats``). The chain lives in the view: the first world of a view runs BURN = 10
   sweeps, every further world SWEEPS = 2 more (the view is rebuilt at every decision).
3. Unused blind cards, the opponent's gossip goods: uniform; each sound-out card: uniform over the hand
   at that time.
Approximation: a Markov chain run for finitely many sweeps (warm-started within a decision), so worlds
are near-exact and consecutive worlds of one decision are correlated. Tested against exact enumeration
of the target on tiny instances (tests/test_harbour_cant.py: marginals of every meaning variable and
every opponent crate within 0.035; without the sweeps the initial pass alone was off by up to 0.14).
Every world satisfies every held fact and (full memory) is a real game history. The opponent's rare
"Wait" (it reveals a hand of one kind of good) is not used as evidence.

Memory conditions: ``memory_view(p, mode)`` holds the facts of the condition (all; the facts stated in
the remembered window; or the Belady summary's facts). Windows run the same chain only over the
remembered opponent events, starting from an all-blind hand of the known size at the cut; crates shipped before the cut
are uniform (or their face-up good). The summary mode gets the opponent's hand flow for free (a perfect
summariser would keep "opponent holds Tea + 3 unknown", a few tokens), but a crate's stall link only if
its "k" fact is held. Forgetful worlds are not real histories (they need only match the status and the
legal moves): they redraw the lexicon, the opponent's hand and the opponent's face-down crate goods.

What a k0 world still knows beyond the status: nothing hidden. Every variable is redrawn from its prior
(uniform), the opponent's hand uniformly (size kept) and every face-down opponent crate uniformly. The
clone keeps public past events (epoch structure, the opponent's past actions) but nothing in the future
of the game depends on them except through the redrawn values. So measured memory dependence is not a
lower bound on this account. (The clone also keeps the true fact lists and the opponent's private lines;
nothing in play, rollouts or the heuristic reads them.)

Levels: W words, T tides, V visits, drift every D tides, customs every I tides, majority bonus B.
T calibrated on cheap self-play (GreedyAgent with one world, both seats) to 32k / 64k / 128k Qwen2.5
tokens of the player's own log at the last decision (measured 32.2k / 65.0k / 129.4k; an lfmcts:20
self-play game at the old T = 216 gave the same tokens per tide as greedy). TOK_RATIO 1.62 measured.

Public schedule of use (``next_use``): there is none for words. Proxy: a fact about a live variable is
needed now; facts about dead variables and opponent crate links are needed at the next customs tide
(or the end).

Action ids: 0-17 deliver good g to open stall k (g * 3 + k, stalls oldest first); 18-23 sound out with
good g; 24-26 restock from quay slot i; 27-50 name word w (second sound-out decision); 51 wait.
Chance: word meaning (6), draws (6), stall words (W, W-1), value (3), visit (open stalls x 6), gossip
stall (open stalls) and good (6), swap words (W, W-1), reborn word (W) and meaning (6), customs (<= 24).
"""

from __future__ import annotations

import math
from pathlib import Path

import pyspiel

from membench.games.longbase import Log, LongState
from scbench.games.base import SCGame

CHANCE = pyspiel.PlayerId.CHANCE
NG = 6
ALL = (1 << NG) - 1
GOODS = ("Salt", "Tea", "Silk", "Iron", "Wax", "Pepper")
WORDS = ("KAPO", "MILU", "RENU", "TIKA", "ZAFI", "LOMO", "BESA", "DURI", "FENO", "GAVU", "HOLI", "JUMA",
         "KESI", "NOLA", "PIRU", "SOKA", "TUVE", "VAMI", "WEKO", "YUNA", "BOTA", "DAMI", "FUSA", "GOLE")
DELIV, SOUND, RESTOCK, WORD, WAIT = 0, 18, 24, 27, 51
NACT = 52
HAND0, HANDMAX, RESTOCK_MAX, MAXOPEN, QUAY = 4, 5, 3, 3, 3
BLK = 24
BIG = 10 ** 6
CAP = 4000
BITS = tuple(tuple(g for g in range(NG) if (m >> g) & 1) for m in range(ALL + 1))
# Qwen2.5 tokens per fact in the compact summary (aids text), measured (see the test-time report)
N_COST, E_COST, C_COST, K_COST = 5.0, 10.0, 14.0, 14.0


# ---------------------------------------------------------------------- lexicon CSP helpers
def propagate(dom, cls):
    """Unit propagation of clauses (a, b, g) = (m(a) = g or m(b) = g) on domain bitmasks `dom` (list,
    changed in place). Returns the unresolved clauses (both sides still possible, neither fixed to g),
    or None on contradiction."""
    n = len(cls)
    if not n:
        return []
    watch = {}
    for i, (a, b, g) in enumerate(cls):
        watch.setdefault(a, []).append(i)
        watch.setdefault(b, []).append(i)
    alive = [True] * n
    queue = list(range(n))
    while queue:
        i = queue.pop()
        if not alive[i]:
            continue
        a, b, g = cls[i]
        bit = 1 << g
        da, db = dom[a], dom[b]
        if da == bit or db == bit:
            alive[i] = False
            continue
        ia, ib = da & bit, db & bit
        if not ia and not ib:
            return None
        if ia and ib:
            continue
        v = a if ia else b
        dom[v] = bit
        alive[i] = False
        queue.extend(watch[v])
    return [cls[i] for i in range(n) if alive[i]]


def _groups(rest):
    par = {}

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    for a, b, _ in rest:
        par.setdefault(a, a)
        par.setdefault(b, b)
        ra, rb = find(a), find(b)
        if ra != rb:
            par[ra] = rb
    out = {}
    for c in rest:
        out.setdefault(find(c[0]), []).append(c)
    return list(out.values())


def _enum(vs, cls, dom, cap):
    """All joint values of vars `vs` satisfying clauses `cls` (None if more than cap)."""
    deg = {v: 0 for v in vs}
    for a, b, _ in cls:
        deg[a] += 1
        deg[b] += 1
    vs = sorted(vs, key=lambda v: -deg[v])
    pos = {v: i for i, v in enumerate(vs)}
    checks = [[] for _ in vs]
    for a, b, g in cls:
        checks[max(pos[a], pos[b])].append((a, b, g))
    cur = {}
    out = []
    n = len(vs)

    def rec(i):
        if len(out) > cap:
            return
        if i == n:
            out.append(tuple(cur[v] for v in vs))
            return
        v = vs[i]
        for x in BITS[dom[v]]:
            cur[v] = x
            ok = True
            for a, b, g in checks[i]:
                if cur[a] != g and cur[b] != g:
                    ok = False
                    break
            if ok:
                rec(i + 1)
        del cur[v]
    rec(0)
    if len(out) > cap:
        return vs, None
    return vs, out


def _dfs_draw(vs, cls, dom, rng):
    """One solution by randomised DFS (approximate; used only for huge loose groups)."""
    cur = {}
    vs = list(vs)
    rng.shuffle(vs)
    pos = {v: i for i, v in enumerate(vs)}
    checks = [[] for _ in vs]
    for a, b, g in cls:
        checks[max(pos[a], pos[b])].append((a, b, g))

    def rec(i):
        if i == len(vs):
            return True
        v = vs[i]
        xs = list(BITS[dom[v]])
        rng.shuffle(xs)
        for x in xs:
            cur[v] = x
            if all(cur[a] == g or cur[b] == g for a, b, g in checks[i]) and rec(i + 1):
                return True
        del cur[v]
        return False
    rec(0)
    return [cur[v] for v in vs], vs


class Unsat(Exception):
    """A clause group has no solution under the given domains (unit propagation cannot see this)."""


def draw_lexicon(dom, rest, rng, cache, stats=None):
    """Values for every variable: uniform over the assignments satisfying the propagated domains `dom`
    and the unresolved clauses `rest` (exact unless a group exceeds CAP solutions)."""
    rnd = rng.random
    vals = [BITS[d][0] if not d & (d - 1) else BITS[d][int(rnd() * len(BITS[d]))] for d in dom]
    for cls in _groups(rest):
        key = (tuple(sorted(cls)), tuple(dom[v] for v in sorted({v for c in cls for v in c[:2]})))
        hit = cache.get(key)
        if hit is None:
            vs = sorted({v for c in cls for v in c[:2]})
            hit = _enum(vs, cls, dom, CAP)
            cache[key] = hit
        vs, sols = hit
        if sols is not None:
            if not sols:
                raise Unsat()
            for v, x in zip(vs, rng.choice(sols)):
                vals[v] = x
            continue
        for _ in range(3000):
            cand = {v: rng.choice(BITS[dom[v]]) for v in vs}
            if all(cand[a] == g or cand[b] == g for a, b, g in cls):
                break
        else:
            xs, order = _dfs_draw(vs, cls, dom, rng)
            cand = dict(zip(order, xs))
            if stats is not None:
                stats["dfs"] = stats.get("dfs", 0) + 1
        if stats is not None:
            stats["rejection"] = stats.get("rejection", 0) + 1
        for v in vs:
            vals[v] = cand[v]
    return vals


class View:
    """What a player holds under a memory condition, prepared for fast world drawing."""

    __slots__ = ("mask", "cons", "dom", "rest", "kctx", "cut", "smode", "full", "cache", "stats", "chain",
                 "chain_static")

    def __init__(self, mask, cons, dom, rest, kctx, cut, smode, full):
        self.mask, self.cons, self.dom, self.rest = mask, cons, dom, rest
        self.kctx, self.cut, self.smode, self.full = kctx, cut, smode, full
        self.cache = {}
        self.stats = {}
        self.chain = None        # sampler state carried from one world draw to the next
        self.chain_static = None  # the opponent's private lines, prepared once per view


# ---------------------------------------------------------------------- state
class HarbourState(LongState):
    _MUT = ("cur", "stalls", "quay", "pts", "cq", "up")
    _NEST = ("hand", "crates", "cc")
    _LOGS = ("fd",)
    _LOGS2 = ("seen", "hev", "prv", "tstart")

    def _setup(self):
        self.C = g = type(self.get_game())
        self.TOK_RATIO = g.TOK_RATIO_G
        W = g.W
        self.val = ()
        self.vh = ()
        self.death = ()
        self.vname = ()
        self.nborn = (1,) * W
        self.cur = list(range(W))
        self.hand = [[0] * NG, [0] * NG]
        self.crates = [[], []]
        self.cc = [[0] * NG, [0] * NG]
        self.up = [0, 0]
        self.stalls = []
        self.quay = []
        self.pts = [0, 0]
        self.tide = 0
        self.actor = 0
        self.step = 0
        self.phase = 0
        self.pend = -1
        self.ph = -1
        self.stage = 0           # 0 setup, 1 tide chance, 2 restock chance, 3 end-of-tide chance
        self.tmp = ()
        self.nsid = 1
        self.done = False
        self.fd = Log()
        self.seen = [Log(), Log()]
        self.hev = [Log(), Log()]
        self.prv = [Log(), Log()]
        self.tstart = [Log(), Log()]
        self.cq = [("m", w) for w in range(W)] + [("d", 0)] * HAND0 + [("d", 1)] * HAND0 + [("q",)] * QUAY

    # ------------------------------------------------------------ structure
    def _cur_player(self):
        if self.cq:
            return CHANCE
        if self.done:
            return pyspiel.PlayerId.TERMINAL
        return self.actor

    def _facedown(self, p):
        u = self.up[p]
        return [i for i in range(len(self.crates[p])) if not (u >> i) & 1]

    def _chance(self):
        t = self.cq[0]
        k = t[0]
        W = self.C.W
        if k in ("m", "d", "q", "gg", "bd", "rf", "rm"):
            o = NG
        elif k in ("sa", "wa", "rw"):
            o = W
        elif k in ("sb", "wb"):
            o = W - 1
        elif k == "sv":
            o = 3
        elif k == "v":
            o = len(self.stalls) * NG
        elif k == "gs":
            o = len(self.stalls)
        elif k == "cu":
            n = len(self._facedown(t[1]))
            if n <= BLK:
                o = n
            else:
                nb = (n + BLK - 1) // BLK
                return [(b, min(BLK, n - b * BLK) / n) for b in range(nb)]
        else:  # "cv": index inside a block
            n = len(self._facedown(t[1]))
            o = min(BLK, n - t[2] * BLK)
        p = 1.0 / o
        return [(a, p) for a in range(o)]

    def _visible(self, actor, action):
        if actor == CHANCE:
            k = self.cq[0][0]
            if k in ("m", "rm"):
                return (False, False)
            if k in ("d", "bd", "gg"):
                p = self.cq[0][1]
                return (p == 0, p == 1)
            return (True, True)
        if self.phase == 0 and action < RESTOCK:
            return (actor == 0, actor == 1)
        return (True, True)

    def _legal(self, p):
        if self.phase == 1:
            return [WORD + w for w in range(self.C.W)]
        h = self.hand[p]
        gs = [g for g in range(NG) if h[g]]
        n = len(self.stalls)
        acts = [DELIV + g * 3 + k for g in gs for k in range(n)]
        acts += [SOUND + g for g in gs]
        if sum(h) <= RESTOCK_MAX:
            acts += [RESTOCK + i for i in range(QUAY)]
        if len(acts) < 2:
            acts.append(WAIT)
        acts.sort()
        return acts

    # ------------------------------------------------------------ helpers
    def _sname(self, st):
        return f"S{st[0]} ({WORDS[st[1]]}|{WORDS[st[2]]})"

    def _fact(self, viewers, data, li=None):
        if self._nolog:
            return
        fid = len(self.fd)
        self.fd.append(data)
        for x in viewers:
            self.seen[x].append((len(self._obs[x]) if li is None else li, fid))

    def _render(self, d):
        k = d[0]
        if k == "i":
            return "Your starting hand: " + ", ".join(GOODS[g] for g in d[1]) + "."
        if k == "b":
            return f"Your blind draw: {GOODS[d[1]]}."
        if k == "g":
            _, sid, wa, wb, g, acc = d
            return f"Gossip: S{sid} ({WORDS[wa]}|{WORDS[wb]}) would {'accept' if acc else 'refuse'} {GOODS[g]}."
        if k == "p":
            return f"You pick {GOODS[d[1]]} to sound out with."
        if k == "s":
            return f"You sound out {WORDS[d[1]]} with {GOODS[d[2]]}: {'yes' if d[3] else 'no'}."
        _, g, sid, wa, wb, num, v = d
        return f"You deliver {GOODS[g]} to S{sid} ({WORDS[wa]}|{WORDS[wb]}): accepted as crate #{num}, +{v}."

    def _accepts(self, st, g):
        val, cur = self.val, self.cur
        return val[cur[st[1]]] == g or val[cur[st[2]]] == g

    def _lex_result(self, va, vb, g, viewers, li=None):
        """Facts stating whether a stall with vars va, vb accepts g (true lexicon)."""
        if self.val[va] == g or self.val[vb] == g:
            self._fact(viewers, ("c", va, vb, g), li)
            return True
        self._fact(viewers, ("n", va, g), li)
        self._fact(viewers, ("n", vb, g), li)
        return False

    # ------------------------------------------------------------ dynamics
    def _do(self, actor, a):
        if actor == CHANCE:
            return self._do_chance(a)
        p, o = actor, 1 - actor
        hi = len(self._hist)
        if self.phase == 1:
            w = a - WORD
            g = self.pend
            v = self.cur[w]
            yes = self.val[v] == g
            self.emit(o, f"P{p} sounds out {WORDS[w]}.")
            li = len(self._obs[p])
            self._fact((p,), ("e", v, g) if yes else ("n", v, g), li)
            if not self._nolog:
                self.prv[p].append((li, "s", (self.ph, w, v)))
            self.emit(p, self._render(("s", w, g, yes)), ("s", w, g, yes))
            self.phase = 0
            self.pend = self.ph = -1
            return self._end_turn()
        if a == WAIT:
            self.emit(None, f"P{p} waits.")
            return self._end_turn()
        if a >= RESTOCK:
            i = a - RESTOCK
            g = self.quay[i]
            if not self._nolog:
                self.hev[p].append(("Q", len(self._obs[o]), sum(self.hand[p]), g))
            self.hand[p][g] += 1
            self.tmp = (i, g)
            self.cq += [("rf", i), ("bd", p)]
            self.stage = 2
            return
        if a >= SOUND:
            g = a - SOUND
            self.pend, self.ph = g, hi
            self.phase = 1
            if not self._nolog:
                self.hev[p].append(("S", len(self._obs[o]), sum(self.hand[p]), hi))
                self.prv[p].append((len(self._obs[p]), "p", hi))
            self.emit(p, self._render(("p", g)), ("p", g))
            return
        g, k = divmod(a, 3)
        st = self.stalls[k]
        sid, wa, wb, v, _ = st
        va, vb = self.cur[wa], self.cur[wb]
        hs = sum(self.hand[p])
        self.hand[p][g] -= 1
        S = self._sname(st)
        if self.val[va] == g or self.val[vb] == g:
            d = len(self.crates[p])
            self.crates[p].append(g)
            self.cc[p][g] += 1
            self.pts[p] += v
            del self.stalls[k]
            lio, lip = len(self._obs[o]), len(self._obs[p])
            self._fact((p,), ("c", va, vb, g), lip)
            self._fact((o,), ("k", p, d, va, vb), lio)
            if not self._nolog:
                self.hev[p].append(("A", lio, hs, d, va, vb, hi, k))
                self.prv[p].append((lip, "a", (hi, sid, wa, wb, d + 1, v)))
            dd = ("a", g, sid, wa, wb, d + 1, v)
            self.emit(p, self._render(dd), dd)
            self.emit(o, f"P{p} delivers to {S}: accepted as crate #{d + 1}, +{v}.")
        else:
            self.pts[p] -= 1
            if not self._nolog:
                self.hev[p].append(("R", len(self._obs[o]), hs, g))
            self._fact((0, 1), ("n", va, g))
            self._fact((0, 1), ("n", vb, g))
            self.emit(None, f"P{p} delivers {GOODS[g]} to {S}: refused, -1.")
        return self._end_turn()

    def _end_turn(self):
        if self.step == 0:
            self.step = 1
            self.actor = 1 - self.actor
            return
        g = self.C
        t = self.tide
        if t < g.T:
            if t % g.D == 0:
                if self._drift_kind(t) == "Swap":
                    self.cq += [("wa",), ("wb",)]
                else:
                    self.cq += [("rw",), ("rm",)]
            if t % g.I == 0:
                for p in (0, 1):
                    if len(self.crates[p]) > (self.up[p]).bit_count():
                        self.cq.append(("cu", p))
        self.stage = 3
        if not self.cq:
            self._start_tide()

    def _drift_kind(self, t):
        return "Swap" if (t // self.C.D) % 3 == 0 else "Rebirth"

    def _start_tide(self):
        g = self.C
        self.tide += 1
        if self.tide > g.T:
            return self._final()
        for p in (0, 1):
            if not self._nolog:
                self.tstart[p].append(len(self._obs[p]))
        self.cq += [("sa",), ("sb",), ("sv",)] + [("v",)] * g.V + [("gs", 0), ("gg", 0), ("gs", 1), ("gg", 1)]
        self.stage = 1

    def _final(self):
        g = self.C
        self.done = True
        parts = []
        for p in (0, 1):
            parts.append(f"P{p} " + ", ".join(f"{GOODS[x]} {self.cc[p][x]}" for x in range(NG)))
        maj = []
        for x in range(NG):
            a, b = self.cc[0][x], self.cc[1][x]
            if a != b:
                w = 0 if a > b else 1
                self.pts[w] += g.B
                maj.append(f"{GOODS[x]} P{w}")
        self.emit(None, "Final reveal, crates per good: " + "; ".join(parts) + ". Majorities (+" + str(g.B) +
                  " each): " + (", ".join(maj) or "none") + f". Final score: P0 {self.pts[0]}, P1 {self.pts[1]} + 0.5.")

    def _do_chance(self, a):
        t = self.cq.pop(0)
        k = t[0]
        hi = len(self._hist)
        g = self.C
        if k == "m":
            self.val += (a,)
            self.vh += (hi,)
            self.death += (BIG,)
            self.vname += (f"{WORDS[t[1]]}#1",)
        elif k == "d":
            p = t[1]
            self.hand[p][a] += 1
            self.tmp = self.tmp + ((a, hi),)
            if len(self.tmp) == HAND0:
                gs = tuple(x for x, _ in self.tmp)
                hs = tuple(h for _, h in self.tmp)
                if not self._nolog:
                    self.hev[p].append(("I", 0, 0, hs))
                    self.prv[p].append((len(self._obs[p]), "i", hs))
                self.emit(p, self._render(("i", gs)), ("i", gs))
                self.tmp = ()
        elif k == "q":
            self.quay.append(a)
            if len(self.quay) == QUAY:
                self.emit(None, "Quay: " + ", ".join(GOODS[x] for x in self.quay) + ".")
        elif k == "sa":
            self.tmp = (a,)
        elif k == "sb":
            wa = self.tmp[0]
            self.tmp = (wa, a if a < wa else a + 1)
        elif k == "sv":
            wa, wb = self.tmp
            st = (self.nsid, wa, wb, a + 1, self.tide)
            self.nsid += 1
            self.stalls.append(st)
            extra = ""
            if len(self.stalls) > MAXOPEN:
                old = self.stalls.pop(0)
                extra = f" {self._sname(old)} closes unfilled."
            first = (self.tide - 1) % 2
            self.actor, self.step, self.phase = first, 0, 0
            self.emit(None, f"Tide {self.tide} (P{first} first): S{st[0]} opens: {WORDS[wa]}|{WORDS[wb]}, "
                            f"worth {a + 1}.{extra}")
            self.tmp = ()
        elif k == "v":
            st = self.stalls[a // NG]
            x = a % NG
            acc = self._lex_result(self.cur[st[1]], self.cur[st[2]], x, (0, 1))
            self.emit(None, f"Visit: {GOODS[x]} to {self._sname(st)}: {'accepted' if acc else 'refused'}.")
        elif k == "gs":
            p = t[1]
            self.tmp = (a,)
            self.emit(1 - p, f"P{p} hears gossip at S{self.stalls[a][0]}.")
        elif k == "gg":
            p = t[1]
            st = self.stalls[self.tmp[0]]
            li = len(self._obs[p])
            va, vb = self.cur[st[1]], self.cur[st[2]]
            acc = self._lex_result(va, vb, a, (p,), li)
            if not self._nolog:
                self.prv[p].append((li, "g", (hi, st[0], st[1], st[2], va, vb)))
            d = ("g", st[0], st[1], st[2], a, acc)
            self.emit(p, self._render(d), d)
            self.tmp = ()
        elif k == "bd":
            p = t[1]
            if not self._nolog:
                self.hev[p].append(("B", len(self._obs[1 - p]), sum(self.hand[p]), hi))
                self.prv[p].append((len(self._obs[p]), "b", hi))
            self.hand[p][a] += 1
            self.emit(p, self._render(("b", a)), ("b", a))
        elif k == "rf":
            i, x = self.tmp
            self.quay[i] = a
            self.emit(None, f"P{self.actor} restocks: takes {GOODS[x]} from the quay (refilled: {GOODS[a]}) "
                            f"and draws blind.")
            self.tmp = ()
        elif k == "wa":
            self.tmp = (a,)
        elif k == "wb":
            wa = self.tmp[0]
            wb = a if a < wa else a + 1
            self.cur[wa], self.cur[wb] = self.cur[wb], self.cur[wa]
            self.emit(None, f"Drift: {WORDS[wa]} and {WORDS[wb]} swap meanings.")
            self.tmp = ()
        elif k == "rw":
            self.tmp = (a,)
        elif k == "rm":
            w = self.tmp[0]
            old = self.cur[w]
            dl = list(self.death)
            dl[old] = self.tide
            self.death = tuple(dl) + (BIG,)
            nb = list(self.nborn)
            nb[w] += 1
            self.nborn = tuple(nb)
            self.vname += (f"{WORDS[w]}#{nb[w]}",)
            self.cur[w] = len(self.val)
            self.val += (a,)
            self.vh += (hi,)
            self.emit(None, f"Drift: {WORDS[w]} is reborn.")
            self.tmp = ()
        elif k == "cu" or k == "cv":
            p = t[1]
            fdn = self._facedown(p)
            if k == "cu" and len(fdn) > BLK:
                self.cq.insert(0, ("cv", p, a))
                return
            j = a if k == "cu" else t[2] * BLK + a
            d = fdn[j]
            self.up[p] |= 1 << d
            self.emit(None, f"Customs opens P{p} crate #{d + 1}: {GOODS[self.crates[p][d]]}.")
        if not self.cq:
            if self.stage == 0 or self.stage == 3:
                self._start_tide()
            elif self.stage == 2:
                self.stage = 1
                self._end_turn()

    # ------------------------------------------------------------ scoring
    def _returns(self):
        a, b = self.pts[0], self.pts[1] + 0.5
        return [1.0, -1.0] if a > b else [-1.0, 1.0]

    def heuristic(self, player):
        o = 1 - player
        d = float(self.pts[player] - self.pts[o]) + (0.5 if player == 1 else -0.5)
        if self.done:
            return d
        g = self.C
        left = max(0, g.T - self.tide) + (0.5 if self.step == 0 else 0.0)
        sig = (0.6 + 0.45 * left) ** 0.5 * 1.4142
        cp, co = self.cc[player], self.cc[o]
        B = g.B
        for x in range(NG):
            df = cp[x] - co[x]
            if df:
                d += B * math.erf(df / sig)
        # hand: cards are future deliveries; fillable stalls now
        hp, ho = self.hand[player], self.hand[o]
        d += 0.45 * (sum(hp) - sum(ho))
        if self.stalls:
            val, cur = self.val, self.cur
            fp = fo = 0
            for st in self.stalls:
                m1, m2 = val[cur[st[1]]], val[cur[st[2]]]
                if hp[m1] or hp[m2]:
                    fp += st[3]
                if ho[m1] or ho[m2]:
                    fo += st[3]
            d += 0.35 * (fp - fo)
        return d

    # ------------------------------------------------------------ presentation
    def _action_str(self, player, a):
        if a == WAIT:
            return "Wait (no other move is possible)"
        if a >= WORD:
            g = GOODS[self.pend] if self.pend >= 0 else "your chosen good"
            return f"Sound out {WORDS[a - WORD]} (does it mean {g}?)"
        if a >= RESTOCK:
            i = a - RESTOCK
            x = GOODS[self.quay[i]] if i < len(self.quay) else "?"
            return f"Restock: take {x} from quay slot {i + 1} and draw one good blind"
        if a >= SOUND:
            return f"Sound out with {GOODS[a - SOUND]} (then name a word)"
        g, k = divmod(a, 3)
        if k < len(self.stalls):
            st = self.stalls[k]
            return f"Deliver {GOODS[g]} to {self._sname(st)}, worth {st[3]}"
        return f"Deliver {GOODS[g]} to stall slot {k + 1}"

    def _next_drift(self):
        g = self.C
        t = (self.tide // g.D + 1) * g.D
        return t if t < g.T else None

    def status_text(self, player):
        g = self.C
        o = 1 - player
        if self.done:
            return (f"Game over. You are Player {player}. Final score: you {self.pts[player]}, opponent "
                    f"{self.pts[o]} (Player 1 adds 0.5).")
        if self.tide < 1:
            return f"You are Player {player}. The harbour is being set up."
        L = [f"You are Player {player}. Tide {self.tide} of {g.T}; Player {(self.tide - 1) % 2} acted first this tide."]
        L.append(f"Points: you {self.pts[player]}, opponent {self.pts[o]} (Player 1 adds 0.5 at the end). "
                 f"Majority bonus {g.B} per good.")
        nd = self._next_drift()
        nc = (self.tide // g.I + 1) * g.I
        L.append((f"Next drift: tide {nd} ({self._drift_kind(nd)}). " if nd else "No more drifts. ") +
                 (f"Next customs: tide {nc}." if nc < g.T else "No more customs."))
        L.append("Vocabulary: " + ", ".join(WORDS[:g.W]) + ".")
        if self.stalls:
            L.append("Open stalls (oldest first): " + "; ".join(
                f"{i + 1}. {self._sname(st)} worth {st[3]}, opened tide {st[4]}" for i, st in enumerate(self.stalls)) + ".")
        else:
            L.append("Open stalls: none.")
        L.append("Quay: " + ", ".join(f"{i + 1}. {GOODS[x]}" for i, x in enumerate(self.quay)) + ".")
        h = self.hand[player]
        L.append("Your hand: " + (", ".join(f"{GOODS[x]} x{h[x]}" for x in range(NG) if h[x]) or "empty") + ".")
        for who, q in (("Your", player), ("Opponent's", o)):
            n = len(self.crates[q])
            ups = [i for i in range(n) if (self.up[q] >> i) & 1]
            s = f"{who} crates: {n}"
            if q == player:
                s += " (" + ", ".join(f"{GOODS[x]} {self.cc[q][x]}" for x in range(NG)) + ")"
            s += "; face-up: " + (", ".join(f"#{i + 1} {GOODS[self.crates[q][i]]}" for i in ups) or "none") + "."
            L.append(s)
        L.append(f"Opponent's hand: {sum(self.hand[o])} cards.")
        if self.current_player() == player:
            if self.phase == 1:
                L.append(f"Your move: name a word to sound out with {GOODS[self.pend]}.")
            else:
                L.append("Your move: deliver, sound out" + (", or restock." if sum(h) <= RESTOCK_MAX else "."))
        else:
            L.append("Opponent to move.")
        if self.memory_aids:
            L.append(self.aids_text(player))
        return "\n".join(L)

    def aids_text(self, player):
        """Complete fact summary: every variable's remaining meanings, unresolved clauses, opponent crate
        links (with the opponent's quay takes and shown goods of the last 10 tides)."""
        v = self.memory_view(player, None)
        o = 1 - player
        holder = {}
        for w in range(self.C.W):
            holder[self.cur[w]] = WORDS[w]
        rows = []
        for x, d in enumerate(v.dom):
            if d == ALL:
                continue
            nm = self.vname[x] + (f"[{holder[x]}]" if x in holder else "[dead]")
            if not d & (d - 1):
                rows.append(f"{nm}={GOODS[BITS[d][0]]}")
            else:
                rows.append(f"{nm} not " + "/".join(GOODS[g] for g in range(NG) if not (d >> g) & 1))
        cl = [f"{self.vname[a]}={GOODS[g]} or {self.vname[b]}={GOODS[g]}" for a, b, g in v.rest]
        kr = []
        for d, (a, b) in sorted(v.kctx.items()):
            s = f"#{d + 1} {self.vname[a]}|{self.vname[b]}"
            if (self.up[o] >> d) & 1:
                s += f"={GOODS[self.crates[o][d]]}"
            kr.append(s)
        ev = []
        lo = self.tstart[player][max(0, len(self.tstart[player]) - 10)] if len(self.tstart[player]) else 0
        for e in self.hev[o]:
            if e[1] >= lo and e[0] in ("Q", "R"):
                ev.append(("took " if e[0] == "Q" else "showed ") + GOODS[e[3]])
        return ("Memory aid. Meanings (word#k = k-th meaning born at that word, [current word]): " +
                ("; ".join(rows) or "none") + ". Clauses: " + ("; ".join(cl) or "none") +
                ". Opponent crates (stall vars): " + ("; ".join(kr) or "none") +
                ". Opponent recent cards: " + (", ".join(ev) or "none") + ".")

    # ------------------------------------------------------------ memory: facts and views
    def _item(self, t):
        if t[0] == "k":
            return -1
        if t[0] == "c":
            return (t[1], t[2])
        return (t[1],)

    def fact_cost(self, fid):
        k = self.fd[fid][0]
        return N_COST if k == "n" else E_COST if k == "e" else C_COST if k == "c" else K_COST

    def facts(self, p):
        out = []
        fd = self.fd
        for li, fid in self.seen[p]:
            t = fd[fid]
            k = t[0]
            out.append((li, fid, N_COST if k == "n" else E_COST if k == "e" else C_COST if k == "c" else K_COST,
                        self._item(t)))
        return out

    def starts(self, p):
        return self.tstart[p].tolist()

    def next_use(self, item, t):
        g = self.C
        if item != -1:
            for v in item:
                if self.death[v] > t:
                    return t
        nc = ((t + 1 + g.I - 1) // g.I) * g.I
        return min(nc, g.T) - 1

    def summary_facts(self, p, budget):
        """Belady summary (longbase) with the bookkeeping a perfect summariser would do: a negative fact
        about a variable whose value is held is not kept; a positive fact drops the variable's negatives
        and the clauses it satisfies; a clause already satisfied by a held value is not kept."""
        import heapq
        fd = self.fd
        held = {}
        total = 0.0
        heap, last_t, t = [], None, 0
        t_of = self._clock(p)
        fixed = {}            # var -> (good, fid)
        byvar = {}            # var -> set of held fids mentioning it

        def drop(f):
            nonlocal total
            total -= held.pop(f)[0]
            tt = fd[f]
            if tt[0] in ("n", "e"):
                byvar.get(tt[1], set()).discard(f)
                if tt[0] == "e" and fixed.get(tt[1], (0, -1))[1] == f:
                    del fixed[tt[1]]
            elif tt[0] == "c":
                byvar.get(tt[1], set()).discard(f)
                byvar.get(tt[2], set()).discard(f)

        for li, fid in self.seen[p]:
            t = t_of(li)
            if t != last_t:
                last_t = t
                heap = [(-self.next_use(it, t), l0, f) for f, (_, it, l0) in held.items()]
                heapq.heapify(heap)
            tt = fd[fid]
            k = tt[0]
            if k == "n" and tt[1] in fixed:
                continue
            if k == "c" and ((tt[1] in fixed and fixed[tt[1]][0] == tt[3]) or
                             (tt[2] in fixed and fixed[tt[2]][0] == tt[3])):
                continue
            if k == "e":
                v = tt[1]
                for f in list(byvar.get(v, ())):
                    t2 = fd[f]
                    if t2[0] == "n" or (t2[0] == "c" and t2[3] == tt[2]):
                        drop(f)
                fixed[v] = (tt[2], fid)
            if k in ("n", "e"):
                byvar.setdefault(tt[1], set()).add(fid)
            elif k == "c":
                byvar.setdefault(tt[1], set()).add(fid)
                byvar.setdefault(tt[2], set()).add(fid)
            cost = N_COST if k == "n" else E_COST if k == "e" else C_COST if k == "c" else K_COST
            it = self._item(tt)
            held[fid] = (cost, it, li)
            total += cost
            heapq.heappush(heap, (-self.next_use(it, t), li, fid))
            while total > budget and heap:
                _, _, f = heapq.heappop(heap)
                if f in held:
                    drop(f)
        return set(held)

    def summary_size(self, p):
        """Tokens of the complete (bookkept) fact summary: per variable its remaining meanings, the
        unresolved clauses and the opponent crate links (the memory-aids content)."""
        v = self.memory_view(p, None)
        c = 0.0
        for d in v.dom:
            if d == ALL:
                continue
            c += E_COST if not d & (d - 1) else N_COST * (NG - len(BITS[d]))
        return c + C_COST * len(v.rest) + K_COST * len(v.kctx)

    def memory_view(self, p, mode):
        smode = False
        if mode is None:
            fids = [f for _, f in self.seen[p]]
            cut = 0
        elif mode[0] == "s":
            fids = self.summary_facts(p, mode[1])
            cut = 0
            smode = True
        else:
            cut = self._window_cut(p, mode)
            fids = [f for li, f in self.seen[p] if li >= cut]
        full = not smode and cut == 0
        o = 1 - p
        dom = [ALL] * len(self.val)
        cls = []
        kctx = {}
        fd = self.fd
        upo = self.up[o]
        cro = self.crates[o]
        fs = set(fids)
        for f in fs:
            t = fd[f]
            k = t[0]
            if k == "n":
                dom[t[1]] &= ~(1 << t[2])
            elif k == "e":
                dom[t[1]] &= 1 << t[2]
            elif k == "c":
                cls.append(t[1:])
            elif t[1] == o:
                kctx[t[2]] = (t[3], t[4])
                if (upo >> t[2]) & 1:
                    cls.append((t[3], t[4], cro[t[2]]))
        rest = propagate(dom, cls)
        if rest is None:
            raise RuntimeError("held facts contradict each other")
        mask = 0
        for x, d in enumerate(dom):
            if not d & (d - 1):
                mask |= 1 << x
        return View(mask, frozenset(fs), dom, rest, kctx, cut, smode, full)

    def known_all(self, p):
        return self.memory_view(p, None).mask

    def uncertain_live(self, p):
        """Live words whose current meaning is not certain for a full-memory player (lexicon facts only)."""
        v = self.memory_view(p, None)
        sup = {x: set(BITS[d]) for x, d in enumerate(v.dom)}
        for cls in _groups(v.rest):
            vs = sorted({x for c in cls for x in c[:2]})
            vs2, sols = _enum(vs, cls, v.dom, 20000)
            if sols is not None:
                for i, x in enumerate(vs2):
                    sup[x] = {s[i] for s in sols}
        return sum(1 for w in range(self.C.W) if len(sup[self.cur[w]]) > 1)

    def forgetting_options(self, p):
        """{action: (kind, log index)}: deliveries the player's own log proves will be refused ("refuse"),
        and sound-out words whose answer the log already settles ("sound"), when a move that is not proven
        wrong is also available."""
        if self.cq or self.done or self.current_player() != p:
            return {}
        v = self.memory_view(p, None)
        last = {}
        fd = self.fd
        for li, fid in self.seen[p]:
            t = fd[fid]
            if t[0] in ("n", "e"):
                last[t[1]] = li
            elif t[0] == "c":
                last[t[1]] = last[t[2]] = li
        out = {}
        useful = False
        cur = self.cur
        for a in self.legal_actions():
            if self.phase == 1:
                x = cur[a - WORD]
                d = v.dom[x]
                if (not d & (d - 1)) or not (d >> self.pend) & 1:
                    if x in last:
                        out[a] = ("sound", last[x])
                        continue
                useful = True
            elif a < SOUND:
                g, k = divmod(a, 3)
                st = self.stalls[k]
                xa, xb = cur[st[1]], cur[st[2]]
                if not ((v.dom[xa] | v.dom[xb]) >> g) & 1 and (xa in last or xb in last):
                    out[a] = ("refuse", max(last.get(xa, -1), last.get(xb, -1)))
                else:
                    useful = True
            else:
                useful = True
        return out if useful else {}

    # ------------------------------------------------------------ determinization
    def _xpass(self, o, view, rng):
        """Choose the card every remembered opponent delivery used (see module doc). Returns
        (cards, uses, sounds, start index) or None."""
        ev = self.hev[o].tolist()
        n = len(ev)
        if view.full or view.smode:
            i0 = 0
            cards = []
        else:
            i0 = n
            for i in range(n):
                if ev[i][1] >= view.cut:
                    i0 = i
                    break
            nb = ev[i0][2] if i0 < n else sum(self.hand[o])
            cards = [(-1, -1)] * nb
        hand = tuple(range(len(cards)))
        dom = view.dom
        upo = self.up[o]
        cro = self.crates[o]
        kctx = view.kctx
        uses, sounds = [], []
        stack = []           # (event index, hand, len(cards), len(uses), len(sounds), remaining options)
        i = i0
        nodes = 0
        while i < n:
            e = ev[i]
            k = e[0]
            if k == "I":
                cards.extend((-1, h) for h in e[3])
                hand = hand + tuple(range(len(cards) - HAND0, len(cards)))
                i += 1
                continue
            if k == "Q":
                cards.append((e[3], -1))
                hand = hand + (len(cards) - 1,)
                i += 1
                continue
            if k == "B":
                cards.append((-1, e[3]))
                hand = hand + (len(cards) - 1,)
                i += 1
                continue
            if k == "S":
                sounds.append((e[3], hand))
                i += 1
                continue
            # a delivery: candidate cards with weights
            if k == "A":
                d = e[3]
                if (upo >> d) & 1:
                    typ, gx = "f", cro[d]
                elif d in kctx:
                    typ, gx = "l", dom[e[4]] | dom[e[5]]
                else:
                    typ, gx = "x", 0
            else:
                typ, gx = "f", e[3]
            opts = []
            for c in hand:
                kg = cards[c][0]
                if typ == "x":
                    opts.append((rng.random(), c, typ))
                elif kg < 0:
                    opts.append((rng.random() ** (3.0 if typ == "l" else 6.0), c, typ))
                elif (typ == "f" and kg == gx) or (typ == "l" and (gx >> kg) & 1):
                    opts.append((rng.random(), c, typ))
            opts.sort(reverse=True)
            while not opts:
                nodes += 1
                if not stack or nodes > 20000:
                    return None
                i, hand, nc, nu, ns, opts = stack.pop()
                del cards[nc:]
                del uses[nu:]
                del sounds[ns:]
            _, c, typ = opts.pop(0)
            if opts:
                stack.append((i, hand, len(cards), len(uses), len(sounds), opts))
            uses.append((i, c, typ))
            hand = tuple(x for x in hand if x != c)
            i += 1
        return cards, uses, sounds, hand, i0

    def _start(self, o, view):
        """(first remembered opponent card event, hand size there) of a view."""
        ev = self.hev[o].tolist()
        n = len(ev)
        if view.full or view.smode:
            return 0, 0
        i0 = n
        for i in range(n):
            if ev[i][1] >= view.cut:
                i0 = i
                break
        return i0, (ev[i0][2] if i0 < n else sum(self.hand[o]))

    def _fpass(self, o, view, rng, vals):
        """Forward pass: each delivery picks a card (and a blind card's value) with the exact local
        weights given the lexicon `vals` (see _opts). None at a dead end."""
        ev = self.hev[o].tolist()
        i0, nb = self._start(o, view)
        cards = [(-1, -1)] * nb
        hand = list(range(nb))
        dl, ch, sounds = [], [], []
        for i in range(i0, len(ev)):
            e = ev[i]
            k = e[0]
            if k == "I":
                for h in e[3]:
                    hand.append(len(cards))
                    cards.append((-1, h))
            elif k == "Q":
                hand.append(len(cards))
                cards.append((e[3], -1))
            elif k == "B":
                hand.append(len(cards))
                cards.append((-1, e[3]))
            elif k == "S":
                sounds.append((e[3], None))
            else:
                oo = self._opts(cards, hand, self._allowed(o, view, e, vals))
                if not oo:
                    return None
                r = rng.random() * sum(x[2] for x in oo)
                for x in oo:
                    r -= x[2]
                    if r <= 0:
                        break
                hand.remove(x[0])
                dl.append(i)
                ch.append((x[0], x[1]))
        return cards, dl, ch, sounds, i0

    def _entries(self, o, i0, ncards):
        """Event index at which each card of the pass entered the opponent's hand (-1: before the cut)."""
        ev = self.hev[o].tolist()
        ent = []
        for i in range(i0, len(ev)):
            k = ev[i][0]
            if k == "I":
                ent += [i] * HAND0
            elif k == "Q" or k == "B":
                ent.append(i)
        return [-1] * (ncards - len(ent)) + ent

    def _allowed(self, o, view, e, vals):
        """Goods the card of delivery event e may have, given the lexicon `vals` (None: any)."""
        if e[0] == "R":
            return (e[3],)
        d = e[3]
        if (self.up[o] >> d) & 1:
            return (self.crates[o][d],)
        if d in view.kctx:
            a, b = vals[e[4]], vals[e[5]]
            return (a,) if a == b else (a, b)
        return None

    @staticmethod
    def _opts(cards, cs, allowed):
        """(card, value, weight) options of one delivery among cards `cs`: a known card weighs 1 if its
        good is allowed; a blind card weighs 1/6 per allowed value (1 in total if anything goes)."""
        out = []
        for c in cs:
            kg = cards[c][0]
            if kg >= 0:
                if allowed is None or kg in allowed:
                    out.append((c, kg, 1.0))
            elif allowed is None:
                out.append((c, -1, 1.0))
            else:
                for v in allowed:
                    out.append((c, v, 1.0 / 6))
        return out

    def _gibbs(self, o, view, rng, cards, ent, dl, ch, vals, sweeps):
        """Gibbs sweeps over (card choices, lexicon); see the module doc. dl: delivery event indices;
        ch: per delivery (card, value); ent: event index at which each card entered the hand."""
        ev = self.hev[o].tolist()
        free = set(range(len(cards))) - {c for c, _ in ch}
        nd = len(dl)
        for _ in range(sweeps):
            ch0, free0 = ch[:], set(free)
            al = [self._allowed(o, view, ev[i], vals) for i in dl]
            j = 0
            while j < nd:
                t = dl[j]
                ct = ch[j][0]
                u = dl[j + 1] if j + 1 < nd else None
                cu = ch[j + 1][0] if u is not None else -1
                if u is not None and ent[cu] < t:
                    # joint resample of deliveries j, j+1 (their cards may swap)
                    pool = {ct, cu} | free
                    ot = self._opts(cards, [c for c in pool if ent[c] < t], al[j])
                    ou = self._opts(cards, [c for c in pool if ent[c] < u], al[j + 1])
                    combos = [(x, y, x[2] * y[2]) for x in ot for y in ou if x[0] != y[0]]
                    if not combos:          # keep the current pair (never leave a stale choice)
                        j += 2
                        continue
                    r = rng.random() * sum(cw for _, _, cw in combos)
                    for x, y, cw in combos:
                        r -= cw
                        if r <= 0:
                            break
                    free |= {ct, cu}
                    free -= {x[0], y[0]}
                    ch[j], ch[j + 1] = (x[0], x[1]), (y[0], y[1])
                    j += 2
                    continue
                oo = self._opts(cards, [c for c in ({ct} | free) if ent[c] < t], al[j])
                if not oo:
                    j += 1
                    continue
                r = rng.random() * sum(x[2] for x in oo)
                for x in oo:
                    r -= x[2]
                    if r <= 0:
                        break
                free.add(ct)
                free.discard(x[0])
                ch[j] = (x[0], x[1])
                j += 1
            xc = []
            for (c, v), i in zip(ch, dl):
                e = ev[i]
                if e[0] == "A" and v >= 0 and e[3] in view.kctx:
                    xc.append((e[4], e[5], v))
            dom = view.dom[:]
            rest = propagate(dom, view.rest + xc)
            try:
                if rest is None:
                    raise Unsat()
                vals = draw_lexicon(dom, rest, rng, view.cache, view.stats)
            except Unsat:
                # the new card choices admit no lexicon: reject this sweep's card update (the previous
                # cards and lexicon are consistent), as a Metropolis step would
                ch, free = ch0, free0
                view.stats["unsat"] = view.stats.get("unsat", 0) + 1
        return ch, vals

    def world(self, player, rng, view):
        o = 1 - player
        stats = view.stats
        ev = self.hev[o].tolist()
        if view.chain is None:
            # initial state of the chain: a lexicon from the held facts, then a forward pass given it; if
            # that dead-ends, the backtracking pass (_xpass) and a lexicon given its known-card clauses
            vals = draw_lexicon(view.dom[:], view.rest, rng, view.cache, stats)
            fp = self._fpass(o, view, rng, vals)
            if fp is not None:
                cards, dl, ch, sounds, i0 = fp
            else:
                stats["fallback"] = stats.get("fallback", 0) + 1
                for _ in range(60):
                    xp = self._xpass(o, view, rng)
                    if xp is None:
                        stats["xfail"] = stats.get("xfail", 0) + 1
                        continue
                    cards, uses, sounds, hand, i0 = xp
                    xc = []
                    for i, c, typ in uses:
                        kg = cards[c][0]
                        if typ == "l" and kg >= 0:
                            e = ev[i]
                            xc.append((e[4], e[5], kg))
                    dom = view.dom[:]
                    rest = propagate(dom, view.rest + xc) if xc else view.rest
                    if rest is not None:
                        try:
                            vals = draw_lexicon(dom, rest, rng, view.cache, stats)
                            break
                        except Unsat:     # unit propagation missed a contradiction: try another pass
                            pass
                    stats["retry"] = stats.get("retry", 0) + 1
                else:
                    raise RuntimeError("Harbour Cant sampler: no consistent world found")
                dl, ch = [], []
                for i, c, typ in uses:
                    kg = cards[c][0]
                    if kg < 0:
                        al = self._allowed(o, view, ev[i], vals)
                        kg = -1 if al is None else rng.choice(al)
                    dl.append(i)
                    ch.append((c, kg))
            nsw = self.C.BURN
        else:
            cards, dl, ch, sounds, i0, vals = view.chain
            ch = ch[:]
            nsw = self.C.SWEEPS
        if nsw and dl:
            ent = self._entries(o, i0, len(cards))
            ch, vals = self._gibbs(o, view, rng, cards, ent, dl, ch, vals, nsw)
        elif not dl:
            vals = draw_lexicon(view.dom[:], view.rest, rng, view.cache, stats)
        view.chain = (cards, dl, ch[:], sounds, i0, vals)
        # blind values, crate goods, sound-out cards, the final hand
        cv = [cg for cg, _ in cards]
        crates = list(self.crates[o])
        upo = self.up[o]
        newv = {}
        used = {}
        for (c, v), i in zip(ch, dl):
            e = ev[i]
            used[i] = c
            if cv[c] < 0:
                cv[c] = v if v >= 0 else int(rng.random() * NG)
            if e[0] == "A":
                crates[e[3]] = cv[c]
                newv[e[6]] = cv[c] * 3 + e[7]
        rnd = rng.random
        for c in range(len(cv)):
            if cv[c] < 0:
                cv[c] = int(rnd() * NG)
        # replay the hand: the card each sound-out showed is uniform over the hand at that time
        nb = len(cards) - sum(HAND0 if e[0] == "I" else 1 for e in ev[i0:] if e[0] in "IQB")
        hand = list(range(nb))
        nxt = nb
        for i in range(i0, len(ev)):
            k = ev[i][0]
            if k == "I":
                hand += range(nxt, nxt + HAND0)
                nxt += HAND0
            elif k == "Q" or k == "B":
                hand.append(nxt)
                nxt += 1
            elif k == "S":
                newv[ev[i][3]] = SOUND + cv[rng.choice(hand)]
            else:
                hand.remove(used[i])
        if not view.full:
            done = {ev[i][3] for i in dl if ev[i][0] == "A"}
            for d in range(len(crates)):
                if d not in done and not (upo >> d) & 1:
                    crates[d] = int(rnd() * NG)
        w = self.clone()
        w.val = tuple(vals)
        hd = [0] * NG
        for c in hand:
            hd[cv[c]] += 1
        w.hand[o] = hd
        w.crates[o] = crates
        cc = [0] * NG
        for x in crates:
            cc[x] += 1
        w.cc[o] = cc
        if not view.full:
            return w
        # full memory: a real game history (chance outcomes, hidden action parts, private lines)
        for x, h in enumerate(self.vh):
            newv[h] = vals[x]
        for c, (kg, h) in enumerate(cards):
            if h >= 0:
                newv[h] = cv[c]
        st = view.chain_static
        if st is None:
            rec = {}
            for li, kind, data in self.prv[o]:
                rec[li] = (kind, data)
            st = view.chain_static = ([(li, rec[li]) for li, _ in self._pd[o]],
                                      [data[0] for _, kind, data in self.prv[o] if kind == "g"])
        for h in st[1]:
            newv[h] = int(rnd() * NG)
        pd = []
        for li, (kind, data) in st[0]:
            if kind == "i":
                d = ("i", tuple(newv[h] for h in data))
            elif kind == "b":
                d = ("b", newv[data])
            elif kind == "g":
                h, sid, wa, wb, va, vb = data
                x = newv[h]
                d = ("g", sid, wa, wb, x, vals[va] == x or vals[vb] == x)
            elif kind == "p":
                d = ("p", newv[data] - SOUND)
            elif kind == "s":
                h, wd, var = data
                x = newv[h] - SOUND
                d = ("s", wd, x, vals[var] == x)
            else:
                h, sid, wa, wb, num, v = data
                d = ("a", newv[h] // 3, sid, wa, wb, num, v)
            pd.append((li, d))
        w._rewrite_private(o, pd, newv)
        return w

    def _fast_resample(self, player, rng):
        if self.tide < 1:
            return None
        return self.world(player, rng, self.memory_view(player, None))

    def resample_forgetful(self, player, rng, k):
        return self.world(player, rng, self.memory_view(player, None if k is None else ("k", k)))


_RULES = (Path(__file__).parent / "rules" / "harbour_cant.md").read_text(encoding="utf-8")


class HarbourGame(SCGame):
    STATE_CLS = HarbourState
    NUM_DISTINCT_ACTIONS = NACT
    MAX_CHANCE_OUTCOMES = 24
    TOK_RATIO_G = 1.62
    BURN, SWEEPS = 10, 2       # Gibbs sweeps: first world of a view, each further world
    W, T, V, D, I, B = 16, 216, 2, 4, 18, 10

    @classmethod
    def finish(cls):
        cls.MAX_GAME_LENGTH = 4 * cls.T
        cls.RULES = _RULES.format(W=cls.W, T=cls.T, V=cls.V, D=cls.D, I=cls.I, B=cls.B)
        return cls


def _level(lv, **kw):
    return type(f"HarbourGame{lv}", (HarbourGame,), {"SHORT_NAME": f"harbour_cant_{lv}",
                                                     "LONG_NAME": f"Harbour Cant (load {lv})", **kw}).finish()


LEVELS = {
    0: _level(0, W=12, T=48, V=2, D=3, I=12, B=3),
    1: _level(1, W=16, T=234, V=2, D=4, I=18, B=10),
    2: _level(2, W=20, T=468, V=2, D=5, I=24, B=18),
    3: _level(3, W=24, T=936, V=2, D=6, I=32, B=36),
}
