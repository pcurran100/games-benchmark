"""Tidepress (design cand_15).

Players: Player 0 (the design's A, moves first) and Player 1 (B).

Chance (deal), steps 0-19, one tile per step, alternating P0, P1, P0, ...
  outcome id = value - 1 (0..11), probability proportional to copies left.
  The 4 tiles never dealt are the face-down set-aside tiles.
Player actions: id = (value - 1) * 4 + offset, offset 0..3 -> slot t + offset
  on turn t (1-based). 48 distinct actions. Duplicate values are one action.

Interpretation choices (see rules file):
* Turn t (1..20) belongs to Player 0 if t % 4 in (0, 1), else Player 1.
  After the placement the press reveals slot t. After turn 20 the press rolls
  slots 21, 22, 23 automatically and the open line is printed.
* An empty slot breaks an open line (crest scores, tide flips). An empty slot
  with no open line does nothing (the tide does not flip).
* "Follows the tide" compares with the previous tile of the open line.
* Winner: more points; tie -> player with the single longest scored line;
  tie again -> draw.
* Info: placements are public as (player, slot); the value is private to the
  placer until revealed. Hand sizes are implied by the public turn order.
"""

from __future__ import annotations

from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

N_VALUES = 12
COPIES = 2
HAND = 10
DEAL = 2 * HAND
TURNS = 20
SLOTS = 23  # slots 1..23, index 0 unused
LINE_W = 0.45  # heuristic weight of the open line to its crest owner


def turn_player(t):
    return 0 if t % 4 in (0, 1) else 1


class TidepressState(SCState):
    def _setup(self):
        self.deal_step = 0
        self.hand = [[0] * N_VALUES, [0] * N_VALUES]  # counts by value-1
        self.dealt = [[0] * N_VALUES, [0] * N_VALUES]  # original hands
        self.owner = [-1] * (SLOTS + 1)
        self.val = [0] * (SLOTS + 1)  # value 1..12, 0 = empty
        self.slot_turn = [0] * (SLOTS + 1)
        self.revealed = [False] * (SLOTS + 1)
        self.turn = 1  # current turn (1..20), 21 = finished
        self.tide = 1  # +1 rising, -1 falling
        self.line_len = 0
        self.last_val = 0
        self.crest = -1
        self.score = [0, 0]
        self.longest = [0, 0]
        self.done = False

    # ----- structure -----
    def _cur_player(self):
        if self.deal_step < DEAL:
            return pyspiel.PlayerId.CHANCE
        if self.done:
            return pyspiel.PlayerId.TERMINAL
        return turn_player(self.turn)

    def _legal(self, player):
        t = self.turn
        h = self.hand[player]
        offs = [o for o in range(4) if self.owner[t + o] < 0]
        return [v * 4 + o for v in range(N_VALUES) if h[v] for o in offs]

    def _chance(self):
        d0, d1 = self.dealt
        rem = [COPIES - d0[v] - d1[v] for v in range(N_VALUES)]
        tot = 24 - self.deal_step
        return [(v, r / tot) for v, r in enumerate(rem) if r]

    def _visible(self, actor, action):
        if actor == pyspiel.PlayerId.CHANCE:
            p = self.deal_step % 2
            return (p == 0, p == 1)
        return (actor == 0, actor == 1)

    # ----- printing -----
    def _close_line(self, why):
        c = self.crest
        n = self.line_len
        self.score[c] += n
        if n > self.longest[c]:
            self.longest[c] = n
        self.emit(None, f"  {why} The line of length {n} is printed: Player {c} (crest) scores {n}. "
                        f"Score: P0 {self.score[0]}, P1 {self.score[1]}.")
        self.line_len = 0
        self.crest = -1

    def _reveal(self, s):
        self.revealed[s] = True
        o = self.owner[s]
        if o < 0:
            if self.line_len:
                self._close_line(f"Slot {s} is empty and breaks the line.")
                self.tide = -self.tide
                self.emit(None, f"  The tide flips to {'Rising' if self.tide > 0 else 'Falling'}; no line is open.")
            else:
                self.emit(None, f"  Slot {s} is empty; no line is open.")
            return
        v = self.val[s]
        head = f"Press reveals slot {s}: Player {o}'s {v}."
        if not self.line_len:
            self.line_len, self.last_val, self.crest = 1, v, o
            self.emit(None, f"  {head} It starts a new {'Rising' if self.tide > 0 else 'Falling'} line (length 1).")
            return
        if (v - self.last_val) * self.tide > 0:
            self.line_len += 1
            self.last_val, self.crest = v, o
            self.emit(None, f"  {head} It follows the tide; line length {self.line_len}, crest Player {o}.")
            return
        self._close_line(f"{head} It breaks the line.")
        self.tide = -self.tide
        self.line_len, self.last_val, self.crest = 1, v, o
        self.emit(None, f"  The tide flips to {'Rising' if self.tide > 0 else 'Falling'}; "
                        f"the {v} starts a new line (length 1).")

    # ----- dynamics -----
    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            p = self.deal_step % 2
            self.hand[p][a] += 1
            self.dealt[p][a] += 1
            self.emit(p, f"Deal: you receive a {a + 1}.")
            self.deal_step += 1
            return
        t = self.turn
        v, o = divmod(a, 4)
        s = t + o
        self.hand[actor][v] -= 1
        self.owner[s] = actor
        self.val[s] = v + 1
        self.slot_turn[s] = t
        self.emit(actor, f"Turn {t}: you set your {v + 1} face-down in slot {s}.")
        self.emit(1 - actor, f"Turn {t}: Player {actor} sets a face-down tile in slot {s}.")
        self._reveal(t)
        if t == TURNS:
            for s2 in range(TURNS + 1, SLOTS + 1):
                self._reveal(s2)
            if self.line_len:
                self._close_line("End of the bed.")
            self.done = True
            self.emit(None, f"Game over. Final score: P0 {self.score[0]}, P1 {self.score[1]}; "
                            f"longest lines P0 {self.longest[0]}, P1 {self.longest[1]}.")
        self.turn = t + 1

    # ----- scoring -----
    def _winner(self):
        sc, lg = self.score, self.longest
        if sc[0] != sc[1]:
            return 0 if sc[0] > sc[1] else 1
        if lg[0] != lg[1]:
            return 0 if lg[0] > lg[1] else 1
        return -1

    def _returns(self):
        w = self._winner()
        if w < 0:
            return [0.0, 0.0]
        return [1.0, -1.0] if w == 0 else [-1.0, 1.0]

    def heuristic(self, player):
        """Score diff after printing the already-fixed slots (contiguous filled
        slots right after the press, values known in a determinized world),
        plus a share of the open line credited to its crest owner."""
        sc = self.score[:]
        lg = self.longest[:]
        n, last, crest, tide = self.line_len, self.last_val, self.crest, self.tide
        s = self.turn
        own, val = self.owner, self.val
        while s <= SLOTS and own[s] >= 0 and not self.revealed[s]:
            v = val[s]
            if n and (v - last) * tide > 0:
                n += 1
            else:
                if n:
                    sc[crest] += n
                    if n > lg[crest]:
                        lg[crest] = n
                    tide = -tide
                n = 1
            last, crest = v, own[s]
            s += 1
        d = sc[player] - sc[1 - player] + 0.1 * (lg[player] - lg[1 - player])
        if n:
            # line potential: longer lines and extreme tide positions favour holding
            room = (N_VALUES - last) if tide > 0 else (last - 1)
            w = LINE_W * n + 0.04 * room
            d += w if crest == player else -w
        return d

    # ----- presentation -----
    def _action_str(self, player, a):
        v, o = divmod(a, 4)
        if self.deal_step < DEAL:
            return f"Set a {v + 1} at pool offset {o}"
        s = self.turn + o
        tag = " (revealed immediately)" if o == 0 else ""
        return f"Set your {v + 1} in slot {s}{tag}"

    def status_text(self, player):
        if self.deal_step < DEAL:
            return "Deal in progress."
        opp = 1 - player
        L = []
        if self.done:
            L.append("Game over.")
        else:
            t = self.turn
            L.append(f"Turn {t} of {TURNS} (Player {turn_player(t)} to set; you are Player {player}). "
                     f"Pool: slots {t}-{t + 3}; the press reveals slot {t} after this placement.")
        L.append(f"Score: you {self.score[player]}, opponent {self.score[opp]}. "
                 f"Longest line: you {self.longest[player]}, opponent {self.longest[opp]}.")
        if self.line_len:
            L.append(f"Tide: {'Rising' if self.tide > 0 else 'Falling'}. Open line: length {self.line_len}, "
                     f"last tile {self.last_val}, crest {'you' if self.crest == player else 'opponent'}.")
        else:
            L.append(f"Tide: {'Rising' if self.tide > 0 else 'Falling'}. No line is open.")
        cells = []
        for s in range(1, SLOTS + 1):
            o = self.owner[s]
            if o < 0:
                cells.append(f"{s}:{'empty' if self.revealed[s] else '.'}")
                continue
            who = "Y" if o == player else "O"
            if self.revealed[s]:
                cells.append(f"{s}:{who}{self.val[s]}")
            elif o == player:
                cells.append(f"{s}:{who}{self.val[s]}(hidden)")
            else:
                cells.append(f"{s}:{who}?")
        L.append("Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, "
                 ". = empty unrevealed slot):")
        L.append("  " + " ".join(cells))
        h = self.hand[player]
        L.append("Your hand: " + (", ".join(str(v + 1) for v in range(N_VALUES) for _ in range(h[v])) or "empty"))
        unseen = [COPIES - self.dealt[player][v] for v in range(N_VALUES)]
        for s in range(1, SLOTS + 1):
            if self.owner[s] == opp and self.revealed[s]:
                unseen[self.val[s] - 1] -= 1
        if not self.memory_aids:
            L.append(f"Opponent hand: {sum(self.hand[opp])} tiles.")
            return "\n".join(L)
        L.append(f"Opponent hand: {sum(self.hand[opp])} tiles. Values not yet seen by you "
                 f"(opponent's hand/face-down tiles or the 4 set-aside): "
                 + ", ".join(str(v + 1) for v in range(N_VALUES) for _ in range(unseen[v])))
        return "\n".join(L)

    # ----- determinization -----
    def _fast_resample(self, player, rng):
        opp = 1 - player
        acts = self.history_actions()
        unseen = []
        for v in range(N_VALUES):
            unseen += [v] * (COPIES - self.dealt[player][v])
        hidden_slots = []
        opp_known = []
        for s in range(1, SLOTS + 1):
            if self.owner[s] == opp:
                if self.revealed[s]:
                    unseen.remove(self.val[s] - 1)
                    opp_known.append(self.val[s] - 1)
                else:
                    hidden_slots.append(s)
        rng.shuffle(unseen)
        k = len(hidden_slots)
        nh = sum(self.hand[opp])
        new_hidden = unseen[:k]
        new_hand = unseen[k:k + nh]
        for s, v in zip(hidden_slots, new_hidden):
            i = DEAL + self.slot_turn[s] - 1
            acts[i] = v * 4 + acts[i] % 4
        deal_vals = opp_known + new_hidden + new_hand
        rng.shuffle(deal_vals)
        j = 0
        for i in range(opp, min(DEAL, len(acts)), 2):
            acts[i] = deal_vals[j]
            j += 1
        return self.replay(acts)


class TidepressGame(SCGame):
    SHORT_NAME = "tidepress"
    LONG_NAME = "Tidepress"
    NUM_DISTINCT_ACTIONS = N_VALUES * 4
    MAX_CHANCE_OUTCOMES = N_VALUES
    MAX_GAME_LENGTH = TURNS
    STATE_CLS = TidepressState
    RULES = (Path(__file__).parent / "rules" / "tidepress.md").read_text(encoding="utf-8")
