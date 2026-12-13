<!-- system: You are a world-class games strategist and writer. You write concise, general strategy guides for newly invented games. -->
Write a STRATEGY BOOK for the game below: the conventional wisdom a strong player would pass on to a capable newcomer.

Sources: the one-page rules, and a digest of self-play games by a strong search agent (move frequencies by phase, the largest value swings with the position from the mover's view, and complete example games with the agent's value estimates). Distil general lessons from them; do not narrate specific games.

Requirements
- Keep it GENERAL: principles that hold against any competent opponent. Do not include anything specific to particular opponents or to the search agent's quirks.
- Sections, in order (markdown headings exactly):
  ## Core principles        (5-8 bullet points, each with a one-line why)
  ## Openings               (typical good first moves / plans and why)
  ## Key situations         (5-8 recurring situations: how to recognise them, what to do)
  ## Reading the opponent   (what the opponent's actions reveal about their hidden info, and what yours reveal)
  ## Common mistakes        (5-8 mistakes and the correction)
  ## Endgame                (how play changes near the end)
- Concrete and actionable: refer to the game's own terms (moves, phases, pieces) so a player can tell whether a given move follows the advice.
- 600-1000 words. No preamble.

# RULES
# Tidepress

Two players: Player 0 (moves first) and Player 1.

## Components
- 24 type tiles: values 1-12, two copies of each. A placed tile shows its owner publicly; its value stays hidden until revealed.
- A bed of 23 slots (1-23), a press, and a tide (Rising / Falling).

## Setup
Shuffle the tiles. Deal 10 to each player as a private hand. The remaining 4 are set aside face-down, unseen by both players, and never used. The tide starts Rising and no line is open.

## Turn order
There are exactly 20 turns, in snake order: Player 0, Player 1, Player 1, Player 0, Player 0, Player 1, Player 1, Player 0, ... (turn t belongs to Player 0 if t mod 4 is 0 or 1, otherwise to Player 1). Each player takes 10 turns; Player 0 takes the first and the last turn.

## A turn (turn t)
1. **Set:** the active player places one tile from their hand face-down into an empty slot among t, t+1, t+2, t+3 (the "pool"). Slot t+3 is always empty, so a move always exists.
2. **Roll:** the press reveals slot t (see Printing). A tile set into slot t is therefore revealed immediately.

After turn 20, the press reveals slots 21, 22 and 23 in order (no placements), then the open line is printed.

## Printing (when a slot is revealed)
- If no line is open, a revealed tile starts a new line of length 1.
- Otherwise the tile **follows the tide** if it is strictly higher than the line's previous tile (tide Rising) or strictly lower (tide Falling). A following tile joins the line (length +1) and becomes its new last tile.
- A tile that does not follow (lower when Rising, higher when Falling, or equal) **breaks** the line: the owner of the line's last tile (the **crest**) scores points equal to the line's length, the tide flips, and the breaking tile starts a new line of length 1.
- An empty slot also breaks an open line: the crest scores the length and the tide flips, but no line is open until the next tile is revealed. An empty slot with no open line does nothing.
- At the end, the open line is printed and its crest scores its length.

Every placed tile ends up in exactly one line, so the two scores always total 20.

## Information
Both players see every slot's owner, every revealed value, the tide, the open line, the scores and hand sizes. Each player knows their own hand and the values of their own face-down tiles. The 4 set-aside tiles are never revealed.

## End and winner
The player with more points wins. If tied, the player who scored the single longest line wins. If that is also tied, the game is a draw.


# SELF-PLAY DIGEST
# Annotated self-play digest: tidepress
12 games of the strongest agent against itself. Seat-0 wins 6, draws 1, seat-1 wins 5. Mean decisions per game: 20.0.

## Most frequent moves by phase (move description: count)
- opening: Set your 1 in slot 10: 4, Set your 12 in slot 5: 3, Set your 4 in slot 9: 3, Set your 9 in slot 2 (revealed immediately): 3, Set your 5 in slot 3 (revealed immediately): 3, Set your 11 in slot 10: 2, Set your 7 in slot 4: 2, Set your 1 in slot 7: 2, Set your 11 in slot 8: 2, Set your 3 in slot 4: 2, Set your 10 in slot 6: 2, Set your 11 in slot 9: 2
- middlegame: Set your 7 in slot 17: 3, Set your 1 in slot 12: 3, Set your 12 in slot 14: 3, Set your 6 in slot 17: 3, Set your 12 in slot 16: 3, Set your 3 in slot 11: 3, Set your 12 in slot 12: 3, Set your 6 in slot 15: 3, Set your 2 in slot 12: 2, Set your 6 in slot 13: 2, Set your 1 in slot 16: 2, Set your 8 in slot 11: 2
- endgame: Set your 8 in slot 22: 3, Set your 9 in slot 19: 3, Set your 6 in slot 22: 3, Set your 9 in slot 20: 3, Set your 12 in slot 18: 3, Set your 7 in slot 19: 3, Set your 11 in slot 18: 2, Set your 8 in slot 19: 2, Set your 5 in slot 20: 2, Set your 6 in slot 21: 2, Set your 9 in slot 23: 2, Set your 1 in slot 18: 2

## Critical moments (largest value swings), with the mover's view
### game 9003, ply 16, player 0: swing +1.44 (vs_opponent_view)
Situation:
Turn 17 of 20 (Player 0 to set; you are Player 0). Pool: slots 17-20; the press reveals slot 17 after this placement.
Score: you 4, opponent 6. Longest line: you 2, opponent 2.
Tide: Falling. Open line: length 3, last tile 1, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:Y7 2:O9 3:O5 4:Y3 5:Y11 6:O7 7:empty 8:Y8 9:O12 10:O3 11:empty 12:Y9 13:empty 14:O8 15:Y5 16:Y1 17:O? 18:O? 19:Y4(hidden) 20:. 21:. 22:. 23:.
Your hand: 2, 10
Opponent hand: 2 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 1, 2, 4, 6, 6, 10, 11, 12
Chosen: Set your 2 in slot 20 (root value 0.585). Top alternatives: Set your 2 in slot 20 (v=0.621, n=760); Set your 10 in slot 20 (v=0.469, n=239)

### game 9003, ply 14, player 1: swing +1.44 (vs_opponent_view)
Situation:
Turn 15 of 20 (Player 1 to set; you are Player 1). Pool: slots 15-18; the press reveals slot 15 after this placement.
Score: you 6, opponent 4. Longest line: you 2, opponent 2.
Tide: Falling. Open line: length 1, last tile 8, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:O7 2:Y9 3:Y5 4:O3 5:O11 6:Y7 7:empty 8:O8 9:Y12 10:Y3 11:empty 12:O9 13:empty 14:Y8 15:O? 16:O? 17:Y6(hidden) 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 1, 6, 12
Opponent hand: 3 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 1, 2, 2, 4, 4, 5, 10, 10, 11
Chosen: Set your 12 in slot 18 (root value 0.86). Top alternatives: Set your 12 in slot 18 (v=0.899, n=516); Set your 1 in slot 18 (v=0.872, n=414); Set your 6 in slot 18 (v=0.493, n=69)

### game 9003, ply 15, player 0: swing +1.40 (vs_opponent_view)
Situation:
Turn 16 of 20 (Player 0 to set; you are Player 0). Pool: slots 16-19; the press reveals slot 16 after this placement.
Score: you 4, opponent 6. Longest line: you 2, opponent 2.
Tide: Falling. Open line: length 2, last tile 5, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:Y7 2:O9 3:O5 4:Y3 5:Y11 6:O7 7:empty 8:Y8 9:O12 10:O3 11:empty 12:Y9 13:empty 14:O8 15:Y5 16:Y1(hidden) 17:O? 18:O? 19:. 20:. 21:. 22:. 23:.
Your hand: 2, 4, 10
Opponent hand: 2 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 1, 2, 4, 6, 6, 10, 11, 12
Chosen: Set your 4 in slot 19 (root value 0.541). Top alternatives: Set your 4 in slot 19 (v=0.588, n=490); Set your 10 in slot 19 (v=0.538, n=346); Set your 2 in slot 19 (v=0.405, n=163)

### game 9003, ply 13, player 1: swing +1.36 (vs_opponent_view)
Situation:
Turn 14 of 20 (Player 1 to set; you are Player 1). Pool: slots 14-17; the press reveals slot 14 after this placement.
Score: you 6, opponent 4. Longest line: you 2, opponent 2.
Tide: Falling. No line is open.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:O7 2:Y9 3:Y5 4:O3 5:O11 6:Y7 7:empty 8:O8 9:Y12 10:Y3 11:empty 12:O9 13:empty 14:Y8(hidden) 15:O? 16:O? 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 1, 6, 6, 12
Opponent hand: 3 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 1, 2, 2, 4, 4, 5, 10, 10, 11
Chosen: Set your 6 in slot 17 (root value 0.782). Top alternatives: Set your 6 in slot 17 (v=0.845, n=850); Set your 12 in slot 17 (v=0.5, n=102); Set your 1 in slot 17 (v=0.255, n=47)

### game 9005, ply 10, player 1: swing +1.20 (vs_opponent_view)
Situation:
Turn 11 of 20 (Player 1 to set; you are Player 1). Pool: slots 11-14; the press reveals slot 11 after this placement.
Score: you 3, opponent 3. Longest line: you 2, opponent 2.
Tide: Rising. Open line: length 1, last tile 11, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:O12 3:Y12 4:O4 5:empty 6:Y5 7:empty 8:O5 9:Y4 10:Y11 11:O? 12:O? 13:Y3(hidden) 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 1, 6, 7, 10, 10
Opponent hand: 5 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 1, 2, 2, 3, 6, 7, 8, 8, 9, 9, 11
Chosen: Set your 10 in slot 14 (root value 0.556). Top alternatives: Set your 10 in slot 14 (v=0.633, n=881); Set your 7 in slot 14 (v=0.058, n=52); Set your 1 in slot 14 (v=0.042, n=48); Set your 6 in slot 14 (v=-0.444, n=18)

### game 9010, ply 16, player 0: swing +1.20 (vs_opponent_view)
Situation:
Turn 17 of 20 (Player 0 to set; you are Player 0). Pool: slots 17-20; the press reveals slot 17 after this placement.
Score: you 6, opponent 5. Longest line: you 2, opponent 1.
Tide: Rising. Open line: length 2, last tile 12, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:Y10 2:empty 3:O3 4:Y2 5:empty 6:O5 7:empty 8:Y5 9:O7 10:O1 11:Y9 12:Y1 13:O9 14:O4 15:Y6 16:Y12 17:O? 18:O? 19:Y3(hidden) 20:. 21:. 22:. 23:.
Your hand: 2, 11
Opponent hand: 2 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 4, 6, 7, 8, 8, 10, 11, 12
Chosen: Set your 11 in slot 20 (root value 1.0). Top alternatives: Set your 11 in slot 20 (v=1.0, n=500); Set your 2 in slot 20 (v=1.0, n=499)

### game 9010, ply 8, player 0: swing +1.18 (vs_opponent_view)
Situation:
Turn 9 of 20 (Player 0 to set; you are Player 0). Pool: slots 9-12; the press reveals slot 9 after this placement.
Score: you 3, opponent 1. Longest line: you 2, opponent 1.
Tide: Falling. Open line: length 1, last tile 5, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:Y10 2:empty 3:O3 4:Y2 5:empty 6:O5 7:empty 8:Y5 9:O? 10:O? 11:Y9(hidden) 12:. 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 1, 2, 3, 6, 11, 12
Opponent hand: 6 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 1, 4, 4, 6, 7, 7, 8, 8, 9, 10, 11, 12
Chosen: Set your 1 in slot 12 (root value 0.832). Top alternatives: Set your 1 in slot 12 (v=0.915, n=284); Set your 2 in slot 12 (v=0.879, n=232); Set your 3 in slot 12 (v=0.868, n=212); Set your 6 in slot 12 (v=0.744, n=121)

### game 9010, ply 15, player 0: swing +1.18 (vs_opponent_view)
Situation:
Turn 16 of 20 (Player 0 to set; you are Player 0). Pool: slots 16-19; the press reveals slot 16 after this placement.
Score: you 6, opponent 5. Longest line: you 2, opponent 1.
Tide: Rising. Open line: length 1, last tile 6, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:Y10 2:empty 3:O3 4:Y2 5:empty 6:O5 7:empty 8:Y5 9:O7 10:O1 11:Y9 12:Y1 13:O9 14:O4 15:Y6 16:Y12(hidden) 17:O? 18:O? 19:. 20:. 21:. 22:. 23:.
Your hand: 2, 3, 11
Opponent hand: 2 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 4, 6, 7, 8, 8, 10, 11, 12
Chosen: Set your 3 in slot 19 (root value 0.985). Top alternatives: Set your 3 in slot 19 (v=1.0, n=374); Set your 11 in slot 19 (v=1.0, n=374); Set your 2 in slot 19 (v=0.94, n=251)

### game 9010, ply 14, player 1: swing +1.17 (vs_opponent_view)
Situation:
Turn 15 of 20 (Player 1 to set; you are Player 1). Pool: slots 15-18; the press reveals slot 15 after this placement.
Score: you 4, opponent 6. Longest line: you 1, opponent 2.
Tide: Falling. Open line: length 1, last tile 4, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:O10 2:empty 3:Y3 4:O2 5:empty 6:Y5 7:empty 8:O5 9:Y7 10:Y1 11:O9 12:O1 13:Y9 14:Y4 15:O? 16:O? 17:Y6(hidden) 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 4, 8, 12
Opponent hand: 3 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 2, 3, 6, 7, 8, 10, 11, 11, 12
Chosen: Set your 12 in slot 18 (root value 0.199). Top alternatives: Set your 12 in slot 18 (v=0.252, n=917); Set your 4 in slot 18 (v=-0.302, n=53); Set your 8 in slot 18 (v=-0.552, n=29)

### game 9003, ply 12, player 0: swing +1.16 (vs_opponent_view)
Situation:
Turn 13 of 20 (Player 0 to set; you are Player 0). Pool: slots 13-16; the press reveals slot 13 after this placement.
Score: you 3, opponent 6. Longest line: you 2, opponent 2.
Tide: Rising. Open line: length 1, last tile 9, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:Y7 2:O9 3:O5 4:Y3 5:Y11 6:O7 7:empty 8:Y8 9:O12 10:O3 11:empty 12:Y9 13:. 14:O? 15:Y5(hidden) 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 1, 2, 4, 10
Opponent hand: 4 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 1, 2, 4, 6, 6, 8, 10, 11, 12
Chosen: Set your 1 in slot 16 (root value 0.579). Top alternatives: Set your 1 in slot 16 (v=0.71, n=877); Set your 2 in slot 16 (v=-0.107, n=28); Set your 4 in slot 16 (v=-0.148, n=27); Set your 10 in slot 16 (v=-0.3, n=20)

### game 9008, ply 8, player 0: swing +1.12 (vs_opponent_view)
Situation:
Turn 9 of 20 (Player 0 to set; you are Player 0). Pool: slots 9-12; the press reveals slot 9 after this placement.
Score: you 3, opponent 1. Longest line: you 2, opponent 1.
Tide: Falling. Open line: length 1, last tile 1, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:O8 3:empty 4:Y10 5:empty 6:O7 7:Y8 8:Y1 9:O? 10:O? 11:Y3(hidden) 12:. 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 3, 4, 4, 9, 9, 12
Opponent hand: 6 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 1, 2, 2, 5, 5, 6, 6, 7, 10, 11, 11, 12
Chosen: Set your 12 in slot 12 (root value 0.594). Top alternatives: Set your 12 in slot 12 (v=0.678, n=859); Set your 3 in slot 12 (v=0.211, n=71); Set your 9 in slot 12 (v=0.044, n=45); Set your 4 in slot 12 (v=-0.25, n=24)

### game 9008, ply 14, player 1: swing +1.12 (vs_opponent_view)
Situation:
Turn 15 of 20 (Player 1 to set; you are Player 1). Pool: slots 15-18; the press reveals slot 15 after this placement.
Score: you 4, opponent 6. Longest line: you 1, opponent 2.
Tide: Rising. Open line: length 1, last tile 11, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:Y8 3:empty 4:O10 5:empty 6:Y7 7:O8 8:O1 9:Y2 10:Y1 11:O3 12:O12 13:Y5 14:Y11 15:O? 16:O? 17:Y11(hidden) 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 2, 5, 10
Opponent hand: 3 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 3, 4, 4, 6, 6, 7, 9, 9, 12
Chosen: Set your 2 in slot 18 (root value 0.525). Top alternatives: Set your 2 in slot 18 (v=0.573, n=935); Set your 10 in slot 18 (v=-0.071, n=42); Set your 5 in slot 18 (v=-0.409, n=22)

### game 9008, ply 6, player 1: swing +1.12 (vs_opponent_view)
Situation:
Turn 7 of 20 (Player 1 to set; you are Player 1). Pool: slots 7-10; the press reveals slot 7 after this placement.
Score: you 1, opponent 1. Longest line: you 1, opponent 1.
Tide: Rising. Open line: length 1, last tile 7, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:Y8 3:empty 4:O10 5:empty 6:Y7 7:O? 8:O? 9:Y2(hidden) 10:. 11:. 12:. 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 1, 2, 5, 5, 10, 11, 11
Opponent hand: 7 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 1, 3, 3, 4, 4, 6, 6, 7, 8, 9, 9, 12, 12
Chosen: Set your 1 in slot 10 (root value 0.529). Top alternatives: Set your 1 in slot 10 (v=0.591, n=369); Set your 10 in slot 10 (v=0.565, n=322); Set your 11 in slot 10 (v=0.533, n=257); Set your 5 in slot 10 (v=-0.061, n=33)

### game 9010, ply 7, player 0: swing +1.10 (vs_opponent_view)
Situation:
Turn 8 of 20 (Player 0 to set; you are Player 0). Pool: slots 8-11; the press reveals slot 8 after this placement.
Score: you 3, opponent 1. Longest line: you 2, opponent 1.
Tide: Falling. No line is open.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:Y10 2:empty 3:O3 4:Y2 5:empty 6:O5 7:empty 8:Y5(hidden) 9:O? 10:O? 11:. 12:. 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 1, 2, 3, 6, 9, 11, 12
Opponent hand: 6 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 1, 4, 4, 6, 7, 7, 8, 8, 9, 10, 11, 12
Chosen: Set your 9 in slot 11 (root value 0.745). Top alternatives: Set your 9 in slot 11 (v=0.83, n=224); Set your 6 in slot 11 (v=0.822, n=213); Set your 2 in slot 11 (v=0.722, n=133); Set your 12 in slot 11 (v=0.706, n=126)

### game 9008, ply 5, player 1: swing +1.04 (vs_opponent_view)
Situation:
Turn 6 of 20 (Player 1 to set; you are Player 1). Pool: slots 6-9; the press reveals slot 6 after this placement.
Score: you 1, opponent 1. Longest line: you 1, opponent 1.
Tide: Rising. No line is open.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:Y8 3:empty 4:O10 5:empty 6:Y7(hidden) 7:O? 8:O? 9:. 10:. 11:. 12:. 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 1, 2, 2, 5, 5, 10, 11, 11
Opponent hand: 7 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 1, 3, 3, 4, 4, 6, 6, 7, 8, 9, 9, 12, 12
Chosen: Set your 2 in slot 9 (root value 0.454). Top alternatives: Set your 2 in slot 9 (v=0.574, n=500); Set your 5 in slot 9 (v=0.438, n=224); Set your 10 in slot 9 (v=0.341, n=135); Set your 11 in slot 9 (v=0.207, n=82)

### game 9003, ply 17, player 1: swing -1.04 (self)
Situation:
Turn 18 of 20 (Player 1 to set; you are Player 1). Pool: slots 18-21; the press reveals slot 18 after this placement.
Score: you 6, opponent 7. Longest line: you 2, opponent 3.
Tide: Rising. Open line: length 1, last tile 6, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:O7 2:Y9 3:Y5 4:O3 5:O11 6:Y7 7:empty 8:O8 9:Y12 10:Y3 11:empty 12:O9 13:empty 14:Y8 15:O5 16:O1 17:Y6 18:Y12(hidden) 19:O? 20:O? 21:. 22:. 23:.
Your hand: 1, 6
Opponent hand: 1 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 2, 2, 4, 4, 10, 10, 11
Chosen: Set your 1 in slot 21 (root value -0.179). Top alternatives: Set your 1 in slot 21 (v=-0.144, n=914); Set your 6 in slot 21 (v=-0.553, n=85)

### game 9010, ply 13, player 1: swing +1.03 (vs_opponent_view)
Situation:
Turn 14 of 20 (Player 1 to set; you are Player 1). Pool: slots 14-17; the press reveals slot 14 after this placement.
Score: you 3, opponent 6. Longest line: you 1, opponent 2.
Tide: Rising. Open line: length 1, last tile 9, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:O10 2:empty 3:Y3 4:O2 5:empty 6:Y5 7:empty 8:O5 9:Y7 10:Y1 11:O9 12:O1 13:Y9 14:Y4(hidden) 15:O? 16:O? 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 4, 6, 8, 12
Opponent hand: 3 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 2, 3, 6, 7, 8, 10, 11, 11, 12
Chosen: Set your 6 in slot 17 (root value 0.063). Top alternatives: Set your 6 in slot 17 (v=0.15, n=560); Set your 4 in slot 17 (v=0.025, n=242); Set your 8 in slot 17 (v=-0.049, n=162); Set your 12 in slot 17 (v=-0.543, n=35)

### game 9000, ply 15, player 0: swing -1.02 (self)
Situation:
Turn 16 of 20 (Player 0 to set; you are Player 0). Pool: slots 16-19; the press reveals slot 16 after this placement.
Score: you 4, opponent 7. Longest line: you 2, opponent 3.
Tide: Rising. Open line: length 1, last tile 3, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:Y6 4:O4 5:O12 6:Y1 7:empty 8:Y9 9:O10 10:O11 11:Y7 12:Y2 13:O6 14:O2 15:Y3 16:Y1(hidden) 17:O? 18:O? 19:. 20:. 21:. 22:. 23:.
Your hand: 5, 5, 8
Opponent hand: 2 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 3, 4, 7, 8, 9, 10, 11, 12
Chosen: Set your 8 in slot 19 (root value -0.868). Top alternatives: Set your 8 in slot 19 (v=-0.833, n=743); Set your 5 in slot 19 (v=-0.969, n=256)

### game 9010, ply 6, player 1: swing +1.02 (vs_opponent_view)
Situation:
Turn 7 of 20 (Player 1 to set; you are Player 1). Pool: slots 7-10; the press reveals slot 7 after this placement.
Score: you 0, opponent 3. Longest line: you 0, opponent 2.
Tide: Rising. Open line: length 1, last tile 5, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:O10 2:empty 3:Y3 4:O2 5:empty 6:Y5 7:. 8:O? 9:Y7(hidden) 10:. 11:. 12:. 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 1, 4, 4, 6, 8, 9, 12
Opponent hand: 7 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 11, 12
Chosen: Set your 1 in slot 10 (root value 0.352). Top alternatives: Set your 1 in slot 10 (v=0.564, n=798); Set your 8 in slot 10 (v=-0.182, n=33); Set your 4 in slot 7 (revealed immediately) (v=-0.25, n=28); Set your 4 in slot 10 (v=-0.348, n=23)

### game 9005, ply 9, player 1: swing +1.02 (vs_opponent_view)
Situation:
Turn 10 of 20 (Player 1 to set; you are Player 1). Pool: slots 10-13; the press reveals slot 10 after this placement.
Score: you 1, opponent 3. Longest line: you 1, opponent 2.
Tide: Falling. Open line: length 2, last tile 4, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:O12 3:Y12 4:O4 5:empty 6:Y5 7:empty 8:O5 9:Y4 10:Y11(hidden) 11:O? 12:O? 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 1, 3, 6, 7, 10, 10
Opponent hand: 5 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 1, 2, 2, 3, 6, 7, 8, 8, 9, 9, 11
Chosen: Set your 3 in slot 13 (root value 0.372). Top alternatives: Set your 3 in slot 13 (v=0.417, n=278); Set your 7 in slot 13 (v=0.409, n=269); Set your 6 in slot 13 (v=0.407, n=268); Set your 10 in slot 13 (v=0.287, n=143)

### game 9008, ply 13, player 1: swing +1.01 (vs_opponent_view)
Situation:
Turn 14 of 20 (Player 1 to set; you are Player 1). Pool: slots 14-17; the press reveals slot 14 after this placement.
Score: you 3, opponent 6. Longest line: you 1, opponent 2.
Tide: Falling. Open line: length 1, last tile 5, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:Y8 3:empty 4:O10 5:empty 6:Y7 7:O8 8:O1 9:Y2 10:Y1 11:O3 12:O12 13:Y5 14:Y11(hidden) 15:O? 16:O? 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 2, 5, 10, 11
Opponent hand: 3 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 3, 4, 4, 6, 6, 7, 9, 9, 12
Chosen: Set your 11 in slot 17 (root value 0.42). Top alternatives: Set your 11 in slot 17 (v=0.515, n=791); Set your 10 in slot 17 (v=0.128, n=86); Set your 5 in slot 17 (v=0.059, n=68); Set your 2 in slot 17 (v=-0.037, n=54)

### game 9005, ply 8, player 0: swing +1.00 (vs_opponent_view)
Situation:
Turn 9 of 20 (Player 0 to set; you are Player 0). Pool: slots 9-12; the press reveals slot 9 after this placement.
Score: you 3, opponent 1. Longest line: you 2, opponent 1.
Tide: Falling. Open line: length 1, last tile 5, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:Y12 3:O12 4:Y4 5:empty 6:O5 7:empty 8:Y5 9:O? 10:O? 11:Y3(hidden) 12:. 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 2, 7, 8, 9, 9, 11
Opponent hand: 6 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 1, 1, 2, 3, 4, 6, 6, 7, 8, 10, 10, 11
Chosen: Set your 11 in slot 12 (root value 0.644). Top alternatives: Set your 11 in slot 12 (v=0.747, n=799); Set your 9 in slot 12 (v=0.44, n=116); Set your 8 in slot 12 (v=0.1, n=40); Set your 7 in slot 12 (v=-0.067, n=30)

### game 9008, ply 7, player 0: swing +1.00 (vs_opponent_view)
Situation:
Turn 8 of 20 (Player 0 to set; you are Player 0). Pool: slots 8-11; the press reveals slot 8 after this placement.
Score: you 1, opponent 1. Longest line: you 1, opponent 1.
Tide: Rising. Open line: length 2, last tile 8, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:O8 3:empty 4:Y10 5:empty 6:O7 7:Y8 8:Y1(hidden) 9:O? 10:O? 11:. 12:. 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 3, 3, 4, 4, 9, 9, 12
Opponent hand: 6 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 1, 2, 2, 5, 5, 6, 6, 7, 10, 11, 11, 12
Chosen: Set your 3 in slot 11 (root value 0.468). Top alternatives: Set your 3 in slot 11 (v=0.57, n=581); Set your 4 in slot 11 (v=0.408, n=218); Set your 9 in slot 11 (v=0.272, n=114); Set your 12 in slot 11 (v=0.198, n=86)

### game 9008, ply 15, player 0: swing +0.98 (vs_opponent_view)
Situation:
Turn 16 of 20 (Player 0 to set; you are Player 0). Pool: slots 16-19; the press reveals slot 16 after this placement.
Score: you 6, opponent 5. Longest line: you 2, opponent 1.
Tide: Falling. Open line: length 1, last tile 9, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:O8 3:empty 4:Y10 5:empty 6:O7 7:Y8 8:Y1 9:O2 10:O1 11:Y3 12:Y12 13:O5 14:O11 15:Y9 16:Y4(hidden) 17:O? 18:O? 19:. 20:. 21:. 22:. 23:.
Your hand: 3, 4, 9
Opponent hand: 2 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 2, 5, 6, 6, 7, 10, 11, 12
Chosen: Set your 9 in slot 19 (root value 0.452). Top alternatives: Set your 9 in slot 19 (v=0.479, n=405); Set your 4 in slot 19 (v=0.457, n=352); Set your 3 in slot 19 (v=0.401, n=242)

### game 9008, ply 16, player 0: swing +0.98 (vs_opponent_view)
Situation:
Turn 17 of 20 (Player 0 to set; you are Player 0). Pool: slots 17-20; the press reveals slot 17 after this placement.
Score: you 6, opponent 5. Longest line: you 2, opponent 1.
Tide: Falling. Open line: length 2, last tile 4, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:O8 3:empty 4:Y10 5:empty 6:O7 7:Y8 8:Y1 9:O2 10:O1 11:Y3 12:Y12 13:O5 14:O11 15:Y9 16:Y4 17:O? 18:O? 19:Y9(hidden) 20:. 21:. 22:. 23:.
Your hand: 3, 4
Opponent hand: 2 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 2, 5, 6, 6, 7, 10, 11, 12
Chosen: Set your 4 in slot 20 (root value 0.451). Top alternatives: Set your 4 in slot 20 (v=0.45, n=500); Set your 3 in slot 20 (v=0.453, n=499)

## Example complete games (move list with values)
### game 9000 result [-1.0, 1.0]
 0 P0: Set your 6 in slot 3  (v=-0.211)
 1 P1: Set your 4 in slot 4  (v=-0.036)
 2 P1: Set your 12 in slot 5  (v=-0.004)
 3 P0: Set your 1 in slot 6  (v=-0.313)
 4 P0: Set your 9 in slot 8  (v=-0.115)
 5 P1: Set your 10 in slot 9  (v=-0.113)
 6 P1: Set your 11 in slot 10  (v=0.089)
 7 P0: Set your 7 in slot 11  (v=0.269)
 8 P0: Set your 2 in slot 12  (v=0.467)
 9 P1: Set your 6 in slot 13  (v=0.309)
10 P1: Set your 2 in slot 14  (v=0.394)
11 P0: Set your 3 in slot 15  (v=0.148)
12 P0: Set your 1 in slot 16  (v=0.149)
13 P1: Set your 7 in slot 17  (v=0.592)
14 P1: Set your 11 in slot 18  (v=0.63)
15 P0: Set your 8 in slot 19  (v=-0.868)
16 P0: Set your 5 in slot 20  (v=None)
17 P1: Set your 3 in slot 21  (v=0.793)
18 P1: Set your 8 in slot 22  (v=None)
19 P0: Set your 5 in slot 23  (v=None)
Final position:
history=[4, 7, 0, 2, 5, 9, 2, 5, 6, 11, 0, 10, 1, 10, 4, 6, 7, 3, 8, 1, 22, 14, 46, 2, 35, 39, 43, 27, 7, 23, 7, 11, 3, 27, 43, 31, 19, 11, 31, 19]
P0 view:
Game over.
Score: you 7, opponent 13. Longest line: you 2, opponent 3.
Tide: Falling. No line is open.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:Y6 4:O4 5:O12 6:Y1 7:empty 8:Y9 9:O10 10:O11 11:Y7 12:Y2 13:O6 14:O2 15:Y3 16:Y1 17:O7 18:O11 19:Y8 20:Y5 21:O3 22:O8 23:Y5
Your hand: empty
Opponent hand: 0 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 4, 9, 10, 12
P1 view:
Game over.
Score: you 13, opponent 7. Longest line: you 3, opponent 2.
Tide: Falling. No line is open.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:O6 4:Y4 5:Y12 6:O1 7:empty 8:O9 9:Y10 10:Y11 11:O7 12:O2 13:Y6 14:Y2 15:O3 16:O1 17:Y7 18:Y11 19:O8 20:O5 21:Y3 22:Y8 23:O5
Your hand: empty
Opponent hand: 0 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 4, 9, 10, 12

### game 9001 result [1.0, -1.0]
 0 P0: Set your 7 in slot 4  (v=0.241)
 1 P1: Set your 12 in slot 5  (v=-0.227)
 2 P1: Set your 2 in slot 6  (v=-0.034)
 3 P0: Set your 1 in slot 7  (v=0.476)
 4 P0: Set your 11 in slot 8  (v=0.616)
 5 P1: Set your 4 in slot 9  (v=-0.33)
 6 P1: Set your 8 in slot 10  (v=-0.301)
 7 P0: Set your 8 in slot 11  (v=0.436)
 8 P0: Set your 1 in slot 12  (v=0.625)
 9 P1: Set your 7 in slot 13  (v=-0.059)
10 P1: Set your 12 in slot 14  (v=0.098)
11 P0: Set your 10 in slot 15  (v=0.114)
12 P0: Set your 3 in slot 16  (v=0.22)
13 P1: Set your 4 in slot 17  (v=-0.568)
14 P1: Set your 5 in slot 18  (v=-0.609)
15 P0: Set your 9 in slot 19  (v=-0.171)
16 P0: Set your 10 in slot 20  (v=-0.047)
17 P1: Set your 6 in slot 21  (v=None)
18 P1: Set your 6 in slot 22  (v=None)
19 P0: Set your 9 in slot 23  (v=None)
Final position:
history=[0, 3, 7, 6, 8, 5, 9, 11, 6, 5, 9, 11, 2, 4, 0, 3, 10, 7, 8, 1, 27, 47, 7, 3, 43, 15, 31, 31, 3, 27, 47, 39, 11, 15, 19, 35, 39, 23, 23, 35]
P0 view:
Game over.
Score: you 13, opponent 7. Longest line: you 4, opponent 2.
Tide: Rising. No line is open.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:empty 4:Y7 5:O12 6:O2 7:Y1 8:Y11 9:O4 10:O8 11:Y8 12:Y1 13:O7 14:O12 15:Y10 16:Y3 17:O4 18:O5 19:Y9 20:Y10 21:O6 22:O6 23:Y9
Your hand: empty
Opponent hand: 0 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 2, 3, 5, 11
P1 view:
Game over.
Score: you 7, opponent 13. Longest line: you 2, opponent 4.
Tide: Rising. No line is open.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:empty 4:O7 5:Y12 6:Y2 7:O1 8:O11 9:Y4 10:Y8 11:O8 12:O1 13:Y7 14:Y12 15:O10 16:O3 17:Y4 18:Y5 19:O9 20:O10 21:Y6 22:Y6 23:O9
Your hand: empty
Opponent hand: 0 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 2, 3, 5, 11

### game 9002 result [-1.0, 1.0]
 0 P0: Set your 3 in slot 4  (v=-0.117)
 1 P1: Set your 5 in slot 3  (v=0.219)
 2 P1: Set your 12 in slot 5  (v=0.237)
 3 P0: Set your 1 in slot 7  (v=-0.171)
 4 P0: Set your 10 in slot 6  (v=0.019)
 5 P1: Set your 8 in slot 8  (v=0.209)
 6 P1: Set your 11 in slot 9  (v=0.366)
 7 P0: Set your 4 in slot 10  (v=-0.216)
 8 P0: Set your 2 in slot 12  (v=-0.223)
 9 P1: Set your 10 in slot 13  (v=0.432)
10 P1: Set your 12 in slot 14  (v=0.714)
11 P0: Set your 8 in slot 15  (v=-0.321)
12 P0: Set your 2 in slot 16  (v=-0.094)
13 P1: Set your 7 in slot 17  (v=0.751)
14 P1: Set your 1 in slot 18  (v=0.765)
15 P0: Set your 5 in slot 19  (v=-0.589)
16 P0: Set your 9 in slot 20  (v=-0.62)
17 P1: Set your 6 in slot 21  (v=0.776)
18 P1: Set your 9 in slot 22  (v=None)
19 P0: Set your 4 in slot 23  (v=None)
Final position:
history=[3, 4, 1, 5, 7, 11, 2, 11, 0, 0, 1, 7, 4, 8, 8, 6, 9, 9, 3, 10, 11, 17, 46, 3, 37, 30, 42, 14, 7, 39, 47, 31, 7, 27, 3, 19, 35, 23, 35, 15]
P0 view:
Game over.
Score: you 9, opponent 11. Longest line: you 2, opponent 3.
Tide: Falling. No line is open.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:O5 4:Y3 5:O12 6:Y10 7:Y1 8:O8 9:O11 10:Y4 11:empty 12:Y2 13:O10 14:O12 15:Y8 16:Y2 17:O7 18:O1 19:Y5 20:Y9 21:O6 22:O9 23:Y4
Your hand: empty
Opponent hand: 0 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 3, 6, 7, 11
P1 view:
Game over.
Score: you 11, opponent 9. Longest line: you 3, opponent 2.
Tide: Falling. No line is open.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:Y5 4:O3 5:Y12 6:O10 7:O1 8:Y8 9:Y11 10:O4 11:empty 12:O2 13:Y10 14:Y12 15:O8 16:O2 17:Y7 18:Y1 19:O5 20:O9 21:Y6 22:Y9 23:O4
Your hand: empty
Opponent hand: 0 tiles. Values not yet seen by you (opponent's hand/face-down tiles or the 4 set-aside): 3, 6, 7, 11

