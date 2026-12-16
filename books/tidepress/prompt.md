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
12 games of the strongest agent against itself. Seat-0 wins 6, draws 2, seat-1 wins 4. Mean decisions per game: 20.0.

## Most frequent moves by phase (move description: count)
- opening: Set your 9 in slot 4: 4, Set your 5 in slot 4: 2, Set your 12 in slot 9: 2, Set your 2 in slot 10: 2, Set your 12 in slot 6: 2, Set your 1 in slot 8: 2, Set your 9 in slot 9: 2, Set your 7 in slot 6: 2, Set your 1 in slot 9: 2, Set your 8 in slot 1 (revealed immediately): 2, Set your 4 in slot 2 (revealed immediately): 2, Set your 7 in slot 3 (revealed immediately): 2
- middlegame: Set your 1 in slot 11: 3, Set your 1 in slot 12: 3, Set your 3 in slot 13: 3, Set your 11 in slot 14: 3, Set your 5 in slot 15: 3, Set your 2 in slot 16: 3, Set your 12 in slot 14: 3, Set your 5 in slot 17: 3, Set your 12 in slot 11: 3, Set your 7 in slot 15: 2, Set your 8 in slot 11: 2, Set your 2 in slot 12: 2
- endgame: Set your 10 in slot 20: 5, Set your 6 in slot 21: 4, Set your 6 in slot 23: 3, Set your 8 in slot 21: 3, Set your 12 in slot 18: 3, Set your 7 in slot 19: 2, Set your 7 in slot 22: 2, Set your 7 in slot 18: 2, Set your 3 in slot 20: 2, Set your 4 in slot 22: 2, Set your 9 in slot 18: 2, Set your 4 in slot 19: 2

## Critical moments (largest value swings), with the mover's view
### game 9002, ply 6, player 1: swing +1.48 (vs_opponent_view)
Situation:
Turn 7 of 20 (Player 1 to set; you are Player 1). Pool: slots 7-10; the press reveals slot 7 after this placement.
Score: you 0, opponent 0. Longest line: you 0, opponent 0.
Tide: Rising. Open line: length 3, last tile 12, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:empty 4:O9 5:Y10 6:Y12 7:O? 8:O? 9:Y5(hidden) 10:. 11:. 12:. 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 1, 6, 7, 8, 9, 11, 12
Opponent hand: 7 tiles.
Chosen: Set your 12 in slot 10 (root value 0.873). Top alternatives: Set your 12 in slot 10 (v=0.903, n=556); Set your 11 in slot 10 (v=0.913, n=362); Set your 8 in slot 10 (v=0.755, n=42); Set your 9 in slot 10 (v=0.544, n=18)

### game 9002, ply 5, player 1: swing +1.43 (vs_opponent_view)
Situation:
Turn 6 of 20 (Player 1 to set; you are Player 1). Pool: slots 6-9; the press reveals slot 6 after this placement.
Score: you 0, opponent 0. Longest line: you 0, opponent 0.
Tide: Rising. Open line: length 2, last tile 10, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:empty 4:O9 5:Y10 6:Y12(hidden) 7:O? 8:O? 9:. 10:. 11:. 12:. 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 1, 5, 6, 7, 8, 9, 11, 12
Opponent hand: 7 tiles.
Chosen: Set your 5 in slot 9 (root value 0.826). Top alternatives: Set your 5 in slot 9 (v=0.873, n=780); Set your 11 in slot 9 (v=0.714, n=109); Set your 1 in slot 9 (v=0.63, n=56); Set your 7 in slot 9 (v=0.629, n=18)

### game 9002, ply 4, player 0: swing +1.34 (vs_opponent_view)
Situation:
Turn 5 of 20 (Player 0 to set; you are Player 0). Pool: slots 5-8; the press reveals slot 5 after this placement.
Score: you 0, opponent 0. Longest line: you 0, opponent 0.
Tide: Rising. Open line: length 1, last tile 9, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:empty 4:Y9 5:O? 6:O? 7:Y2(hidden) 8:. 9:. 10:. 11:. 12:. 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 1, 2, 3, 4, 4, 5, 8, 10
Opponent hand: 8 tiles.
Chosen: Set your 1 in slot 8 (root value 0.605). Top alternatives: Set your 1 in slot 8 (v=0.648, n=946); Set your 2 in slot 8 (v=0.155, n=16); Set your 8 in slot 8 (v=-0.105, n=10); Set your 4 in slot 8 (v=-0.35, n=8)

### game 9002, ply 3, player 0: swing +1.26 (vs_opponent_view)
Situation:
Turn 4 of 20 (Player 0 to set; you are Player 0). Pool: slots 4-7; the press reveals slot 4 after this placement.
Score: you 0, opponent 0. Longest line: you 0, opponent 0.
Tide: Rising. No line is open.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:empty 4:Y9(hidden) 5:O? 6:O? 7:. 8:. 9:. 10:. 11:. 12:. 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 1, 2, 2, 3, 4, 4, 5, 8, 10
Opponent hand: 8 tiles.
Chosen: Set your 2 in slot 7 (root value 0.528). Top alternatives: Set your 2 in slot 7 (v=0.572, n=947); Set your 8 in slot 7 (v=-0.165, n=17); Set your 4 in slot 7 (v=-0.104, n=11); Set your 10 in slot 7 (v=-0.532, n=11)

### game 9000, ply 10, player 1: swing +0.90 (vs_opponent_view)
Situation:
Turn 11 of 20 (Player 1 to set; you are Player 1). Pool: slots 11-14; the press reveals slot 11 after this placement.
Score: you 3, opponent 2. Longest line: you 3, opponent 2.
Tide: Rising. Open line: length 2, last tile 10, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:Y4 4:O5 5:Y12 6:O8 7:O3 8:empty 9:Y6 10:Y10 11:O? 12:O? 13:Y3(hidden) 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 2, 7, 8, 11, 11
Opponent hand: 5 tiles.
Chosen: Set your 11 in slot 14 (root value 0.656). Top alternatives: Set your 11 in slot 14 (v=0.694, n=964); Set your 2 in slot 14 (v=-0.535, n=15); Set your 8 in slot 14 (v=-0.254, n=11); Set your 7 in slot 14 (v=-0.311, n=9)

### game 9000, ply 9, player 1: swing +0.86 (vs_opponent_view)
Situation:
Turn 10 of 20 (Player 1 to set; you are Player 1). Pool: slots 10-13; the press reveals slot 10 after this placement.
Score: you 3, opponent 2. Longest line: you 3, opponent 2.
Tide: Rising. Open line: length 1, last tile 6, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:Y4 4:O5 5:Y12 6:O8 7:O3 8:empty 9:Y6 10:Y10(hidden) 11:O? 12:O? 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 2, 3, 7, 8, 11, 11
Opponent hand: 5 tiles.
Chosen: Set your 3 in slot 13 (root value 0.624). Top alternatives: Set your 3 in slot 13 (v=0.659, n=811); Set your 2 in slot 13 (v=0.628, n=121); Set your 7 in slot 13 (v=0.282, n=40); Set your 8 in slot 13 (v=0.188, n=19)

### game 9003, ply 6, player 1: swing +0.85 (vs_opponent_view)
Situation:
Turn 7 of 20 (Player 1 to set; you are Player 1). Pool: slots 7-10; the press reveals slot 7 after this placement.
Score: you 1, opponent 1. Longest line: you 1, opponent 1.
Tide: Rising. Open line: length 1, last tile 12, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:Y8 3:empty 4:O5 5:empty 6:Y12 7:O? 8:O? 9:Y9(hidden) 10:. 11:. 12:. 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 1, 3, 5, 6, 6, 7, 12
Opponent hand: 7 tiles.
Chosen: Set your 3 in slot 10 (root value 0.311). Top alternatives: Set your 3 in slot 10 (v=0.348, n=899); Set your 1 in slot 10 (v=0.175, n=44); Set your 7 in slot 10 (v=0.037, n=28); Set your 6 in slot 10 (v=-0.208, n=16)

### game 9011, ply 8, player 0: swing +0.84 (vs_opponent_view)
Situation:
Turn 9 of 20 (Player 0 to set; you are Player 0). Pool: slots 9-12; the press reveals slot 9 after this placement.
Score: you 1, opponent 2. Longest line: you 1, opponent 2.
Tide: Rising. Open line: length 2, last tile 10, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:empty 4:Y9 5:O7 6:O1 7:Y8 8:Y10 9:O? 10:O? 11:Y7(hidden) 12:. 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 3, 3, 5, 6, 6, 12
Opponent hand: 6 tiles.
Chosen: Set your 12 in slot 12 (root value 0.151). Top alternatives: Set your 12 in slot 12 (v=0.176, n=959); Set your 5 in slot 12 (v=-0.281, n=18); Set your 3 in slot 12 (v=-0.581, n=11); Set your 6 in slot 12 (v=-0.638, n=11)

### game 9001, ply 8, player 0: swing +0.84 (vs_opponent_view)
Situation:
Turn 9 of 20 (Player 0 to set; you are Player 0). Pool: slots 9-12; the press reveals slot 9 after this placement.
Score: you 3, opponent 1. Longest line: you 2, opponent 1.
Tide: Falling. Open line: length 1, last tile 9, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:Y9 2:O6 3:empty 4:empty 5:empty 6:O5 7:Y11 8:Y9 9:O? 10:O? 11:Y1(hidden) 12:. 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 1, 3, 7, 8, 10, 10
Opponent hand: 6 tiles.
Chosen: Set your 8 in slot 12 (root value 0.683). Top alternatives: Set your 8 in slot 12 (v=0.721, n=825); Set your 7 in slot 12 (v=0.633, n=95); Set your 10 in slot 12 (v=0.493, n=38); Set your 1 in slot 12 (v=0.216, n=21)

### game 9001, ply 7, player 0: swing +0.82 (vs_opponent_view)
Situation:
Turn 8 of 20 (Player 0 to set; you are Player 0). Pool: slots 8-11; the press reveals slot 8 after this placement.
Score: you 1, opponent 1. Longest line: you 1, opponent 1.
Tide: Rising. Open line: length 2, last tile 11, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:Y9 2:O6 3:empty 4:empty 5:empty 6:O5 7:Y11 8:Y9(hidden) 9:O? 10:O? 11:. 12:. 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 1, 1, 3, 7, 8, 10, 10
Opponent hand: 6 tiles.
Chosen: Set your 1 in slot 11 (root value 0.666). Top alternatives: Set your 1 in slot 11 (v=0.677, n=960); Set your 7 in slot 11 (v=0.554, n=24); Set your 10 in slot 11 (v=0.371, n=10); Set your 8 in slot 11 (v=-0.184, n=4)

### game 9003, ply 12, player 0: swing +0.81 (vs_opponent_view)
Situation:
Turn 13 of 20 (Player 0 to set; you are Player 0). Pool: slots 13-16; the press reveals slot 13 after this placement.
Score: you 4, opponent 4. Longest line: you 2, opponent 1.
Tide: Falling. Open line: length 1, last tile 2, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:O8 3:empty 4:Y5 5:empty 6:O12 7:Y9 8:Y1 9:O9 10:O3 11:Y8 12:Y2 13:O? 14:O? 15:Y4(hidden) 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 3, 7, 10, 11
Opponent hand: 4 tiles.
Chosen: Set your 11 in slot 16 (root value 0.309). Top alternatives: Set your 11 in slot 16 (v=0.344, n=918); Set your 7 in slot 16 (v=-0.049, n=35); Set your 10 in slot 16 (v=-0.067, n=29); Set your 3 in slot 16 (v=-0.203, n=17)

### game 9002, ply 8, player 0: swing +0.81 (vs_opponent_view)
Situation:
Turn 9 of 20 (Player 0 to set; you are Player 0). Pool: slots 9-12; the press reveals slot 9 after this placement.
Score: you 0, opponent 3. Longest line: you 0, opponent 3.
Tide: Falling. Open line: length 2, last tile 1, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:empty 4:Y9 5:O10 6:O12 7:Y2 8:Y1 9:O? 10:O? 11:Y8(hidden) 12:. 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 2, 3, 4, 4, 5, 10
Opponent hand: 6 tiles.
Chosen: Set your 2 in slot 12 (root value -0.06). Top alternatives: Set your 2 in slot 12 (v=-0.022, n=608); Set your 3 in slot 12 (v=-0.062, n=301); Set your 4 in slot 12 (v=-0.234, n=44); Set your 5 in slot 12 (v=-0.276, n=39)

### game 9011, ply 7, player 0: swing +0.81 (vs_opponent_view)
Situation:
Turn 8 of 20 (Player 0 to set; you are Player 0). Pool: slots 8-11; the press reveals slot 8 after this placement.
Score: you 1, opponent 2. Longest line: you 1, opponent 2.
Tide: Rising. Open line: length 1, last tile 8, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:empty 4:Y9 5:O7 6:O1 7:Y8 8:Y10(hidden) 9:O? 10:O? 11:. 12:. 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 3, 3, 5, 6, 6, 7, 12
Opponent hand: 6 tiles.
Chosen: Set your 7 in slot 11 (root value 0.113). Top alternatives: Set your 7 in slot 11 (v=0.148, n=926); Set your 6 in slot 11 (v=-0.111, n=43); Set your 5 in slot 11 (v=-0.706, n=13); Set your 12 in slot 11 (v=-0.647, n=11)

### game 9005, ply 16, player 0: swing +0.80 (vs_opponent_view)
Situation:
Turn 17 of 20 (Player 0 to set; you are Player 0). Pool: slots 17-20; the press reveals slot 17 after this placement.
Score: you 8, opponent 5. Longest line: you 2, opponent 2.
Tide: Falling. Open line: length 1, last tile 10, crest opponent.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:Y8 2:O4 3:O7 4:Y9 5:empty 6:Y3 7:O6 8:O12 9:empty 10:Y5 11:Y12 12:O3 13:O11 14:Y4 15:Y11 16:O10 17:O? 18:. 19:Y2(hidden) 20:. 21:. 22:. 23:.
Your hand: 7, 9
Opponent hand: 2 tiles.
Chosen: Set your 7 in slot 18 (root value 0.45). Top alternatives: Set your 7 in slot 18 (v=0.474, n=652); Set your 9 in slot 18 (v=0.458, n=311); Set your 9 in slot 20 (v=0.113, n=25); Set your 7 in slot 20 (v=-0.397, n=11)

### game 9005, ply 15, player 0: swing +0.79 (vs_opponent_view)
Situation:
Turn 16 of 20 (Player 0 to set; you are Player 0). Pool: slots 16-19; the press reveals slot 16 after this placement.
Score: you 7, opponent 5. Longest line: you 2, opponent 2.
Tide: Rising. Open line: length 1, last tile 11, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:Y8 2:O4 3:O7 4:Y9 5:empty 6:Y3 7:O6 8:O12 9:empty 10:Y5 11:Y12 12:O3 13:O11 14:Y4 15:Y11 16:O? 17:O? 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 2, 7, 9
Opponent hand: 2 tiles.
Chosen: Set your 2 in slot 19 (root value 0.442). Top alternatives: Set your 2 in slot 19 (v=0.48, n=665); Set your 9 in slot 19 (v=0.415, n=140); Set your 7 in slot 19 (v=0.362, n=71); Set your 9 in slot 18 (v=0.341, n=43)

### game 9003, ply 11, player 0: swing +0.77 (vs_opponent_view)
Situation:
Turn 12 of 20 (Player 0 to set; you are Player 0). Pool: slots 12-15; the press reveals slot 12 after this placement.
Score: you 3, opponent 4. Longest line: you 2, opponent 1.
Tide: Rising. Open line: length 1, last tile 8, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:O8 3:empty 4:Y5 5:empty 6:O12 7:Y9 8:Y1 9:O9 10:O3 11:Y8 12:Y2(hidden) 13:O? 14:O? 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 3, 4, 7, 10, 11
Opponent hand: 4 tiles.
Chosen: Set your 4 in slot 15 (root value 0.269). Top alternatives: Set your 4 in slot 15 (v=0.299, n=532); Set your 3 in slot 15 (v=0.264, n=380); Set your 10 in slot 15 (v=0.184, n=47); Set your 7 in slot 15 (v=0.131, n=34)

### game 9003, ply 10, player 1: swing +0.77 (vs_opponent_view)
Situation:
Turn 11 of 20 (Player 1 to set; you are Player 1). Pool: slots 11-14; the press reveals slot 11 after this placement.
Score: you 3, opponent 3. Longest line: you 1, opponent 2.
Tide: Falling. Open line: length 1, last tile 3, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:Y8 3:empty 4:O5 5:empty 6:Y12 7:O9 8:O1 9:Y9 10:Y3 11:O? 12:O? 13:Y7(hidden) 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 1, 5, 6, 6, 12
Opponent hand: 5 tiles.
Chosen: Set your 12 in slot 14 (root value 0.505). Top alternatives: Set your 12 in slot 14 (v=0.533, n=932); Set your 1 in slot 14 (v=0.303, n=40); Set your 6 in slot 14 (v=-0.057, n=16); Set your 5 in slot 14 (v=-0.276, n=11)

### game 9010, ply 12, player 0: swing +0.77 (vs_opponent_view)
Situation:
Turn 13 of 20 (Player 0 to set; you are Player 0). Pool: slots 13-16; the press reveals slot 13 after this placement.
Score: you 5, opponent 3. Longest line: you 3, opponent 2.
Tide: Falling. Open line: length 1, last tile 1, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:O4 3:empty 4:Y9 5:O5 6:Y2 7:Y12 8:O4 9:O3 10:empty 11:Y6 12:Y1 13:O? 14:O? 15:Y11(hidden) 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 2, 3, 5, 10
Opponent hand: 4 tiles.
Chosen: Set your 2 in slot 16 (root value 0.809). Top alternatives: Set your 2 in slot 16 (v=0.826, n=381); Set your 5 in slot 16 (v=0.821, n=335); Set your 3 in slot 16 (v=0.813, n=267); Set your 10 in slot 16 (v=0.055, n=16)

### game 9000, ply 11, player 0: swing -0.76 (self)
Situation:
Turn 12 of 20 (Player 0 to set; you are Player 0). Pool: slots 12-15; the press reveals slot 12 after this placement.
Score: you 2, opponent 5. Longest line: you 2, opponent 3.
Tide: Falling. Open line: length 1, last tile 1, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:O4 4:Y5 5:O12 6:Y8 7:Y3 8:empty 9:O6 10:O10 11:Y1 12:Y1(hidden) 13:O? 14:O? 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 2, 5, 6, 7, 9
Opponent hand: 4 tiles.
Chosen: Set your 5 in slot 15 (root value -0.514). Top alternatives: Set your 5 in slot 15 (v=-0.484, n=731); Set your 6 in slot 15 (v=-0.502, n=196); Set your 9 in slot 15 (v=-0.801, n=30); Set your 7 in slot 15 (v=-0.831, n=26)

### game 9002, ply 7, player 0: swing -0.75 (self)
Situation:
Turn 8 of 20 (Player 0 to set; you are Player 0). Pool: slots 8-11; the press reveals slot 8 after this placement.
Score: you 0, opponent 3. Longest line: you 0, opponent 3.
Tide: Falling. Open line: length 1, last tile 2, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:empty 4:Y9 5:O10 6:O12 7:Y2 8:Y1(hidden) 9:O? 10:O? 11:. 12:. 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 2, 3, 4, 4, 5, 8, 10
Opponent hand: 6 tiles.
Chosen: Set your 8 in slot 11 (root value -0.149). Top alternatives: Set your 8 in slot 11 (v=-0.121, n=751); Set your 10 in slot 11 (v=-0.122, n=130); Set your 4 in slot 11 (v=-0.305, n=37); Set your 2 in slot 11 (v=-0.35, n=29)

### game 9010, ply 11, player 0: swing +0.75 (vs_opponent_view)
Situation:
Turn 12 of 20 (Player 0 to set; you are Player 0). Pool: slots 12-15; the press reveals slot 12 after this placement.
Score: you 4, opponent 3. Longest line: you 3, opponent 2.
Tide: Rising. Open line: length 1, last tile 6, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:O4 3:empty 4:Y9 5:O5 6:Y2 7:Y12 8:O4 9:O3 10:empty 11:Y6 12:Y1(hidden) 13:O? 14:O? 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 2, 3, 5, 10, 11
Opponent hand: 4 tiles.
Chosen: Set your 11 in slot 15 (root value 0.786). Top alternatives: Set your 11 in slot 15 (v=0.803, n=881); Set your 5 in slot 15 (v=0.751, n=69); Set your 10 in slot 15 (v=0.642, n=29); Set your 3 in slot 15 (v=0.5, n=16)

### game 9008, ply 18, player 1: swing +0.75 (vs_opponent_view)
Situation:
Turn 19 of 20 (Player 1 to set; you are Player 1). Pool: slots 19-22; the press reveals slot 19 after this placement.
Score: you 7, opponent 8. Longest line: you 1, opponent 2.
Tide: Falling. Open line: length 1, last tile 9, crest opponent.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:Y7 4:O10 5:Y1 6:O4 7:O1 8:Y10 9:Y2 10:O3 11:O12 12:Y5 13:Y11 14:O3 15:O8 16:Y2 17:Y11 18:O9 19:O? 20:Y5(hidden) 21:. 22:. 23:.
Your hand: 8
Opponent hand: 1 tiles.
Chosen: Set your 8 in slot 21 (root value -0.106). Top alternatives: Set your 8 in slot 21 (v=-0.091, n=788); Set your 8 in slot 22 (v=-0.163, n=211)

### game 9011, ply 10, player 1: swing +0.74 (vs_opponent_view)
Situation:
Turn 11 of 20 (Player 1 to set; you are Player 1). Pool: slots 11-14; the press reveals slot 11 after this placement.
Score: you 2, opponent 3. Longest line: you 2, opponent 2.
Tide: Falling. Open line: length 2, last tile 2, crest you.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:empty 4:O9 5:Y7 6:Y1 7:O8 8:O10 9:Y9 10:Y2 11:O? 12:O? 13:Y2(hidden) 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 4, 4, 5, 11, 12
Opponent hand: 5 tiles.
Chosen: Set your 12 in slot 14 (root value 0.591). Top alternatives: Set your 12 in slot 14 (v=0.628, n=930); Set your 11 in slot 14 (v=0.203, n=27); Set your 4 in slot 14 (v=0.044, n=22); Set your 5 in slot 14 (v=0.022, n=20)

### game 9003, ply 5, player 1: swing +0.74 (vs_opponent_view)
Situation:
Turn 6 of 20 (Player 1 to set; you are Player 1). Pool: slots 6-9; the press reveals slot 6 after this placement.
Score: you 1, opponent 1. Longest line: you 1, opponent 1.
Tide: Rising. No line is open.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:Y8 3:empty 4:O5 5:empty 6:Y12(hidden) 7:O? 8:O? 9:. 10:. 11:. 12:. 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 1, 3, 5, 6, 6, 7, 9, 12
Opponent hand: 7 tiles.
Chosen: Set your 9 in slot 9 (root value 0.199). Top alternatives: Set your 9 in slot 9 (v=0.258, n=740); Set your 6 in slot 9 (v=0.127, n=166); Set your 12 in slot 9 (v=-0.057, n=46); Set your 5 in slot 9 (v=-0.188, n=16)

### game 9008, ply 8, player 0: swing +0.74 (vs_opponent_view)
Situation:
Turn 9 of 20 (Player 0 to set; you are Player 0). Pool: slots 9-12; the press reveals slot 9 after this placement.
Score: you 4, opponent 1. Longest line: you 2, opponent 1.
Tide: Rising. Open line: length 1, last tile 10, crest opponent.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:O7 4:Y10 5:O1 6:Y4 7:Y1 8:O10 9:O? 10:. 11:Y12(hidden) 12:. 13:. 14:. 15:. 16:. 17:. 18:. 19:. 20:. 21:. 22:. 23:.
Your hand: 3, 3, 4, 8, 9, 9
Opponent hand: 6 tiles.
Chosen: Set your 3 in slot 10 (root value 0.696). Top alternatives: Set your 3 in slot 10 (v=0.735, n=868); Set your 4 in slot 10 (v=0.665, n=92); Set your 9 in slot 10 (v=0.141, n=11); Set your 4 in slot 12 (v=0.157, n=8)

## Example complete games (move list with values)
### game 9000 result [-1.0, 1.0]
 0 P0: Set your 5 in slot 4  (v=-0.16)
 1 P1: Set your 4 in slot 3  (v=0.159)
 2 P1: Set your 12 in slot 5  (v=0.127)
 3 P0: Set your 3 in slot 7  (v=-0.087)
 4 P0: Set your 8 in slot 6  (v=-0.129)
 5 P1: Set your 6 in slot 9  (v=0.28)
 6 P1: Set your 10 in slot 10  (v=0.194)
 7 P0: Set your 1 in slot 11  (v=0.26)
 8 P0: Set your 1 in slot 12  (v=0.241)
 9 P1: Set your 3 in slot 13  (v=0.624)
10 P1: Set your 11 in slot 14  (v=0.656)
11 P0: Set your 5 in slot 15  (v=-0.514)
12 P0: Set your 2 in slot 16  (v=-0.499)
13 P1: Set your 8 in slot 17  (v=0.791)
14 P1: Set your 2 in slot 18  (v=0.833)
15 P0: Set your 7 in slot 19  (v=-0.852)
16 P0: Set your 9 in slot 20  (v=-0.857)
17 P1: Set your 11 in slot 21  (v=0.877)
18 P1: Set your 7 in slot 22  (v=None)
19 P0: Set your 6 in slot 23  (v=None)
Final position:
history=[4, 7, 0, 2, 5, 9, 2, 5, 6, 11, 0, 10, 1, 10, 4, 6, 7, 3, 8, 1, 19, 13, 46, 11, 29, 23, 39, 3, 3, 11, 43, 19, 7, 31, 7, 27, 35, 43, 27, 23]
P0 view:
Game over.
Score: you 7, opponent 13. Longest line: you 2, opponent 3.
Tide: Falling. No line is open.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:O4 4:Y5 5:O12 6:Y8 7:Y3 8:empty 9:O6 10:O10 11:Y1 12:Y1 13:O3 14:O11 15:Y5 16:Y2 17:O8 18:O2 19:Y7 20:Y9 21:O11 22:O7 23:Y6
Your hand: empty
Opponent hand: 0 tiles.
P1 view:
Game over.
Score: you 13, opponent 7. Longest line: you 3, opponent 2.
Tide: Falling. No line is open.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:Y4 4:O5 5:Y12 6:O8 7:O3 8:empty 9:Y6 10:Y10 11:O1 12:O1 13:Y3 14:Y11 15:O5 16:O2 17:Y8 18:Y2 19:O7 20:O9 21:Y11 22:Y7 23:O6
Your hand: empty
Opponent hand: 0 tiles.

### game 9001 result [1.0, -1.0]
 0 P0: Set your 9 in slot 1 (revealed immediately)  (v=0.317)
 1 P1: Set your 6 in slot 2 (revealed immediately)  (v=-0.21)
 2 P1: Set your 5 in slot 6  (v=-0.226)
 3 P0: Set your 11 in slot 7  (v=0.361)
 4 P0: Set your 9 in slot 8  (v=0.434)
 5 P1: Set your 12 in slot 9  (v=0.103)
 6 P1: Set your 2 in slot 10  (v=0.157)
 7 P0: Set your 1 in slot 11  (v=0.666)
 8 P0: Set your 8 in slot 12  (v=0.683)
 9 P1: Set your 4 in slot 13  (v=-0.328)
10 P1: Set your 12 in slot 14  (v=-0.213)
11 P0: Set your 7 in slot 15  (v=0.887)
12 P0: Set your 1 in slot 16  (v=0.924)
13 P1: Set your 6 in slot 17  (v=-0.868)
14 P1: Set your 7 in slot 18  (v=-0.889)
15 P0: Set your 10 in slot 19  (v=0.942)
16 P0: Set your 3 in slot 20  (v=0.952)
17 P1: Set your 8 in slot 21  (v=-0.952)
18 P1: Set your 4 in slot 22  (v=None)
19 P0: Set your 10 in slot 23  (v=None)
Final position:
history=[0, 3, 7, 6, 8, 5, 9, 11, 6, 5, 9, 11, 2, 4, 0, 3, 10, 7, 8, 1, 32, 20, 19, 43, 35, 47, 7, 3, 31, 15, 47, 27, 3, 23, 27, 39, 11, 31, 15, 39]
P0 view:
Game over.
Score: you 14, opponent 6. Longest line: you 3, opponent 1.
Tide: Rising. No line is open.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:Y9 2:O6 3:empty 4:empty 5:empty 6:O5 7:Y11 8:Y9 9:O12 10:O2 11:Y1 12:Y8 13:O4 14:O12 15:Y7 16:Y1 17:O6 18:O7 19:Y10 20:Y3 21:O8 22:O4 23:Y10
Your hand: empty
Opponent hand: 0 tiles.
P1 view:
Game over.
Score: you 6, opponent 14. Longest line: you 1, opponent 3.
Tide: Rising. No line is open.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:O9 2:Y6 3:empty 4:empty 5:empty 6:Y5 7:O11 8:O9 9:Y12 10:Y2 11:O1 12:O8 13:Y4 14:Y12 15:O7 16:O1 17:Y6 18:Y7 19:O10 20:O3 21:Y8 22:Y4 23:O10
Your hand: empty
Opponent hand: 0 tiles.

### game 9002 result [-1.0, 1.0]
 0 P0: Set your 9 in slot 4  (v=-0.042)
 1 P1: Set your 10 in slot 5  (v=0.625)
 2 P1: Set your 12 in slot 6  (v=0.732)
 3 P0: Set your 2 in slot 7  (v=0.528)
 4 P0: Set your 1 in slot 8  (v=0.605)
 5 P1: Set your 5 in slot 9  (v=0.826)
 6 P1: Set your 12 in slot 10  (v=0.873)
 7 P0: Set your 8 in slot 11  (v=-0.149)
 8 P0: Set your 2 in slot 12  (v=-0.06)
 9 P1: Set your 8 in slot 13  (v=0.728)
10 P1: Set your 11 in slot 14  (v=0.779)
11 P0: Set your 5 in slot 15  (v=-0.185)
12 P0: Set your 3 in slot 16  (v=-0.16)
13 P1: Set your 1 in slot 17  (v=0.607)
14 P1: Set your 9 in slot 18  (v=0.63)
15 P0: Set your 4 in slot 19  (v=-0.423)
16 P0: Set your 10 in slot 20  (v=-0.432)
17 P1: Set your 6 in slot 21  (v=0.898)
18 P1: Set your 7 in slot 22  (v=None)
19 P0: Set your 4 in slot 23  (v=None)
Final position:
history=[3, 4, 1, 5, 7, 11, 2, 11, 0, 0, 1, 7, 4, 8, 8, 6, 9, 9, 3, 10, 35, 39, 47, 7, 3, 19, 47, 31, 7, 31, 43, 19, 11, 3, 35, 15, 39, 23, 27, 15]
P0 view:
Game over.
Score: you 7, opponent 13. Longest line: you 2, opponent 3.
Tide: Falling. No line is open.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:empty 4:Y9 5:O10 6:O12 7:Y2 8:Y1 9:O5 10:O12 11:Y8 12:Y2 13:O8 14:O11 15:Y5 16:Y3 17:O1 18:O9 19:Y4 20:Y10 21:O6 22:O7 23:Y4
Your hand: empty
Opponent hand: 0 tiles.
P1 view:
Game over.
Score: you 13, opponent 7. Longest line: you 3, opponent 2.
Tide: Falling. No line is open.
Bed (Y = yours, O = opponent's, ? = face-down unknown, (hidden) = your face-down tile, . = empty unrevealed slot):
  1:empty 2:empty 3:empty 4:O9 5:Y10 6:Y12 7:O2 8:O1 9:Y5 10:Y12 11:O8 12:O2 13:Y8 14:Y11 15:O5 16:O3 17:Y1 18:Y9 19:O4 20:O10 21:Y6 22:Y7 23:O4
Your hand: empty
Opponent hand: 0 tiles.

