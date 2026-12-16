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
# Gaffer's Frontier

Players: Player 0 (places first) and Player 1. Same-colour tiles that touch fuse into vessels; each vessel goes to whoever put more value into it.

## Components
- 5x5 grid, columns A-E, rows 1-5. Row 1 is Player 0's home row, row 5 is Player 1's home row.
- Each player has a private bag of 12 tiles: 3 colours (Amber, Cobalt, Verdant) x values 1-4, one tile of each. Both sets are identical and publicly known.

## Setup
Each player draws 4 random tiles from their own bag into a hidden hand (Player 0 first).

## Turn order
Exactly 20 placements, in this fixed order of players:
0 1 1 0  1 0 0 1  1 0 0 1  0 1 1 0  1 0 0 1.
Each player places 10 tiles.

## A placement (two decisions)
1. **Pick a tile** from your hand (the opponent does not see which).
2. **Choose a cell and a mode:**
   - **Blow:** place the tile face-down, hot, with heat 2. Legal on an empty cell in your home row, or an empty cell orthogonally adjacent to one of your own tiles (hot or not).
   - **Cast:** place the tile face-up; its colour and value are public at once. Legal on an empty cell in your home row, or an empty cell orthogonally adjacent to any tile (either owner).
   - (If neither is possible, Cast is legal on any empty cell.)
Then, if your bag is not empty, you draw 1 tile (only you see it; the opponent is told you drew).

## Cooling
After each placement, every hot tile of the *other* player loses 1 heat. At heat 0 the tile turns face-up and everyone sees it. So a blown tile stays hidden through exactly two opponent placements. Tile ownership is always public.

## Vessels and scoring
After the 20th placement all remaining hot tiles are revealed. Every maximal orthogonally connected group of 2 or more same-colour tiles is a vessel; it may mix both players' tiles. Single tiles score nothing. For each vessel:
- Sum each player's tile values in it. The higher sum wins the vessel; equal sums mean nobody wins it.
- The winner scores 1 point per tile in the vessel, plus 2 more if the vessel contains a cell in the opponent's home row (frontier bonus).

Higher total score wins. Tie-breaks, in order: more vessels won; then the higher best single-vessel score (the most points from one vessel). If still tied, the game is a draw.

## Information
You always see the board, every tile's owner, the face of every cooled or cast tile, the heat of every hot tile, and the opponent's hand and bag sizes. You do not see the opponent's hand, their draws, or the faces of their hot tiles. The opponent's unseen tiles are their full set minus their face-up tiles.

## End
The game ends after exactly 20 placements (40 decisions). Each player keeps 2 unplaced tiles.


# SELF-PLAY DIGEST
# Annotated self-play digest: gaffers_frontier
12 games of the strongest agent against itself. Seat-0 wins 7, draws 3, seat-1 wins 2. Mean decisions per game: 40.0.

## Most frequent moves by phase (move description: count)
- opening: Pick Verdant 4 from your hand: 10, Pick Cobalt 3 from your hand: 9, Cast at C1 (face-up, public now): 9, Pick Verdant 3 from your hand: 9, Pick Verdant 2 from your hand: 8, Pick Amber 4 from your hand: 8, Pick Cobalt 1 from your hand: 7, Pick Amber 3 from your hand: 7, Pick Amber 2 from your hand: 6, Pick Cobalt 4 from your hand: 6, Pick Cobalt 2 from your hand: 6, Cast at C2 (face-up, public now): 6
- middlegame: Pick Cobalt 4 from your hand: 10, Pick Amber 3 from your hand: 9, Pick Cobalt 3 from your hand: 9, Pick Amber 4 from your hand: 8, Pick Cobalt 1 from your hand: 7, Pick Amber 2 from your hand: 7, Pick Verdant 3 from your hand: 6, Pick Verdant 4 from your hand: 6, Pick Verdant 2 from your hand: 6, Pick Amber 1 from your hand: 6, Cast at D3 (face-up, public now): 6, Cast at B4 (face-up, public now): 5
- endgame: Pick Verdant 1 from your hand: 10, Pick Amber 1 from your hand: 9, Pick Verdant 2 from your hand: 9, Pick Verdant 3 from your hand: 8, Pick Cobalt 2 from your hand: 8, Pick Amber 4 from your hand: 5, Cast at E3 (face-up, public now): 5, Blow at B4 (face-down, hot for 2 opponent placements): 5, Pick Amber 3 from your hand: 4, Cast at E4 (face-up, public now): 4, Pick Cobalt 1 from your hand: 4, Pick Verdant 4 from your hand: 4

## Critical moments (largest value swings), with the mover's view
### game 9010, ply 35, player 0: swing +1.37 (vs_opponent_view)
Situation:
You are Player 0 (home row 1). Placement 18 of 20: your turn, choose a cell for Verdant 4.
Remaining placement order (by player): 0 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  0C2~1   .   1??~1   .     .  
  4  0C4   1??~2 1C3   1C4     .  
  3  0C3     .   0V2   1A3     .  
  2  0C1   0A4   1V3   1A1     .  
  1    .   0A2   1V4   0V3   1V2  
Your hand: Amber 1, Amber 3, Verdant 1, Verdant 4. Your bag: 0 tiles.
Opponent: 3 tiles in hand, 0 in bag, 2 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [B1,B2] 6-0 won by Player 0 for 2; Verdant [C1,D1,E1,C2,C3] 5-9 won by Player 1 for 7; Cobalt [A2,A3,A4,A5] 10-0 won by Player 0 for 6; Amber [D2,D3] 0-4 won by Player 1 for 2; Cobalt [C4,D4] 0-7 won by Player 1 for 2.
Score now: you 8, opponent 11.
Chosen: Cast at E2 (face-up, public now) (root value 0.78). Top alternatives: Cast at E2 (face-up, public now) (v=0.795, n=983); Cast at B3 (face-up, public now) (v=0.414, n=5); Cast at E3 (face-up, public now) (v=0.333, n=3); Blow at B3 (face-down, hot for 2 opponent placements) (v=-0.069, n=2)

### game 9010, ply 34, player 0: swing +1.35 (vs_opponent_view)
Situation:
You are Player 0 (home row 1). Placement 18 of 20: your turn, choose a tile.
Remaining placement order (by player): 0 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  0C2~1   .   1??~1   .     .  
  4  0C4   1??~2 1C3   1C4     .  
  3  0C3     .   0V2   1A3     .  
  2  0C1   0A4   1V3   1A1     .  
  1    .   0A2   1V4   0V3   1V2  
Your hand: Amber 1, Amber 3, Verdant 1, Verdant 4. Your bag: 0 tiles.
Opponent: 3 tiles in hand, 0 in bag, 2 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [B1,B2] 6-0 won by Player 0 for 2; Verdant [C1,D1,E1,C2,C3] 5-9 won by Player 1 for 7; Cobalt [A2,A3,A4,A5] 10-0 won by Player 0 for 6; Amber [D2,D3] 0-4 won by Player 1 for 2; Cobalt [C4,D4] 0-7 won by Player 1 for 2.
Score now: you 8, opponent 11.
Chosen: Pick Verdant 4 from your hand (root value 0.76). Top alternatives: Pick Verdant 4 from your hand (v=0.77, n=986); Pick Verdant 1 from your hand (v=0.161, n=7); Pick Amber 3 from your hand (v=0.035, n=4); Pick Amber 1 from your hand (v=-0.604, n=2)

### game 9005, ply 39, player 1: swing +1.33 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a cell for Verdant 3.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1V1   0??~2   .   0??~1   .  
  4  0A3   0??~2 1A2   0V4     .  
  3  0A1     .   1A1   0V3     .  
  2  1V2   0C3   1A3   1C1   1C3  
  1  0C2   0C1   1A4   1C2     .  
Your hand: Cobalt 4, Verdant 3, Verdant 4. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 3 hot on board.
Vessels now (ignoring opponent hot tiles): Cobalt [A1,B1,B2] 6-0 won by Player 0 for 3; Amber [C1,C2,C3,C4] 0-10 won by Player 1 for 6; Cobalt [D1,D2,E2] 0-6 won by Player 1 for 5; Amber [A3,A4] 4-0 won by Player 0 for 2; Verdant [D3,D4] 7-0 won by Player 0 for 2.
Score now: you 11, opponent 7.
Chosen: Cast at B3 (face-up, public now) (root value 0.614). Top alternatives: Cast at B3 (face-up, public now) (v=0.657, n=763); Blow at B3 (face-down, hot for 2 opponent placements) (v=0.592, n=132); Cast at E3 (face-up, public now) (v=0.468, n=18); Cast at E5 (face-up, public now) (v=0.407, n=16)

### game 9002, ply 35, player 0: swing +1.31 (vs_opponent_view)
Situation:
You are Player 0 (home row 1). Placement 18 of 20: your turn, choose a cell for Cobalt 2.
Remaining placement order (by player): 0 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1??~2 1C4   1C3   1??~1   .  
  4    .   0C3     .     .     .  
  3  0V4~1 0C4   1??~1   .     .  
  2  0V3   0V1   1V4   0A4   0A1  
  1  1A1   1A3   1V3   0A2     .  
Your hand: Amber 3, Cobalt 1, Cobalt 2, Verdant 2. Your bag: 0 tiles.
Opponent: 3 tiles in hand, 0 in bag, 3 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [A1,B1] 0-4 won by Player 1 for 4; Verdant [C1,A2,B2,C2,A3] 8-7 won by Player 0 for 5; Amber [D1,D2,E2] 7-0 won by Player 0 for 3; Cobalt [B3,B4,B5,C5] tied 7-7, no winner.
Score now: you 8, opponent 4.
Chosen: Cast at A4 (face-up, public now) (root value 0.517). Top alternatives: Cast at A4 (face-up, public now) (v=0.565, n=851); Blow at A4 (face-down, hot for 2 opponent placements) (v=0.394, n=86); Cast at C4 (face-up, public now) (v=0.26, n=17); Blow at D3 (face-down, hot for 2 opponent placements) (v=0.188, n=16)

### game 9010, ply 39, player 1: swing +1.30 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a cell for Verdant 1.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  0??~1   .   1C1     .     .  
  4  0C4   1C2   1C3   1C4     .  
  3  0C3     .   0V2   1A3   0V1  
  2  0C1   0A4   1V3   1A1   0V4  
  1    .   0A2   1V4   0V3   1V2  
Your hand: Amber 2, Amber 4, Verdant 1. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 1 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [B1,B2] 6-0 won by Player 0 for 2; Verdant [C1,D1,E1,C2,E2,C3,E3] 10-9 won by Player 0 for 7; Cobalt [A2,A3,A4,B4,C4,D4,C5] 8-10 won by Player 1 for 7; Amber [D2,D3] 0-4 won by Player 1 for 2.
Score now: you 9, opponent 9.
Chosen: Blow at B3 (face-down, hot for 2 opponent placements) (root value 0.631). Top alternatives: Blow at B3 (face-down, hot for 2 opponent placements) (v=0.66, n=566); Cast at E4 (face-up, public now) (v=0.633, n=215); Blow at E4 (face-down, hot for 2 opponent placements) (v=0.596, n=124); Cast at B3 (face-up, public now) (v=0.567, n=87)

### game 9010, ply 38, player 1: swing +1.30 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a tile.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  0??~1   .   1C1     .     .  
  4  0C4   1C2   1C3   1C4     .  
  3  0C3     .   0V2   1A3   0V1  
  2  0C1   0A4   1V3   1A1   0V4  
  1    .   0A2   1V4   0V3   1V2  
Your hand: Amber 2, Amber 4, Verdant 1. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 1 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [B1,B2] 6-0 won by Player 0 for 2; Verdant [C1,D1,E1,C2,E2,C3,E3] 10-9 won by Player 0 for 7; Cobalt [A2,A3,A4,B4,C4,D4,C5] 8-10 won by Player 1 for 7; Amber [D2,D3] 0-4 won by Player 1 for 2.
Score now: you 9, opponent 9.
Chosen: Pick Verdant 1 from your hand (root value 0.622). Top alternatives: Pick Verdant 1 from your hand (v=0.644, n=978); Pick Amber 4 from your hand (v=-0.39, n=11); Pick Amber 2 from your hand (v=-0.443, n=10)

### game 9005, ply 38, player 1: swing +1.29 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a tile.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1V1   0??~2   .   0??~1   .  
  4  0A3   0??~2 1A2   0V4     .  
  3  0A1     .   1A1   0V3     .  
  2  1V2   0C3   1A3   1C1   1C3  
  1  0C2   0C1   1A4   1C2     .  
Your hand: Cobalt 4, Verdant 3, Verdant 4. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 3 hot on board.
Vessels now (ignoring opponent hot tiles): Cobalt [A1,B1,B2] 6-0 won by Player 0 for 3; Amber [C1,C2,C3,C4] 0-10 won by Player 1 for 6; Cobalt [D1,D2,E2] 0-6 won by Player 1 for 5; Amber [A3,A4] 4-0 won by Player 0 for 2; Verdant [D3,D4] 7-0 won by Player 0 for 2.
Score now: you 11, opponent 7.
Chosen: Pick Verdant 3 from your hand (root value 0.572). Top alternatives: Pick Verdant 3 from your hand (v=0.6, n=734); Pick Verdant 4 from your hand (v=0.495, n=162); Pick Cobalt 4 from your hand (v=0.486, n=103)

### game 9003, ply 31, player 0: swing +1.27 (vs_opponent_view)
Situation:
You are Player 0 (home row 1). Placement 16 of 20: your turn, choose a cell for Amber 4.
Remaining placement order (by player): 0 1 0 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5    .   0V4     .   1A4     .  
  4  1V4   0V3     .     .     .  
  3  1C2   0V1     .     .     .  
  2  1C4   1C1   1??~2 1??~2   .  
  1  1C3   0C2   0C3   0C1   0C4  
Your hand: Amber 1, Amber 2, Amber 3, Amber 4. Your bag: 1 tiles.
Opponent: 4 tiles in hand, 0 in bag, 2 hot on board.
Vessels now (ignoring opponent hot tiles): Cobalt [A1,B1,C1,D1,E1,A2,B2,A3] tied 10-10, no winner; Verdant [B3,A4,B4,B5] 8-4 won by Player 0 for 6.
Score now: you 6, opponent 0.
Chosen: Cast at E2 (face-up, public now) (root value 0.619). Top alternatives: Cast at E2 (face-up, public now) (v=0.682, n=532); Cast at C5 (face-up, public now) (v=0.612, n=356); Cast at C3 (face-up, public now) (v=0.498, n=34); Blow at E2 (face-down, hot for 2 opponent placements) (v=0.514, n=29)

### game 9010, ply 37, player 0: swing +1.26 (vs_opponent_view)
Situation:
You are Player 0 (home row 1). Placement 19 of 20: your turn, choose a cell for Verdant 1.
Remaining placement order (by player): 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  0C2~1   .   1C1     .     .  
  4  0C4   1??~1 1C3   1C4     .  
  3  0C3     .   0V2   1A3     .  
  2  0C1   0A4   1V3   1A1   0V4  
  1    .   0A2   1V4   0V3   1V2  
Your hand: Amber 1, Amber 3, Verdant 1. Your bag: 0 tiles.
Opponent: 3 tiles in hand, 0 in bag, 1 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [B1,B2] 6-0 won by Player 0 for 2; Verdant [C1,D1,E1,C2,E2,C3] tied 9-9, no winner; Cobalt [A2,A3,A4,A5] 10-0 won by Player 0 for 6; Amber [D2,D3] 0-4 won by Player 1 for 2; Cobalt [C4,D4,C5] 0-8 won by Player 1 for 3.
Score now: you 8, opponent 5.
Chosen: Cast at E3 (face-up, public now) (root value 0.674). Top alternatives: Cast at E3 (face-up, public now) (v=0.69, n=542); Blow at E3 (face-down, hot for 2 opponent placements) (v=0.681, n=408); Cast at B3 (face-up, public now) (v=0.663, n=30); Blow at B3 (face-down, hot for 2 opponent placements) (v=0.451, n=8)

### game 9003, ply 30, player 0: swing +1.25 (vs_opponent_view)
Situation:
You are Player 0 (home row 1). Placement 16 of 20: your turn, choose a tile.
Remaining placement order (by player): 0 1 0 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5    .   0V4     .   1A4     .  
  4  1V4   0V3     .     .     .  
  3  1C2   0V1     .     .     .  
  2  1C4   1C1   1??~2 1??~2   .  
  1  1C3   0C2   0C3   0C1   0C4  
Your hand: Amber 1, Amber 2, Amber 3, Amber 4. Your bag: 1 tiles.
Opponent: 4 tiles in hand, 0 in bag, 2 hot on board.
Vessels now (ignoring opponent hot tiles): Cobalt [A1,B1,C1,D1,E1,A2,B2,A3] tied 10-10, no winner; Verdant [B3,A4,B4,B5] 8-4 won by Player 0 for 6.
Score now: you 6, opponent 0.
Chosen: Pick Amber 4 from your hand (root value 0.59). Top alternatives: Pick Amber 4 from your hand (v=0.618, n=796); Pick Amber 3 from your hand (v=0.529, n=168); Pick Amber 2 from your hand (v=0.322, n=25); Pick Amber 1 from your hand (v=0.05, n=10)

### game 9002, ply 34, player 0: swing +1.23 (vs_opponent_view)
Situation:
You are Player 0 (home row 1). Placement 18 of 20: your turn, choose a tile.
Remaining placement order (by player): 0 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1??~2 1C4   1C3   1??~1   .  
  4    .   0C3     .     .     .  
  3  0V4~1 0C4   1??~1   .     .  
  2  0V3   0V1   1V4   0A4   0A1  
  1  1A1   1A3   1V3   0A2     .  
Your hand: Amber 3, Cobalt 1, Cobalt 2, Verdant 2. Your bag: 0 tiles.
Opponent: 3 tiles in hand, 0 in bag, 3 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [A1,B1] 0-4 won by Player 1 for 4; Verdant [C1,A2,B2,C2,A3] 8-7 won by Player 0 for 5; Amber [D1,D2,E2] 7-0 won by Player 0 for 3; Cobalt [B3,B4,B5,C5] tied 7-7, no winner.
Score now: you 8, opponent 4.
Chosen: Pick Cobalt 2 from your hand (root value 0.438). Top alternatives: Pick Cobalt 2 from your hand (v=0.462, n=945); Pick Verdant 2 from your hand (v=0.035, n=26); Pick Cobalt 1 from your hand (v=0.06, n=21); Pick Amber 3 from your hand (v=-0.131, n=7)

### game 9010, ply 36, player 0: swing +1.23 (vs_opponent_view)
Situation:
You are Player 0 (home row 1). Placement 19 of 20: your turn, choose a tile.
Remaining placement order (by player): 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  0C2~1   .   1C1     .     .  
  4  0C4   1??~1 1C3   1C4     .  
  3  0C3     .   0V2   1A3     .  
  2  0C1   0A4   1V3   1A1   0V4  
  1    .   0A2   1V4   0V3   1V2  
Your hand: Amber 1, Amber 3, Verdant 1. Your bag: 0 tiles.
Opponent: 3 tiles in hand, 0 in bag, 1 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [B1,B2] 6-0 won by Player 0 for 2; Verdant [C1,D1,E1,C2,E2,C3] tied 9-9, no winner; Cobalt [A2,A3,A4,A5] 10-0 won by Player 0 for 6; Amber [D2,D3] 0-4 won by Player 1 for 2; Cobalt [C4,D4,C5] 0-8 won by Player 1 for 3.
Score now: you 8, opponent 5.
Chosen: Pick Verdant 1 from your hand (root value 0.644). Top alternatives: Pick Verdant 1 from your hand (v=0.665, n=976); Pick Amber 1 from your hand (v=-0.126, n=13); Pick Amber 3 from your hand (v=-0.34, n=10)

### game 9011, ply 38, player 1: swing +1.18 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a tile.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5    .   1C3   1C2   0V4   0V3  
  4    .   1V2   1V4   0??~1 0C4  
  3    .     .   1V3   0A2   0??~2
  2    .     .   1A4   1A3   1A1  
  1  0A4   0A3   1A2   0C3   0C1  
Your hand: Cobalt 1, Cobalt 4, Verdant 1. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 2 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [A1,B1,C1,C2,D2,E2,D3] 9-10 won by Player 1 for 9; Cobalt [D1,E1] 4-0 won by Player 0 for 2; Verdant [C3,B4,C4] 0-9 won by Player 1 for 3; Cobalt [B5,C5] 0-5 won by Player 1 for 2; Verdant [D5,E5] 7-0 won by Player 0 for 4.
Score now: you 14, opponent 6.
Chosen: Pick Verdant 1 from your hand (root value 0.545). Top alternatives: Pick Verdant 1 from your hand (v=0.56, n=882); Pick Cobalt 4 from your hand (v=0.49, n=91); Pick Cobalt 1 from your hand (v=0.243, n=26)

### game 9011, ply 39, player 1: swing +1.18 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a cell for Verdant 1.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5    .   1C3   1C2   0V4   0V3  
  4    .   1V2   1V4   0??~1 0C4  
  3    .     .   1V3   0A2   0??~2
  2    .     .   1A4   1A3   1A1  
  1  0A4   0A3   1A2   0C3   0C1  
Your hand: Cobalt 1, Cobalt 4, Verdant 1. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 2 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [A1,B1,C1,C2,D2,E2,D3] 9-10 won by Player 1 for 9; Cobalt [D1,E1] 4-0 won by Player 0 for 2; Verdant [C3,B4,C4] 0-9 won by Player 1 for 3; Cobalt [B5,C5] 0-5 won by Player 1 for 2; Verdant [D5,E5] 7-0 won by Player 0 for 4.
Score now: you 14, opponent 6.
Chosen: Cast at A4 (face-up, public now) (root value 0.545). Top alternatives: Cast at A4 (face-up, public now) (v=0.587, n=631); Cast at B3 (face-up, public now) (v=0.544, n=124); Blow at A4 (face-down, hot for 2 opponent placements) (v=0.528, n=91); Blow at B3 (face-down, hot for 2 opponent placements) (v=0.494, n=69)

### game 9005, ply 35, player 0: swing +1.15 (vs_opponent_view)
Situation:
You are Player 0 (home row 1). Placement 18 of 20: your turn, choose a cell for Amber 4.
Remaining placement order (by player): 0 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1??~1   .     .   0V2~1   .  
  4  0A3     .   1??~1 0V4     .  
  3  0A1     .   1A1   0V3     .  
  2  1V2   0C3   1A3   1C1   1C3  
  1  0C2   0C1   1A4   1??~2   .  
Your hand: Amber 2, Amber 4, Cobalt 4, Verdant 1. Your bag: 0 tiles.
Opponent: 3 tiles in hand, 0 in bag, 3 hot on board.
Vessels now (ignoring opponent hot tiles): Cobalt [A1,B1,B2] 6-0 won by Player 0 for 3; Amber [C1,C2,C3] 0-8 won by Player 1 for 5; Cobalt [D2,E2] 0-4 won by Player 1 for 2; Amber [A3,A4] 4-0 won by Player 0 for 2; Verdant [D3,D4,D5] 9-0 won by Player 0 for 5.
Score now: you 10, opponent 7.
Chosen: Blow at B4 (face-down, hot for 2 opponent placements) (root value 0.777). Top alternatives: Blow at B4 (face-down, hot for 2 opponent placements) (v=0.825, n=846); Cast at E4 (face-up, public now) (v=0.699, n=31); Blow at E4 (face-down, hot for 2 opponent placements) (v=0.625, n=19); Cast at E5 (face-up, public now) (v=0.58, n=17)

### game 9008, ply 39, player 1: swing +1.13 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a cell for Verdant 3.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  0V3   1C3   1C4   1A1   1A4  
  4  0V2   0??~1 1A2   0A2   1A3  
  3  0C3     .   0A3   0A4     .  
  2  0C2     .   1V2   1V1     .  
  1    .   0C1   0C4   1V4     .  
Your hand: Cobalt 1, Cobalt 2, Verdant 3. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 1 hot on board.
Vessels now (ignoring opponent hot tiles): Cobalt [B1,C1] 5-0 won by Player 0 for 2; Verdant [D1,C2,D2] 0-7 won by Player 1 for 5; Cobalt [A2,A3] 5-0 won by Player 0 for 2; Amber [C3,D3,C4,D4,E4,D5,E5] 9-10 won by Player 1 for 7; Verdant [A4,A5] 5-0 won by Player 0 for 4; Cobalt [B5,C5] 0-7 won by Player 1 for 2.
Score now: you 14, opponent 8.
Chosen: Blow at E2 (face-down, hot for 2 opponent placements) (root value 0.459). Top alternatives: Blow at E2 (face-down, hot for 2 opponent placements) (v=0.483, n=248); Blow at B2 (face-down, hot for 2 opponent placements) (v=0.468, n=139); Cast at E1 (face-up, public now) (v=0.501, n=126); Cast at B2 (face-up, public now) (v=0.46, n=121)

### game 9002, ply 36, player 0: swing -1.12 (self)
Situation:
You are Player 0 (home row 1). Placement 19 of 20: your turn, choose a tile.
Remaining placement order (by player): 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1??~1 1C4   1C3   1C1     .  
  4  0C2   0C3     .     .     .  
  3  0V4~1 0C4   1V2     .     .  
  2  0V3   0V1   1V4   0A4   0A1  
  1  1A1   1A3   1V3   0A2     .  
Your hand: Amber 3, Cobalt 1, Verdant 2. Your bag: 0 tiles.
Opponent: 3 tiles in hand, 0 in bag, 1 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [A1,B1] 0-4 won by Player 1 for 4; Verdant [C1,A2,B2,C2,A3,C3] 8-9 won by Player 1 for 8; Amber [D1,D2,E2] 7-0 won by Player 0 for 3; Cobalt [B3,A4,B4,B5,C5,D5] 9-8 won by Player 0 for 8.
Score now: you 11, opponent 12.
Chosen: Pick Verdant 2 from your hand (root value -0.602). Top alternatives: Pick Verdant 2 from your hand (v=-0.593, n=972); Pick Cobalt 1 from your hand (v=-1.0, n=14); Pick Amber 3 from your hand (v=-0.901, n=13)

### game 9008, ply 37, player 0: swing +1.11 (vs_opponent_view)
Situation:
You are Player 0 (home row 1). Placement 19 of 20: your turn, choose a cell for Cobalt 2.
Remaining placement order (by player): 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  0V3   1C3   1C4   1A1   1A4  
  4  0V2   0A1~1 1A2   0A2   1A3  
  3  0C3     .   0A3   0A4     .  
  2    .     .   1V2   1V1     .  
  1    .   0C1   0C4   1??~1   .  
Your hand: Cobalt 2, Verdant 1, Verdant 4. Your bag: 0 tiles.
Opponent: 3 tiles in hand, 0 in bag, 1 hot on board.
Vessels now (ignoring opponent hot tiles): Cobalt [B1,C1] 5-0 won by Player 0 for 2; Verdant [C2,D2] 0-3 won by Player 1 for 2; Amber [C3,D3,B4,C4,D4,E4,D5,E5] tied 10-10, no winner; Verdant [A4,A5] 5-0 won by Player 0 for 4; Cobalt [B5,C5] 0-7 won by Player 1 for 2.
Score now: you 6, opponent 4.
Chosen: Cast at A2 (face-up, public now) (root value 0.667). Top alternatives: Cast at A2 (face-up, public now) (v=0.696, n=323); Blow at B3 (face-down, hot for 2 opponent placements) (v=0.691, n=230); Cast at B3 (face-up, public now) (v=0.689, n=216); Blow at A2 (face-down, hot for 2 opponent placements) (v=0.684, n=202)

### game 9005, ply 34, player 0: swing +1.11 (vs_opponent_view)
Situation:
You are Player 0 (home row 1). Placement 18 of 20: your turn, choose a tile.
Remaining placement order (by player): 0 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1??~1   .     .   0V2~1   .  
  4  0A3     .   1??~1 0V4     .  
  3  0A1     .   1A1   0V3     .  
  2  1V2   0C3   1A3   1C1   1C3  
  1  0C2   0C1   1A4   1??~2   .  
Your hand: Amber 2, Amber 4, Cobalt 4, Verdant 1. Your bag: 0 tiles.
Opponent: 3 tiles in hand, 0 in bag, 3 hot on board.
Vessels now (ignoring opponent hot tiles): Cobalt [A1,B1,B2] 6-0 won by Player 0 for 3; Amber [C1,C2,C3] 0-8 won by Player 1 for 5; Cobalt [D2,E2] 0-4 won by Player 1 for 2; Amber [A3,A4] 4-0 won by Player 0 for 2; Verdant [D3,D4,D5] 9-0 won by Player 0 for 5.
Score now: you 10, opponent 7.
Chosen: Pick Amber 4 from your hand (root value 0.737). Top alternatives: Pick Amber 4 from your hand (v=0.767, n=928); Pick Cobalt 4 from your hand (v=0.306, n=32); Pick Amber 2 from your hand (v=0.483, n=27); Pick Verdant 1 from your hand (v=0.147, n=12)

### game 9002, ply 31, player 0: swing +1.10 (vs_opponent_view)
Situation:
You are Player 0 (home row 1). Placement 16 of 20: your turn, choose a cell for Verdant 4.
Remaining placement order (by player): 0 1 0 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5    .   1C4   1??~1 1??~2   .  
  4    .   0C3     .     .     .  
  3    .   0C4   1??~2   .     .  
  2  0V3   0V1   1V4   0A4   0A1  
  1  1A1   1A3   1V3   0A2     .  
Your hand: Amber 3, Cobalt 1, Verdant 2, Verdant 4. Your bag: 1 tiles.
Opponent: 4 tiles in hand, 0 in bag, 3 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [A1,B1] 0-4 won by Player 1 for 4; Verdant [C1,A2,B2,C2] 4-7 won by Player 1 for 6; Amber [D1,D2,E2] 7-0 won by Player 0 for 3; Cobalt [B3,B4,B5] 7-4 won by Player 0 for 5.
Score now: you 8, opponent 10.
Chosen: Blow at A3 (face-down, hot for 2 opponent placements) (root value 0.304). Top alternatives: Blow at A3 (face-down, hot for 2 opponent placements) (v=0.329, n=637); Cast at A3 (face-up, public now) (v=0.296, n=334); Cast at D4 (face-up, public now) (v=0.106, n=6); Cast at D3 (face-up, public now) (v=-0.038, n=4)

### game 9007, ply 39, player 1: swing +1.10 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a cell for Verdant 3.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5    .     .     .   1A1   0V2  
  4    .     .   0??~2 0C4   1A4  
  3    .   1V4   0C2   0C1   0??~2
  2  1C4   1C3   1V2   1V1   0A4  
  1  1C1   0V3   0A2   1A3   0A3  
Your hand: Amber 2, Cobalt 2, Verdant 3. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 2 hot on board.
Vessels now (ignoring opponent hot tiles): Cobalt [A1,A2,B2] 0-8 won by Player 1 for 5; Amber [C1,D1,E1,E2] 9-3 won by Player 0 for 4; Verdant [C2,D2] 0-3 won by Player 1 for 2; Cobalt [C3,D3,D4] 7-0 won by Player 0 for 3.
Score now: you 7, opponent 7.
Chosen: Blow at B4 (face-down, hot for 2 opponent placements) (root value 0.478). Top alternatives: Blow at B4 (face-down, hot for 2 opponent placements) (v=0.509, n=444); Cast at B4 (face-up, public now) (v=0.508, n=372); Cast at A3 (face-up, public now) (v=0.458, n=91); Blow at A3 (face-down, hot for 2 opponent placements) (v=0.429, n=64)

### game 9002, ply 33, player 1: swing +1.10 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 17 of 20: your turn, choose a cell for Cobalt 2.
Remaining placement order (by player): 1 0 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5    .   1C4   1C3   1C1~1   .  
  4    .   0C3     .     .     .  
  3  0??~2 0C4   1V2~1   .     .  
  2  0V3   0V1   1V4   0A4   0A1  
  1  1A1   1A3   1V3   0A2     .  
Your hand: Amber 2, Amber 4, Cobalt 2, Verdant 1. Your bag: 0 tiles.
Opponent: 4 tiles in hand, 0 in bag, 1 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [A1,B1] 0-4 won by Player 1 for 4; Verdant [C1,A2,B2,C2,C3] 4-9 won by Player 1 for 7; Amber [D1,D2,E2] 7-0 won by Player 0 for 3; Cobalt [B3,B4,B5,C5,D5] 7-8 won by Player 1 for 5.
Score now: you 16, opponent 3.
Chosen: Blow at A5 (face-down, hot for 2 opponent placements) (root value 0.795). Top alternatives: Blow at A5 (face-down, hot for 2 opponent placements) (v=0.829, n=224); Cast at A4 (face-up, public now) (v=0.816, n=188); Cast at E5 (face-up, public now) (v=0.808, n=149); Blow at E5 (face-down, hot for 2 opponent placements) (v=0.804, n=110)

### game 9008, ply 36, player 0: swing +1.10 (vs_opponent_view)
Situation:
You are Player 0 (home row 1). Placement 19 of 20: your turn, choose a tile.
Remaining placement order (by player): 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  0V3   1C3   1C4   1A1   1A4  
  4  0V2   0A1~1 1A2   0A2   1A3  
  3  0C3     .   0A3   0A4     .  
  2    .     .   1V2   1V1     .  
  1    .   0C1   0C4   1??~1   .  
Your hand: Cobalt 2, Verdant 1, Verdant 4. Your bag: 0 tiles.
Opponent: 3 tiles in hand, 0 in bag, 1 hot on board.
Vessels now (ignoring opponent hot tiles): Cobalt [B1,C1] 5-0 won by Player 0 for 2; Verdant [C2,D2] 0-3 won by Player 1 for 2; Amber [C3,D3,B4,C4,D4,E4,D5,E5] tied 10-10, no winner; Verdant [A4,A5] 5-0 won by Player 0 for 4; Cobalt [B5,C5] 0-7 won by Player 1 for 2.
Score now: you 6, opponent 4.
Chosen: Pick Cobalt 2 from your hand (root value 0.652). Top alternatives: Pick Cobalt 2 from your hand (v=0.672, n=967); Pick Verdant 1 from your hand (v=0.231, n=22); Pick Verdant 4 from your hand (v=-0.356, n=10)

### game 9005, ply 37, player 0: swing +1.09 (vs_opponent_view)
Situation:
You are Player 0 (home row 1). Placement 19 of 20: your turn, choose a cell for Amber 2.
Remaining placement order (by player): 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1V1     .     .   0V2~1   .  
  4  0A3   0A4~2 1A2   0V4     .  
  3  0A1     .   1A1   0V3     .  
  2  1V2   0C3   1A3   1C1   1C3  
  1  0C2   0C1   1A4   1??~1   .  
Your hand: Amber 2, Cobalt 4, Verdant 1. Your bag: 0 tiles.
Opponent: 3 tiles in hand, 0 in bag, 1 hot on board.
Vessels now (ignoring opponent hot tiles): Cobalt [A1,B1,B2] 6-0 won by Player 0 for 3; Amber [C1,C2,A3,C3,A4,B4,C4] 8-10 won by Player 1 for 9; Cobalt [D2,E2] 0-4 won by Player 1 for 2; Verdant [D3,D4,D5] 9-0 won by Player 0 for 5.
Score now: you 8, opponent 11.
Chosen: Blow at B5 (face-down, hot for 2 opponent placements) (root value 0.72). Top alternatives: Blow at B5 (face-down, hot for 2 opponent placements) (v=0.735, n=210); Cast at B5 (face-up, public now) (v=0.735, n=207); Blow at B3 (face-down, hot for 2 opponent placements) (v=0.735, n=151); Blow at C5 (face-down, hot for 2 opponent placements) (v=0.727, n=146)

### game 9002, ply 30, player 0: swing +1.09 (vs_opponent_view)
Situation:
You are Player 0 (home row 1). Placement 16 of 20: your turn, choose a tile.
Remaining placement order (by player): 0 1 0 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5    .   1C4   1??~1 1??~2   .  
  4    .   0C3     .     .     .  
  3    .   0C4   1??~2   .     .  
  2  0V3   0V1   1V4   0A4   0A1  
  1  1A1   1A3   1V3   0A2     .  
Your hand: Amber 3, Cobalt 1, Verdant 2, Verdant 4. Your bag: 1 tiles.
Opponent: 4 tiles in hand, 0 in bag, 3 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [A1,B1] 0-4 won by Player 1 for 4; Verdant [C1,A2,B2,C2] 4-7 won by Player 1 for 6; Amber [D1,D2,E2] 7-0 won by Player 0 for 3; Cobalt [B3,B4,B5] 7-4 won by Player 0 for 5.
Score now: you 8, opponent 10.
Chosen: Pick Verdant 4 from your hand (root value 0.288). Top alternatives: Pick Verdant 4 from your hand (v=0.298, n=977); Pick Amber 3 from your hand (v=-0.066, n=9); Pick Verdant 2 from your hand (v=-0.088, n=9); Pick Cobalt 1 from your hand (v=-0.622, n=4)

## Example complete games (move list with values)
### game 9000 result [1.0, -1.0]
 0 P0: Pick Cobalt 1 from your hand  (v=0.243)
 1 P0: Blow at D1 (face-down, hot for 2 opponent placements)  (v=0.253)
 2 P1: Pick Amber 2 from your hand  (v=-0.275)
 3 P1: Blow at D5 (face-down, hot for 2 opponent placements)  (v=-0.37)
 4 P1: Pick Verdant 2 from your hand  (v=-0.358)
 5 P1: Cast at D4 (face-up, public now)  (v=-0.318)
 6 P0: Pick Cobalt 4 from your hand  (v=0.028)
 7 P0: Cast at D2 (face-up, public now)  (v=0.055)
 8 P1: Pick Verdant 4 from your hand  (v=0.179)
 9 P1: Cast at E4 (face-up, public now)  (v=0.231)
10 P0: Pick Cobalt 3 from your hand  (v=-0.086)
11 P0: Blow at C1 (face-down, hot for 2 opponent placements)  (v=-0.154)
12 P0: Pick Amber 1 from your hand  (v=-0.172)
13 P0: Blow at A1 (face-down, hot for 2 opponent placements)  (v=-0.095)
14 P1: Pick Cobalt 1 from your hand  (v=-0.124)
15 P1: Cast at A5 (face-up, public now)  (v=-0.135)
16 P1: Pick Amber 3 from your hand  (v=-0.14)
17 P1: Cast at C5 (face-up, public now)  (v=-0.041)
18 P0: Pick Verdant 3 from your hand  (v=-0.015)
19 P0: Cast at B5 (face-up, public now)  (v=0.091)
20 P0: Pick Verdant 4 from your hand  (v=0.358)
21 P0: Cast at B4 (face-up, public now)  (v=0.205)
22 P1: Pick Cobalt 3 from your hand  (v=-0.263)
23 P1: Cast at A4 (face-up, public now)  (v=-0.204)
24 P0: Pick Verdant 1 from your hand  (v=0.231)
25 P0: Cast at B3 (face-up, public now)  (v=0.231)
26 P1: Pick Amber 4 from your hand  (v=-0.223)
27 P1: Cast at D3 (face-up, public now)  (v=-0.132)
28 P1: Pick Amber 1 from your hand  (v=-0.121)
29 P1: Cast at C3 (face-up, public now)  (v=-0.082)
30 P0: Pick Amber 3 from your hand  (v=0.47)
31 P0: Cast at C2 (face-up, public now)  (v=0.523)
32 P1: Pick Verdant 3 from your hand  (v=-0.124)
33 P1: Cast at A3 (face-up, public now)  (v=-0.14)
34 P0: Pick Amber 4 from your hand  (v=0.715)
35 P0: Cast at E3 (face-up, public now)  (v=0.721)
36 P0: Pick Verdant 2 from your hand  (v=0.771)
37 P0: Cast at B2 (face-up, public now)  (v=0.798)
38 P1: Pick Verdant 1 from your hand  (v=-0.744)
39 P1: Blow at C4 (face-down, hot for 2 opponent placements)  (v=-0.733)
Final position:
history=[4, 7, 0, 2, 5, 9, 1, 4, 4, 18, 6, 1, 58, 11, 9, 49, 0, 7, 29, 11, 11, 51, 2, 6, 16, 10, 0, 12, 3, 4, 53, 7, 2, 57, 6, 10, 55, 5, 11, 45, 8, 6, 43, 3, 8, 35, 9, 3, 39, 8, 0, 37, 10, 2, 27, 1, 10, 33, 3, 41, 9, 25, 8, 46]
P0 view:
Game over.
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1C1   0V3   1A3   1A2     .  
  4  1C3   0V4   1V1   1V2   1V4  
  3  1V3   0V1   1A1   1A4   0A4  
  2    .   0V2   0A3   0C4     .  
  1  0A1     .   0C3   0C1     .  
Your hand: Amber 2, Cobalt 2. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 0 hot on board.
Vessels now: Cobalt [C1,D1,D2] 8-0 won by Player 0 for 3; Verdant [B2,A3,B3,B4,C4,D4,E4,B5] tied 10-10, no winner; Amber [C2,C3,D3,E3] 7-5 won by Player 0 for 4; Cobalt [A4,A5] 0-4 won by Player 1 for 2; Amber [C5,D5] 0-5 won by Player 1 for 2.
Score now: you 7, opponent 4.
P1 view:
Game over.
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1C1   0V3   1A3   1A2     .  
  4  1C3   0V4   1V1   1V2   1V4  
  3  1V3   0V1   1A1   1A4   0A4  
  2    .   0V2   0A3   0C4     .  
  1  0A1     .   0C3   0C1     .  
Your hand: Cobalt 2, Cobalt 4. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 0 hot on board.
Vessels now: Cobalt [C1,D1,D2] 8-0 won by Player 0 for 3; Verdant [B2,A3,B3,B4,C4,D4,E4,B5] tied 10-10, no winner; Amber [C2,C3,D3,E3] 7-5 won by Player 0 for 4; Cobalt [A4,A5] 0-4 won by Player 1 for 2; Amber [C5,D5] 0-5 won by Player 1 for 2.
Score now: you 4, opponent 7.

### game 9001 result [-1.0, 1.0]
 0 P0: Pick Amber 1 from your hand  (v=0.273)
 1 P0: Cast at B1 (face-up, public now)  (v=0.265)
 2 P1: Pick Verdant 4 from your hand  (v=-0.128)
 3 P1: Blow at B5 (face-down, hot for 2 opponent placements)  (v=-0.178)
 4 P1: Pick Verdant 2 from your hand  (v=-0.205)
 5 P1: Blow at A5 (face-down, hot for 2 opponent placements)  (v=-0.16)
 6 P0: Pick Amber 4 from your hand  (v=0.095)
 7 P0: Cast at C1 (face-up, public now)  (v=0.128)
 8 P1: Pick Verdant 1 from your hand  (v=0.272)
 9 P1: Blow at B4 (face-down, hot for 2 opponent placements)  (v=0.298)
10 P0: Pick Cobalt 4 from your hand  (v=0.178)
11 P0: Cast at B3 (face-up, public now)  (v=0.201)
12 P0: Pick Cobalt 3 from your hand  (v=-0.151)
13 P0: Cast at C3 (face-up, public now)  (v=-0.097)
14 P1: Pick Cobalt 2 from your hand  (v=-0.327)
15 P1: Cast at D1 (face-up, public now)  (v=-0.283)
16 P1: Pick Cobalt 4 from your hand  (v=-0.208)
17 P1: Blow at E1 (face-down, hot for 2 opponent placements)  (v=-0.184)
18 P0: Pick Verdant 4 from your hand  (v=0.328)
19 P0: Cast at E2 (face-up, public now)  (v=0.339)
20 P0: Pick Verdant 2 from your hand  (v=0.419)
21 P0: Cast at D2 (face-up, public now)  (v=0.504)
22 P1: Pick Amber 2 from your hand  (v=0.266)
23 P1: Cast at C4 (face-up, public now)  (v=0.321)
24 P0: Pick Verdant 1 from your hand  (v=0.13)
25 P0: Cast at D4 (face-up, public now)  (v=0.21)
26 P1: Pick Amber 3 from your hand  (v=0.099)
27 P1: Cast at E4 (face-up, public now)  (v=0.065)
28 P1: Pick Amber 1 from your hand  (v=0.265)
29 P1: Blow at D5 (face-down, hot for 2 opponent placements)  (v=0.298)
30 P0: Pick Verdant 3 from your hand  (v=0.023)
31 P0: Blow at D3 (face-down, hot for 2 opponent placements)  (v=0.125)
32 P1: Pick Amber 4 from your hand  (v=0.529)
33 P1: Blow at E5 (face-down, hot for 2 opponent placements)  (v=0.572)
34 P0: Pick Amber 3 from your hand  (v=0.308)
35 P0: Cast at C5 (face-up, public now)  (v=0.35)
36 P0: Pick Cobalt 1 from your hand  (v=0.141)
37 P0: Cast at E3 (face-up, public now)  (v=0.197)
38 P1: Pick Verdant 3 from your hand  (v=0.845)
39 P1: Blow at A4 (face-down, hot for 2 opponent placements)  (v=0.872)
Final position:
history=[0, 3, 7, 8, 7, 5, 9, 11, 0, 15, 6, 11, 54, 4, 9, 52, 8, 3, 17, 11, 8, 44, 1, 7, 35, 5, 6, 37, 1, 5, 19, 3, 7, 20, 10, 11, 31, 9, 9, 29, 10, 1, 47, 2, 8, 49, 4, 2, 51, 0, 0, 58, 6, 10, 38, 2, 3, 60, 2, 57, 4, 41, 10, 42]
P0 view:
Game over.
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1V2   1V4   0A3   1A1   1A4  
  4  1V3   1V1   1A2   0V1   1A3  
  3    .   0C4   0C3   0V3   0C1  
  2    .     .     .   0V2   0V4  
  1    .   0A1   0A4   1C2   1C4  
Your hand: Amber 2, Cobalt 2. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 0 hot on board.
Vessels now: Amber [B1,C1] 5-0 won by Player 0 for 2; Cobalt [D1,E1] 0-6 won by Player 1 for 4; Verdant [D2,E2,D3,D4] 10-0 won by Player 0 for 4; Cobalt [B3,C3] 7-0 won by Player 0 for 2; Verdant [A4,B4,A5,B5] 0-10 won by Player 1 for 4; Amber [C4,E4,C5,D5,E5] 3-10 won by Player 1 for 5.
Score now: you 8, opponent 13.
P1 view:
Game over.
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1V2   1V4   0A3   1A1   1A4  
  4  1V3   1V1   1A2   0V1   1A3  
  3    .   0C4   0C3   0V3   0C1  
  2    .     .     .   0V2   0V4  
  1    .   0A1   0A4   1C2   1C4  
Your hand: Cobalt 1, Cobalt 3. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 0 hot on board.
Vessels now: Amber [B1,C1] 5-0 won by Player 0 for 2; Cobalt [D1,E1] 0-6 won by Player 1 for 4; Verdant [D2,E2,D3,D4] 10-0 won by Player 0 for 4; Cobalt [B3,C3] 7-0 won by Player 0 for 2; Verdant [A4,B4,A5,B5] 0-10 won by Player 1 for 4; Amber [C4,E4,C5,D5,E5] 3-10 won by Player 1 for 5.
Score now: you 13, opponent 8.

### game 9002 result [-1.0, 1.0]
 0 P0: Pick Amber 2 from your hand  (v=0.249)
 1 P0: Cast at D1 (face-up, public now)  (v=0.271)
 2 P1: Pick Verdant 3 from your hand  (v=-0.126)
 3 P1: Cast at C1 (face-up, public now)  (v=-0.152)
 4 P1: Pick Verdant 4 from your hand  (v=-0.037)
 5 P1: Blow at C2 (face-down, hot for 2 opponent placements)  (v=-0.035)
 6 P0: Pick Amber 4 from your hand  (v=0.033)
 7 P0: Cast at D2 (face-up, public now)  (v=0.076)
 8 P1: Pick Amber 3 from your hand  (v=0.447)
 9 P1: Blow at B1 (face-down, hot for 2 opponent placements)  (v=0.46)
10 P0: Pick Verdant 1 from your hand  (v=0.048)
11 P0: Cast at B2 (face-up, public now)  (v=0.006)
12 P0: Pick Amber 1 from your hand  (v=-0.473)
13 P0: Blow at E2 (face-down, hot for 2 opponent placements)  (v=-0.512)
14 P1: Pick Amber 1 from your hand  (v=0.053)
15 P1: Cast at A1 (face-up, public now)  (v=0.047)
16 P1: Pick Cobalt 4 from your hand  (v=0.166)
17 P1: Blow at B5 (face-down, hot for 2 opponent placements)  (v=0.246)
18 P0: Pick Cobalt 3 from your hand  (v=-0.31)
19 P0: Cast at B4 (face-up, public now)  (v=-0.348)
20 P0: Pick Cobalt 4 from your hand  (v=-0.323)
21 P0: Blow at B3 (face-down, hot for 2 opponent placements)  (v=-0.31)
22 P1: Pick Cobalt 3 from your hand  (v=0.561)
23 P1: Blow at C5 (face-down, hot for 2 opponent placements)  (v=0.597)
24 P0: Pick Verdant 3 from your hand  (v=-0.368)
25 P0: Blow at A2 (face-down, hot for 2 opponent placements)  (v=-0.318)
26 P1: Pick Cobalt 1 from your hand  (v=0.664)
27 P1: Blow at D5 (face-down, hot for 2 opponent placements)  (v=0.701)
28 P1: Pick Verdant 2 from your hand  (v=0.777)
29 P1: Blow at C3 (face-down, hot for 2 opponent placements)  (v=0.798)
30 P0: Pick Verdant 4 from your hand  (v=0.288)
31 P0: Blow at A3 (face-down, hot for 2 opponent placements)  (v=0.304)
32 P1: Pick Cobalt 2 from your hand  (v=0.78)
33 P1: Blow at A5 (face-down, hot for 2 opponent placements)  (v=0.795)
34 P0: Pick Cobalt 2 from your hand  (v=0.438)
35 P0: Cast at A4 (face-up, public now)  (v=0.517)
36 P0: Pick Verdant 2 from your hand  (v=-0.602)
37 P0: Cast at D3 (face-up, public now)  (v=-0.581)
38 P1: Pick Verdant 1 from your hand  (v=0.959)
39 P1: Cast at E3 (face-up, public now)  (v=0.994)
Final position:
history=[3, 4, 1, 6, 6, 10, 2, 11, 1, 19, 0, 10, 17, 0, 11, 26, 1, 3, 29, 8, 2, 14, 4, 8, 25, 9, 0, 30, 7, 0, 13, 7, 7, 54, 8, 6, 45, 10, 7, 34, 2, 6, 56, 9, 10, 22, 11, 4, 58, 3, 9, 36, 5, 11, 32, 5, 5, 52, 5, 43, 9, 39, 8, 41]
P0 view:
Game over.
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1C2   1C4   1C3   1C1     .  
  4  0C2   0C3     .     .     .  
  3  0V4   0C4   1V2   0V2   1V1  
  2  0V3   0V1   1V4   0A4   0A1  
  1  1A1   1A3   1V3   0A2     .  
Your hand: Amber 3, Cobalt 1. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 0 hot on board.
Vessels now: Amber [A1,B1] 0-4 won by Player 1 for 4; Verdant [C1,A2,B2,C2,A3,C3,D3,E3] tied 10-10, no winner; Amber [D1,D2,E2] 7-0 won by Player 0 for 3; Cobalt [B3,A4,B4,A5,B5,C5,D5] 9-10 won by Player 1 for 7.
Score now: you 3, opponent 11.
P1 view:
Game over.
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1C2   1C4   1C3   1C1     .  
  4  0C2   0C3     .     .     .  
  3  0V4   0C4   1V2   0V2   1V1  
  2  0V3   0V1   1V4   0A4   0A1  
  1  1A1   1A3   1V3   0A2     .  
Your hand: Amber 2, Amber 4. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 0 hot on board.
Vessels now: Amber [A1,B1] 0-4 won by Player 1 for 4; Verdant [C1,A2,B2,C2,A3,C3,D3,E3] tied 10-10, no winner; Amber [D1,D2,E2] 7-0 won by Player 0 for 3; Cobalt [B3,A4,B4,A5,B5,C5,D5] 9-10 won by Player 1 for 7.
Score now: you 11, opponent 3.

