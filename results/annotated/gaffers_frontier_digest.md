# Annotated self-play digest: gaffers_frontier
12 games of the strongest agent against itself. Seat-0 wins 6, draws 2, seat-1 wins 4. Mean decisions per game: 40.0.

## Most frequent moves by phase (move description: count)
- opening: Pick Cobalt 1 from your hand: 10, Pick Verdant 4 from your hand: 10, Pick Amber 4 from your hand: 9, Pick Amber 3 from your hand: 8, Pick Cobalt 2 from your hand: 8, Pick Cobalt 3 from your hand: 7, Pick Verdant 3 from your hand: 7, Pick Verdant 2 from your hand: 6, Pick Verdant 1 from your hand: 6, Cast at D5 (face-up, public now): 5, Pick Amber 1 from your hand: 5, Cast at A1 (face-up, public now): 5
- middlegame: Pick Amber 2 from your hand: 10, Pick Amber 3 from your hand: 9, Pick Cobalt 3 from your hand: 9, Pick Amber 1 from your hand: 8, Pick Verdant 2 from your hand: 8, Pick Cobalt 4 from your hand: 8, Pick Cobalt 2 from your hand: 6, Pick Verdant 3 from your hand: 6, Pick Amber 4 from your hand: 6, Pick Verdant 1 from your hand: 6, Cast at C5 (face-up, public now): 5, Cast at D3 (face-up, public now): 4
- endgame: Pick Cobalt 4 from your hand: 9, Pick Amber 4 from your hand: 8, Pick Amber 1 from your hand: 7, Pick Amber 2 from your hand: 7, Pick Cobalt 3 from your hand: 6, Pick Verdant 1 from your hand: 6, Cast at B4 (face-up, public now): 6, Pick Verdant 2 from your hand: 6, Pick Cobalt 2 from your hand: 6, Pick Amber 3 from your hand: 6, Pick Verdant 4 from your hand: 6, Blow at C3 (face-down, hot for 2 opponent placements): 4

## Critical moments (largest value swings), with the mover's view
### game 9006, ply 39, player 1: swing +1.58 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a cell for Cobalt 4.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1C3   1C1   1C2   0C4   1V4  
  4    .     .   1A2   0??~1 1V3  
  3    .   1A1   0A3   0C2     .  
  2  0A1   1A3   1A4   0C3     .  
  1  0??~2 0A4   0V4   0V2     .  
Your hand: Cobalt 4, Verdant 1, Verdant 2. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 2 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [B1,A2,B2,C2,B3,C3,C4] 8-10 won by Player 1 for 9; Verdant [C1,D1] 6-0 won by Player 0 for 2; Cobalt [D2,D3] 5-0 won by Player 0 for 2; Verdant [E4,E5] 0-7 won by Player 1 for 2; Cobalt [A5,B5,C5,D5] 4-6 won by Player 1 for 4.
Score now: you 15, opponent 4.
Chosen: Cast at B4 (face-up, public now) (root value 0.872). Top alternatives: Cast at B4 (face-up, public now) (v=0.949, n=138); Cast at E3 (face-up, public now) (v=0.908, n=119); Blow at A4 (face-down, hot for 2 opponent placements) (v=0.916, n=119); Cast at A4 (face-up, public now) (v=0.903, n=113)

### game 9002, ply 39, player 1: swing +1.54 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a cell for Cobalt 2.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5    .   0A4   1V3   1C3   1C1  
  4    .   0A2   0A1   1A3   1A2  
  3    .     .   1A1   1A4   0??~1
  2  0V3   1C4     .   0??~2 0C3  
  1  0V2     .   0C2   0C1   1V4  
Your hand: Cobalt 2, Verdant 1, Verdant 2. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 2 hot on board.
Vessels now (ignoring opponent hot tiles): Verdant [A1,A2] 5-0 won by Player 0 for 2; Cobalt [C1,D1] 3-0 won by Player 0 for 2; Amber [C3,D3,B4,C4,D4,E4,B5] 7-10 won by Player 1 for 7; Cobalt [D5,E5] 0-4 won by Player 1 for 2.
Score now: you 9, opponent 4.
Chosen: Blow at C2 (face-down, hot for 2 opponent placements) (root value 0.716). Top alternatives: Blow at C2 (face-down, hot for 2 opponent placements) (v=0.882, n=289); Cast at B1 (face-up, public now) (v=0.824, n=204); Blow at B1 (face-down, hot for 2 opponent placements) (v=0.821, n=201); Cast at C2 (face-up, public now) (v=0.7, n=120)

### game 9002, ply 38, player 1: swing +1.52 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a tile.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5    .   0A4   1V3   1C3   1C1  
  4    .   0A2   0A1   1A3   1A2  
  3    .     .   1A1   1A4   0??~1
  2  0V3   1C4     .   0??~2 0C3  
  1  0V2     .   0C2   0C1   1V4  
Your hand: Cobalt 2, Verdant 1, Verdant 2. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 2 hot on board.
Vessels now (ignoring opponent hot tiles): Verdant [A1,A2] 5-0 won by Player 0 for 2; Cobalt [C1,D1] 3-0 won by Player 0 for 2; Amber [C3,D3,B4,C4,D4,E4,B5] 7-10 won by Player 1 for 7; Cobalt [D5,E5] 0-4 won by Player 1 for 2.
Score now: you 9, opponent 4.
Chosen: Pick Cobalt 2 from your hand (root value 0.688). Top alternatives: Pick Cobalt 2 from your hand (v=0.74, n=922); Pick Verdant 1 from your hand (v=0.16, n=50); Pick Verdant 2 from your hand (v=-0.111, n=27)

### game 9006, ply 38, player 1: swing +1.51 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a tile.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1C3   1C1   1C2   0C4   1V4  
  4    .     .   1A2   0??~1 1V3  
  3    .   1A1   0A3   0C2     .  
  2  0A1   1A3   1A4   0C3     .  
  1  0??~2 0A4   0V4   0V2     .  
Your hand: Cobalt 4, Verdant 1, Verdant 2. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 2 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [B1,A2,B2,C2,B3,C3,C4] 8-10 won by Player 1 for 9; Verdant [C1,D1] 6-0 won by Player 0 for 2; Cobalt [D2,D3] 5-0 won by Player 0 for 2; Verdant [E4,E5] 0-7 won by Player 1 for 2; Cobalt [A5,B5,C5,D5] 4-6 won by Player 1 for 4.
Score now: you 15, opponent 4.
Chosen: Pick Cobalt 4 from your hand (root value 0.807). Top alternatives: Pick Cobalt 4 from your hand (v=0.876, n=668); Pick Verdant 1 from your hand (v=0.691, n=188); Pick Verdant 2 from your hand (v=0.636, n=143)

### game 9011, ply 34, player 0: swing -1.50 (self)
Situation:
You are Player 0 (home row 1). Placement 18 of 20: your turn, choose a tile.
Remaining placement order (by player): 0 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1V1   0C3   1C1   1C3   0C2  
  4  0C1   1V2   1C4   0A4     .  
  3    .     .     .   0A2     .  
  2    .   0A3   1A4   1A3   1A2  
  1    .     .   0V1   0V4   1A1  
Your hand: Amber 1, Cobalt 4, Verdant 2, Verdant 3. Your bag: 0 tiles.
Opponent: 3 tiles in hand, 0 in bag, 0 hot on board.
Vessels now (ignoring opponent hot tiles): Verdant [C1,D1] 5-0 won by Player 0 for 2; Amber [E1,B2,C2,D2,E2,D3,D4] 9-10 won by Player 1 for 9; Cobalt [C4,B5,C5,D5,E5] 5-8 won by Player 1 for 5.
Score now: you 2, opponent 14.
Chosen: Pick Cobalt 4 from your hand (root value -0.942). Top alternatives: Pick Cobalt 4 from your hand (v=-0.899, n=316); Pick Amber 1 from your hand (v=-0.939, n=262); Pick Verdant 2 from your hand (v=-0.972, n=215); Pick Verdant 3 from your hand (v=-0.981, n=206)

### game 9009, ply 39, player 1: swing +1.46 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a cell for Cobalt 4.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1A4   0C4   1C1   1C2   0V3  
  4  1A1     .   1V4   0??~1 0V2  
  3    .   1V3   1V2   1C3   0V1  
  2  0C3   0A1   1V1     .     .  
  1  0C2   0??~2 0A2     .     .  
Your hand: Amber 2, Amber 3, Cobalt 4. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 2 hot on board.
Vessels now (ignoring opponent hot tiles): Cobalt [A1,A2] 5-0 won by Player 0 for 2; Verdant [C2,B3,C3,C4] 0-10 won by Player 1 for 4; Verdant [E3,E4,E5] 6-0 won by Player 0 for 5; Amber [A4,A5] 0-5 won by Player 1 for 2; Cobalt [B5,C5,D5] 4-3 won by Player 0 for 5.
Score now: you 6, opponent 12.
Chosen: Cast at B4 (face-up, public now) (root value 0.586). Top alternatives: Cast at B4 (face-up, public now) (v=0.715, n=645); Blow at B4 (face-down, hot for 2 opponent placements) (v=0.601, n=281); Cast at E2 (face-up, public now) (v=-0.467, n=15); Cast at D1 (face-up, public now) (v=-0.538, n=13)

### game 9009, ply 38, player 1: swing +1.42 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a tile.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1A4   0C4   1C1   1C2   0V3  
  4  1A1     .   1V4   0??~1 0V2  
  3    .   1V3   1V2   1C3   0V1  
  2  0C3   0A1   1V1     .     .  
  1  0C2   0??~2 0A2     .     .  
Your hand: Amber 2, Amber 3, Cobalt 4. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 2 hot on board.
Vessels now (ignoring opponent hot tiles): Cobalt [A1,A2] 5-0 won by Player 0 for 2; Verdant [C2,B3,C3,C4] 0-10 won by Player 1 for 4; Verdant [E3,E4,E5] 6-0 won by Player 0 for 5; Amber [A4,A5] 0-5 won by Player 1 for 2; Cobalt [B5,C5,D5] 4-3 won by Player 0 for 5.
Score now: you 6, opponent 12.
Chosen: Pick Cobalt 4 from your hand (root value 0.539). Top alternatives: Pick Cobalt 4 from your hand (v=0.577, n=968); Pick Amber 3 from your hand (v=-0.579, n=19); Pick Amber 2 from your hand (v=-0.833, n=12)

### game 9006, ply 37, player 0: swing +1.40 (vs_opponent_view)
Situation:
You are Player 0 (home row 1). Placement 19 of 20: your turn, choose a cell for Amber 2.
Remaining placement order (by player): 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1??~1 1C1   1C2   0C4   1V4  
  4    .     .   1A2   0C1~1 1V3  
  3    .   1A1   0A3   0C2     .  
  2  0A1   1A3   1A4   0C3     .  
  1    .   0A4   0V4   0V2     .  
Your hand: Amber 2, Verdant 1, Verdant 3. Your bag: 0 tiles.
Opponent: 3 tiles in hand, 0 in bag, 1 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [B1,A2,B2,C2,B3,C3,C4] 8-10 won by Player 1 for 9; Verdant [C1,D1] 6-0 won by Player 0 for 2; Cobalt [D2,D3,D4,B5,C5,D5] 10-3 won by Player 0 for 8; Verdant [E4,E5] 0-7 won by Player 1 for 2.
Score now: you 10, opponent 11.
Chosen: Blow at A1 (face-down, hot for 2 opponent placements) (root value 0.704). Top alternatives: Blow at A1 (face-down, hot for 2 opponent placements) (v=0.822, n=241); Cast at B4 (face-up, public now) (v=0.799, n=209); Cast at A1 (face-up, public now) (v=0.774, n=186); Blow at A3 (face-down, hot for 2 opponent placements) (v=0.76, n=171)

### game 9006, ply 36, player 0: swing +1.36 (vs_opponent_view)
Situation:
You are Player 0 (home row 1). Placement 19 of 20: your turn, choose a tile.
Remaining placement order (by player): 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1??~1 1C1   1C2   0C4   1V4  
  4    .     .   1A2   0C1~1 1V3  
  3    .   1A1   0A3   0C2     .  
  2  0A1   1A3   1A4   0C3     .  
  1    .   0A4   0V4   0V2     .  
Your hand: Amber 2, Verdant 1, Verdant 3. Your bag: 0 tiles.
Opponent: 3 tiles in hand, 0 in bag, 1 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [B1,A2,B2,C2,B3,C3,C4] 8-10 won by Player 1 for 9; Verdant [C1,D1] 6-0 won by Player 0 for 2; Cobalt [D2,D3,D4,B5,C5,D5] 10-3 won by Player 0 for 8; Verdant [E4,E5] 0-7 won by Player 1 for 2.
Score now: you 10, opponent 11.
Chosen: Pick Amber 2 from your hand (root value 0.667). Top alternatives: Pick Amber 2 from your hand (v=0.694, n=983); Pick Verdant 1 from your hand (v=-1.0, n=8); Pick Verdant 3 from your hand (v=-1.0, n=8)

### game 9001, ply 39, player 1: swing +1.33 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a cell for Cobalt 3.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  0C3   1C4   1V2   1V4     .  
  4  1C2   0V4   0C2   1V1   1A1  
  3  0C4   0V1   1A3   1A2   1A4  
  2    .     .   0A4   0A2     .  
  1  0??~1   .   0A1   0A3     .  
Your hand: Cobalt 1, Cobalt 3, Verdant 3. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 1 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [C1,D1,C2,D2,C3,D3,E3,E4] tied 10-10, no winner; Cobalt [A3,A4,A5,B5] 7-6 won by Player 0 for 6; Verdant [B3,B4] 5-0 won by Player 0 for 2; Verdant [D4,C5,D5] 0-7 won by Player 1 for 3.
Score now: you 3, opponent 8.
Chosen: Cast at A2 (face-up, public now) (root value 0.916). Top alternatives: Cast at A2 (face-up, public now) (v=1.0, n=957); Cast at B1 (face-up, public now) (v=-1.0, n=6); Cast at E1 (face-up, public now) (v=-1.0, n=6); Cast at B2 (face-up, public now) (v=-1.0, n=6)

### game 9003, ply 39, player 1: swing +1.32 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a cell for Cobalt 2.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1V2   0V4   1C4     .   1C1  
  4  0V2     .   1V4   0V1   0V3  
  3    .     .   1A3   1A4   1V1  
  2    .   0??~2 0A2   1A2     .  
  1  0C2   0C3   0A1   0A4   1A1  
Your hand: Cobalt 2, Cobalt 3, Verdant 3. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 1 hot on board.
Vessels now (ignoring opponent hot tiles): Cobalt [A1,B1] 5-0 won by Player 0 for 2; Amber [C1,D1,E1,C2,D2,C3,D3] 7-10 won by Player 1 for 9; Verdant [E3,C4,D4,E4] 4-5 won by Player 1 for 4; Verdant [A4,A5,B5] 6-2 won by Player 0 for 5.
Score now: you 13, opponent 7.
Chosen: Cast at A2 (face-up, public now) (root value 0.373). Top alternatives: Cast at A2 (face-up, public now) (v=0.522, n=205); Cast at D5 (face-up, public now) (v=0.459, n=148); Blow at D5 (face-down, hot for 2 opponent placements) (v=0.419, n=124); Blow at E2 (face-down, hot for 2 opponent placements) (v=0.359, n=103)

### game 9001, ply 34, player 0: swing -1.30 (self)
Situation:
You are Player 0 (home row 1). Placement 18 of 20: your turn, choose a tile.
Remaining placement order (by player): 0 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  0C3   1C4   1V2   1V4     .  
  4  1C2   0V4   0C2   1V1   1A1  
  3    .   0V1   1A3   1A2   1A4  
  2    .     .   0A4   0A2     .  
  1  0V3~1   .   0A1     .     .  
Your hand: Amber 3, Cobalt 1, Cobalt 4, Verdant 2. Your bag: 0 tiles.
Opponent: 3 tiles in hand, 0 in bag, 0 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [C1,C2,D2,C3,D3,E3,E4] 7-10 won by Player 1 for 9; Verdant [B3,B4] 5-0 won by Player 0 for 2; Cobalt [A4,A5,B5] 3-6 won by Player 1 for 3; Verdant [D4,C5,D5] 0-7 won by Player 1 for 3.
Score now: you 2, opponent 15.
Chosen: Pick Cobalt 4 from your hand (root value -0.98). Top alternatives: Pick Cobalt 4 from your hand (v=-0.948, n=307); Pick Amber 3 from your hand (v=-0.984, n=246); Pick Cobalt 1 from your hand (v=-1.0, n=223); Pick Verdant 2 from your hand (v=-1.0, n=223)

### game 9001, ply 38, player 1: swing +1.30 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a tile.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  0C3   1C4   1V2   1V4     .  
  4  1C2   0V4   0C2   1V1   1A1  
  3  0C4   0V1   1A3   1A2   1A4  
  2    .     .   0A4   0A2     .  
  1  0??~1   .   0A1   0A3     .  
Your hand: Cobalt 1, Cobalt 3, Verdant 3. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 1 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [C1,D1,C2,D2,C3,D3,E3,E4] tied 10-10, no winner; Cobalt [A3,A4,A5,B5] 7-6 won by Player 0 for 6; Verdant [B3,B4] 5-0 won by Player 0 for 2; Verdant [D4,C5,D5] 0-7 won by Player 1 for 3.
Score now: you 3, opponent 8.
Chosen: Pick Cobalt 3 from your hand (root value 0.888). Top alternatives: Pick Cobalt 3 from your hand (v=0.915, n=985); Pick Cobalt 1 from your hand (v=-1.0, n=7); Pick Verdant 3 from your hand (v=-1.0, n=7)

### game 9001, ply 37, player 0: swing +1.28 (vs_opponent_view)
Situation:
You are Player 0 (home row 1). Placement 19 of 20: your turn, choose a cell for Amber 3.
Remaining placement order (by player): 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  0C3   1C4   1V2   1V4     .  
  4  1C2   0V4   0C2   1V1   1A1  
  3  0C4   0V1   1A3   1A2   1A4  
  2    .     .   0A4   0A2     .  
  1  0V3~1   .   0A1     .     .  
Your hand: Amber 3, Cobalt 1, Verdant 2. Your bag: 0 tiles.
Opponent: 3 tiles in hand, 0 in bag, 0 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [C1,C2,D2,C3,D3,E3,E4] 7-10 won by Player 1 for 9; Cobalt [A3,A4,A5,B5] 7-6 won by Player 0 for 6; Verdant [B3,B4] 5-0 won by Player 0 for 2; Verdant [D4,C5,D5] 0-7 won by Player 1 for 3.
Score now: you 8, opponent 12.
Chosen: Cast at D1 (face-up, public now) (root value 0.415). Top alternatives: Cast at D1 (face-up, public now) (v=0.51, n=147); Blow at B2 (face-down, hot for 2 opponent placements) (v=0.496, n=135); Blow at E2 (face-down, hot for 2 opponent placements) (v=0.492, n=130); Cast at B1 (face-up, public now) (v=0.484, n=128)

### game 9003, ply 38, player 1: swing +1.27 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a tile.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1V2   0V4   1C4     .   1C1  
  4  0V2     .   1V4   0V1   0V3  
  3    .     .   1A3   1A4   1V1  
  2    .   0??~2 0A2   1A2     .  
  1  0C2   0C3   0A1   0A4   1A1  
Your hand: Cobalt 2, Cobalt 3, Verdant 3. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 1 hot on board.
Vessels now (ignoring opponent hot tiles): Cobalt [A1,B1] 5-0 won by Player 0 for 2; Amber [C1,D1,E1,C2,D2,C3,D3] 7-10 won by Player 1 for 9; Verdant [E3,C4,D4,E4] 4-5 won by Player 1 for 4; Verdant [A4,A5,B5] 6-2 won by Player 0 for 5.
Score now: you 13, opponent 7.
Chosen: Pick Cobalt 2 from your hand (root value 0.323). Top alternatives: Pick Cobalt 2 from your hand (v=0.358, n=455); Pick Verdant 3 from your hand (v=0.308, n=315); Pick Cobalt 3 from your hand (v=0.275, n=229)

### game 9011, ply 33, player 1: swing +1.27 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 17 of 20: your turn, choose a cell for Verdant 2.
Remaining placement order (by player): 1 0 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1V1   0C3   1C1   1C3   0C2  
  4  0C1     .   1C4   0A4     .  
  3    .     .     .   0A2     .  
  2    .   0A3   1A4   1A3   1A2  
  1    .     .   0V1   0V4   1A1  
Your hand: Cobalt 2, Verdant 2, Verdant 3, Verdant 4. Your bag: 0 tiles.
Opponent: 4 tiles in hand, 0 in bag, 0 hot on board.
Vessels now (ignoring opponent hot tiles): Verdant [C1,D1] 5-0 won by Player 0 for 2; Amber [E1,B2,C2,D2,E2,D3,D4] 9-10 won by Player 1 for 9; Cobalt [C4,B5,C5,D5,E5] 5-8 won by Player 1 for 5.
Score now: you 14, opponent 2.
Chosen: Cast at B4 (face-up, public now) (root value 0.71). Top alternatives: Cast at B4 (face-up, public now) (v=0.891, n=442); Blow at B4 (face-down, hot for 2 opponent placements) (v=0.859, n=355); Cast at A3 (face-up, public now) (v=0.388, n=49); Blow at E3 (face-down, hot for 2 opponent placements) (v=0.333, n=45)

### game 9001, ply 36, player 0: swing +1.25 (vs_opponent_view)
Situation:
You are Player 0 (home row 1). Placement 19 of 20: your turn, choose a tile.
Remaining placement order (by player): 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  0C3   1C4   1V2   1V4     .  
  4  1C2   0V4   0C2   1V1   1A1  
  3  0C4   0V1   1A3   1A2   1A4  
  2    .     .   0A4   0A2     .  
  1  0V3~1   .   0A1     .     .  
Your hand: Amber 3, Cobalt 1, Verdant 2. Your bag: 0 tiles.
Opponent: 3 tiles in hand, 0 in bag, 0 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [C1,C2,D2,C3,D3,E3,E4] 7-10 won by Player 1 for 9; Cobalt [A3,A4,A5,B5] 7-6 won by Player 0 for 6; Verdant [B3,B4] 5-0 won by Player 0 for 2; Verdant [D4,C5,D5] 0-7 won by Player 1 for 3.
Score now: you 8, opponent 12.
Chosen: Pick Amber 3 from your hand (root value 0.385). Top alternatives: Pick Amber 3 from your hand (v=0.431, n=967); Pick Cobalt 1 from your hand (v=-1.0, n=16); Pick Verdant 2 from your hand (v=-1.0, n=16)

### game 9004, ply 39, player 1: swing +1.23 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a cell for Verdant 4.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1V3   1V2   1A4   1A2   1A1  
  4    .   0A2   1C4   0C2   0C3  
  3  1C3     .   0??~2   .   0??~2
  2  0A4     .   0V4   1A3     .  
  1  0A3   0A1   1C1   0V2     .  
Your hand: Cobalt 2, Verdant 1, Verdant 4. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 2 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [A1,B1,A2] 8-0 won by Player 0 for 3; Cobalt [C4,D4,E4] 5-4 won by Player 0 for 3; Verdant [A5,B5] 0-5 won by Player 1 for 2; Amber [C5,D5,E5] 0-7 won by Player 1 for 3.
Score now: you 5, opponent 6.
Chosen: Cast at E1 (face-up, public now) (root value 0.532). Top alternatives: Cast at E1 (face-up, public now) (v=0.684, n=868); Blow at E2 (face-down, hot for 2 opponent placements) (v=-0.143, n=28); Cast at E2 (face-up, public now) (v=-0.2, n=25); Cast at D3 (face-up, public now) (v=-0.273, n=22)

### game 9004, ply 38, player 1: swing +1.20 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a tile.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1V3   1V2   1A4   1A2   1A1  
  4    .   0A2   1C4   0C2   0C3  
  3  1C3     .   0??~2   .   0??~2
  2  0A4     .   0V4   1A3     .  
  1  0A3   0A1   1C1   0V2     .  
Your hand: Cobalt 2, Verdant 1, Verdant 4. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 2 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [A1,B1,A2] 8-0 won by Player 0 for 3; Cobalt [C4,D4,E4] 5-4 won by Player 0 for 3; Verdant [A5,B5] 0-5 won by Player 1 for 2; Amber [C5,D5,E5] 0-7 won by Player 1 for 3.
Score now: you 5, opponent 6.
Chosen: Pick Verdant 4 from your hand (root value 0.503). Top alternatives: Pick Verdant 4 from your hand (v=0.537, n=976); Pick Cobalt 2 from your hand (v=-0.917, n=12); Pick Verdant 1 from your hand (v=-1.0, n=11)

### game 9001, ply 33, player 1: swing +1.20 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 17 of 20: your turn, choose a cell for Cobalt 2.
Remaining placement order (by player): 1 0 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  0C3   1C4   1V2   1V4     .  
  4    .   0V4   0C2   1V1   1A1  
  3    .   0V1   1A3   1A2   1A4  
  2    .     .   0A4   0A2     .  
  1  0??~2   .   0A1     .     .  
Your hand: Cobalt 1, Cobalt 2, Cobalt 3, Verdant 3. Your bag: 0 tiles.
Opponent: 4 tiles in hand, 0 in bag, 1 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [C1,C2,D2,C3,D3,E3,E4] 7-10 won by Player 1 for 9; Verdant [B3,B4] 5-0 won by Player 0 for 2; Verdant [D4,C5,D5] 0-7 won by Player 1 for 3; Cobalt [A5,B5] 3-4 won by Player 1 for 2.
Score now: you 14, opponent 2.
Chosen: Cast at A4 (face-up, public now) (root value 0.87). Top alternatives: Cast at A4 (face-up, public now) (v=0.942, n=137); Blow at E5 (face-down, hot for 2 opponent placements) (v=0.927, n=124); Cast at A2 (face-up, public now) (v=0.915, n=118); Cast at B1 (face-up, public now) (v=0.904, n=115)

### game 9005, ply 39, player 1: swing +1.19 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a cell for Verdant 4.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1A3   0V3   0??~1 1V1     .  
  4  1A4   0V1   1C4   1C3     .  
  3    .   0C2   0C4   1C2     .  
  2    .   0C1   1V2   1C1     .  
  1  0??~2 0A3   1V3   0C3   0??~2
Your hand: Amber 1, Amber 2, Verdant 4. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 3 hot on board.
Vessels now (ignoring opponent hot tiles): Verdant [C1,C2] 0-5 won by Player 1 for 4; Cobalt [D1,B2,D2,B3,C3,D3,C4,D4] tied 10-10, no winner; Amber [A4,A5] 0-7 won by Player 1 for 2; Verdant [B4,B5] 4-0 won by Player 0 for 4.
Score now: you 6, opponent 4.
Chosen: Blow at E2 (face-down, hot for 2 opponent placements) (root value 0.187). Top alternatives: Blow at E2 (face-down, hot for 2 opponent placements) (v=0.351, n=188); Cast at E2 (face-up, public now) (v=0.241, n=116); Cast at E5 (face-up, public now) (v=0.2, n=100); Blow at E5 (face-down, hot for 2 opponent placements) (v=0.204, n=98)

### game 9007, ply 38, player 1: swing +1.17 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a tile.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1C3   1C1   1C4   1V4   1A2  
  4  0V4   0V3   0??~1 0V1   0C3  
  3    .     .     .   1A3   1A1  
  2  1V2   1V1     .   0A4     .  
  1  0A2   0A3   0C1   0C2     .  
Your hand: Amber 4, Cobalt 2, Verdant 3. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 1 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [A1,B1] 5-0 won by Player 0 for 2; Cobalt [C1,D1] 3-0 won by Player 0 for 2; Verdant [A2,B2] 0-3 won by Player 1 for 2; Amber [D2,D3,E3] tied 4-4, no winner; Verdant [A4,B4] 7-0 won by Player 0 for 2; Verdant [D4,D5] 1-4 won by Player 1 for 2; Cobalt [A5,B5,C5] 0-8 won by Player 1 for 3.
Score now: you 7, opponent 6.
Chosen: Pick Cobalt 2 from your hand (root value 0.293). Top alternatives: Pick Cobalt 2 from your hand (v=0.332, n=419); Pick Amber 4 from your hand (v=0.299, n=374); Pick Verdant 3 from your hand (v=0.204, n=206)

### game 9007, ply 39, player 1: swing +1.17 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a cell for Cobalt 2.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1C3   1C1   1C4   1V4   1A2  
  4  0V4   0V3   0??~1 0V1   0C3  
  3    .     .     .   1A3   1A1  
  2  1V2   1V1     .   0A4     .  
  1  0A2   0A3   0C1   0C2     .  
Your hand: Amber 4, Cobalt 2, Verdant 3. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 1 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [A1,B1] 5-0 won by Player 0 for 2; Cobalt [C1,D1] 3-0 won by Player 0 for 2; Verdant [A2,B2] 0-3 won by Player 1 for 2; Amber [D2,D3,E3] tied 4-4, no winner; Verdant [A4,B4] 7-0 won by Player 0 for 2; Verdant [D4,D5] 1-4 won by Player 1 for 2; Cobalt [A5,B5,C5] 0-8 won by Player 1 for 3.
Score now: you 7, opponent 6.
Chosen: Blow at A3 (face-down, hot for 2 opponent placements) (root value 0.291). Top alternatives: Blow at A3 (face-down, hot for 2 opponent placements) (v=0.444, n=187); Blow at C3 (face-down, hot for 2 opponent placements) (v=0.365, n=126); Cast at C3 (face-up, public now) (v=0.339, n=115); Blow at B3 (face-down, hot for 2 opponent placements) (v=0.327, n=104)

### game 9006, ply 34, player 0: swing +1.16 (vs_opponent_view)
Situation:
You are Player 0 (home row 1). Placement 18 of 20: your turn, choose a tile.
Remaining placement order (by player): 0 0 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1??~2 1C1   1C2   0C4   1V4  
  4    .     .   1??~1 0C1~1 1V3  
  3    .   1??~1 0A3   0C2     .  
  2    .   1A3   1A4   0C3     .  
  1    .   0A4   0V4   0V2     .  
Your hand: Amber 1, Amber 2, Verdant 1, Verdant 3. Your bag: 0 tiles.
Opponent: 3 tiles in hand, 0 in bag, 3 hot on board.
Vessels now (ignoring opponent hot tiles): Amber [B1,B2,C2,C3] tied 7-7, no winner; Verdant [C1,D1] 6-0 won by Player 0 for 2; Cobalt [D2,D3,D4,B5,C5,D5] 10-3 won by Player 0 for 8; Verdant [E4,E5] 0-7 won by Player 1 for 2.
Score now: you 10, opponent 2.
Chosen: Pick Amber 1 from your hand (root value 0.461). Top alternatives: Pick Amber 1 from your hand (v=0.512, n=379); Pick Amber 2 from your hand (v=0.476, n=271); Pick Verdant 3 from your hand (v=0.453, n=258); Pick Verdant 1 from your hand (v=0.231, n=91)

### game 9005, ply 38, player 1: swing +1.13 (vs_opponent_view)
Situation:
You are Player 1 (home row 5). Placement 20 of 20: your turn, choose a tile.
Remaining placement order (by player): 1
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  1A3   0V3   0??~1 1V1     .  
  4  1A4   0V1   1C4   1C3     .  
  3    .   0C2   0C4   1C2     .  
  2    .   0C1   1V2   1C1     .  
  1  0??~2 0A3   1V3   0C3   0??~2
Your hand: Amber 1, Amber 2, Verdant 4. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 3 hot on board.
Vessels now (ignoring opponent hot tiles): Verdant [C1,C2] 0-5 won by Player 1 for 4; Cobalt [D1,B2,D2,B3,C3,D3,C4,D4] tied 10-10, no winner; Amber [A4,A5] 0-7 won by Player 1 for 2; Verdant [B4,B5] 4-0 won by Player 0 for 4.
Score now: you 6, opponent 4.
Chosen: Pick Verdant 4 from your hand (root value 0.134). Top alternatives: Pick Verdant 4 from your hand (v=0.166, n=429); Pick Amber 1 from your hand (v=0.138, n=354); Pick Amber 2 from your hand (v=0.065, n=216)

## Example complete games (move list with values)
### game 9000 result [1.0, -1.0]
 0 P0: Pick Cobalt 1 from your hand  (v=0.117)
 1 P0: Cast at B1 (face-up, public now)  (v=0.09)
 2 P1: Pick Verdant 2 from your hand  (v=-0.048)
 3 P1: Cast at E5 (face-up, public now)  (v=-0.076)
 4 P1: Pick Amber 2 from your hand  (v=-0.049)
 5 P1: Cast at E4 (face-up, public now)  (v=-0.161)
 6 P0: Pick Cobalt 4 from your hand  (v=0.143)
 7 P0: Blow at D1 (face-down, hot for 2 opponent placements)  (v=0.167)
 8 P1: Pick Cobalt 1 from your hand  (v=-0.208)
 9 P1: Cast at E1 (face-up, public now)  (v=-0.174)
10 P0: Pick Amber 3 from your hand  (v=0.164)
11 P0: Cast at D5 (face-up, public now)  (v=0.193)
12 P0: Pick Verdant 4 from your hand  (v=0.292)
13 P0: Blow at D4 (face-down, hot for 2 opponent placements)  (v=0.316)
14 P1: Pick Amber 3 from your hand  (v=-0.201)
15 P1: Cast at D3 (face-up, public now)  (v=-0.183)
16 P1: Pick Cobalt 2 from your hand  (v=-0.359)
17 P1: Blow at D2 (face-down, hot for 2 opponent placements)  (v=-0.32)
18 P0: Pick Verdant 3 from your hand  (v=0.328)
19 P0: Blow at C4 (face-down, hot for 2 opponent placements)  (v=0.241)
20 P0: Pick Cobalt 2 from your hand  (v=0.538)
21 P0: Blow at C1 (face-down, hot for 2 opponent placements)  (v=0.648)
22 P1: Pick Verdant 4 from your hand  (v=0.009)
23 P1: Cast at C5 (face-up, public now)  (v=0.045)
24 P0: Pick Cobalt 3 from your hand  (v=0.783)
25 P0: Blow at B2 (face-down, hot for 2 opponent placements)  (v=0.893)
26 P1: Pick Amber 1 from your hand  (v=0.21)
27 P1: Blow at C3 (face-down, hot for 2 opponent placements)  (v=0.239)
28 P1: Pick Cobalt 3 from your hand  (v=-0.314)
29 P1: Blow at E2 (face-down, hot for 2 opponent placements)  (v=-0.224)
30 P0: Pick Verdant 1 from your hand  (v=0.893)
31 P0: Cast at B4 (face-up, public now)  (v=0.932)
32 P1: Pick Cobalt 4 from your hand  (v=-0.949)
33 P1: Blow at C2 (face-down, hot for 2 opponent placements)  (v=-0.886)
34 P0: Pick Amber 4 from your hand  (v=0.981)
35 P0: Blow at A4 (face-down, hot for 2 opponent placements)  (v=0.984)
36 P0: Pick Verdant 2 from your hand  (v=0.948)
37 P0: Cast at A3 (face-up, public now)  (v=0.976)
38 P1: Pick Amber 4 from your hand  (v=-1.0)
39 P1: Cast at A1 (face-up, public now)  (v=-1.0)
Final position:
history=[4, 7, 0, 2, 5, 9, 1, 4, 4, 15, 6, 9, 61, 11, 1, 51, 0, 7, 18, 11, 4, 21, 2, 2, 59, 10, 11, 48, 3, 2, 39, 7, 5, 28, 6, 10, 46, 5, 5, 16, 8, 11, 57, 3, 6, 24, 9, 0, 36, 8, 6, 30, 10, 8, 45, 1, 7, 26, 3, 42, 9, 33, 3, 13]
P0 view:
Game over.
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5    .     .   1V4   0A3   1V2  
  4  0A4   0V1   0V3   0V4   1A2  
  3  0V2     .   1A1   1A3     .  
  2    .   0C3   1C4   1C2   1C3  
  1  1A4   0C1   0C2   0C4   1C1  
Your hand: Amber 1, Amber 2. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 0 hot on board.
Vessels now: Cobalt [B1,C1,D1,E1,B2,C2,D2,E2] tied 10-10, no winner; Amber [C3,D3] 0-4 won by Player 1 for 2; Verdant [B4,C4,D4,C5] 8-4 won by Player 0 for 6.
Score now: you 6, opponent 2.
P1 view:
Game over.
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5    .     .   1V4   0A3   1V2  
  4  0A4   0V1   0V3   0V4   1A2  
  3  0V2     .   1A1   1A3     .  
  2    .   0C3   1C4   1C2   1C3  
  1  1A4   0C1   0C2   0C4   1C1  
Your hand: Verdant 1, Verdant 3. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 0 hot on board.
Vessels now: Cobalt [B1,C1,D1,E1,B2,C2,D2,E2] tied 10-10, no winner; Amber [C3,D3] 0-4 won by Player 1 for 2; Verdant [B4,C4,D4,C5] 8-4 won by Player 0 for 6.
Score now: you 2, opponent 6.

### game 9001 result [-1.0, 1.0]
 0 P0: Pick Amber 1 from your hand  (v=0.088)
 1 P0: Blow at C1 (face-down, hot for 2 opponent placements)  (v=0.189)
 2 P1: Pick Cobalt 4 from your hand  (v=-0.09)
 3 P1: Blow at B5 (face-down, hot for 2 opponent placements)  (v=-0.077)
 4 P1: Pick Verdant 4 from your hand  (v=-0.013)
 5 P1: Cast at D5 (face-up, public now)  (v=-0.029)
 6 P0: Pick Cobalt 3 from your hand  (v=-0.003)
 7 P0: Cast at A5 (face-up, public now)  (v=-0.031)
 8 P1: Pick Verdant 1 from your hand  (v=-0.022)
 9 P1: Cast at D4 (face-up, public now)  (v=0.071)
10 P0: Pick Verdant 4 from your hand  (v=-0.114)
11 P0: Cast at B4 (face-up, public now)  (v=-0.052)
12 P0: Pick Cobalt 2 from your hand  (v=-0.247)
13 P0: Blow at C4 (face-down, hot for 2 opponent placements)  (v=-0.204)
14 P1: Pick Amber 2 from your hand  (v=0.042)
15 P1: Cast at D3 (face-up, public now)  (v=0.081)
16 P1: Pick Verdant 2 from your hand  (v=0.047)
17 P1: Cast at C5 (face-up, public now)  (v=0.108)
18 P0: Pick Amber 4 from your hand  (v=-0.488)
19 P0: Blow at C2 (face-down, hot for 2 opponent placements)  (v=-0.45)
20 P0: Pick Verdant 1 from your hand  (v=-0.398)
21 P0: Cast at B3 (face-up, public now)  (v=-0.426)
22 P1: Pick Amber 4 from your hand  (v=0.238)
23 P1: Blow at E3 (face-down, hot for 2 opponent placements)  (v=0.318)
24 P0: Pick Amber 2 from your hand  (v=-0.158)
25 P0: Cast at D2 (face-up, public now)  (v=0.018)
26 P1: Pick Amber 3 from your hand  (v=0.401)
27 P1: Cast at C3 (face-up, public now)  (v=0.439)
28 P1: Pick Amber 1 from your hand  (v=0.333)
29 P1: Cast at E4 (face-up, public now)  (v=0.443)
30 P0: Pick Verdant 3 from your hand  (v=0.322)
31 P0: Blow at A1 (face-down, hot for 2 opponent placements)  (v=0.325)
32 P1: Pick Cobalt 2 from your hand  (v=0.803)
33 P1: Cast at A4 (face-up, public now)  (v=0.87)
34 P0: Pick Cobalt 4 from your hand  (v=-0.98)
35 P0: Cast at A3 (face-up, public now)  (v=-0.229)
36 P0: Pick Amber 3 from your hand  (v=0.385)
37 P0: Cast at D1 (face-up, public now)  (v=0.415)
38 P1: Pick Cobalt 3 from your hand  (v=0.888)
39 P1: Cast at A2 (face-up, public now)  (v=0.916)
Final position:
history=[0, 3, 7, 8, 7, 5, 9, 11, 0, 16, 6, 7, 54, 4, 11, 59, 8, 6, 53, 11, 8, 49, 1, 11, 45, 5, 5, 46, 1, 1, 39, 3, 9, 57, 10, 3, 26, 9, 8, 35, 10, 3, 40, 2, 1, 29, 4, 2, 37, 0, 0, 51, 6, 10, 12, 2, 5, 43, 7, 33, 2, 19, 6, 23]
P0 view:
Game over.
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  0C3   1C4   1V2   1V4     .  
  4  1C2   0V4   0C2   1V1   1A1  
  3  0C4   0V1   1A3   1A2   1A4  
  2  1C3     .   0A4   0A2     .  
  1  0V3     .   0A1   0A3     .  
Your hand: Cobalt 1, Verdant 2. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 0 hot on board.
Vessels now: Amber [C1,D1,C2,D2,C3,D3,E3,E4] tied 10-10, no winner; Cobalt [A2,A3,A4,A5,B5] 7-9 won by Player 1 for 5; Verdant [B3,B4] 5-0 won by Player 0 for 2; Verdant [D4,C5,D5] 0-7 won by Player 1 for 3.
Score now: you 2, opponent 8.
P1 view:
Game over.
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5  0C3   1C4   1V2   1V4     .  
  4  1C2   0V4   0C2   1V1   1A1  
  3  0C4   0V1   1A3   1A2   1A4  
  2  1C3     .   0A4   0A2     .  
  1  0V3     .   0A1   0A3     .  
Your hand: Cobalt 1, Verdant 3. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 0 hot on board.
Vessels now: Amber [C1,D1,C2,D2,C3,D3,E3,E4] tied 10-10, no winner; Cobalt [A2,A3,A4,A5,B5] 7-9 won by Player 1 for 5; Verdant [B3,B4] 5-0 won by Player 0 for 2; Verdant [D4,C5,D5] 0-7 won by Player 1 for 3.
Score now: you 8, opponent 2.

### game 9002 result [1.0, -1.0]
 0 P0: Pick Cobalt 1 from your hand  (v=0.189)
 1 P0: Cast at D1 (face-up, public now)  (v=0.107)
 2 P1: Pick Cobalt 3 from your hand  (v=-0.059)
 3 P1: Cast at D5 (face-up, public now)  (v=-0.056)
 4 P1: Pick Verdant 3 from your hand  (v=0.024)
 5 P1: Cast at C5 (face-up, public now)  (v=0.005)
 6 P0: Pick Amber 1 from your hand  (v=0.092)
 7 P0: Cast at C4 (face-up, public now)  (v=0.049)
 8 P1: Pick Amber 3 from your hand  (v=-0.193)
 9 P1: Blow at D4 (face-down, hot for 2 opponent placements)  (v=-0.139)
10 P0: Pick Amber 4 from your hand  (v=0.132)
11 P0: Cast at B5 (face-up, public now)  (v=0.119)
12 P0: Pick Verdant 2 from your hand  (v=0.289)
13 P0: Cast at A1 (face-up, public now)  (v=0.336)
14 P1: Pick Amber 2 from your hand  (v=-0.46)
15 P1: Cast at E4 (face-up, public now)  (v=-0.507)
16 P1: Pick Verdant 4 from your hand  (v=-0.418)
17 P1: Cast at E1 (face-up, public now)  (v=-0.407)
18 P0: Pick Cobalt 3 from your hand  (v=0.07)
19 P0: Cast at E2 (face-up, public now)  (v=-0.045)
20 P0: Pick Amber 2 from your hand  (v=0.338)
21 P0: Blow at B4 (face-down, hot for 2 opponent placements)  (v=0.422)
22 P1: Pick Amber 1 from your hand  (v=-0.203)
23 P1: Cast at C3 (face-up, public now)  (v=-0.133)
24 P0: Pick Verdant 3 from your hand  (v=0.504)
25 P0: Cast at A2 (face-up, public now)  (v=0.497)
26 P1: Pick Cobalt 4 from your hand  (v=-0.308)
27 P1: Cast at B2 (face-up, public now)  (v=-0.367)
28 P1: Pick Amber 4 from your hand  (v=-0.478)
29 P1: Blow at D3 (face-down, hot for 2 opponent placements)  (v=-0.333)
30 P0: Pick Amber 3 from your hand  (v=0.451)
31 P0: Blow at E3 (face-down, hot for 2 opponent placements)  (v=0.602)
32 P1: Pick Cobalt 1 from your hand  (v=-0.004)
33 P1: Blow at E5 (face-down, hot for 2 opponent placements)  (v=0.15)
34 P0: Pick Cobalt 4 from your hand  (v=0.601)
35 P0: Blow at D2 (face-down, hot for 2 opponent placements)  (v=0.636)
36 P0: Pick Cobalt 2 from your hand  (v=0.719)
37 P0: Cast at C1 (face-up, public now)  (v=0.828)
38 P1: Pick Cobalt 2 from your hand  (v=0.688)
39 P1: Blow at C2 (face-down, hot for 2 opponent placements)  (v=0.716)
Final position:
history=[3, 4, 1, 6, 6, 10, 2, 11, 4, 19, 0, 6, 59, 0, 10, 57, 1, 0, 47, 8, 2, 48, 4, 3, 55, 9, 9, 13, 7, 1, 51, 7, 11, 21, 8, 6, 31, 10, 1, 44, 2, 0, 37, 9, 10, 23, 11, 7, 25, 3, 3, 38, 5, 2, 40, 5, 4, 60, 7, 28, 5, 17, 5, 26]
P0 view:
Game over.
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5    .   0A4   1V3   1C3   1C1  
  4    .   0A2   0A1   1A3   1A2  
  3    .     .   1A1   1A4   0A3  
  2  0V3   1C4   1C2   0C4   0C3  
  1  0V2     .   0C2   0C1   1V4  
Your hand: Verdant 1, Verdant 4. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 0 hot on board.
Vessels now: Verdant [A1,A2] 5-0 won by Player 0 for 2; Cobalt [C1,D1,B2,C2,D2,E2] 10-6 won by Player 0 for 6; Amber [C3,D3,E3,B4,C4,D4,E4,B5] tied 10-10, no winner; Cobalt [D5,E5] 0-4 won by Player 1 for 2.
Score now: you 8, opponent 2.
P1 view:
Game over.
Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.
      A     B     C     D     E
  5    .   0A4   1V3   1C3   1C1  
  4    .   0A2   0A1   1A3   1A2  
  3    .     .   1A1   1A4   0A3  
  2  0V3   1C4   1C2   0C4   0C3  
  1  0V2     .   0C2   0C1   1V4  
Your hand: Verdant 1, Verdant 2. Your bag: 0 tiles.
Opponent: 2 tiles in hand, 0 in bag, 0 hot on board.
Vessels now: Verdant [A1,A2] 5-0 won by Player 0 for 2; Cobalt [C1,D1,B2,C2,D2,E2] 10-6 won by Player 0 for 6; Amber [C3,D3,E3,B4,C4,D4,E4,B5] tied 10-10, no winner; Cobalt [D5,E5] 0-4 won by Player 1 for 2.
Score now: you 2, opponent 8.
