"""Canker & Comb (batch-4 memory design cand4_08), v0.2 long game.

Two rival beekeepers share one row of N fruit trees for S seasons. Every tree instance (the initial
trees and every sapling) has a hidden rot and a hidden strain (copper / sulphur) that change by fixed
public rules: harvests (+1), matching sprays (-2), season-end weather, dust, stumps and hive healing.
Players see hums (window counts after acts), one gust per turn, honey / dust at season ends, harvest
yields and withers; each sees only their own scouts and patron lines. See rules/canker_comb.md.

Judge's revision (the one documented revision), as applied: ONE gust per turn (the design had two),
and it is coarser: it reports only the number of sporing trees among the living trees of its 3-spot
window and the strain of each of them (no clean / pale counts); a scout shows the rot, and the strain
only if the tree is sporing (rot >= 4; the design showed it from rot 1). Strain is therefore seen only
while a tree is sporing (scout, gust, dust), so strain facts are rare and become old.

Changes needed for the long form / the framework (not rule changes): loads set N, H, k, S, T (the
design's table, with S recalibrated to the token targets and kept even for seat balance); the last
season end skips the rot update, withers and sprouts (they cannot affect the score); a scout of a stump
gives no private line; patron picks print a one-line public notice (the pick itself is hidden).
Tuning (the design names the weather rate as the ecology knob): weather is dry 2/3, copper-damp 1/6,
sulphur-damp 1/6 (design: 1/3 each). Damp weather moves every rot >= 1 tree of the matching strain, so
it leaks strains through later hums and yields within a few seasons and drives turnover; with 1/3 each,
a player remembering only the last 8k tokens knew the strains almost as well as full memory (0.86 vs 0.88
probability of the true strain, load 1); with 1/6 the gap is 0.65 vs 0.79 (load 1) and 0.60 vs 0.85
(load 3). Greedy self-play then has ~50% of living trees at rot >= 1 (rot 0 50%, 1 27%, 2 13%, pale or
sporing ~10%), ~88% of spots living; the design's 20-40% at rot >= 1 is not reachable under its rules
because harvesting (the main score source) adds +1 every time.

Hidden values and facts
-----------------------
Hidden values: the (rot, strain) pair each tree instance starts with (initial trees: 10 outcomes,
saplings: 6), plus the opponent's patron spots (hidden choices, action ids 25 + spot). Given the public
history (sprays, harvests, hive coverage, dust, stumps, weather, withers), every instance's trajectory
is a function of its own pair only. The real state tracks, for each live instance, the current rot under
every candidate pair (``cr``) and which candidates are consistent with the wither history (``am``).
Facts (``F``): one-tree facts "O" (own scouts, public harvest yields, own patron lines) store the set of
consistent candidates; window facts "W" (hums, gusts, honey, dust; 1-3 living trees of a 3-spot window)
store each tree's band code (clean / pale / sporing copper / sporing sulphur) under every candidate.

Sampler (exact)
---------------
Each instance's consistent candidates are merged into classes that no held fact can tell apart (same
codes at every held window fact, and the same current rot and strain if alive). Instances with a single
class are constants. Window facts become tables over the classes of the multi-class instances they touch;
a chain over spots (forward filtering with the pair state (x_{i-1}, x_i), backward sampling) draws the
joint exactly, where a spot's variable is the tuple of the classes of its multi-class instances. Within a
class a candidate is drawn by its prior weight. The view (classes, tables, forward messages) is built
once per decision; each world is one backward pass. Largest spot domain seen in self-play: 96
(load 3, full memory), 16 (load 1); a domain above ``CAP`` raises (never seen). Opponent patrons: a
uniform random set of the right size (exact given the log; the opponent's policy is ignored, as everywhere).
Full-memory worlds are real games: chance outcomes of tree instances and the opponent's patron picks are rewritten via ``_hsub``,
the opponent's private lines (scouts, patron picks, patron reports) are re-rendered from the world, and
its patron tally is recomputed.

Memory conditions
-----------------
* all / sB (summary): the instance structure (births, deaths, hive coverage, dust, weather, sprays and
  harvests: public history kept in the cloned state) is used to project candidate pairs from birth; only
  the held facts constrain them. So a summary player gets the whole public history for free (generous:
  measured summary resistance is a lower bound).
* kK / rT (windows): the player remembers only the log from the cut on. Each tree alive at the cut gets
  a fresh (rot, strain) at the cut, drawn from the orchard prior ``CUT_W`` (the rot distribution of
  living trees in self-play), saplings born later their sapling prior; both are projected through the
  public events after the cut only, and constrained by the remembered facts and withers. A k0 world thus
  knows only the status (trees, stumps, hives, keepers, harvest marks, weather, scores, own patron spots
  and tally): the public history before the cut is dropped, so measured memory dependence is not a
  lower bound in that respect. Forgetful worlds need not be real histories: their opponent patron tally
  is a fixed estimate and only the opponent's patron-pick lines are re-rendered.
* Summary (Belady) retention: there is no public schedule; ``next_use`` says a fact about a tree that is
  alive is needed now and a fact whose trees are all dead is never needed, so the summary drops facts
  about dead trees first, then the oldest facts.

Action ids: 0-24 turn = (step + 2) * 5 + act, step in -2..2, act 0 scout, 1 copper spray, 2 sulphur
spray, 3 harvest, 4 hive; 25 + j: pick spot j as a patron. Chance outcomes: initial tree 2 * rot +
strain (0-9), weather (0 dry, 1 copper-damp, 2 sulphur-damp), gust spot (0..N-1), sapling 2 * rot +
strain (0-5).
"""

from __future__ import annotations

import bisect
import itertools
from pathlib import Path

import numpy as np
import pyspiel

from membench.games.longbase import Log, LongState
from scbench.games.base import SCGame

CHANCE = pyspiel.PlayerId.CHANCE
SCOUT, SPRAY_CU, SPRAY_SU, HARVEST, HIVE = range(5)
PATRON = 25
INIT_W = (3, 3, 2, 1, 1)          # initial rot 0-4 (strain 50/50)
SAP_R = 3                         # sapling rot 0-2 uniform
WEATHER_P = (2 / 3, 1 / 6, 1 / 6)  # dry, copper-damp, sulphur-damp (tuned; the design had 1/3 each)
CUT_W = (50, 27, 13, 3, 4, 3, 1)   # orchard prior of a forgotten living tree, rot 0-6 (greedy self-play, load 1;
                                  # rot 6 occurs mid-season only: a harvested rot-5 tree)
NCUT = 2 * len(CUT_W)
STRAIN = ("copper", "sulphur")
WEATHER = ("dry", "copper-damp", "sulphur-damp")
YIELD = (3, 3, 2, 1)
WITHER = 6
KOMI = 0.5
HZ = 5                            # heuristic horizon (seasons)
ONE_COST = 11.0                   # Qwen tokens per one-tree fact in the compact note (aids format, measured)
WIN_COST = 20.0                   # per window fact ("S12 h8 7a/8b/9a 2c1s; ", measured)
CAP = 20000                       # largest spot domain handled by the exact chain (seen: 96)


def yld(r):
    return YIELD[r] if r < 4 else 0


def code(r, s):
    return 0 if r <= 2 else (1 if r == 3 else 2 + s)


def end_upd(r, s, ncu, nsu, nst, und, weather):
    d = (ncu if s == 0 else nsu) + nst
    if r >= 1 and weather == s + 1:
        d += 1
    if r >= 3:
        d += 1
    elif und:
        d -= 1
    r += d
    return r if r > 0 else 0


_LUT = {}


def lut(n, obs):
    """0/1 table over the band codes (0-3) of n trees for a window observation
    obs = (clean count, sporing count, copper-sporing count, strain-set mask), -1 = not observed."""
    key = (n, obs)
    t = _LUT.get(key)
    if t is None:
        oc, ons, ocu, om = obs
        t = np.zeros((4,) * n)
        for cb in itertools.product(range(4), repeat=n):
            nc = sum(1 for c in cb if c == 0)
            ns = sum(1 for c in cb if c >= 2)
            ncu = sum(1 for c in cb if c == 2)
            sm = 0
            for c in cb:
                if c >= 2:
                    sm |= 1 << (c - 2)
            if (oc < 0 or nc == oc) and (ons < 0 or ns == ons) and (ocu < 0 or ncu == ocu) and (om < 0 or sm == om):
                t[cb] = 1.0
        _LUT[key] = t
    return t


def obs_ok(codes, obs):
    return lut(len(codes), obs)[tuple(codes)] > 0


def smask_names(m):
    return "+".join(STRAIN[s] for s in (0, 1) if (m >> s) & 1)


class View:
    """Held facts of a memory condition, with the exact chain prepared for drawing worlds."""

    __slots__ = ("mask", "cons", "cut", "cur", "cls", "chain", "indep", "spots", "maps", "alpha", "psi",
                 "D", "N", "stats")

    def draw(self, rng):
        """inst -> candidate."""
        N = self.N
        x = [0] * N
        D, alpha, psi = self.D, self.alpha, self.psi
        if self.chain:
            v = alpha[N - 1][:, 0]
            x[N - 1] = _pick(v, rng)
            for c in range(N - 1, 0, -1):
                if D[c - 1] == 1:
                    continue
                xn = x[c + 1] if c + 1 < N else 0
                v = alpha[c - 1][:, x[c]]
                ps = psi.get(c)
                if ps is not None:
                    v = v * ps[:, x[c], xn]
                x[c - 1] = _pick(v, rng)
        k_of = {}
        for i in range(N):
            for inst, m in self.maps[i]:
                k_of[inst] = int(m[x[i]])
        for inst, cw in self.indep:
            k_of[inst] = _pick(cw, rng)
        out = {}
        for inst, classes in self.cls.items():
            k = k_of.get(inst, 0)
            cands, ws = classes[k]
            out[inst] = cands[0] if len(cands) == 1 else rng.choices(cands, ws)[0]
        return out


def _pick(v, rng):
    if len(v) == 1:
        return 0
    cs = np.cumsum(v)
    i = int(np.searchsorted(cs, rng.random() * cs[-1], side="right"))
    return min(i, len(v) - 1)


def _prepare(N, insts, factors):
    """insts: {inst: (spot, live, weights, bits, cur)}; cur: tuple of (rot) per candidate or None.
    factors: [(center, insts tuple, codes tuple, obs)]. Returns a View (without mask / cons / cut)."""
    v = View()
    v.N = N
    cols = {i: [] for i in insts}
    for _, fi, fc, _ in factors:
        for i, c in zip(fi, fc):
            cols[i].append(c)
    cls, rep = {}, {}
    for i, (spot, live, ws, bits, cur) in insts.items():
        col = cols[i]
        groups = {}
        for c in range(len(ws)):
            if not (bits >> c) & 1:
                continue
            key = tuple(cc[c] for cc in col)
            if live:
                key += (cur[c], c & 1)
            groups.setdefault(key, []).append(c)
        if not groups:
            raise RuntimeError(f"no consistent candidate for tree instance {i}")
        cl = [(cs, [ws[c] for c in cs]) for cs in groups.values()]
        cls[i] = cl
        rep[i] = [cs[0] for cs, _ in cl]
    cw = {i: np.array([sum(w) for _, w in cl], dtype=float) for i, cl in cls.items()}
    tables = {}
    for center, fi, fc, obs in factors:
        idx, multi = [], []
        for i, c in zip(fi, fc):
            r = rep[i]
            if len(r) == 1:
                idx.append(c[r[0]])
            else:
                multi.append(i)
                idx.append(np.array([c[k] for k in r]))
        t = lut(len(fi), obs)
        if not multi:
            if t[tuple(idx)] <= 0:
                raise RuntimeError("held facts contradict each other")
            continue
        m = len(multi)
        j = 0
        for a in range(len(idx)):
            if not isinstance(idx[a], int):
                shape = [1] * m
                shape[j] = -1
                idx[a] = idx[a].reshape(shape)
                j += 1
        tb = t[tuple(idx)]
        if m == 1:
            cw[multi[0]] = cw[multi[0]] * tb
            continue
        key = tuple(multi)
        old = tables.get(key)
        tables[key] = tb if old is None else old * tb
    for i, w in cw.items():
        if w.sum() <= 0:
            raise RuntimeError(f"held facts exclude every class of tree instance {i}")
    inchain = set()
    for key in tables:
        inchain.update(key)
    v.cls = cls
    v.indep = [(i, cw[i]) for i in cls if len(cls[i]) > 1 and i not in inchain]
    spots = [[] for _ in range(N)]
    for i in sorted(inchain):
        spots[insts[i][0]].append(i)
    D = [1] * N
    maps = [[] for _ in range(N)]
    phi = []
    for s in range(N):
        sizes = [len(cls[i]) for i in spots[s]]
        d = 1
        for z in sizes:
            d *= z
        if d > CAP:
            raise RuntimeError(f"spot domain {d} too large")
        D[s] = d
        f = np.ones(d)
        stride = d
        ar = np.arange(d)
        for i, z in zip(spots[s], sizes):
            stride //= z
            m = (ar // stride) % z
            maps[s].append((i, m))
            f = f * cw[i][m]
        phi.append(f)
    v.D, v.maps, v.spots = D, maps, spots
    psi = {}
    for key, tb in tables.items():
        sp = [insts[i][0] for i in key]
        lo, hi = min(sp), max(sp)
        c = lo + 1 if hi - lo == 2 else lo
        shp = (D[c - 1] if c > 0 else 1, D[c], D[c + 1] if c + 1 < N else 1)
        idx = []
        for i, s in zip(key, sp):
            ax = s - c + 1
            m = dict(maps[s])[i]
            sh = [1, 1, 1]
            sh[ax] = -1
            idx.append(m.reshape(sh))
        g = tb[tuple(idx)]
        old = psi.get(c)
        psi[c] = np.broadcast_to(g, shp) * (1.0 if old is None else old)
    v.psi = psi
    v.chain = bool(tables)
    alpha = [None] * N
    if v.chain:
        prev = phi[0].reshape(1, -1)
        for c in range(N):
            nphi = phi[c + 1] if c + 1 < N else np.ones(1)
            ps = psi.get(c)
            if ps is None:
                a = prev.sum(axis=0)[:, None] * nphi[None, :]
            else:
                a = np.einsum("ab,abc->bc", prev, ps) * nphi[None, :]
            z = a.sum()
            if z <= 0:
                raise RuntimeError("held facts are inconsistent (chain)")
            a = a / z
            alpha[c] = a
            prev = a
    v.alpha = alpha
    v.stats = {"maxD": max(D), "chain": len(inchain), "classes": sum(len(c) for c in cls.values())}
    return v


class CankerState(LongState):
    _MUT = ("rot", "strn", "ins", "harv", "stage", "hv", "kp", "fruit", "honey", "tally", "shed", "cr", "am", "cq")
    _NEST = ("hq", "pat")
    _LOGS = ("F", "PEV", "INS", "DEAD", "PCL")
    _LOGS2 = ("seen", "priv", "sstart")

    # ------------------------------------------------------------ setup
    def _setup(self):
        self.C = g = type(self.get_game())
        self.TOK_RATIO = g.TOK_RATIO_G
        N = g.N
        self.rot = [-1] * N
        self.strn = [-1] * N
        self.ins = [-1] * N
        self.harv = [0] * N
        self.stage = [0] * N
        self.hv = [0] * N
        self.kp = [0, N - 1]
        self.fruit = [0, 0]
        self.honey = [0, 0]
        self.tally = [0, 0]
        self.shed = [g.H, g.H]
        self.cr = [()] * N
        self.am = [0] * N
        self.hq = [[], []]
        self.pat = [[], []]
        self.phx = ((), ())
        self.cq = [("t", j) for j in range(N)] + [("w",)]
        self.season = -1
        self.tdone = 0
        self.actor = 0
        self.phase = 0
        self.weather = 0
        self.F = Log()
        self.PEV = Log()
        self.INS = Log()
        self.DEAD = Log()
        self.PCL = Log()
        self.seen = [Log(), Log()]
        self.priv = [Log(), Log()]
        self.sstart = [Log(), Log()]
        self._vc = None

    # ------------------------------------------------------------ structure
    def _cur_player(self):
        if self.cq:
            return CHANCE
        if self.season >= self.C.S:
            return pyspiel.PlayerId.TERMINAL
        if self.phase == 2:
            return 0 if len(self.pat[0]) < self.C.K else 1
        return self.actor

    def _chance(self):
        t = self.cq[0][0]
        if t == "t":
            return [(c, INIT_W[c // 2] / 20.0) for c in range(10)]
        if t == "s":
            return [(c, 1.0 / (2 * SAP_R)) for c in range(2 * SAP_R)]
        if t == "w":
            return [(a, WEATHER_P[a]) for a in range(3)]
        N = self.C.N
        return [(a, 1.0 / N) for a in range(N)]

    def _visible(self, actor, action):
        if actor == CHANCE:
            t = self.cq[0][0]
            return (False, False) if t in ("t", "s") else (True, True)
        if action >= PATRON:
            return (actor == 0, actor == 1)
        return (True, True)

    def _legal(self, p):
        N = self.C.N
        if self.phase == 2:
            return [PATRON + j for j in range(N) if j not in self.pat[p]]
        k = self.kp[p]
        out = []
        for d in (-2, -1, 0, 1, 2):
            x = k + d
            if x < 0 or x >= N:
                continue
            b = (d + 2) * 5
            out.append(b + SCOUT)
            if self.rot[x] >= 0:
                out.append(b + SPRAY_CU)
                out.append(b + SPRAY_SU)
                if not self.harv[x]:
                    out.append(b + HARVEST)
                if not self.hv[x]:
                    out.append(b + HIVE)
        return out

    # ------------------------------------------------------------ facts
    def _li(self):
        return (len(self._obs[0]), len(self._obs[1]))

    def _ev(self, *e):
        self.PEV.append(self._li() + e)

    def _window(self, kind, center):
        """A window observation over the living trees of center-1..center+1 (kind h hum, g gust,
        y honey, d dust). Emits the line; returns (spots, true codes)."""
        N = self.C.N
        rot, strn = self.rot, self.strn
        sp = [j for j in (center - 1, center, center + 1) if 0 <= j < N and rot[j] >= 0]
        cds = [code(rot[j], strn[j]) for j in sp]
        nc = sum(1 for c in cds if c == 0)
        ns = sum(1 for c in cds if c >= 2)
        ncu = sum(1 for c in cds if c == 2)
        sm = 0
        for c in cds:
            if c >= 2:
                sm |= 1 << (c - 2)
        tag = f"S{self.season + 1}"
        if kind == "h":
            q = self.hv[center] - 1
            obs = (nc, ns, -1, -1)
            text = f"Hum of hive {center + 1} (P{q}): {nc} clean, {ns} sporing."
        elif kind == "g":
            obs = (-1, ns, ncu, -1)
            lo, hi = max(0, center - 1) + 1, min(N - 1, center + 1) + 1
            if not sp:
                self.emit(None, f"Gust over {lo}-{hi}: no trees.")
                return sp, cds
            names = ", ".join(STRAIN[c - 2] for c in sorted(cds) if c >= 2)
            text = f"Gust over {lo}-{hi}: {ns} sporing" + (f" ({names})." if ns else ".")
        elif kind == "y":
            q = self.hv[center] - 1
            obs = (nc, 0, -1, -1)
            text = f"End {tag}: hive {center + 1} (P{q}) makes {nc} honey."
        else:
            q = self.hv[center] - 1
            obs = (-1, -1, -1, sm)
            text = f"End {tag}: hive {center + 1} (P{q}) is dusted ({smask_names(sm)})."
        if not self._nolog:
            fid = len(self.F)
            cr = self.cr
            codes = tuple(tuple(code(v, c & 1) for c, v in enumerate(cr[j])) for j in sp)
            self.F.append(("W", kind, center, tuple(self.ins[j] for j in sp), codes, obs, self.season))
            for x in (0, 1):
                self.seen[x].append((len(self._obs[x]), fid))
            self._ev("W", fid)
        self.emit(None, text)
        return sp, cds

    def _one(self, viewers, kind, j, obs, bits):
        """Record a one-tree fact about the instance on spot j; returns its fact id."""
        fid = len(self.F)
        self.F.append(("O", kind, self.ins[j], bits, obs, self.season, j, self.cr[j]))
        for x in viewers:
            self.seen[x].append((len(self._obs[x]), fid))
        return fid

    # ------------------------------------------------------------ dynamics
    def _do(self, actor, a):
        if actor == CHANCE:
            return self._do_chance(a)
        if a >= PATRON:
            return self._do_patron(actor, a - PATRON)
        p = actor
        N = self.C.N
        d, act = a // 5 - 2, a % 5
        x0 = self.kp[p]
        x = x0 + d
        self.kp[p] = x
        nl = self._nolog
        tag = f"S{self.season + 1}.{self.tdone + 1}"
        mv = f"{x0 + 1}>{x + 1}" if d else f"stays {x + 1}"
        rot = self.rot
        if act == SCOUT:
            self.emit(None, f"{tag} P{p}: {mv}, scouts {x + 1}.")
            if rot[x] >= 0:
                r = rot[x]
                s = self.strn[x] if r >= 4 else -1
                pd = ("sc", tag, x, r, s)
                if not nl:
                    bits = 0
                    for c, v in enumerate(self.cr[x]):
                        if v == r and (s < 0 or (c & 1) == s):
                            bits |= 1 << c
                    fid = self._one((p,), "s", x, (r, s), bits)
                    self.priv[p].append((len(self._obs[p]), "sc", fid))
                    self._ev("C", fid)
                self.emit(p, self._render(pd), pd)
        elif act == SPRAY_CU or act == SPRAY_SU:
            sp = act - SPRAY_CU
            self.emit(None, f"{tag} P{p}: {mv}, sprays {STRAIN[sp]} on {x + 1}.")
            if self.strn[x] == sp:
                rot[x] = max(0, rot[x] - 2)
            if not nl:
                self.cr[x] = tuple(max(0, v - 2) if (c & 1) == sp else v for c, v in enumerate(self.cr[x]))
                self._ev("S", self.ins[x], sp)
        elif act == HARVEST:
            r = rot[x]
            y = yld(r)
            self.fruit[p] += y
            self.harv[x] = 1
            if not nl:
                bits = 0
                for c, v in enumerate(self.cr[x]):
                    if yld(v) == y:
                        bits |= 1 << c
                fid = self._one((0, 1), "h", x, (y,), bits)
                self._ev("H", self.ins[x], fid)
                self.cr[x] = tuple(v + 1 for v in self.cr[x])
            rot[x] = r + 1
            self.emit(None, f"{tag} P{p}: {mv}, harvests {x + 1}: {y} fruit.")
        else:
            if self.shed[p] > 0:
                self.shed[p] -= 1
                src = "from shed"
            else:
                y = self.hq[p].pop(0)
                self.hv[y] = 0
                src = f"moved from {y + 1}"
            self.hv[x] = p + 1
            self.hq[p].append(x)
            self.emit(None, f"{tag} P{p}: {mv}, hive on {x + 1} ({src}).")
        for h in (x - 1, x, x + 1):
            if 0 <= h < N and self.hv[h]:
                self._window("h", h)
        self.cq.append(("g",))

    def _do_patron(self, p, j):
        self.pat[p].append(j)
        i = len(self.pat[p]) - 1
        ph = list(self.phx)
        ph[p] = ph[p] + (len(self._hist),)
        self.phx = tuple(ph)
        K = self.C.K
        self.emit(None, f"P{p} picks patron {i + 1} of {K} (hidden).")
        pd = ("pp", j, i, K)
        if not self._nolog:
            self.priv[p].append((len(self._obs[p]), "pp", i))
        self.emit(p, self._render(pd), pd)
        if len(self.pat[1]) == K:
            self.phase = 1
            self.cq.append(("w",))

    def _new_inst(self, j, c, kind):
        self.rot[j] = c // 2
        self.strn[j] = c & 1
        if self._nolog:
            return
        self.ins[j] = len(self.INS)
        self.INS.append((j, kind, len(self._hist), self.season, len(self.PEV)))
        n = 10 if kind == 0 else 2 * SAP_R
        self.cr[j] = tuple(cc // 2 for cc in range(n))
        self.am[j] = (1 << n) - 1
        self._ev("B", self.ins[j])

    def _do_chance(self, a):
        t = self.cq.pop(0)
        k = t[0]
        if k == "t":
            self._new_inst(t[1], a, 0)
        elif k == "s":
            self._new_inst(t[1], a, 1)
        elif k == "w":
            self.season += 1
            self.weather = a
            self.tdone = 0
            self.actor = self.season % 2
            self.phase = 1
            for p in (0, 1):
                self.sstart[p].append(len(self._obs[p]))
            self.emit(None, f"Season {self.season + 1} of {self.C.S}: weather {WEATHER[a]}; P{self.actor} moves first.")
        else:
            self._window("g", a)
            self.tdone += 1
            if self.tdone >= 2 * self.C.T:
                self._end_season()
            else:
                self.actor = 1 - self.actor

    def _end_season(self):
        g = self.C
        N = g.N
        s = self.season
        tag = f"End S{s + 1}:"
        rot, strn, hv = self.rot, self.strn, self.hv
        nl = self._nolog
        dust = [0] * N
        for h in range(N):
            if hv[h]:
                q = hv[h] - 1
                sp = [j for j in (h - 1, h, h + 1) if 0 <= j < N and rot[j] >= 0]
                m = 0
                for j in sp:
                    if rot[j] >= 4:
                        m |= 1 << strn[j]
                if m:
                    dust[h] = m
                    self._window("d", h)
                else:
                    self.honey[q] += sum(1 for j in sp if rot[j] <= 2)
                    self._window("y", h)
        if s >= 2 and len(self.pat[1]) == g.K:
            if not nl:
                rec = []
                for j in range(N):
                    if rot[j] >= 0:
                        b = 0
                        for c, v in enumerate(self.cr[j]):
                            if v <= 2:
                                b |= 1 << c
                        rec.append((self.ins[j], b))
                    else:
                        rec.append((-1, 0))
                self.PCL.append(tuple(rec))
            for q in (0, 1):
                cl = tuple(1 if 0 <= rot[j] <= 2 else 0 for j in self.pat[q])
                gain = 2 * sum(cl)
                self.tally[q] += gain
                pd = ("pl", s, tuple(self.pat[q]), cl, gain)
                if not nl:
                    li = len(self._obs[q])
                    self.priv[q].append((li, "pl", len(self.PCL) - 1))
                    for j, c in zip(self.pat[q], cl):
                        if rot[j] >= 0:
                            b = rec[j][1]
                            fid = self._one((q,), "p", j, (c,), b if c else ((1 << len(self.cr[j])) - 1) & ~b)
                            self._ev("P", fid)
                self.emit(q, self._render(pd), pd)
        if s == g.S - 1:
            self.season = g.S
            return
        # rot update (values at the start of the phase)
        new = list(rot)
        ents = []
        w = self.weather
        for j in range(N):
            r = rot[j]
            if r < 0:
                continue
            ncu = nsu = nst = 0
            und = False
            for h in (j - 1, j, j + 1):
                if 0 <= h < N:
                    if hv[h]:
                        m = dust[h]
                        if m:
                            ncu += m & 1
                            nsu += (m >> 1) & 1
                        else:
                            und = True
                    if h != j and rot[h] < 0:
                        nst += 1
            new[j] = end_upd(r, strn[j], ncu, nsu, nst, und, w)
            if not nl:
                nc = tuple(end_upd(v, c & 1, ncu, nsu, nst, und, w) for c, v in enumerate(self.cr[j]))
                self.cr[j] = nc
                wm = 0
                for c, v in enumerate(nc):
                    if v >= WITHER:
                        wm |= 1 << c
                died = new[j] >= WITHER
                if died:
                    self.DEAD.append((self.ins[j], s, self.am[j] & wm))
                else:
                    self.am[j] &= ~wm
                ents.append((self.ins[j], ncu, nsu, nst, und, died))
        if not nl:
            self._ev("E", w, tuple(ents))
        sprout = []
        for j in range(N):
            if rot[j] < 0:
                self.stage[j] += 1
                if self.stage[j] == 2:
                    sprout.append(j)
        withered = []
        for j in range(N):
            if rot[j] >= 0:
                if new[j] >= WITHER:
                    withered.append(j)
                    rot[j] = -1
                    strn[j] = -1
                    self.ins[j] = -1
                    self.stage[j] = 0
                    self.cr[j] = ()
                    self.am[j] = 0
                    if hv[j]:
                        q = hv[j] - 1
                        self.hq[q].remove(j)
                        self.shed[q] += 1
                        hv[j] = 0
                else:
                    rot[j] = new[j]
        if withered:
            self.emit(None, f"{tag} withered " + ", ".join(str(j + 1) for j in withered) + ".")
        if sprout:
            self.emit(None, f"{tag} saplings sprout on " + ", ".join(str(j + 1) for j in sprout) + ".")
            for j in sprout:
                self.cq.append(("s", j))
        self.harv = [0] * N
        if s == 1 and g.K > 0:
            self.phase = 2
        else:
            self.cq.append(("w",))

    # ------------------------------------------------------------ scoring
    def _totals(self):
        t = [self.fruit[q] + self.honey[q] + self.tally[q] for q in (0, 1)]
        t[1] += KOMI
        return t

    def _returns(self):
        t = self._totals()
        return [1.0, -1.0] if t[0] > t[1] else [-1.0, 1.0]

    def heuristic(self, player):
        o = 1 - player
        t = self._totals()
        d = t[player] - t[o]
        g = self.C
        s = self.season
        if s < 0 or s >= g.S:
            return d
        R = g.S - s
        hz = min(R, HZ)
        N = g.N
        rot = self.rot
        hvv = [0.0, 0.0]
        for h in range(N):
            q = self.hv[h]
            if q:
                spor, cl = False, 0
                for j in (h - 1, h, h + 1):
                    if 0 <= j < N:
                        r = rot[j]
                        if r >= 4:
                            spor = True
                        elif 0 <= r <= 2:
                            cl += 1
                hvv[q - 1] += -1.0 if spor else cl
        for q in (0, 1):
            hvv[q] += 0.8 * self.shed[q]
        pv = [0.0, 0.0]
        rp = min(HZ, g.S - max(s, 2))
        for q in (0, 1):
            for j in self.pat[q]:
                r = rot[j]
                pv[q] += 2.0 if 0 <= r <= 2 else (0.6 if r == 3 else 0.0)
        return d + 0.9 * hz * (hvv[player] - hvv[o]) + rp * (pv[player] - pv[o])

    # ------------------------------------------------------------ presentation
    def _render(self, d):
        k = d[0]
        if k == "sc":
            _, tag, x, r, s = d
            return f"{tag} you scout {x + 1}: rot {r}" + (f", {STRAIN[s]}." if s >= 0 else ".")
        if k == "pp":
            _, j, i, K = d
            return f"You pick spot {j + 1} as patron {i + 1} of {K} (private)."
        _, s, spots, cl, gain = d
        body = ", ".join(f"{j + 1} {'clean' if c else 'not clean'}" for j, c in zip(spots, cl))
        return f"End S{s + 1} patrons (private): {body}; +{gain} points."

    def _action_str(self, player, a):
        if a >= PATRON:
            return f"Pick spot {a - PATRON + 1} as a patron"
        d, act = a // 5 - 2, a % 5
        x = self.kp[player] + d
        mv = f"Step {d:+d} to {x + 1}" if d else f"Stay on {x + 1}"
        what = ("scout", "spray copper", "spray sulphur", "harvest", "place a hive")[act]
        if act == HIVE and self.shed[player] == 0 and self.hq[player]:
            what += f" (moves your hive from {self.hq[player][0] + 1})"
        return f"{mv}, {what}"

    def status_text(self, player):
        g = self.C
        o = 1 - player
        t = self._totals()
        if self.season >= g.S:
            return (f"Game over. You are Player {player}. Totals (fruit + honey + patrons{', + komi' if player else ''}): "
                    f"you {t[player]}, opponent {t[o]}.")
        if self.season < 0:
            return f"You are Player {player}. The orchard is being planted."
        N = g.N
        row = []
        for j in range(N):
            if self.rot[j] < 0:
                c = "stump"
            else:
                c = "tree" + (", harvested" if self.harv[j] else "")
            if self.hv[j]:
                c += f", hive P{self.hv[j] - 1}"
            ks = [f"P{q}" for q in (0, 1) if self.kp[q] == j]
            if ks:
                c += ", keeper " + "+".join(ks)
            row.append(f"{j + 1}: {c}")
        L = [f"You are Player {player}. Season {self.season + 1} of {g.S}, weather {WEATHER[self.weather]}; "
             f"turns this season: {self.tdone} of {2 * g.T} taken.",
             "Row: " + "; ".join(row) + "."]
        for q in (0, 1):
            who = "Your" if q == player else "Opponent's"
            hs = ", ".join(str(j + 1) for j in self.hq[q]) or "none"
            L.append(f"{who} hives (oldest first): {hs}; in shed {self.shed[q]}.")
        L.append(f"Fruit: you {self.fruit[player]}, opponent {self.fruit[o]}. Honey: you {self.honey[player]}, "
                 f"opponent {self.honey[o]}.")
        if self.pat[player]:
            L.append(f"Your patron spots: {', '.join(str(j + 1) for j in self.pat[player])}; your patron points: "
                     f"{self.tally[player]}.")
        if self.phase == 2:
            L.append("Patron picks: choose your next patron spot." if self.current_player() == player
                     else "The opponent is picking patron spots.")
        elif not self.cq:
            L.append("Your move." if self.current_player() == player else "Opponent to move.")
        if self.memory_aids:
            L.append(self.aids_text(player))
        return "\n".join(L)

    def _iname(self):
        """inst -> 'spot letter' name (a, b, c... in order of instances on that spot)."""
        cnt, out = {}, {}
        for i, rec in enumerate(self.INS):
            j = rec[0]
            n = cnt.get(j, 0)
            cnt[j] = n + 1
            out[i] = f"{j + 1}{chr(97 + n) if n < 26 else str(n)}"
        return out

    def aids_text(self, player):
        """Every fact the player holds, compactly (trees named spot + letter by instance)."""
        nm = self._iname()
        out = []
        for _, fid in self.seen[player]:
            r = self.F[fid]
            if r[0] == "O":
                _, k, i, _, obs, s, _, _ = r
                if k == "s":
                    out.append(f"S{s + 1} {nm[i]} rot {obs[0]}" + (f" {STRAIN[obs[1]]}" if obs[1] >= 0 else ""))
                elif k == "h":
                    out.append(f"S{s + 1} {nm[i]} {obs[0]} fruit")
                else:
                    out.append(f"S{s + 1} {nm[i]} {'clean' if obs[0] else 'not clean'}")
            else:
                _, k, c, insts, _, obs, s = r
                trees = "/".join(nm[i] for i in insts)
                oc, ons, ocu, om = obs
                if k == "h":
                    v = f"{oc}c{ons}s"
                elif k == "g":
                    v = f"{ons}s" + (f"({ocu}cu)" if ons else "")
                elif k == "y":
                    v = f"{oc} honey"
                else:
                    v = f"dust {smask_names(om)}"
                out.append(f"S{s + 1} {k}{c + 1} {trees} {v}")
        dead = ", ".join(f"{nm[i]} S{s + 1}" for i, s, _ in self.DEAD)
        return "Facts held: " + ("; ".join(out) or "none") + ". Withered: " + (dead or "none") + "."

    # ------------------------------------------------------------ memory views
    def facts(self, p):
        F = self.F
        out = []
        for li, fid in self.seen[p]:
            r = F[fid]
            if r[0] == "O":
                out.append((li, fid, ONE_COST, r[2]))
            else:
                out.append((li, fid, WIN_COST, r[3]))
        return out

    def fact_cost(self, fid):
        return ONE_COST if self.F[fid][0] == "O" else WIN_COST

    def known_all(self, p):
        m = 0
        for _, fid in self.seen[p]:
            if self.F[fid][0] == "O":
                m |= 1 << fid
        return m

    def starts(self, p):
        return self.sstart[p].tolist()

    def _life(self):
        """inst -> (birth season, death season or None) (cached by log lengths)."""
        key = (len(self.INS), len(self.DEAD))
        if self._vc is not None and self._vc[0] == ("life", key):
            return self._vc[1]
        dd = {i: s for i, s, _ in self.DEAD}
        life = {i: (rec[3], dd.get(i)) for i, rec in enumerate(self.INS)}
        self._vc = (("life", key), life)
        return life

    def next_use(self, item, t):
        """No public schedule. Proxy: a fact about a tree alive at schedule step t is needed now (t); a
        fact whose trees are all dead by t is never needed again."""
        life = self._life()
        for i in (item if isinstance(item, tuple) else (item,)):
            b, dth = life[i]
            if b <= t and (dth is None or dth >= t):
                return t
        return 10 ** 6

    def _held(self, p, mode):
        F = self.F
        if mode is None:
            fs = [fid for _, fid in self.seen[p]]
            cut = None
        elif mode[0] == "s":
            fs = self.summary_facts(p, mode[1])
            cut = None
        else:
            c = self._window_cut(p, mode)
            fs = [fid for li, fid in self.seen[p] if li >= c]
            cut = c
        one, win = set(), set()
        for f in fs:
            (one if F[f][0] == "O" else win).add(f)
        return one, win, cut

    def memory_view(self, p, mode):
        key = (p, mode, len(self._obs[p]), len(self.F), len(self.PEV))
        vc = getattr(self, "_vcache", None)
        if vc is not None and vc[0] == key:
            return vc[1]
        one, win, cut = self._held(p, mode)
        if cut is not None and cut == 0:
            cut = None
        if cut is None:
            v = self._view_birth(one, win)
        else:
            v = self._view_cut(p, cut, one, win)
        v.mask = sum(1 << f for f in one)
        v.cons = frozenset(win)
        v.cut = cut
        self._vcache = (key, v)
        return v

    def _view_birth(self, one, win):
        F, INS = self.F, self.INS
        N = self.C.N
        bits = {}
        live = {}
        for j in range(N):
            i = self.ins[j]
            if i >= 0:
                live[i] = j
                bits[i] = self.am[j]
        for i, _, m in self.DEAD:
            bits[i] = m
        for f in one:
            r = F[f]
            bits[r[2]] &= r[3]
        insts = {}
        for i, rec in enumerate(INS):
            n = 10 if rec[1] == 0 else 2 * SAP_R
            ws = [INIT_W[c // 2] for c in range(n)] if rec[1] == 0 else [1.0] * n
            if i in live:
                insts[i] = (rec[0], True, ws, bits[i], self.cr[live[i]])
            else:
                insts[i] = (rec[0], False, ws, bits[i], None)
        factors = []
        for f in sorted(win):
            r = F[f]
            factors.append((r[2], r[3], r[4], r[5]))
        v = _prepare(N, insts, factors)
        v.cur = None
        return v

    def _pev_start(self, p, cut):
        P = self.PEV
        lo, hi = 0, len(P)
        while lo < hi:
            m = (lo + hi) // 2
            if P[m][p] >= cut:
                hi = m
            else:
                lo = m + 1
        return lo

    def _view_cut(self, p, cut, one, win):
        """Windowed memory: trees alive at the cut get a fresh (rot, strain) from the orchard prior and
        are projected through the public events after the cut only."""
        F, INS = self.F, self.INS
        N = self.C.N
        e0 = self._pev_start(p, cut)
        cur, ws, bits, spot = {}, {}, {}, {}
        P = self.PEV
        alive = [i for i, rec in enumerate(INS) if rec[4] < e0]
        # an instance born before e0 is alive at e0 iff it is alive now or dies at an E event after e0
        live_now = {self.ins[j] for j in range(N) if self.ins[j] >= 0}
        dead_late = set()
        for e in P[e0:]:
            if e[2] == "E":
                for ent in e[4]:
                    if ent[5]:
                        dead_late.add(ent[0])
        for i in alive:
            if i in live_now or i in dead_late:
                cur[i] = [c // 2 for c in range(NCUT)]
                ws[i] = [CUT_W[c // 2] for c in range(NCUT)]
                bits[i] = (1 << NCUT) - 1
                spot[i] = INS[i][0]
        codes = {}
        dead = set()
        for e in P[e0:]:
            k = e[2]
            if k == "B":
                i = e[3]
                n = 2 * SAP_R if INS[i][1] == 1 else 10
                cur[i] = [c // 2 for c in range(n)]
                ws[i] = [1.0] * n if n == 2 * SAP_R else [INIT_W[c // 2] for c in range(n)]
                bits[i] = (1 << n) - 1
                spot[i] = INS[i][0]
            elif k == "S":
                i, sp = e[3], e[4]
                cur[i] = [max(0, v - 2) if (c & 1) == sp else v for c, v in enumerate(cur[i])]
            elif k == "H":
                i, f = e[3], e[4]
                if f in one:
                    y = F[f][4][0]
                    b = 0
                    for c, v in enumerate(cur[i]):
                        if yld(v) == y:
                            b |= 1 << c
                    bits[i] &= b
                cur[i] = [v + 1 for v in cur[i]]
            elif k == "C" or k == "P":
                f = e[3]
                if f in one:
                    r = F[f]
                    i = r[2]
                    b = 0
                    if k == "C":
                        ro, so = r[4]
                        for c, v in enumerate(cur[i]):
                            if v == ro and (so < 0 or (c & 1) == so):
                                b |= 1 << c
                    else:
                        cl = r[4][0]
                        for c, v in enumerate(cur[i]):
                            if (v <= 2) == bool(cl):
                                b |= 1 << c
                    bits[i] &= b
            elif k == "W":
                f = e[3]
                if f in win:
                    r = F[f]
                    codes[f] = tuple(tuple(code(v, c & 1) for c, v in enumerate(cur[i])) for i in r[3])
            elif k == "E":
                w = e[3]
                for i, ncu, nsu, nst, und, died in e[4]:
                    nc = [end_upd(v, c & 1, ncu, nsu, nst, und, w) for c, v in enumerate(cur[i])]
                    cur[i] = nc
                    b = 0
                    for c, v in enumerate(nc):
                        if (v >= WITHER) == died:
                            b |= 1 << c
                    bits[i] &= b
                    if died:
                        dead.add(i)
        insts = {}
        for i in cur:
            insts[i] = (spot[i], i not in dead, ws[i], bits[i], tuple(cur[i]) if i not in dead else None)
        factors = []
        for f in sorted(win):
            r = F[f]
            factors.append((r[2], r[3], codes[f], r[5]))
        v = _prepare(N, insts, factors)
        v.cur = {i: insts[i][4] for i in insts if insts[i][1]}
        return v

    def forgetting_options(self, p):
        """{action: ("spray", log index)}: a spray of the wrong strain on a tree whose strain p's own scout
        (of that tree instance, while sporing) stated."""
        if self.is_terminal() or self.cq or self.phase != 1 or self.current_player() != p:
            return {}
        N = self.C.N
        known = {}
        for li, fid in self.seen[p]:
            r = self.F[fid]
            if r[0] == "O" and r[1] == "s" and r[4][1] >= 0:
                known[r[2]] = (r[4][1], li)
        out = {}
        for a in self.legal_actions():
            act = a % 5
            if act not in (SPRAY_CU, SPRAY_SU):
                continue
            x = self.kp[p] + a // 5 - 2
            i = self.ins[x]
            if i in known and known[i][0] != act - SPRAY_CU:
                out[a] = ("spray", known[i][1])
        return out

    # ------------------------------------------------------------ determinization
    def world(self, player, rng, view):
        w = self.clone()
        o = 1 - player
        N = self.C.N
        cand = view.draw(rng)
        w._cand = cand                      # drawn candidate per tree instance (read by tests only)
        hsub = {}
        full = view.cut is None
        for j in range(N):
            i = self.ins[j]
            if i >= 0:
                c = cand[i]
                w.rot[j] = self.cr[j][c] if full else view.cur[i][c]
                w.strn[j] = c & 1
        if full:
            INS = self.INS
            for i, c in cand.items():
                hsub[INS[i][2]] = c
        m = len(self.pat[o])
        newd = {}
        if m:
            spots = rng.sample(range(N), m)
            w.pat[o] = spots
            pr = {li: (k, ref) for li, k, ref in self.priv[o]}
            if full:
                for i, hi in enumerate(self.phx[o]):
                    hsub[hi] = PATRON + spots[i]
                tal = 0
                for rec in self.PCL:
                    for j in spots:
                        i, b = rec[j]
                        if i >= 0 and (b >> cand[i]) & 1:
                            tal += 2
                w.tally = list(self.tally)
                w.tally[o] = tal
            else:
                w.tally = list(self.tally)
                w.tally[o] = 2 * int(0.6 * m * len(self.PCL) + 0.5)
            for li, d in self._pd[o]:
                k, ref = pr[li]
                if k == "pp":
                    newd[li] = ("pp", spots[ref], ref, d[3])
                elif full and k == "pl":
                    rec = self.PCL[ref]
                    cl = tuple(1 if rec[j][0] >= 0 and (rec[j][1] >> cand[rec[j][0]]) & 1 else 0 for j in spots)
                    newd[li] = ("pl", d[1], tuple(spots), cl, 2 * sum(cl))
        if full:
            pr = {li: (k, ref) for li, k, ref in self.priv[o]}
            for li, d in self._pd[o]:
                k, ref = pr[li]
                if k == "sc":
                    r = self.F[ref]
                    c = cand[r[2]]
                    ro = r[7][c]
                    newd[li] = ("sc", d[1], d[2], ro, (c & 1) if ro >= 4 else -1)
        w._rewrite_private(o, [(li, newd.get(li, d)) for li, d in self._pd[o]], hsub)
        return w

    def _fast_resample(self, player, rng):
        return self.world(player, rng, self.memory_view(player, None))

    def resample_forgetful(self, player, rng, k):
        return self.world(player, rng, self.memory_view(player, None if k is None else ("k", k)))


_RULES = (Path(__file__).parent / "rules" / "canker_comb.md").read_text(encoding="utf-8")


class CankerGame(SCGame):
    N, H, K, S, T = 14, 3, 2, 30, 7
    STATE_CLS = CankerState
    TOK_RATIO_G = 2.0          # Qwen2.5 tokens per chars/4 of the log (measured: 1.95-2.01 at loads 0-3)

    @classmethod
    def finish(cls):
        cls.NUM_DISTINCT_ACTIONS = PATRON + cls.N
        cls.MAX_CHANCE_OUTCOMES = max(10, cls.N)
        cls.MAX_GAME_LENGTH = 2 * cls.S * cls.T + 2 * cls.K
        cls.RULES = _RULES.format(N=cls.N, H=cls.H, K=cls.K, S=cls.S, T=cls.T, T2=2 * cls.T)
        return cls


def _level(lv, **kw):
    return type(f"CankerGame{lv}", (CankerGame,), {"SHORT_NAME": f"canker_comb_{lv}",
                                                     "LONG_NAME": f"Canker & Comb (load {lv})", **kw}).finish()


LEVELS = {
    0: _level(0, N=10, H=2, K=1, S=10, T=6),     # 122 decisions, ~8.5k (screening)
    1: _level(1, N=14, H=3, K=2, S=30, T=7),     # 424 decisions, ~32k Qwen tokens (greedy self-play)
    2: _level(2, N=18, H=4, K=3, S=52, T=8),     # 838 decisions, ~64k
    3: _level(3, N=24, H=5, K=4, S=80, T=10),    # 1,608 decisions, ~130k
}
