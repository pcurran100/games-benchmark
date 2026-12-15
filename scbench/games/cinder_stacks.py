"""
Cinder Stacks (design cand_10).

Rule revision v1.1 (after filters v3: first-player score 0.36): the final tie-break
now goes to Player 0 instead of Player 1.

Revision v2 (13 Dec 2026): opening compensation + smoke tie-break. Targets filter (c),
seat balance (v1.1: Player 0 scored 0.68 in ismcts:200:h self-play).
  * Cause: a first-move edge, not mainly ties. At the start the frontier is exactly the
    four orthogonal Inner rooms (C2 B3 D3 C4), and Player 0 acts on them first: it can
    salvage its own exposed Inner room or burn one of Player 1's before Player 1 can
    react, and it keeps that one-tempo lead in the salvage race. In small v2 checks Player 0
    mostly won outright by 1 point (6-5, 5-4); only 1-2 games in 20 were level on points.
    The fixed seat tie-break (P1 in v1, P0 in v1.1) only moved the balance by
    deciding the few remaining ties.
  * Change 1 (the compensation): Player 1 starts with 6 salvage tokens, Player 0 with 5.
    The extra token is exactly one tempo, the resource Player 0's first move gains. The
    "more unused tokens" tie-break is unchanged, so it now also slightly favours Player 1
    when both spend the same number of tokens.
    Check (ismcts:100:h self-play, 40 games): seat-0 score 0.725 without the extra token,
    0.425 with it; for comparison, forbidding Player 0 from salvaging on turn 1 gave 0.625.
  * Change 2: if points AND unused tokens are equal, the player with less SMOKE wins.
    Smoke = for each surviving catalog room, the number of orthogonally adjacent rooms
    burnt during play (C3 does not count), summed. Only if smoke is equal too does the
    fixed Player 0 tie-break apply. Both seats can fight for smoke equally (ignite next
    to rooms the opponent seems to protect, steer fire away from your own), which gives
    neutral ignitions a purpose without lengthening the game.
  * The heuristic gets a small smoke term. Board, deal, actions, information and game
    length are unchanged.

A fire spreads through a 5x5 archive from the centre room C3. Each player
secretly holds 4 catalog rooms (2 Inner worth 2 pts, 2 Outer worth 1 pt). On
each turn a player ignites or salvages one frontier room.

Interpretation choices (see rules/cinder_stacks.md, which matches this code):
  * Players are numbered Player 0 (moves first) and Player 1. The design's
    final tie-break "Player 2 wins" becomes "Player 1 (the second player)
    wins", so there are no draws.
  * Grid: columns A-E (left to right), rows 1-5 (top to bottom); C3 is the
    centre. The Inner ring is the 8 rooms around C3 (incl. diagonals), even
    though the diagonal ones (B2, D2, B4, D4) only reach the frontier after an
    orthogonal neighbour burns (fire spreads orthogonally, as written).
  * Rooms cut off from the fire by salvages are simply never reached: they
    are not burnt, so they count for their owner.
  * The deal is 8 sequential chance draws; each player is told their whole
    catalog (sorted) once the deal is complete, so the draw order is not
    part of anyone's information.
  * All player actions are public; the only hidden information is the
    opponent's catalog (minus announced "Lost" rooms).
  * At game end all catalogs and the final scores are announced publicly.

Action ids (players):
  0-24   Ignite room  (cell = row*5 + col, row 0 = "1", col 0 = "A")
  25-49  Salvage room (25 + cell)
Chance outcomes: cell id 0-24 (never 12) of the catalog card dealt.
  Deal steps: 0,1 P0 Inner; 2,3 P1 Inner; 4,5 P0 Outer; 6,7 P1 Outer.
"""

from __future__ import annotations

from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

N = 25
CENTRE = 12
SALV = 25
TOKENS = (5, 6)  # v2: Player 1 gets one extra token (opening compensation)
DEAL_STEPS = 8
COLS = "ABCDE"
INNER = [c for c in range(N) if c != CENTRE and max(abs(c // 5 - 2), abs(c % 5 - 2)) == 1]
OUTER = [c for c in range(N) if c != CENTRE and c not in INNER]
IS_INNER = [c in INNER for c in range(N)]
PTS = [2 if IS_INNER[c] else (0 if c == CENTRE else 1) for c in range(N)]
NEIGH = []
for _c in range(N):
    _r, _k = divmod(_c, 5)
    NEIGH.append(tuple(nr * 5 + nk for nr, nk in ((_r - 1, _k), (_r + 1, _k), (_r, _k - 1), (_r, _k + 1))
                       if 0 <= nr < 5 and 0 <= nk < 5))
# (owner, deck) of each deal step
DEAL = [(0, INNER), (0, INNER), (1, INNER), (1, INNER), (0, OUTER), (0, OUTER), (1, OUTER), (1, OUTER)]
INNER_SLOTS = [[0, 1], [2, 3]]
OUTER_SLOTS = [[4, 5], [6, 7]]

EMPTY, BURNT, SALV0, SALV1 = 0, 1, 2, 3


def cname(c):
    return f"{COLS[c % 5]}{c // 5 + 1}"


def cdesc(c):
    return f"{cname(c)} ({'Inner, 2 pts' if IS_INNER[c] else 'Outer, 1 pt'})"


class CinderStacksState(SCState):
    def _setup(self):
        self.cells = [EMPTY] * N
        self.cells[CENTRE] = BURNT
        self.owner = [-1] * N
        self.cat = [[], []]
        self.lost = [[], []]
        self.tokens = list(TOKENS)
        self.deal_step = 0
        self.turn = 0
        self.frontier = []

    def _recompute_frontier(self):
        cells = self.cells
        self.frontier = [c for c in range(N) if cells[c] == EMPTY and any(cells[n] == BURNT for n in NEIGH[c])]

    # ----- structure -----
    def _cur_player(self):
        if self.deal_step < DEAL_STEPS:
            return pyspiel.PlayerId.CHANCE
        if not self.frontier:
            return pyspiel.PlayerId.TERMINAL
        return self.turn % 2

    def _legal(self, player):
        f = self.frontier
        if self.tokens[player] > 0:
            return f + [SALV + c for c in f]
        return list(f)

    def _chance(self):
        deck = DEAL[self.deal_step][1]
        owner = self.owner
        rem = [c for c in deck if owner[c] < 0]
        p = 1.0 / len(rem)
        return [(c, p) for c in rem]

    def _visible(self, actor, action):
        if actor >= 0:
            return (True, True)
        o = DEAL[self.deal_step][0]
        return (o == 0, o == 1)

    # ----- dynamics -----
    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            o = DEAL[self.deal_step][0]
            self.owner[a] = o
            self.cat[o].append(a)
            self.deal_step += 1
            if self.deal_step == DEAL_STEPS:
                for p in (0, 1):
                    rooms = ", ".join(cdesc(c) for c in sorted(self.cat[p], key=lambda c: (not IS_INNER[c], c)))
                    self.emit(p, f"Setup: you are Player {p}. Your secret catalog rooms are {rooms}. "
                                 f"C3 is burning; Player 0 has {TOKENS[0]} salvage tokens and Player 1 has {TOKENS[1]}; "
                                 f"Player 0 moves first.")
                self._recompute_frontier()
            return
        opp = 1 - actor
        t = self.turn + 1
        if a < SALV:
            c = a
            self.cells[c] = BURNT
            ow = self.owner[c]
            if ow >= 0:
                self.lost[ow].append(c)
            for v in (actor, opp):
                who = "You ignite" if v == actor else "Opponent ignites"
                s = f"Turn {t}: {who} {cname(c)}."
                if ow == v:
                    s += f" It was YOUR catalog room: you announce 'Lost {cdesc(c)}'."
                elif ow >= 0:
                    s += f" Opponent announces 'Lost {cdesc(c)}': it was in their catalog."
                else:
                    s += " No announcement."
                self.emit(v, s)
        else:
            c = a - SALV
            self.cells[c] = SALV0 + actor
            self.tokens[actor] -= 1
            self.emit(actor, f"Turn {t}: You salvage {cname(c)} (you have {self.tokens[actor]} tokens left).")
            self.emit(opp, f"Turn {t}: Opponent salvages {cname(c)} "
                           f"(they have {self.tokens[actor]} tokens left).")
        self.turn += 1
        self._recompute_frontier()
        if not self.frontier:
            sc = self.scores()
            sm = self.smoke()
            r = self._returns()
            w = 0 if r[0] > 0 else 1
            txt = (f"Game over: the frontier is empty. Player 0 catalog: {', '.join(cname(c) for c in sorted(self.cat[0]))}"
                   f" -> {sc[0]} pts; Player 1 catalog: {', '.join(cname(c) for c in sorted(self.cat[1]))}"
                   f" -> {sc[1]} pts; unused tokens {self.tokens[0]} vs {self.tokens[1]}; "
                   f"smoke {sm[0]} vs {sm[1]}. Player {w} wins.")
            self.emit(None, txt)

    # ----- scoring -----
    def scores(self):
        cells = self.cells
        return [sum(PTS[c] for c in self.cat[p] if cells[c] != BURNT) for p in (0, 1)]

    def smoke(self):
        """v2: per player, burnt rooms (not C3) orthogonally adjacent to each surviving
        catalog room, summed over that player's surviving catalog rooms."""
        cells = self.cells
        out = [0, 0]
        for p in (0, 1):
            for c in self.cat[p]:
                if cells[c] != BURNT:
                    out[p] += sum(1 for n in NEIGH[c] if n != CENTRE and cells[n] == BURNT)
        return out

    def _returns(self):
        s = self.scores()
        if s[0] != s[1]:
            w = 0 if s[0] > s[1] else 1
        elif self.tokens[0] != self.tokens[1]:
            w = 0 if self.tokens[0] > self.tokens[1] else 1
        else:
            sm = self.smoke()
            if sm[0] != sm[1]:
                w = 0 if sm[0] < sm[1] else 1  # v2: less smoke wins
            else:
                w = 0  # v1.1: full ties go to Player 0 (rare since v2)
        return [1.0, -1.0] if w == 0 else [-1.0, 1.0]

    def heuristic(self, player):
        s = self.scores()
        expo = [0, 0]
        for c in self.frontier:
            o = self.owner[c]
            if o >= 0:
                expo[o] += PTS[c]
        opp = 1 - player
        sm = self.smoke()
        # it is the side to move that can hit exposed rooms next
        return ((s[player] - s[opp]) - 0.4 * expo[player] + 0.4 * expo[opp]
                + 0.15 * (self.tokens[player] - self.tokens[opp])
                - 0.05 * (sm[player] - sm[opp]))

    # ----- presentation -----
    def _action_str(self, player, a):
        if player < 0:
            return f"Deal catalog card {cname(a)}"
        c = a if a < SALV else a - SALV
        mine = " (your catalog room)" if self.owner[c] == player and player >= 0 else ""
        if a < SALV:
            return f"Ignite {cname(c)}{mine}"
        return f"Salvage {cname(c)}{mine}"

    def status_text(self, player):
        if self.deal_step < DEAL_STEPS:
            return "Setup in progress."
        opp = 1 - player
        fr = set(self.frontier)
        lines = []
        if self.frontier:
            lines.append(f"Turn {self.turn + 1} (max 24). You are Player {player}; "
                         + ('your move.' if self.turn % 2 == player else "opponent's move."))
        else:
            lines.append("Game over.")
        lines.append("Board (## burnt, f frontier, . unreached, SY salvaged by you, SO salvaged by opponent;")
        lines.append("       suffix * = your catalog room, ! = opponent's announced lost room):")
        lines.append("      A    B    C    D    E")
        for r in range(5):
            row = []
            for k in range(5):
                c = r * 5 + k
                st = self.cells[c]
                if st == BURNT:
                    b = "##"
                elif st == EMPTY:
                    b = "f " if c in fr else ". "
                else:
                    b = "SY" if st - SALV0 == player else "SO"
                if self.owner[c] == player:
                    m = "*"
                elif self.owner[c] == opp and c in self.lost[opp]:
                    m = "!"
                else:
                    m = " "
                row.append((b.rstrip() + m).ljust(3))
            lines.append(f"  {r + 1}   " + "  ".join(row))
        lines.append("Inner ring (2 pts): B2 C2 D2 B3 D3 B4 C4 D4; all border rooms are Outer (1 pt).")
        mine = []
        for c in sorted(self.cat[player], key=lambda c: (not IS_INNER[c], c)):
            st = self.cells[c]
            stat = ("LOST" if st == BURNT else "salvaged by you" if st == SALV0 + player
                    else "salvaged by opponent" if st == SALV0 + opp
                    else "ON THE FRONTIER" if c in fr else "safe for now")
            mine.append(f"{cdesc(c)}: {stat}")
        lines.append("Your catalog: " + "; ".join(mine))
        sc = self.scores()
        ol = self.lost[opp]
        lines.append(f"Your current score: {sc[player]} of 6. Opponent has announced losses: "
                     f"{', '.join(cdesc(c) for c in ol) if ol else 'none'} "
                     f"(opponent score at most {6 - sum(PTS[c] for c in ol)}).")
        cand_in = [c for c in INNER if self.owner[c] != player and self.cells[c] != BURNT]
        cand_out = [c for c in OUTER if self.owner[c] != player and self.cells[c] != BURNT]
        ni = 2 - sum(1 for c in ol if IS_INNER[c])
        no = 2 - sum(1 for c in ol if not IS_INNER[c])
        lines.append(f"Opponent's hidden catalog rooms: {ni} Inner among {' '.join(map(cname, cand_in)) or '-'}; "
                     f"{no} Outer among {' '.join(map(cname, cand_out)) or '-'}.")
        lines.append(f"Salvage tokens: you {self.tokens[player]}, opponent {self.tokens[opp]}. "
                     f"Ties: more unused tokens wins, then less smoke, then Player 0.")
        lines.append(f"Your smoke now: {self.smoke()[player]} (burnt rooms other than C3 touching your "
                     f"unburnt catalog rooms; lower is better in a tie).")
        return "\n".join(lines)

    # ----- determinization: resample opponent's unannounced catalog rooms -----
    def _fast_resample(self, player, rng):
        if self.deal_step < DEAL_STEPS:
            return None
        acts = self.history_actions()
        opp = 1 - player
        cells, owner = self.cells, self.owner
        new = acts[:DEAL_STEPS]
        for deck, slots in ((INNER, INNER_SLOTS[opp]), (OUTER, OUTER_SLOTS[opp])):
            fixed = [c for c in self.lost[opp] if IS_INNER[c] == (deck is INNER)]
            cand = [c for c in deck if owner[c] != player and cells[c] != BURNT]
            hand = fixed + rng.sample(cand, len(slots) - len(fixed))
            rng.shuffle(hand)
            for s, c in zip(slots, hand):
                new[s] = c
        return self.replay(new + acts[DEAL_STEPS:])


class CinderStacksGame(SCGame):
    SHORT_NAME = "cinder_stacks"
    LONG_NAME = "Cinder Stacks"
    NUM_DISTINCT_ACTIONS = 2 * N
    MAX_CHANCE_OUTCOMES = N
    MAX_GAME_LENGTH = N - 1
    STATE_CLS = CinderStacksState
    RULES = (Path(__file__).parent / "rules" / "cinder_stacks.md").read_text(encoding="utf-8")
