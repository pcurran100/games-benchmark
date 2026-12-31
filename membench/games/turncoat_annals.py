"""Turncoat Annals (v0.2 memory track, batch-4 design cand4_14): archivists rebuild a hidden chronicle from
letters written by six scribes who secretly turn to a consistent forgery at hidden times.

Design: designs/candidates_batch4/cand4_14.md. The one documented revision (judge, batch 4): **simplify the
world for a near-exact sampler**: event years are independent (no two-events-per-year rule), the turning
points lie on a coarse grid (one value per edition, plus "never"), every event has at most one forged
year; worlds are drawn by turning-point enumeration plus per-event conditionals.

World (hidden from both players, fixed at setup, every draw at an explicit chance node):
  * E events (folios of 8: A1-A8, B1-B8, ...); event x has a true year t_x, uniform on 1..Y (Y = E/2).
  * Each event is forged with probability 1/4; a forged event has one forged year f_x != t_x (uniform).
    The forged annal is the true annal with forged events moved to their forged years.
  * Each scribe s has a turning edition tau_s, uniform on 1..ED+1 (ED+1 = never). A letter written in
    edition e reads the true annal if e < tau_s, the forged annal otherwise.
  * Each player privately holds D deeds: the true years of D distinct random events (shown in the status).

Play: ED editions; ABBA start order (Player 0, 1, 1, 0, ...). In an edition the players alternate 2T turns.
Each turn chance deals an offer of 7 letters (scribe and two events each, public). The player on turn either
**takes** one letter (reads its content privately; the other six contents are announced) or **enters**
(all seven contents are announced, then the player places a marker: an open event at a year with fewer
than two markers this edition). Each player must make R = min(N, open events at edition start // 2)
entries per edition: entering is forced when the turns left equal the entries missing, and not allowed
once R entries are made. At the edition's end every marker gets a verdict, announced: Exact (3w points,
the event is sealed for the rest of the game), Near (off by one, 1w), Wrong (0), with w = the quarter
of the game containing the edition (1-4; load 0: w = 1). Higher total wins; Player 1 wins ties (komi 0.5).

Interpretation choices (documented): letter pairs are ordered draws (x, then y != x), content "x<y" (x's
year earlier), "x=y" or "x>y" in that scribe's current annal; forged flag and forged year are one chance
node (0 = not forged, k = the k-th year other than t_x); the event of a letter or deed is one chance node
with E outcomes (E <= 64: fewer nodes per letter than folio-then-index); a forced Enter and any decision
with a single option are applied automatically (no forced decisions); the offer's contents are not in the
status (they are in the log line just written); deeds are holdings (status), not memory.

Action ids: 0-6 take letter a-g; 7 enter; 8-15 folio A-H; 16-23 event 1-8 of the folio; 24-47 year 1-24
(Y <= 24) or, for Y > 24, year 1-8 within the chosen era; 48-51 era (years 1-8, 9-16, ...).

Determinization (``View``): Gibbs sampling with exact block conditionals, near-exact. Per event, given the
rest: honest letters (written before their scribe's turn) restrict the true year, forged-annal letters
restrict the annal year (f if forged, else t); with deeds and verdicts this gives two year bitmasks, from
which (unforged, t) and (forged, t, f != t) are drawn with their prior weights. Per scribe: every turning
edition whose letters before it fit the true annal and from it on the forged annal, uniformly. Three
further moves make the chain irreducible on the small instances checked by exact enumeration
(tests/test_turncoat_annals.py): a joint shift of each '='-cluster in both annals (exact Gibbs on the
shift), Metropolis shifts of one annal's '='-cluster that move a forgery between events of the cluster,
and Metropolis role swaps (true and forged year exchanged, turning editions of the scribes involved
redrawn). Identical repeated letters are merged (they add no constraint) and cluster structures are
cached per turning-point / forged-set configuration. The chain
starts at the true world (the one state known to satisfy every remembered letter), burns in BURN sweeps
when a view is first used and makes one sweep per world after that. Opponent deeds are redrawn uniformly
and the opponent's private lines re-rendered from the world.
"""

from __future__ import annotations

from pathlib import Path

import pyspiel

from membench.games.longbase import Log, LongState
from scbench.games.base import SCGame

CHANCE = pyspiel.PlayerId.CHANCE
SCRIBES = ("Odo", "Wulf", "Hild", "Bede", "Aeda", "Cyn")
NS = len(SCRIBES)
LABELS = "abcdefg"
NOFFER = 7
RSYM = ("<", "=", ">")
TAKE, ENTER, FOLIO, EVENT, YEAR, ERA = 0, 7, 8, 16, 24, 48
FORGE_P = 0.25
BURN = 6                  # Gibbs sweeps when a view is first used (chain starts at the true world)
LETTER_COST = 7.0         # Qwen2.5 tokens per letter in the compact fact table ("Odo A3<C7, "), measured
VERDICT_COST = 8.0        # per verdict ("A3@5 Near, "), measured
CHUNK = 1                 # turns whose offers are drawn together (hidden until their turn). Larger chunks were
                          # tried: they do not lower the expected number of chance nodes a search resolves
                          # (fewer, larger bursts), so offers are dealt every turn as in the design.
FUTURE_ENTRY = 2.0        # heuristic: value (x w) of an entry still to be made this edition


def ename(x: int) -> str:
    return f"{chr(65 + x // 8)}{x % 8 + 1}"


def rel(a: int, b: int) -> int:
    return 0 if a < b else (1 if a == b else 2)


def _pick(m: int, rng) -> int:
    k = rng.randrange(m.bit_count())
    while True:
        low = m & -m
        if k == 0:
            return low.bit_length() - 1
        m ^= low
        k -= 1


def _mask(ids) -> int:
    ids = sorted(ids)
    if not ids:
        return 0
    b = bytearray(ids[-1] // 8 + 1)
    for i in ids:
        b[i >> 3] |= 1 << (i & 7)
    return int.from_bytes(bytes(b), "little")


class View:
    """What a player holds under a memory condition, plus a Gibbs chain over (t, f, tau).

    unit[x]: allowed true years of event x (bitmask, bit y = year y) from deeds and verdicts.
    letters: (s, e, x, y, r) remembered letters (r = 0 '<', 1 '=', 2 '>')."""

    __slots__ = ("mask", "cons", "unit", "L", "S", "t", "f", "tau", "ready", "Y", "ED", "M", "FULL", "E", "cache")

    def __init__(self, E, Y, ED, unit, letters, t, f, tau, fids=()):
        self.E, self.Y, self.ED = E, Y, ED
        self.FULL = ((1 << (Y + 1)) - 1) & ~1
        full = self.FULL
        self.M = (tuple(((1 << v) - 1) & full for v in range(Y + 2)),            # years < v
                  tuple(1 << v if 1 <= v <= Y else 0 for v in range(Y + 2)),     # year == v
                  tuple(full & ~((1 << (v + 1)) - 1) for v in range(Y + 2)))     # years > v
        self.unit = list(unit)
        self.L = [[] for _ in range(E)]
        self.S = [[] for _ in range(NS)]
        flip = (2, 1, 0)
        self.cache = {}
        for s, e, x, y, r in sorted(set(letters)):     # repeated identical letters add no constraint
            self.L[x].append((s, e, y, r))
            self.L[y].append((s, e, x, flip[r]))
            self.S[s].append((e, x, y, r))
        self.t, self.f, self.tau = list(t), list(f), list(tau)
        self.ready = False
        self.cons = frozenset(fids)
        self.mask = _mask(fids)

    def sweep(self, rng):
        t, f, tau, M, Y = self.t, self.f, self.tau, self.M, self.Y
        M0, M1, M2 = M
        Ms = M
        full = self.FULL
        wun = 3 * (Y - 1)
        for x in range(self.E):
            mt, ma = self.unit[x], full
            for s, e, z, r in self.L[x]:
                if e < tau[s]:
                    mt &= Ms[r][t[z]]
                else:
                    fz = f[z]
                    ma &= Ms[r][fz if fz else t[z]]
            both = mt & ma
            nu, nt, na = both.bit_count(), mt.bit_count(), ma.bit_count()
            wu, wf = nu * wun, nt * na - nu
            tot = wu + wf
            if tot <= 0:
                continue                  # cannot happen on a valid chain; keep the current value
            if rng.random() * tot < wu:
                t[x], f[x] = _pick(both, rng), 0
            else:
                while True:
                    a, b = _pick(mt, rng), _pick(ma, rng)
                    if a != b:
                        break
                t[x], f[x] = a, b
        for s in range(NS):
            cand = self.tau_cands(s, t, f)
            if cand:
                tau[s] = cand[rng.randrange(len(cand))]
        self.shift(rng)
        self.jumps(rng)
        self.swaps(rng)

    def tau_cands(self, s, t, f):
        """Turning editions of scribe s allowed by its remembered letters, given years t, f."""
        ED = self.ED
        Ls = self.S[s]
        if not Ls:
            return list(range(1, ED + 2))
        hok = [True] * (ED + 2)
        fok = [True] * (ED + 2)
        for e, x, z, r in Ls:
            tx, tz = t[x], t[z]
            if hok[e] and (0 if tx < tz else (1 if tx == tz else 2)) != r:
                hok[e] = False
            if fok[e]:
                ax, az = f[x] or tx, f[z] or tz
                if (0 if ax < az else (1 if ax == az else 2)) != r:
                    fok[e] = False
        okf = [True] * (ED + 2)
        for k in range(ED, 0, -1):
            okf[k] = okf[k + 1] and fok[k]
        cand, okh = [], True
        for k in range(1, ED + 2):
            if okh and okf[k]:
                cand.append(k)
            if k <= ED:
                okh = okh and hok[k]
        return cand

    def jumps(self, rng):
        """Metropolis cluster moves that change which events are forged. Clusters: events tied by '='
        letters within one annal (true-annal clusters from honest letters, forged-annal clusters from
        forged-annal letters, T and A nodes kept apart). A move shifts one annal's values of a whole
        cluster by d (uniform on +-1..+-(Y-1); symmetric) and leaves the other annal as it is: an event
        whose two years become equal becomes unforged, an unforged event whose years split becomes
        forged. Letters inside the cluster keep their relation; letters leaving it are checked; the
        acceptance ratio is the prior ratio (each forged event weighs FORGE_P/(Y-1), unforged 1-FORGE_P).
        Needed because single-event updates cannot move a forgery from one event of a cluster to the
        others (exact-enumeration test)."""
        E, Y, t, f, tau, unit = self.E, self.Y, self.t, self.f, self.tau, self.unit
        if Y < 2:
            return
        rf = (FORGE_P / (Y - 1)) / (1 - FORGE_P)        # prior ratio forged / unforged
        for annal in (0, 1):                             # 0: shift true years, 1: shift annal years
            key = ("j", annal, tuple(tau))
            c = self.cache.get(key)
            if c is None:
                par = list(range(E))

                def find(a):
                    while par[a] != a:
                        par[a] = par[par[a]]
                        a = par[a]
                    return a
                att = [set() for _ in range(E)]
                for s in range(NS):
                    ts = tau[s]
                    for e, x, z, r in self.S[s]:
                        if (e >= ts) != bool(annal):
                            continue
                        if r == 1:
                            ra, rb = find(x), find(z)
                            if ra != rb:
                                par[ra] = rb
                        lt = (x, z, r)
                        att[x].add(lt)
                        att[z].add(lt)
                comps = {}
                for x in range(E):
                    comps.setdefault(find(x), []).append(x)
                c = self.cache[key] = (list(comps.values()), [tuple(a) for a in att])
            comps, att = c
            for evs in comps:
                d = rng.randint(1, Y - 1) * (1 if rng.random() < 0.5 else -1)
                cur = [t[x] if annal == 0 else (f[x] or t[x]) for x in evs]
                if min(cur) + d < 1 or max(cur) + d > Y:
                    continue
                ns = set(evs)
                val = {x: v + d for x, v in zip(evs, cur)}
                if annal == 0 and any(not (unit[x] >> val[x]) & 1 for x in evs):
                    continue
                good = True
                for x in evs:
                    for a, b, r in att[x]:
                        ia, ib = a in ns, b in ns
                        if ia and ib:
                            continue
                        u = val[a] if ia else (t[a] if annal == 0 else (f[a] or t[a]))
                        w = val[b] if ib else (t[b] if annal == 0 else (f[b] or t[b]))
                        if (0 if u < w else (1 if u == w else 2)) != r:
                            good = False
                            break
                    if not good:
                        break
                if not good:
                    continue
                newtf = []
                ratio = 1.0
                for x in evs:
                    tx, ax = t[x], f[x] or t[x]
                    if annal == 0:
                        tx = val[x]
                    else:
                        ax = val[x]
                    nf = 0 if ax == tx else ax
                    if bool(nf) != bool(f[x]):
                        ratio *= rf if nf else 1.0 / rf
                    newtf.append((x, tx, nf))
                if ratio >= 1.0 or rng.random() < ratio:
                    for x, tx, nf in newtf:
                        t[x], f[x] = tx, nf

    def swaps(self, rng, k=2):
        """Role swap (Metropolis): for a forged event, exchange its true and forged years and redraw the
        turning edition of every scribe with letters on it uniformly from its allowed set; acceptance
        = prod |allowed after| / |allowed before| (the year prior is swap-invariant). Moves between the
        'scribe turned early' and 'scribe turned late' explanations of the same letters."""
        t, f, tau, unit = self.t, self.f, self.tau, self.unit
        forged = [x for x in range(self.E) if f[x]]
        if not forged:
            return
        for x in rng.sample(forged, min(k, len(forged))):
            nt, nf = f[x], t[x]
            if not (unit[x] >> nt) & 1:
                continue
            ss = sorted({s for s, e, z, r in self.L[x]})
            if not ss:
                continue
            old = [self.tau_cands(s, t, f) for s in ss]
            t[x], f[x] = nt, nf
            new = [self.tau_cands(s, t, f) for s in ss]
            ratio = 1.0
            for a, b in zip(old, new):
                ratio *= len(b) / max(1, len(a))
            if ratio > 0 and (ratio >= 1.0 or rng.random() < ratio):
                for s, c in zip(ss, new):
                    tau[s] = c[rng.randrange(len(c))]
            else:
                t[x], f[x] = nf, nt

    def shift(self, rng):
        """Cluster move: events tied by '=' letters (in the annal each letter currently follows) move
        together. Nodes: T_x (true year) and A_x (forged-annal year; the same node as T_x if x is
        unforged). Every component spanning two or more events is shifted by a delta drawn uniformly
        among the shifts that keep every remembered constraint; the prior is shift-invariant, so this
        is an exact Gibbs step on the delta. Single-site updates alone cannot move such clusters."""
        E, Y, t, f, tau = self.E, self.Y, self.t, self.f, self.tau
        fm = 0
        for x in range(E):
            if f[x]:
                fm |= 1 << x
        key = ("s", tuple(tau), fm)
        c = self.cache.get(key)
        if c is None:
            par = list(range(2 * E))

            def find(a):
                while par[a] != a:
                    par[a] = par[par[a]]
                    a = par[a]
                return a
            for x in range(E):
                if not f[x]:
                    par[find(E + x)] = find(x)
            att = [set() for _ in range(2 * E)]
            for s in range(NS):
                ts = tau[s]
                for e, x, z, r in self.S[s]:
                    o = 0 if e < ts else E
                    nx, nz = o + x, o + z
                    if r == 1:
                        ra, rb = find(nx), find(nz)
                        if ra != rb:
                            par[ra] = rb
                    lt = (nx, nz, r)
                    att[nx].add(lt)
                    att[nz].add(lt)
            comps = {}
            for n in range(2 * E):
                comps.setdefault(find(n), []).append(n)
            multi = [nodes for nodes in comps.values() if len({n % E for n in nodes}) >= 2]
            c = self.cache[key] = (multi, [tuple(a) for a in att])
            if len(self.cache) > 256:
                self.cache.clear()
                self.cache[key] = c
        comps, att = c
        val = [t[x] for x in range(E)] + [f[x] or t[x] for x in range(E)]
        unit = self.unit
        for nodes in comps:
            evs = {n % E for n in nodes}
            if len(evs) < 2:
                continue
            ns = set(nodes)
            lo = max(1 - val[n] for n in nodes)
            hi = min(Y - val[n] for n in nodes)
            if lo == hi:
                continue
            checks = []
            for n in nodes:
                for nx, nz, r in att[n]:
                    a, b = nx in ns, nz in ns
                    if a and b:
                        continue
                    checks.append((val[nx], a, val[nz], r))
            tn = [n for n in nodes if n < E]
            ok = []
            for d in range(lo, hi + 1):
                if d == 0:
                    ok.append(0)
                    continue
                good = all((unit[n] >> (val[n] + d)) & 1 for n in tn)
                if good:
                    for vx, a, vz, r in checks:
                        u, w = (vx + d, vz) if a else (vx, vz + d)
                        if (0 if u < w else (1 if u == w else 2)) != r:
                            good = False
                            break
                if good:
                    for x in evs:
                        if f[x] and (x in ns) != ((x + E) in ns):
                            nt = t[x] + (d if x in ns else 0)
                            nf = f[x] + (d if (x + E) in ns else 0)
                            if nt == nf:
                                good = False
                                break
                if good:
                    ok.append(d)
            d = ok[rng.randrange(len(ok))]
            if d:
                for n in nodes:               # later components check against the shifted values
                    val[n] += d
                for x in evs:
                    if x in ns:
                        t[x] += d
                    if f[x] and (x + E) in ns:
                        f[x] += d

    def step(self, rng):
        if not self.ready:
            for _ in range(BURN):
                self.sweep(rng)
            self.ready = True
        else:
            self.sweep(rng)

    def violations(self):
        """Number of remembered constraints the chain state breaks (0 on a valid chain)."""
        t, f, tau = self.t, self.f, self.tau
        bad = sum(1 for x in range(self.E) if not (self.unit[x] >> t[x]) & 1)
        for s in range(NS):
            for e, x, z, r in self.S[s]:
                if e < tau[s]:
                    bad += rel(t[x], t[z]) != r
                else:
                    bad += rel(f[x] or t[x], f[z] or t[z]) != r
        return bad


class TurncoatState(LongState):
    _MUT = ("cq", "score", "made", "used", "markers", "slots")
    _LOGS = ("letters", "verd")
    _LOGS2 = ("seen", "priv", "estart", "vseen")
    TOK_RATIO = 1.0           # set per game class from measurement

    # ------------------------------------------------------------ setup
    def _setup(self):
        self.C = C = type(self.get_game())
        self.TOK_RATIO = C.TOK_RATIO_G
        self.t, self.f, self.tau = (), (), ()
        self.letters = Log()                  # (scribe, edition, x, y) per letter dealt
        self.verd = Log()                     # (edition, owner, x, year, result 0 Exact / 1 Near / 2 Wrong)
        self.seen = [Log(), Log()]            # (log index, fact id): 2l = letter l, 2v+1 = verdict v
        self.vseen = [Log(), Log()]           # (log index, verdict index)
        self.priv = [Log(), Log()]            # (log index, hist idx tuple, kind, data)
        self.estart = [Log(), Log()]
        self.deeds = ((), ())
        self.nlet = 0
        self.offer = ()                       # ((letter id, scribe, x, y), ...)
        self.future = ()                      # this edition's undealt offers: (s, x, y, hist s, hist x, hist y)
        self.pend = ()
        self.score = [0, 0]
        self.made = [0, 0]
        self.used = [0, 0]
        self.markers = []                     # (owner, x, year) this edition, in placement order
        self.slots = [0] * (C.Y + 1)
        self.sealed = 0
        self.entered = 0
        self.ed = 0
        self.tn = 0
        self.R = 0
        self.starter = 0
        self.stage = 0                        # 0 take/enter, 1 folio, 2 event, 3 era, 4 year
        self.sf = self.sx = self.sr = -1
        cq = []
        for x in range(C.E):
            cq += [("t", x), ("f", x)]
        cq += [("tau", s) for s in range(NS)]
        for p in (0, 1):
            cq += [("d", p)] * C.DEEDS
        self.cq = cq

    # ------------------------------------------------------------ structure
    def _active(self):
        return self.starter if self.tn % 2 == 1 else 1 - self.starter

    def _cur_player(self):
        if self.cq:
            return CHANCE
        if self.ed > self.C.ED:
            return pyspiel.PlayerId.TERMINAL
        return self._active()

    def _chance(self):
        t = self.cq[0]
        k = t[0]
        C = self.C
        if k == "t":
            return C.OUT_T
        if k == "f":
            return C.OUT_F
        if k == "tau":
            return C.OUT_TAU
        if k == "ls":
            return C.OUT_S
        if k == "lx":
            return C.OUT_E
        if k == "ly":
            return C.OUT_EX[self.pend[2]]
        have = self.deeds[t[1]]
        o = [x for x in range(C.E) if x not in have]
        return [(x, 1.0 / len(o)) for x in o]

    def _visible(self, actor, action):
        if actor != CHANCE:
            return (True, True)
        k = self.cq[0][0]
        if k in ("t", "f", "tau", "ls", "lx", "ly"):      # letters are drawn hidden, revealed per turn
            return (False, False)
        if k == "d":
            p = self.cq[0][1]
            return (p == 0, p == 1)
        return (True, True)

    def _open(self):
        return self.C.ALL & ~self.sealed & ~self.entered

    def _legal(self, p):
        C = self.C
        st = self.stage
        if st == 0:
            return list(range(NOFFER)) + ([ENTER] if self.made[p] < self.R else [])
        op = self._open()
        if st == 1:
            return [FOLIO + k for k in range(C.NF) if (op >> (8 * k)) & 0xFF]
        if st == 2:
            b = (op >> (8 * self.sf)) & 0xFF
            return [EVENT + j for j in range(8) if (b >> j) & 1]
        sl = self.slots
        Y = C.Y
        if st == 3:
            return [ERA + k for k in range(C.NERA) if any(sl[y] < 2 for y in range(8 * k + 1, min(Y, 8 * k + 8) + 1))]
        if Y <= 24:
            return [YEAR + y - 1 for y in range(1, Y + 1) if sl[y] < 2]
        b = 8 * self.sr
        return [YEAR + j for j in range(8) if b + j + 1 <= Y and sl[b + j + 1] < 2]

    # ------------------------------------------------------------ text
    def _lt(self, s, x, y, r):
        return f"{ename(x)}{RSYM[r]}{ename(y)}"

    def _content(self, s, e, x, y):
        """Content of a letter by scribe s in edition e about (x, y) in this state's world."""
        if e < self.tau[s]:
            return rel(self.t[x], self.t[y])
        fx, fy = self.f[x], self.f[y]
        return rel(fx or self.t[x], fy or self.t[y])

    def _render(self, d):
        if d[0] == "d":
            return f"Deed (private): {ename(d[1])} is year {d[2]}."
        _, tag, lab, s, x, y, r = d
        return f"{tag} you read {lab} ({SCRIBES[s]}): {self._lt(s, x, y, r)}."

    def _announce(self, p, skip, what):
        """Announce the contents of the current offer except index `skip` (public), recording facts."""
        if self._nolog:
            return
        tag = f"E{self.ed} T{self.tn}"
        parts = []
        for i, (l, s, x, y) in enumerate(self.offer):
            if i == skip:
                continue
            parts.append(f"{LABELS[i]} {self._lt(s, x, y, self._content(s, self.ed, x, y))}")
        if not self._nolog:
            for q in (0, 1):
                li = len(self._obs[q])
                for i, (l, s, x, y) in enumerate(self.offer):
                    if i != skip:
                        self.seen[q].append((li, 2 * l))
        self.emit(None, f"{tag} P{p} {what}: {', '.join(parts)}.")

    # ------------------------------------------------------------ dynamics
    def _do(self, actor, a):
        if actor == CHANCE:
            return self._do_chance(a)
        p = actor
        if self.stage == 0:
            if a < NOFFER:
                l, s, x, y = self.offer[a]
                self._announce(p, a, f"takes {LABELS[a]}; the others say")
                if not self._nolog:
                    tag = f"E{self.ed} T{self.tn}"
                    li = len(self._obs[p])
                    self.priv[p].append((li, (), "l", (tag, LABELS[a], l, s, x, y)))
                    self.seen[p].append((li, 2 * l))
                    d = ("l", tag, LABELS[a], s, x, y, self._content(s, self.ed, x, y))
                    self.emit(p, self._render(d), d)
                return self._end_turn(p)
            return self._enter(p)
        self._apply_entry(p, a)
        self._advance(p)

    def _enter(self, p, forced=False):
        self._announce(p, -1, "must enter; the letters say" if forced else "enters; the letters say")
        self.stage = 1
        self._advance(p)

    def _advance(self, p):
        while self.stage and not self.cq:
            lg = self._legal(p)
            if len(lg) != 1:
                return
            self._apply_entry(p, lg[0])

    def _apply_entry(self, p, a):
        st = self.stage
        Y = self.C.Y
        if st == 1:
            self.sf = a - FOLIO
            self.stage = 2
        elif st == 2:
            self.sx = 8 * self.sf + a - EVENT
            self.stage = 3 if Y > 24 else 4
        elif st == 3:
            self.sr = a - ERA
            self.stage = 4
        else:
            y = a - YEAR + 1 if Y <= 24 else 8 * self.sr + a - YEAR + 1
            x = self.sx
            self.markers.append((p, x, y))
            self.slots[y] += 1
            self.entered |= 1 << x
            self.made[p] += 1
            self.stage = 0
            self.sf = self.sx = self.sr = -1
            self.emit(None, f"E{self.ed} T{self.tn} P{p} places {ename(x)} at year {y}.")
            self._end_turn(p)

    def _end_turn(self, p):
        self.used[p] += 1
        self.tn += 1
        if self.tn > 2 * self.C.T:
            return self._end_edition()
        if not self.future:
            return self._draw_chunk()
        self._next_offer()

    def _draw_chunk(self):
        """Draw (hidden) the offers of the next CHUNK turns of this edition; they are revealed one turn at
        a time. Same distribution as dealing every turn; one-ply evaluations and rollouts then resolve
        letter chance nodes only once per CHUNK turns (and the search tree's chance recursion stays short)."""
        k = min(CHUNK, 2 * self.C.T - self.tn + 1)
        self.cq += [("ls",), ("lx",), ("ly",)] * (NOFFER * k)

    def _next_offer(self):
        """Reveal the next seven pre-drawn letters (scribe and events) as this turn's offer."""
        fut = self.future
        off = []
        for s, x, y, *_ in fut[:NOFFER]:
            l = self.nlet
            self.nlet += 1
            if not self._nolog:
                self.letters.append((s, self.ed, x, y))
            off.append((l, s, x, y))
        self.offer = tuple(off)
        self.future = fut[NOFFER:]
        p = self._active()
        if not self._nolog:
            self.emit(None, f"E{self.ed} T{self.tn} offer to P{p}: " + ", ".join(
                f"{LABELS[i]} {SCRIBES[s]} {ename(x)}-{ename(y)}" for i, (l, s, x, y) in enumerate(self.offer)) + ".")
        miss = self.R - self.made[p]
        if miss > 0 and miss >= self.C.T - self.used[p]:
            self._enter(p, forced=True)

    def _begin_edition(self, e):
        C = self.C
        self.ed = e
        self.tn = 1
        self.starter = (0, 1, 1, 0)[(e - 1) % 4]
        op = (C.ALL & ~self.sealed).bit_count()
        self.R = min(C.N, op // 2)
        self.made = [0, 0]
        self.used = [0, 0]
        self.markers = []
        self.slots = [0] * (C.Y + 1)
        self.entered = 0
        self.stage = 0
        if not self._nolog:
            for q in (0, 1):
                self.estart[q].append(len(self._obs[q]))
        self.emit(None, f"Edition {e} of {C.ED} begins (weight {C.W[e - 1]}). Player {self.starter} starts. "
                        f"Each player must make {self.R} entries; {op} events are unsealed.")
        self.future = ()
        self._draw_chunk()

    def _end_edition(self):
        C = self.C
        w = C.W[self.ed - 1]
        parts = []
        nv = len(self.verd)
        for i, (o, x, y) in enumerate(self.markers):
            d = abs(self.t[x] - y)
            res = 0 if d == 0 else (1 if d == 1 else 2)
            pts = (3 * w, w, 0)[res]
            self.score[o] += pts
            if res == 0:
                self.sealed |= 1 << x
            parts.append(f"P{o} {ename(x)}@{y} {('Exact', 'Near', 'Wrong')[res]}"
                         + (f" +{pts}" if pts else "") + (" (sealed)" if res == 0 else ""))
            if not self._nolog:
                self.verd.append((self.ed, o, x, y, res))
        if not self._nolog:
            for q in (0, 1):
                li = len(self._obs[q])
                for v in range(nv, nv + len(self.markers)):
                    self.seen[q].append((li, 2 * v + 1))
                    self.vseen[q].append((li, v))
        self.emit(None, f"Edition {self.ed} verdicts: {'; '.join(parts) or 'no entries'}. "
                        f"Score: P0 {self.score[0]} - P1 {self.score[1]}.")
        self.markers = []
        if self.ed >= C.ED:
            self.ed = C.ED + 1
            self.stage = 0
            return
        self._begin_edition(self.ed + 1)

    def _do_chance(self, a):
        C = self.C
        hi = len(self._hist)
        t = self.cq.pop(0)
        k = t[0]
        if k == "t":
            self.t += (a + 1,)
        elif k == "f":
            tt = self.t[-1]
            self.f += (0 if a == 0 else (a if a < tt else a + 1),)
        elif k == "tau":
            self.tau += (a + 1,)
        elif k == "ls":
            self.pend = (a, hi)
        elif k == "lx":
            self.pend = self.pend + (a, hi)
        elif k == "ly":
            s, hs, x, hx = self.pend
            self.future += ((s, x, a, hs, hx, hi),)
            self.pend = ()
        else:                                  # deed
            p = t[1]
            dd = list(self.deeds)
            dd[p] = dd[p] + (a,)
            self.deeds = tuple(dd)
            if not self._nolog:
                li = len(self._obs[p])
                self.priv[p].append((li, (hi,), "d", (a,)))
                d = ("d", a, self.t[a])
                self.emit(p, self._render(d), d)
        if self.cq:
            return
        if self.ed == 0:
            return self._begin_edition(1)
        self._next_offer()

    # ------------------------------------------------------------ scoring
    def _returns(self):
        return [1.0, -1.0] if self.score[0] > self.score[1] else [-1.0, 1.0]

    def _best(self, xs, era=-1):
        """Best verdict points (in units of w) an entry on one of events xs could get now."""
        sl, Y = self.slots, self.C.Y
        best = 0
        for x in xs:
            ty = self.t[x]
            lo, hi = (1, Y) if era < 0 else (8 * era + 1, min(Y, 8 * era + 8))
            if lo <= ty <= hi and sl[ty] < 2:
                return 3
            for y in (ty - 1, ty + 1):
                if lo <= y <= hi and sl[y] < 2:
                    best = 1
        return best

    def heuristic(self, player):
        C = self.C
        h = float(self.score[0] - self.score[1])
        if 1 <= self.ed <= C.ED:
            w = C.W[self.ed - 1]
            t = self.t
            for o, x, y in self.markers:
                d = abs(t[x] - y)
                pts = 3 * w if d == 0 else (w if d == 1 else 0)
                h += pts if o == 0 else -pts
            h += FUTURE_ENTRY * w * ((self.R - self.made[0]) - (self.R - self.made[1]))
            if self.stage and not self.cq:
                p = self._active()
                st = self.stage
                if st == 1:
                    op = self._open()
                    xs = [x for x in range(C.E) if (op >> x) & 1]
                    b = self._best(xs)
                elif st == 2:
                    op = self._open()
                    xs = [8 * self.sf + j for j in range(8) if (op >> (8 * self.sf + j)) & 1]
                    b = self._best(xs)
                else:
                    b = self._best([self.sx], self.sr if st == 4 and C.Y > 24 else -1)
                v = (b - FUTURE_ENTRY) * w          # the pending entry replaces a future one
                h += v if p == 0 else -v
        return h if player == 0 else -h

    # ------------------------------------------------------------ presentation
    def _action_str(self, player, a):
        if a < NOFFER and self.stage == 0:
            l, s, x, y = self.offer[a]
            return f"Take letter {LABELS[a]} ({SCRIBES[s]} {ename(x)}-{ename(y)})"
        if a == ENTER and self.stage == 0:
            return "Enter (all seven letters are announced, then you place a marker)"
        if FOLIO <= a < EVENT:
            return f"Enter in folio {chr(65 + a - FOLIO)}"
        if EVENT <= a < YEAR:
            return f"Enter event {ename(8 * self.sf + a - EVENT)}"
        if a >= ERA:
            k = a - ERA
            return f"Years {8 * k + 1}-{min(self.C.Y, 8 * k + 8)}"
        y = a - YEAR + 1 if self.C.Y <= 24 else 8 * self.sr + a - YEAR + 1
        return f"Place {ename(self.sx)} at year {y}"

    def aids_text(self, player):
        lines = {}
        L = self.letters
        verd = []
        for li, fid in self.seen[player]:
            if fid & 1:
                e, o, x, y, r = self.verd[fid // 2]
                verd.append(f"E{e} {ename(x)}@{y} {('Exact', 'Near', 'Wrong')[r]}")
            else:
                s, e, x, y = L[fid // 2]
                lines.setdefault(e, []).append(f"{SCRIBES[s]} {self._lt(s, x, y, self._content(s, e, x, y))}")
        txt = "Letters known to you, by edition: " + (" | ".join(
            f"E{e}: " + ", ".join(v) for e, v in sorted(lines.items())) or "none")
        return txt + ". Verdicts: " + (", ".join(verd) or "none") + "."

    def status_text(self, player):
        C = self.C
        opp = 1 - player
        if self.ed > C.ED and not self.cq:
            return (f"Game over. You are Player {player}. Final score: you {self.score[player]}, opponent "
                    f"{self.score[opp]} (Player 1 wins ties).")
        if self.ed == 0 or self.cq:
            return f"You are Player {player}. The next offer is being dealt."
        w = C.W[self.ed - 1]
        L = [f"You are Player {player}. Edition {self.ed} of {C.ED} (weight {w}: Exact {3 * w}, Near {w}), "
             f"turn {self.tn} of {2 * C.T}. Turns left this edition including the current one: you "
             f"{C.T - self.used[player]}, opponent {C.T - self.used[opp]}.",
             f"Score: you {self.score[player]}, opponent {self.score[opp]} (Player 1 wins ties).",
             f"Entries this edition: you {self.made[player]} of {self.R}, opponent {self.made[opp]} of {self.R}."]
        mk = ", ".join(f"{ename(x)}@{y} ({'you' if o == player else 'opponent'})" for o, x, y in self.markers)
        L.append(f"Markers this edition: {mk or 'none'}.")
        full = [y for y in range(1, C.Y + 1) if self.slots[y] >= 2]
        if full:
            L.append("Years with both spaces taken: " + ", ".join(map(str, full)) + ".")
        sealed = [ename(x) for x in range(C.E) if (self.sealed >> x) & 1]
        L.append(f"Sealed events (closed for the rest of the game): {', '.join(sealed) or 'none'}.")
        L.append("Your deeds: " + "; ".join(f"{ename(x)} is year {self.t[x]}" for x in self.deeds[player]) + ".")
        L.append("Current offer: " + ", ".join(f"{LABELS[i]} {SCRIBES[s]} {ename(x)}-{ename(y)}"
                                               for i, (l, s, x, y) in enumerate(self.offer)) + ".")
        me = self._active() == player
        if self.stage == 0:
            L.append("Your turn: take a letter" + (" or enter." if self.made[player] < self.R else ".")
                     if me else "Opponent's turn.")
        else:
            who = "You are" if me else "The opponent is"
            what = {1: "choosing a folio", 2: f"choosing an event in folio {chr(65 + max(self.sf, 0))}",
                    3: f"choosing the era for {ename(self.sx)}", 4: f"choosing the year for {ename(self.sx)}"}
            L.append(f"{who} entering: {what[self.stage]}.")
        if self.memory_aids:
            L.append(self.aids_text(player))
        return "\n".join(L)

    # ------------------------------------------------------------ memory views
    def facts(self, p):
        return [(li, fid, VERDICT_COST if fid & 1 else LETTER_COST, 0) for li, fid in self.seen[p]]

    def fact_cost(self, fid):
        return VERDICT_COST if fid & 1 else LETTER_COST

    def known_all(self, p):
        return _mask(fid for _, fid in self.seen[p])

    def summary_size(self, p):
        return sum(self.fact_cost(fid) for _, fid in self.seen[p])

    def summary_facts(self, p, budget):
        """A generous fixed-priority note (no public schedule tells which event matters next): every
        verdict first (unit facts), then letters in the order written (earliest editions are the most
        likely to be honest), while they fit. As a streaming policy: keep letters first come, first kept;
        a new verdict evicts the most recent letter."""
        held, tot = [], 0.0
        for li, fid in self.seen[p]:
            if fid & 1 and tot + VERDICT_COST <= budget:
                held.append(fid)
                tot += VERDICT_COST
        for li, fid in self.seen[p]:
            if not fid & 1:
                if tot + LETTER_COST > budget:
                    break
                held.append(fid)
                tot += LETTER_COST
        return set(held)

    def starts(self, p):
        return self.estart[p].tolist()

    def next_use(self, item, t):
        return t

    def _unit(self, p, vids):
        C = self.C
        full = ((1 << (C.Y + 1)) - 1) & ~1
        unit = [full] * C.E
        for x in self.deeds[p]:
            unit[x] = 1 << self.t[x]
        for v in vids:
            e, o, x, y, r = self.verd[v]
            if r == 0:
                m = 1 << y
            elif r == 1:
                m = ((1 << (y - 1)) | (1 << (y + 1))) & full
            else:
                m = full & ~((1 << (y - 1)) | (1 << y) | (1 << (y + 1)))
            unit[x] &= m
        return unit

    def memory_view(self, p, mode):
        if mode is None:
            fids = [fid for _, fid in self.seen[p]]
        elif mode[0] == "s":
            fids = list(self.summary_facts(p, mode[1]))
        else:
            cut = self._window_cut(p, mode)
            fids = [fid for li, fid in self.seen[p] if li >= cut]
        C = self.C
        L = self.letters.tolist()
        lets = []
        vids = []
        for fid in fids:
            if fid & 1:
                vids.append(fid // 2)
            else:
                s, e, x, y = L[fid // 2]
                lets.append((s, e, x, y, self._content(s, e, x, y)))
        return View(C.E, C.Y, C.ED, self._unit(p, vids), lets, self.t, self.f, self.tau, fids)

    def forgetting_options(self, p):
        """{action: ("year", log index)} at a year choice: years that p's own remembered verdicts on this
        event rule out (Wrong at y rules out y-1..y+1; Near at y rules out all but y-1 and y+1)."""
        if self.cq or self.stage != 4 or self.ed < 1 or self.ed > self.C.ED or self._active() != p:
            return {}
        x, Y = self.sx, self.C.Y
        bad = {}
        for li, v in self.vseen[p]:
            e, o, xx, y, r = self.verd[v]
            if xx != x:
                continue
            ex = (y - 1, y, y + 1) if r == 2 else (tuple(z for z in range(1, Y + 1) if abs(z - y) != 1) if r == 1 else ())
            for z in ex:
                bad[z] = li
        out = {}
        for a in self.legal_actions():
            y = a - YEAR + 1 if Y <= 24 else 8 * self.sr + a - YEAR + 1
            if y in bad:
                out[a] = ("year", bad[y])
        return out

    # ------------------------------------------------------------ determinization
    def world(self, player, rng, view):
        C = self.C
        E = C.E
        view.step(rng)
        w = self.clone()
        w.__dict__.pop("_fview", None)
        t, f, tau = tuple(view.t), tuple(view.f), tuple(view.tau)
        w.t, w.f, w.tau = t, f, tau
        hsub = {}
        for x in range(E):
            hsub[2 * x] = t[x] - 1
            fx = f[x]
            hsub[2 * x + 1] = 0 if fx == 0 else (fx if fx < t[x] else fx - 1)
        for s in range(NS):
            hsub[2 * E + s] = tau[s] - 1
        fut = []                               # undealt offers of this edition: nobody has seen them
        for s, x, y, hs, hx, hy in self.future:
            s, x = rng.randrange(NS), rng.randrange(E)
            y = rng.randrange(E - 1)
            y += y >= x
            hsub[hs], hsub[hx], hsub[hy] = s, x, y
            fut.append((s, x, y, hs, hx, hy))
        w.future = tuple(fut)
        o = 1 - player
        new = rng.sample(range(E), len(self.deeds[o]))
        dd = list(w.deeds)
        dd[o] = tuple(new)
        w.deeds = tuple(dd)
        pv, newd, k = [], {}, 0
        for li, hidx, kind, data in self.priv[o]:
            if kind == "d":
                x = new[k]
                k += 1
                hsub[hidx[0]] = x
                newd[li] = ("d", x, t[x])
                pv.append((li, hidx, kind, (x,)))
            else:
                tag, lab, l, s, x, y = data
                e = int(tag[1:tag.index(" ")])
                newd[li] = ("l", tag, lab, s, x, y, w._content(s, e, x, y))
                pv.append((li, hidx, kind, data))
        w.priv[o] = Log(tuple(pv))
        w._rewrite_private(o, [(li, newd.get(li, d)) for li, d in self._pd[o]], hsub)
        return w

    def _fast_resample(self, player, rng):
        if len(self.deeds[1]) < self.C.DEEDS or self.ed == 0:
            return None
        key = (len(self._hist), player, self.nlet, self.t)
        c = self.__dict__.get("_fview")
        if c is None or c[0] != key:
            c = (key, self.memory_view(player, None))
            self.__dict__["_fview"] = c
        return self.world(player, rng, c[1])

    def resample_forgetful(self, player, rng, k):
        return self.world(player, rng, self.memory_view(player, None if k is None else ("k", k)))


_RULES = (Path(__file__).parent / "rules" / "turncoat_annals.md").read_text(encoding="utf-8")


class TurncoatGame(SCGame):
    E = 32
    ED = 4
    T = 30
    N = 4
    DEEDS = 2
    TOK_RATIO_G = 2.23        # Qwen2.5 tokens per chars/4 of the log (measured, greedy self-play, loads 0-1)
    STATE_CLS = TurncoatState
    NUM_DISTINCT_ACTIONS = 52

    @classmethod
    def finish(cls):
        E, ED = cls.E, cls.ED
        cls.Y = Y = E // 2
        cls.NF = (E + 7) // 8
        cls.NERA = (Y + 7) // 8
        cls.ALL = (1 << E) - 1
        cls.W = tuple(1 for _ in range(ED)) if ED < 4 else tuple(-(-4 * e // ED) for e in range(1, ED + 1))
        cls.OUT_T = [(a, 1.0 / Y) for a in range(Y)]
        cls.OUT_F = [(0, 1 - FORGE_P)] + [(a, FORGE_P / (Y - 1)) for a in range(1, Y)]
        cls.OUT_TAU = [(a, 1.0 / (ED + 1)) for a in range(ED + 1)]
        cls.OUT_S = [(a, 1.0 / NS) for a in range(NS)]
        cls.OUT_E = [(a, 1.0 / E) for a in range(E)]
        cls.OUT_EX = [[(a, 1.0 / (E - 1)) for a in range(E) if a != x] for x in range(E)]
        cls.MAX_CHANCE_OUTCOMES = max(E, Y, ED + 1, NS)
        cls.MAX_GAME_LENGTH = 2 * cls.T * ED + 4 * 2 * cls.N * ED
        cls.RULES = _RULES.format(E=E, Y=Y, ED=ED, T=cls.T, TT=2 * cls.T, N=cls.N, D=cls.DEEDS,
                                  LASTF=chr(64 + cls.NF), TAUMAX=ED + 1,
                                  WTXT=("w = 1 in every edition" if ED < 4 else
                                        "w = the quarter of the game the edition is in (1 to 4)"),
                                  YEARS=("choose the year (1 to " + str(Y) + ")" if Y <= 24 else
                                         "choose an era of 8 years, then the year"))
        return cls


def _level(lv, **kw):
    return type(f"TurncoatGame{lv}", (TurncoatGame,), {"SHORT_NAME": f"turncoat_annals_{lv}",
                                                        "LONG_NAME": f"Turncoat Annals (load {lv})", **kw}).finish()


LEVELS = {
    0: _level(0, E=16, ED=2, T=25, N=3, DEEDS=1),     # 100 turns, ~136 decisions, ~13k Qwen tokens
    1: _level(1, E=32, ED=4, T=35, N=6, DEEDS=2),     # 280 turns, ~420 decisions, ~35k
    2: _level(2, E=48, ED=8, T=31, N=3, DEEDS=3),     # 496 turns, ~640 decisions, ~64k
    3: _level(3, E=64, ED=12, T=42, N=3, DEEDS=4),    # 1,008 turns, ~1,230 decisions, ~129k
}
