"""Heartnote (design cand4_28): layered set building with shared, decaying claim ladders.

Interpretation choices (see rules/heartnote.md):
  * The design's P1 / P2 are Player 0 / Player 1. Player 0 takes the first turn; seats alternate across a
    match in the harness. Player 1's extra setup blind vial(s) are the seat-balance knob EXTRA_VIALS_P1
    (Player 0 draws 1 vial blind, Player 1 draws 1 + EXTRA_VIALS_P1). Tie-break: more first claims,
    then Player 1 wins, so there are no draws.
  * Vials are identified by type (family x strength, 15 types, 2 copies each). Hand vials are named by
    type in the pour actions, so a resampled world can replay the opponent's hidden heart pours by
    substituting the type.
  * A turn is factored into: Acquire (organ slot 0-4 or blind draw), Pour choice (a hand vial type, or
    Keep if the hand would then hold <= 3), Slot (flacon x layer), and, if the flacon sealed, Claim.
    The pour choice is seen only by its actor; the slot is public, and reveals the vial unless it is a
    heart. A newly opened flacon is always the next unused one (A, B, C, D order).
  * Claim decision: it is offered whenever the sealed flacon satisfies ANY of the 12 accords (public
    fact once the heart is revealed). Legal options are the satisfied accords that are public or the
    player's own private accords, plus "claim nothing" (Absolute). If it satisfies no accord at all the
    Absolute is scored automatically. (Offering the decision based on the player's private accords
    would let the opponent learn about them from whether a decision occurred.)
  * Holding bonus: +2 whenever a player claims one of their own private accords, also after it was
    revealed by their earlier claim. The opponent may claim a revealed private accord as a public one
    (ladder value, no bonus).
  * Discarding (design: "if you cannot pour and your hand would exceed 3") is unreachable: a player to
    move always has an open flacon or an unused one (a player with all four sealed never moves again),
    so it is not implemented.
  * End: at the start of a turn, if the organ and bag are both empty, the game ends. When a player
    seals their 4th flacon, the opponent takes two consecutive turns, then the game ends (earlier if
    supply runs out or the opponent also seals their 4th). Critic reveals after the 6th, 12th and 18th
    completed turns, only if the game continues.
  * Bound: after setup the supply (organ + bag) holds 30 - 2 - EXTRA_VIALS_P1 vials (27 with the
    default) and every turn removes one, so at most 28 turns. Decisions: 28 acquires + 28 pour choices
    + 24 slots (24 layers) + 8 claims = 88 at most (MAX_GAME_LENGTH = 90).
  * Determinization (design's sampler, near-exact): opponent's unrevealed private accords are drawn
    from the accords that are not public and not the viewer's. Vials: the history is walked with the
    opponent's hand as tokens (organ takes are known, blind draws unknown). A face-up pour or a revealed
    sealed heart of type t consumes a known t token if one exists, else an unknown one (fixing that
    blind draw to t). A still-hidden heart pour takes a uniformly random token. Remaining unknown
    tokens (in hand or in hidden hearts) are drawn without replacement from the unseen multiset; the
    blind-draw chance outcomes and the hidden pour actions are rewritten accordingly, a bag-count check
    over time validates the world (retry, else keep the true vial identities), then replay.
  * Heuristic: score + projected value of open flacons (best still-reachable claim among available
    accords on current ladders, with completion probability by layers left and a hand check, versus the
    expected Absolute), unused flacons that remaining turns can still fill, and a pending claim.
    Remaining turns per player are estimated from supply and the 4th-seal race.

Action ids (players):
  0-4    Acquire: take the vial in organ slot i
  5      Acquire: draw a vial blind from the bag
  6-20   Pour choice: pour a hand vial of type t = a - 6
  21     Keep (pour nothing)
  22-33  Slot: flacon f = (a-22)//3 (A-D), layer l = (a-22)%3 (0 top, 1 heart, 2 base)
  34-45  Claim accord a - 34
  46     Claim nothing (Absolute)
Chance outcomes: vial type 0-14 (organ fill/refill, blind draws) or accord id 0-11 (setup deal: public,
P0 private x2, P1 private x2; Critic reveals). Vial type = family*3 + (strength-1).
"""

from __future__ import annotations

from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

# Seat-balance knob (design: P2's extra blind vial, 0/1/2). Player 1 draws 1 + EXTRA_VIALS_P1 at setup.
EXTRA_VIALS_P1 = 0   # seat screen 31 Dec 2026: with 1, Player 0 scored 0.27 [0.14, 0.44] in gmcts:50 self-play (n=30)

FAM = ["Citrus", "Floral", "Green", "Wood", "Amber"]
CI, FL, GR, WO, AM = 0, 1, 2, 3, 4
LAYERS = ["top", "heart", "base"]
FNAME = "ABCD"
ACCORDS = [
    ("Chypre", "Citrus top, Wood base"),
    ("Fougere", "Green top, Amber base"),
    ("Cologne", "Citrus top, Citrus heart"),
    ("Bouquet", "Floral top, Floral heart"),
    ("Leather", "Wood heart, Amber base"),
    ("Ozonic", "Green top, Wood heart"),
    ("Powder", "Floral heart, Amber base"),
    ("Verdant", "Green heart, Wood base"),
    ("Soliflore", "all three layers one family"),
    ("Prism", "three different families, total strength >= 7"),
    ("Gourmand", "at least two Amber, total strength >= 6"),
    ("Breeze", "total strength <= 4"),
]
N_ACC = 12
N_TYPES = 15
LADV = (5, 3, 1)
CRITIC_TURNS = (6, 12, 18)
SETUP_LEN = 10 + 2 + EXTRA_VIALS_P1   # 5 accords, 5 organ slots, blind draws

A_BLIND, A_POUR, A_KEEP, A_SLOT, A_CLAIM, A_NONE = 5, 6, 21, 22, 34, 46
PH_SETUP, PH_ACQ, PH_REFILL, PH_BLIND, PH_POUR, PH_SLOT, PH_CLAIM, PH_CRITIC, PH_END = range(9)
E_ACC, E_PRIV, E_ORGAN, E_BLIND, E_TAKE, E_BREQ, E_POUR, E_KEEP, E_SLOT, E_CLAIM, E_CRITIC = range(11)


def fam(t):
    return t // 3


def stren(t):
    return t % 3 + 1


def vname(t):
    return f"{FAM[t // 3]}-{t % 3 + 1}"


def _sat(t, h, b):
    ft, fh, fb = fam(t), fam(h), fam(b)
    tot = stren(t) + stren(h) + stren(b)
    m = 0
    if ft == CI and fb == WO: m |= 1 << 0
    if ft == GR and fb == AM: m |= 1 << 1
    if ft == CI and fh == CI: m |= 1 << 2
    if ft == FL and fh == FL: m |= 1 << 3
    if fh == WO and fb == AM: m |= 1 << 4
    if ft == GR and fh == WO: m |= 1 << 5
    if fh == FL and fb == AM: m |= 1 << 6
    if fh == GR and fb == WO: m |= 1 << 7
    if ft == fh == fb: m |= 1 << 8
    if len({ft, fh, fb}) == 3 and tot >= 7: m |= 1 << 9
    if (ft == AM) + (fh == AM) + (fb == AM) >= 2 and tot >= 6: m |= 1 << 10
    if tot <= 4: m |= 1 << 11
    return m


SAT = [0] * (N_TYPES ** 3)
ACH = [0] * 4096          # partial pattern (15 = empty) -> accords reachable by some completion
_abs_sum = [0.0] * 4096
_abs_n = [0] * 4096
for _t in range(N_TYPES):
    for _h in range(N_TYPES):
        for _b in range(N_TYPES):
            _m = _sat(_t, _h, _b)
            SAT[(_t * 15 + _h) * 15 + _b] = _m
            _ab = max(0, stren(_t) + stren(_h) + stren(_b) - 4)
            for _mask in range(8):
                _pi = (((_t if _mask & 4 else 15) * 16) + (_h if _mask & 2 else 15)) * 16 + (_b if _mask & 1 else 15)
                ACH[_pi] |= _m
                _abs_sum[_pi] += _ab
                _abs_n[_pi] += 1
ABSX = [(_abs_sum[i] / _abs_n[i]) if _abs_n[i] else 0.0 for i in range(4096)]
PCOMP = (1.0, 0.65, 0.45, 0.3)


def absolute(t, h, b):
    return max(0, stren(t) + stren(h) + stren(b) - 4)


class HeartnoteState(SCState):
    def _setup(self):
        self.step = 0
        self.phase = PH_SETUP
        self.cur = 0
        self.turn = 0
        self.pub = [0] * N_ACC
        self.dealt = [0] * N_ACC
        self.claims = [0] * N_ACC
        self.priv = [[-1, -1], [-1, -1]]
        self.organ = [-1] * 5
        self.bag = [2] * N_TYPES
        self.hand = [[], []]
        self.fl = [[-1] * 12, [-1] * 12]
        self.fst = [[0] * 4, [0] * 4]      # 0 unused, 1 open, 2 sealed
        self.score = [0, 0]
        self.firsts = [0, 0]
        self.pend = -1
        self.pslot = -1
        self.sealf = -1
        self.blinder = -1
        self.trigger = -1
        self.extra = 0
        self.winner = -1
        self.ev = []                        # one tuple per history step (for the resampler)

    # ----- helpers -----
    def _supply(self):
        return sum(self.bag) + sum(1 for t in self.organ if t >= 0)

    def _pubmask(self):
        m = 0
        for a in range(N_ACC):
            if self.pub[a]:
                m |= 1 << a
        return m

    def _privmask(self, p):
        m = 0
        for a in self.priv[p]:
            if a >= 0:
                m |= 1 << a
        return m

    def _setup_owner(self, k):
        if 1 <= k <= 4:
            return 0 if k <= 2 else 1
        if k >= 10:
            return 0 if k == 10 else 1
        return -1

    # ----- structure -----
    def _cur_player(self):
        ph = self.phase
        if ph in (PH_SETUP, PH_REFILL, PH_BLIND, PH_CRITIC):
            return pyspiel.PlayerId.CHANCE
        if ph == PH_END:
            return pyspiel.PlayerId.TERMINAL
        return self.cur

    def _legal(self, player):
        ph = self.phase
        if ph == PH_ACQ:
            acts = [i for i in range(5) if self.organ[i] >= 0]
            if sum(self.bag) > 0:
                acts.append(A_BLIND)
            return acts
        if ph == PH_POUR:
            h = self.hand[player]
            acts = [A_POUR + t for t in sorted(set(h))]
            if len(h) <= 3:
                acts.append(A_KEEP)
            return acts
        if ph == PH_SLOT:
            fl, fst = self.fl[player], self.fst[player]
            acts = []
            nopen = 0
            nxt = -1
            for f in range(4):
                if fst[f] == 1:
                    nopen += 1
                    for l in range(3):
                        if fl[f * 3 + l] < 0:
                            acts.append(A_SLOT + f * 3 + l)
                elif fst[f] == 0 and nxt < 0:
                    nxt = f
            if nopen < 2 and nxt >= 0:
                acts.extend(A_SLOT + nxt * 3 + l for l in range(3))
            acts.sort()
            return acts
        if ph == PH_CLAIM:
            return [A_CLAIM + a for a in self._claimable(player, self.sealf)] + [A_NONE]
        return []

    def _claimable(self, p, f):
        fl = self.fl[p]
        m = SAT[(fl[f * 3] * 15 + fl[f * 3 + 1]) * 15 + fl[f * 3 + 2]] & (self._pubmask() | self._privmask(p))
        return [a for a in range(N_ACC) if m >> a & 1]

    def _chance(self):
        ph = self.phase
        if ph == PH_SETUP and self.step < 5 or ph == PH_CRITIC:
            if ph == PH_SETUP:
                rem = [a for a in range(N_ACC) if not self.dealt[a]]
            else:
                rem = [a for a in range(N_ACC) if not self.dealt[a] and not self.pub[a]]
            return [(a, 1.0 / len(rem)) for a in rem]
        tot = sum(self.bag)
        return [(t, c / tot) for t, c in enumerate(self.bag) if c > 0]

    def _visible(self, actor, action):
        if actor >= 0:
            if A_POUR <= action < A_KEEP:
                return (actor == 0, actor == 1)
            return (True, True)
        if self.phase == PH_SETUP:
            o = self._setup_owner(self.step)
            if o < 0:
                return (True, True)
            return (o == 0, o == 1)
        if self.phase == PH_BLIND:
            return (self.blinder == 0, self.blinder == 1)
        return (True, True)

    # ----- dynamics -----
    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            self._do_chance(a)
            return
        ph = self.phase
        tn = self.turn + 1
        if ph == PH_ACQ:
            if a < 5:
                t = self.organ[a]
                self.organ[a] = -1
                h = self.hand[actor]
                h.append(t)
                h.sort()
                self.ev.append((E_TAKE, actor, a, t))
                self.emit(None, f"Turn {tn}: Player {actor} takes {vname(t)} from organ slot {a}.")
                if sum(self.bag) > 0:
                    self.pslot = a
                    self.phase = PH_REFILL
                else:
                    self.emit(None, f"The bag is empty; organ slot {a} stays empty.")
                    self.phase = PH_POUR
            else:
                self.ev.append((E_BREQ, actor, 0, 0))
                self.emit(None, f"Turn {tn}: Player {actor} draws a vial blind from the bag.")
                self.blinder = actor
                self.phase = PH_BLIND
            return
        if ph == PH_POUR:
            if a == A_KEEP:
                self.ev.append((E_KEEP, actor, 0, 0))
                self.emit(None, f"Turn {tn}: Player {actor} keeps all hand vials (no pour).")
                self._end_turn()
            else:
                t = a - A_POUR
                self.pend = t
                self.ev.append((E_POUR, actor, t, 0))
                self.emit(actor, f"Turn {tn}: You choose to pour {vname(t)}.")
                self.phase = PH_SLOT
            return
        if ph == PH_SLOT:
            f, l = divmod(a - A_SLOT, 3)
            t = self.pend
            self.pend = -1
            self.hand[actor].remove(t)
            fl, fst = self.fl[actor], self.fst[actor]
            opened = fst[f] == 0
            fl[f * 3 + l] = t
            if opened:
                fst[f] = 1
            self.ev.append((E_SLOT, actor, f, l))
            op = " (opening it)" if opened else ""
            if l == 1:
                self.emit(actor, f"Turn {tn}: You pour {vname(t)} face-down into flacon {FNAME[f]} heart{op}.")
                self.emit(1 - actor, f"Turn {tn}: Player {actor} pours a hidden vial face-down into flacon "
                                     f"{FNAME[f]} heart{op}.")
            else:
                self.emit(None, f"Turn {tn}: Player {actor} pours {vname(t)} into flacon {FNAME[f]} {LAYERS[l]}{op}.")
            if fl[f * 3] >= 0 and fl[f * 3 + 1] >= 0 and fl[f * 3 + 2] >= 0:
                fst[f] = 2
                tt, hh, bb = fl[f * 3], fl[f * 3 + 1], fl[f * 3 + 2]
                self.emit(None, f"Player {actor}'s flacon {FNAME[f]} seals: top {vname(tt)}, heart {vname(hh)} "
                                f"(revealed), base {vname(bb)}.")
                if SAT[(tt * 15 + hh) * 15 + bb] == 0:
                    v = absolute(tt, hh, bb)
                    self.score[actor] += v
                    self.emit(None, f"Flacon {FNAME[f]} satisfies no accord: Player {actor} scores it as an "
                                    f"Absolute for {v} points.")
                    self._after_seal(actor)
                else:
                    self.sealf = f
                    self.phase = PH_CLAIM
                    return
            self._end_turn()
            return
        if ph == PH_CLAIM:
            f = self.sealf
            fl = self.fl[actor]
            tt, hh, bb = fl[f * 3], fl[f * 3 + 1], fl[f * 3 + 2]
            if a == A_NONE:
                v = absolute(tt, hh, bb)
                self.score[actor] += v
                self.ev.append((E_CLAIM, actor, -1, 0))
                self.emit(None, f"Player {actor} claims no accord with flacon {FNAME[f]}: Absolute for {v} points.")
            else:
                acc = a - A_CLAIM
                c = self.claims[acc]
                v = LADV[min(c, 2)]
                if c == 0:
                    self.firsts[actor] += 1
                self.claims[acc] = c + 1
                own = acc in self.priv[actor]
                txt = f"Player {actor} claims {ACCORDS[acc][0]} with flacon {FNAME[f]}: {v}"
                if own:
                    if not self.pub[acc]:
                        txt += " +2 (Player %d's private accord, now revealed and public)" % actor
                        self.pub[acc] = 1
                    else:
                        txt += " +2 (Player %d's own private accord)" % actor
                    v += 2
                self.score[actor] += v
                self.ev.append((E_CLAIM, actor, acc, 0))
                self.emit(None, txt + f" = {v} points. Next claim of {ACCORDS[acc][0]} pays {LADV[min(c + 1, 2)]}.")
            self._after_seal(actor)
            self._end_turn()
            return
        raise ValueError("bad phase")

    def _after_seal(self, p):
        self.sealf = -1
        if self.trigger < 0 and all(s == 2 for s in self.fst[p]):
            self.trigger = p
            self.extra = 2
            self.emit(None, f"Player {p} has sealed all four flacons: Player {1 - p} takes two more turns, "
                            f"then the game ends.")

    def _do_chance(self, a):
        ph = self.phase
        if ph == PH_SETUP:
            k = self.step
            if k == 0:
                self.dealt[a] = 1
                self.pub[a] = 1
                self.ev.append((E_ACC, -1, a, 0))
                self.emit(None, f"Setup: the public accord is {ACCORDS[a][0]} ({ACCORDS[a][1]}).")
            elif k <= 4:
                o = self._setup_owner(k)
                self.dealt[a] = 1
                self.priv[o][(k - 1) % 2] = a
                self.ev.append((E_PRIV, o, a, 0))
                self.emit(o, f"Setup: you are dealt the private accord {ACCORDS[a][0]} ({ACCORDS[a][1]}).")
            elif k < 10:
                self._take_bag(a)
                self.organ[k - 5] = a
                self.ev.append((E_ORGAN, -1, a, 0))
                self.emit(None, f"Setup: organ slot {k - 5} is filled with {vname(a)}.")
            else:
                o = self._setup_owner(k)
                self._take_bag(a)
                h = self.hand[o]
                h.append(a)
                h.sort()
                self.ev.append((E_BLIND, o, a, 0))
                self.emit(o, f"Setup: you draw {vname(a)} blind.")
                self.emit(1 - o, f"Setup: Player {o} draws a vial blind.")
            self.step = k + 1
            if self.step == SETUP_LEN:
                self.emit(None, "Setup complete. Player 0 takes the first turn.")
                self.cur = 0
                self.phase = PH_ACQ
            return
        if ph == PH_REFILL:
            self._take_bag(a)
            s = self.pslot
            self.organ[s] = a
            self.ev.append((E_ORGAN, -1, a, 0))
            self.emit(None, f"Organ slot {s} is refilled with {vname(a)}.")
            self.phase = PH_POUR
            return
        if ph == PH_BLIND:
            o = self.blinder
            self._take_bag(a)
            h = self.hand[o]
            h.append(a)
            h.sort()
            self.ev.append((E_BLIND, o, a, 0))
            self.emit(o, f"You drew {vname(a)}.")
            self.phase = PH_POUR
            return
        if ph == PH_CRITIC:
            self.dealt[a] = 1
            self.pub[a] = 1
            self.ev.append((E_CRITIC, -1, a, 0))
            self.emit(None, f"Critic after turn {self.turn}: the set-aside accord {ACCORDS[a][0]} "
                            f"({ACCORDS[a][1]}) is revealed and becomes public.")
            self._start_turn(self.cur)
            return
        raise ValueError("bad chance phase")

    def _take_bag(self, t):
        if self.bag[t] <= 0:
            raise ValueError("vial type not in bag")
        self.bag[t] -= 1

    def _end_turn(self):
        self.turn += 1
        self.pend = -1
        if self.trigger >= 0:
            if self.extra == 0 or all(s == 2 for s in self.fst[1 - self.trigger]):
                self._finish()
                return
            nxt = 1 - self.trigger
        else:
            nxt = 1 - self.cur
        if self._supply() == 0:
            self.emit(None, "The organ and the bag are both empty.")
            self._finish()
            return
        if self.turn in CRITIC_TURNS and any(not self.dealt[a] for a in range(N_ACC)):
            self.cur = nxt
            self.phase = PH_CRITIC
            return
        self._start_turn(nxt)

    def _start_turn(self, p):
        if self.trigger >= 0:
            self.extra -= 1
        self.cur = p
        self.phase = PH_ACQ

    def _finish(self):
        self.phase = PH_END
        s, fc = self.score, self.firsts
        if s[0] != s[1]:
            w = 0 if s[0] > s[1] else 1
            why = "higher score"
        elif fc[0] != fc[1]:
            w = 0 if fc[0] > fc[1] else 1
            why = "tie on score, more first claims"
        else:
            w = 1
            why = "full tie, Player 1 wins ties"
        self.winner = w
        self.emit(None, f"Game over. Scores: Player 0 {s[0]}, Player 1 {s[1]}. Player {w} wins ({why}).")

    def _returns(self):
        w = self.winner
        return [1.0, -1.0] if w == 0 else [-1.0, 1.0]

    # ----- heuristic -----
    def _flacon_potential(self, p, avail, pm, rp):
        fl, fst, claims, hand = self.fl[p], self.fst[p], self.claims, self.hand[p]
        tot = 0.0
        left = rp
        for f in range(4):
            if fst[f] != 1:
                continue
            t, h, b = fl[f * 3], fl[f * 3 + 1], fl[f * 3 + 2]
            k = (t < 0) + (h < 0) + (b < 0)
            pidx = ((t if t >= 0 else 15) * 16 + (h if h >= 0 else 15)) * 16 + (b if b >= 0 else 15)
            m = ACH[pidx] & avail
            best = 0
            while m:
                low = m & -m
                acc = low.bit_length() - 1
                v = LADV[min(claims[acc], 2)] + (2 if pm & low else 0)
                if v > best:
                    best = v
                m ^= low
            ax = ABSX[pidx]
            pc = PCOMP[k]
            if k == 1 and best > 0 and hand:
                for x in set(hand):
                    tt, hh, bb = (x if t < 0 else t), (x if h < 0 else h), (x if b < 0 else b)
                    mm = SAT[(tt * 15 + hh) * 15 + bb] & avail
                    while mm:
                        low = mm & -mm
                        acc = low.bit_length() - 1
                        if LADV[min(claims[acc], 2)] + (2 if pm & low else 0) >= best:
                            pc = 0.95
                            break
                        mm ^= low
                    if pc > 0.9:
                        break
            fv = max(ax, pc * best + (1 - pc) * ax)
            if left < k:
                fv *= 0.15
            left -= k
            tot += fv
        unused = sum(1 for s in fst if s == 0)
        if left > 0 and unused:
            tot += 2.6 * min(unused, left // 3) + 0.3 * min(1, left % 3) * (unused > left // 3)
        return tot

    def heuristic(self, player):
        ph = self.phase
        if ph == PH_END:
            d = self.score[player] - self.score[1 - player]
            return float(d)
        S = self._supply()
        mid = ph in (PH_REFILL, PH_BLIND, PH_POUR, PH_SLOT)
        if self.trigger >= 0:
            r = [0.0, 0.0]
            q = 1 - self.trigger
            r[q] = self.extra + (1 if mid and self.cur == q else 0)
        else:
            r = [S / 2.0, S / 2.0]
            if mid:
                r[self.cur] += 1
            # 4th-seal race: the game ends about two opponent turns after a player fills their last layer
            empt = [sum(1 for x in self.fl[p] if x < 0) for p in (0, 1)]
            for p in (0, 1):
                if empt[p] <= r[p]:
                    r[1 - p] = min(r[1 - p], empt[p] + 2)
        pubm = self._pubmask()
        val = [0.0, 0.0]
        for p in (0, 1):
            pm = self._privmask(p)
            val[p] = self.score[p] + self._flacon_potential(p, pubm | pm, pm, r[p]) + 0.15 * len(self.hand[p])
        if ph == PH_CLAIM:
            p, f = self.cur, self.sealf
            fl = self.fl[p]
            best = absolute(fl[f * 3], fl[f * 3 + 1], fl[f * 3 + 2])
            pm = self._privmask(p)
            for acc in self._claimable(p, f):
                best = max(best, LADV[min(self.claims[acc], 2)] + (2 if pm >> acc & 1 else 0))
            val[p] += best
        return val[player] - val[1 - player]

    # ----- presentation -----
    def _action_str(self, player, a):
        if a < 5:
            t = self.organ[a] if self.phase == PH_ACQ else -1
            return f"Take {vname(t)} from organ slot {a}" if t >= 0 else f"Take the vial in organ slot {a}"
        if a == A_BLIND:
            return f"Draw a vial blind from the bag ({sum(self.bag)} in bag)"
        if a < A_KEEP:
            return f"Pour {vname(a - A_POUR)} (choose its flacon layer next)"
        if a == A_KEEP:
            return "Keep: pour nothing this turn"
        if a < A_CLAIM:
            f, l = divmod(a - A_SLOT, 3)
            pv = vname(self.pend) if self.pend >= 0 else "the vial"
            s = f"Pour {pv} into flacon {FNAME[f]} {LAYERS[l]}"
            if l == 1:
                s += " (face-down)"
            if player >= 0 and self.fst[player][f] == 0:
                s += " (opens this flacon)"
            elif player >= 0 and sum(1 for x in self.fl[player][f * 3:f * 3 + 3] if x < 0) == 1:
                s += " (seals it)"
            return s
        if a < A_NONE:
            acc = a - A_CLAIM
            v = LADV[min(self.claims[acc], 2)]
            s = f"Claim {ACCORDS[acc][0]} for {v}"
            if player >= 0 and acc in self.priv[player]:
                s += " + 2 (your private accord" + (")" if self.pub[acc] else "; this reveals it)")
            return s + " points"
        if a == A_NONE:
            if self.phase == PH_CLAIM and player >= 0 and self.sealf >= 0:
                fl, f = self.fl[player], self.sealf
                return f"Claim nothing: Absolute for {absolute(fl[f * 3], fl[f * 3 + 1], fl[f * 3 + 2])} points"
            return "Claim nothing (Absolute)"
        return f"action {a}"

    def _flacon_text(self, p, viewer):
        fl, fst = self.fl[p], self.fst[p]
        out = []
        for f in range(4):
            if fst[f] == 0:
                out.append(f"{FNAME[f]} unused")
                continue
            parts = []
            for l in range(3):
                t = fl[f * 3 + l]
                if t < 0:
                    parts.append(f"{LAYERS[l]} empty")
                elif l == 1 and fst[f] == 1 and p != viewer:
                    parts.append("heart face-down vial")
                elif l == 1 and fst[f] == 1:
                    parts.append(f"heart {vname(t)} (face-down)")
                else:
                    parts.append(f"{LAYERS[l]} {vname(t)}")
            out.append(f"{FNAME[f]} {'sealed' if fst[f] == 2 else 'open'} [" + ", ".join(parts) + "]")
        return "; ".join(out)

    def status_text(self, player):
        if self.phase == PH_SETUP:
            return "Setup in progress."
        opp = 1 - player
        ph = self.phase
        lines = []
        if ph == PH_END:
            lines.append(f"Game over after {self.turn} turns.")
        else:
            pname = {PH_ACQ: "acquire step", PH_REFILL: "organ refill", PH_BLIND: "blind draw",
                     PH_POUR: "pour step", PH_SLOT: "choose a layer", PH_CLAIM: "claim step",
                     PH_CRITIC: "Critic reveal"}[ph]
            who = "you" if self.cur == player else "your opponent"
            lines.append(f"Turn {self.turn + 1}; Player {self.cur} ({who}) to act: {pname}. You are Player {player}.")
        if self.trigger >= 0:
            lines.append(f"Player {self.trigger} has sealed all four flacons; Player {1 - self.trigger} has "
                         f"{self.extra} more turn(s) after the current one, then the game ends.")
        lines.append(f"Scores: Player 0 {self.score[0]} ({self.firsts[0]} first claims), "
                     f"Player 1 {self.score[1]} ({self.firsts[1]} first claims).")
        pa = []
        for a in range(N_ACC):
            if self.pub[a]:
                nm, req = ACCORDS[a]
                tag = ""
                for p in (0, 1):
                    if a in self.priv[p]:
                        tag = " (your private accord)" if p == player else f" (Player {p}'s revealed private accord)"
                pa.append(f"{nm} [{req}] next claim pays {LADV[min(self.claims[a], 2)]}{tag}")
        lines.append("Public accords: " + "; ".join(pa))
        mine = []
        for a in self.priv[player]:
            if a >= 0:
                mine.append(f"{ACCORDS[a][0]} [{ACCORDS[a][1]}] "
                            f"({'revealed' if self.pub[a] else 'secret'}; next claim pays "
                            f"{LADV[min(self.claims[a], 2)]}+2)")
        lines.append("Your private accords: " + "; ".join(mine))
        hidden_left = sum(1 for a in range(N_ACC) if not self.dealt[a])
        nxt_c = [t for t in CRITIC_TURNS if t > self.turn or (t == self.turn and ph == PH_CRITIC)]
        lines.append(f"Set-aside accords still face-down: {hidden_left}; Critic reveals still to come after turns: "
                     f"{', '.join(map(str, nxt_c)) if nxt_c else 'none'}.")
        lines.append("Organ: " + ", ".join(f"{i}: {vname(t) if t >= 0 else 'empty'}"
                                           for i, t in enumerate(self.organ)) + f". Bag: {sum(self.bag)} vials.")
        h = self.hand[player]
        lines.append("Your hand: " + (", ".join(vname(t) for t in h) if h else "empty"))
        if ph == PH_SLOT and self.cur == player and self.pend >= 0:
            lines.append(f"You are pouring {vname(self.pend)}: choose a flacon layer.")
        if ph == PH_CLAIM and self.cur == player:
            lines.append(f"Your flacon {FNAME[self.sealf]} has just sealed: choose an accord to claim, or none.")
        lines.append("Your flacons: " + self._flacon_text(player, player))
        lines.append(f"Opponent's hand: {len(self.hand[opp])} vials (hidden).")
        lines.append("Opponent's flacons: " + self._flacon_text(opp, player))
        return "\n".join(lines)

    # ----- determinization -----
    def _fast_resample(self, player, rng):
        o = 1 - player
        acts = self.history_actions()
        ev = self.ev
        new = acts[:]
        hid = [i for i in range(min(len(ev), SETUP_LEN)) if ev[i][0] == E_PRIV and ev[i][1] == o
               and not self.pub[acts[i]]]
        if hid:
            pool = [a for a in range(N_ACC) if not self.pub[a] and a not in self.priv[player]]
            for i, a in zip(hid, rng.sample(pool, len(hid))):
                new[i] = a
        for _ in range(10):
            res = self._resample_vials(new, player, rng)
            if res is not None:
                return self.replay(res)
        return self.replay(new)

    def _resample_vials(self, base, v, rng):
        o = 1 - v
        ev = self.ev
        new = base[:]
        fst_o = self.fst[o]
        n = len(ev)
        hand = []        # tokens [type or -1, blind step]
        hearts = []      # (token, pour step) for still-hidden pours
        for i in range(n):
            e = ev[i]
            if e[1] != o:
                continue
            k = e[0]
            if k == E_BLIND:
                hand.append([-1, i])
            elif k == E_TAKE:
                hand.append([e[3], -1])
            elif k == E_POUR:
                t = e[2]
                if i + 1 < n:
                    f, l = ev[i + 1][2], ev[i + 1][3]
                    revealed = l != 1 or fst_o[f] == 2
                else:
                    revealed = False
                if revealed:
                    j = -1
                    for jj, tok in enumerate(hand):
                        if tok[0] == t:
                            j = jj
                            break
                    if j < 0:
                        und = [jj for jj, tok in enumerate(hand) if tok[0] < 0]
                        if not und:
                            return None
                        j = rng.choice(und)
                        hand[j][0] = t
                        new[hand[j][1]] = t
                    hand.pop(j)
                else:
                    if not hand:
                        return None
                    tok = hand.pop(rng.randrange(len(hand)))
                    hearts.append((tok, i))
        cnt = [2] * N_TYPES
        for t in self.organ:
            if t >= 0:
                cnt[t] -= 1
        for t in self.hand[v]:
            cnt[t] -= 1
        for p in (0, 1):
            fl = self.fl[p]
            for x in range(12):
                t = fl[x]
                if t < 0 or (p == o and x % 3 == 1 and fst_o[x // 3] != 2):
                    continue
                cnt[t] -= 1
        unk = []
        for tok in hand:
            if tok[0] >= 0:
                cnt[tok[0]] -= 1
            else:
                unk.append(tok)
        for tok, _ in hearts:
            if tok[0] >= 0:
                cnt[tok[0]] -= 1
            else:
                unk.append(tok)
        pool = []
        for t in range(N_TYPES):
            if cnt[t] < 0:
                return None
            pool.extend([t] * cnt[t])
        if len(pool) < len(unk):
            return None
        for tok, t in zip(unk, rng.sample(pool, len(unk))):
            tok[0] = t
            new[tok[1]] = t
        for tok, i in hearts:
            new[i] = A_POUR + tok[0]
        c2 = [2] * N_TYPES
        for i in range(n):
            k = ev[i][0]
            if k == E_ORGAN or k == E_BLIND:
                t = new[i]
                c2[t] -= 1
                if c2[t] < 0:
                    return None
        return new


class HeartnoteGame(SCGame):
    SHORT_NAME = "heartnote"
    LONG_NAME = "Heartnote"
    NUM_DISTINCT_ACTIONS = 47
    MAX_CHANCE_OUTCOMES = 15
    MAX_GAME_LENGTH = 90
    STATE_CLS = HeartnoteState
    RULES = (Path(__file__).parent / "rules" / "heartnote.md").read_text(encoding="utf-8")
