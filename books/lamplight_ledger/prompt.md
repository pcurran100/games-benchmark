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
# Lamplight Ledger

(In this implementation the players are numbered Player 0, who moves first, and Player 1.)

## Components
- 15 cargo tiles: 3 colours (Amber, Blue, Crimson) × values {-2, 1, 2, 3, 4}.
- 3 charter cards, one per colour.
- A ring of 7 slots around a lighthouse, and one beam pointer.
- Two ledgers, each with 4 numbered positions (0-3).

## Rules
**Setup.** Shuffle the tiles. Deal each player 4 tiles face-down into ledger positions 0-3. Each player looks only at their own ledger. Place the other 7 tiles face-down in ring slots 0-6. Shuffle the charters, deal one secretly to each player, and set the third aside unseen. The beam starts pointing between slot 6 and slot 0, so a step of 1 lights slot 0. Player 0 moves first.

**Turn structure.** Players alternate turns until each has taken exactly 10 turns (20 turns in total). A turn has two decisions:
1. **Sweep:** move the beam 1, 2 or 3 slots clockwise. The tile in the lit slot is *illuminated*. If it is face-down, only the active player looks at it.
2. **Log:** choose one of these:
   - **Hold course:** do nothing. The tile stays as it is, so a face-down tile stays face-down.
   - **Swap i** (i = 0-3): take the lit tile into ledger position i, where it is hidden from the opponent. The tile that was in position i goes into the lit slot **face-up**.

**Actions.** The Sweep has 3 legal actions. The Log has 5 legal actions: Hold, or Swap 0-3. The ring always holds 7 tiles and each ledger always holds 4.

**Information.** Both players see:
- every face-up ring tile
- the beam position
- the full action history: every step, every Hold, and every Swap with its ledger position.

Each player also privately knows:
- their own charter and ledger
- every face-down tile they have illuminated. A face-down tile never moves until someone swaps it out, so this knowledge stays valid.

Players therefore also know the exact contents of any opponent ledger position that received a tile they had seen, either a face-up tile or one they had privately illuminated.

**Scoring and end.** After turn 20, reveal everything. For each colour, add up each player's ledger values in that colour. The player with the strictly higher sum **wins the colour**. A tie, including 0-0, means nobody wins it. Winning a colour scores 1 point, or **2 points if it matches your own charter**. The player with more points wins. If points are tied, the higher total ledger value wins. If that is also tied, the game is a draw.


# SELF-PLAY DIGEST
# Annotated self-play digest: lamplight_ledger
12 games of the strongest agent against itself. Seat-0 wins 5, draws 2, seat-1 wins 5. Mean decisions per game: 40.0.

## Most frequent moves by phase (move description: count)
- opening: Hold course: 30, Swap lit tile into ledger position 0: 20, Swap lit tile into ledger position 1: 12, Swap lit tile into ledger position 2: 11, Swap lit tile into ledger position 3: 11, Sweep 3 (light slot 2): 10, Sweep 2 (light slot 4): 8, Sweep 2 (light slot 1): 6, Sweep 2 (light slot 3): 6, Sweep 1 (light slot 0): 5, Sweep 1 (light slot 1): 5, Sweep 1 (light slot 6): 5
- middlegame: Hold course: 51, Swap lit tile into ledger position 3: 8, Sweep 3 (light slot 0): 7, Sweep 3 (light slot 6): 7, Swap lit tile into ledger position 2: 7, Sweep 1 (light slot 3): 6, Swap lit tile into ledger position 1: 6, Sweep 1 (light slot 1): 6, Sweep 1 (light slot 5): 5, Sweep 2 (light slot 0): 5, Sweep 2 (light slot 2): 5, Sweep 1 (light slot 2): 5
- endgame: Hold course: 62, Swap lit tile into ledger position 2: 8, Swap lit tile into ledger position 1: 8, Sweep 1 (light slot 6): 6, Sweep 2 (light slot 1): 5, Sweep 2 (light slot 6): 5, Sweep 1 (light slot 3): 4, Sweep 2 (light slot 5): 4, Swap lit tile into ledger position 0: 4, Sweep 3 (light slot 0): 4, Sweep 3 (light slot 5): 4, Sweep 1 (light slot 0): 4

## Critical moments (largest value swings), with the mover's view
### game 9010, ply 32, player 0: swing +1.12 (vs_opponent_view)
Situation:
Turn 17 of 20; sweep step; beam at slot 5.
Ring: 0: face-down; 1: face-up Crimson +1; 2: face-down; 3: face-down; 4: face-up Crimson +3; 5: face-up Crimson +2; 6: face-up Blue +2
Your ledger: 0: Blue +3, 1: Amber +4, 2: Blue +1, 3: Blue +4
Opponent ledger: 4 face-down tiles.
Your charter: Blue
Your colour sums: Amber 4, Blue 8, Crimson 0
Chosen: Sweep 2 (light slot 0) (root value 0.522). Top alternatives: Sweep 2 (light slot 0) (v=0.552, n=920); Sweep 3 (light slot 1) (v=0.307, n=62); Sweep 1 (light slot 6) (v=-0.319, n=17)

### game 9010, ply 33, player 0: swing -1.08 (self)
Situation:
Turn 17 of 20; log step; beam at slot 0.
Ring: 0: face-down; 1: face-up Crimson +1; 2: face-down; 3: face-down; 4: face-up Crimson +3; 5: face-up Crimson +2; 6: face-up Blue +2
Your ledger: 0: Blue +3, 1: Amber +4, 2: Blue +1, 3: Blue +4
Opponent ledger: 4 face-down tiles.
Your charter: Blue
Your colour sums: Amber 4, Blue 8, Crimson 0
Chosen: Hold course (root value -0.558). Top alternatives: Hold course (v=-0.526, n=797); Swap lit tile into ledger position 2 (v=-0.637, n=82); Swap lit tile into ledger position 0 (v=-0.64, n=67); Swap lit tile into ledger position 1 (v=-0.795, n=27)

### game 9010, ply 30, player 1: swing +0.93 (vs_opponent_view)
Situation:
Turn 16 of 20; sweep step; beam at slot 3.
Ring: 0: face-down; 1: face-up Crimson +1; 2: face-down; 3: face-down; 4: face-up Crimson +3; 5: face-up Crimson +2; 6: face-up Blue +2
Your ledger: 0: Amber +3, 1: Amber +2, 2: Crimson +4, 3: Amber +1
Opponent ledger: 4 face-down tiles.
Your charter: Amber
Your colour sums: Amber 6, Blue 0, Crimson 4
Chosen: Sweep 2 (light slot 5) (root value 0.606). Top alternatives: Sweep 2 (light slot 5) (v=0.635, n=533); Sweep 1 (light slot 4) (v=0.603, n=429); Sweep 3 (light slot 6) (v=0.212, n=37)

### game 9009, ply 30, player 1: swing +0.92 (vs_opponent_view)
Situation:
Turn 16 of 20; sweep step; beam at slot 4.
Ring: 0: face-up Blue +1; 1: face-up Amber +2; 2: face-up Blue -2; 3: face-down; 4: face-up Crimson +1; 5: face-up Crimson -2; 6: face-down
Your ledger: 0: Blue +2, 1: Crimson +4, 2: Amber +1, 3: Crimson +3
Opponent ledger: 4 face-down tiles.
Your charter: Crimson
Your colour sums: Amber 1, Blue 2, Crimson 7
Chosen: Sweep 2 (light slot 6) (root value 0.075). Top alternatives: Sweep 2 (light slot 6) (v=0.106, n=933); Sweep 3 (light slot 0) (v=-0.268, n=41); Sweep 1 (light slot 5) (v=-0.521, n=25)

### game 9010, ply 31, player 1: swing +0.91 (vs_opponent_view)
Situation:
Turn 16 of 20; log step; beam at slot 5.
Ring: 0: face-down; 1: face-up Crimson +1; 2: face-down; 3: face-down; 4: face-up Crimson +3; 5: face-up Crimson +2; 6: face-up Blue +2
Your ledger: 0: Amber +3, 1: Amber +2, 2: Crimson +4, 3: Amber +1
Opponent ledger: 4 face-down tiles.
Your charter: Amber
Your colour sums: Amber 6, Blue 0, Crimson 4
Chosen: Hold course (root value 0.594). Top alternatives: Hold course (v=0.629, n=881); Swap lit tile into ledger position 3 (v=0.509, n=87); Swap lit tile into ledger position 1 (v=0.17, n=20); Swap lit tile into ledger position 2 (v=-0.549, n=6)

### game 9009, ply 31, player 1: swing -0.88 (self)
Situation:
Turn 16 of 20; log step; beam at slot 6.
Ring: 0: face-up Blue +1; 1: face-up Amber +2; 2: face-up Blue -2; 3: face-down; 4: face-up Crimson +1; 5: face-up Crimson -2; 6: face-down
Your ledger: 0: Blue +2, 1: Crimson +4, 2: Amber +1, 3: Crimson +3
Opponent ledger: 4 face-down tiles.
Your charter: Crimson
Your colour sums: Amber 1, Blue 2, Crimson 7
Chosen: Hold course (root value -0.808). Top alternatives: Hold course (v=-0.798, n=261); Swap lit tile into ledger position 2 (v=-0.805, n=242); Swap lit tile into ledger position 0 (v=-0.808, n=206); Swap lit tile into ledger position 3 (v=-0.808, n=191)

### game 9011, ply 39, player 1: swing +0.85 (vs_opponent_view)
Situation:
Turn 20 of 20; log step; beam at slot 4.
Ring: 0: face-down; 1: face-down; 2: face-up Amber +1; 3: face-up Amber -2; 4: face-up Crimson -2; 5: face-up Blue +3; 6: face-up Blue -2
Your ledger: 0: Blue +4, 1: Crimson +1, 2: Crimson +4, 3: Amber +4
Opponent ledger: 4 face-down tiles.
Your charter: Blue
Your colour sums: Amber 4, Blue 4, Crimson 5
Chosen: Hold course (root value 0.675). Top alternatives: Hold course (v=0.681, n=995); Swap lit tile into ledger position 0 (v=-1.0, n=1); Swap lit tile into ledger position 1 (v=-0.778, n=1); Swap lit tile into ledger position 2 (v=-0.819, n=1)

### game 9007, ply 39, player 1: swing +0.84 (vs_opponent_view)
Situation:
Turn 20 of 20; log step; beam at slot 0.
Ring: 0: face-up Amber +3; 1: face-up Amber +1; 2: face-up Crimson -2; 3: face-up Blue -2; 4: face-up Amber -2; 5: face-up Amber +2; 6: face-up Crimson +1
Your ledger: 0: Blue +4, 1: Crimson +4, 2: Amber +4, 3: Blue +1
Opponent ledger: 4 face-down tiles.
Your charter: Amber
Your colour sums: Amber 4, Blue 5, Crimson 4
Chosen: Swap lit tile into ledger position 1 (root value 0.668). Top alternatives: Swap lit tile into ledger position 1 (v=0.679, n=407); Hold course (v=0.665, n=298); Swap lit tile into ledger position 2 (v=0.666, n=292); Swap lit tile into ledger position 0 (v=-0.75, n=1)

### game 9011, ply 38, player 1: swing +0.83 (vs_opponent_view)
Situation:
Turn 20 of 20; sweep step; beam at slot 3.
Ring: 0: face-down; 1: face-down; 2: face-up Amber +1; 3: face-up Amber -2; 4: face-up Crimson -2; 5: face-up Blue +3; 6: face-up Blue -2
Your ledger: 0: Blue +4, 1: Crimson +1, 2: Crimson +4, 3: Amber +4
Opponent ledger: 4 face-down tiles.
Your charter: Blue
Your colour sums: Amber 4, Blue 4, Crimson 5
Chosen: Sweep 1 (light slot 4) (root value 0.656). Top alternatives: Sweep 1 (light slot 4) (v=0.665, n=406); Sweep 2 (light slot 5) (v=0.66, n=360); Sweep 3 (light slot 6) (v=0.636, n=233)

### game 9007, ply 35, player 1: swing +0.83 (vs_opponent_view)
Situation:
Turn 18 of 20; log step; beam at slot 3.
Ring: 0: face-up Amber +3; 1: face-up Amber +1; 2: face-up Crimson -2; 3: face-up Blue -2; 4: face-up Amber -2; 5: face-up Amber +2; 6: face-up Crimson +1
Your ledger: 0: Blue +4, 1: Crimson +4, 2: Amber +4, 3: Blue +1
Opponent ledger: 4 face-down tiles.
Your charter: Amber
Your colour sums: Amber 4, Blue 5, Crimson 4
Chosen: Hold course (root value 0.644). Top alternatives: Hold course (v=0.66, n=966); Swap lit tile into ledger position 1 (v=0.406, n=15); Swap lit tile into ledger position 3 (v=0.083, n=9); Swap lit tile into ledger position 2 (v=0.139, n=5)

### game 9007, ply 36, player 0: swing +0.82 (vs_opponent_view)
Situation:
Turn 19 of 20; sweep step; beam at slot 3.
Ring: 0: face-up Amber +3; 1: face-up Amber +1; 2: face-up Crimson -2; 3: face-up Blue -2; 4: face-up Amber -2; 5: face-up Amber +2; 6: face-up Crimson +1
Your ledger: 0: Crimson +2, 1: Crimson +3, 2: Blue +2, 3: Blue +3
Opponent ledger: 4 face-down tiles.
Your charter: Crimson
Your colour sums: Amber 0, Blue 5, Crimson 5
Chosen: Sweep 3 (light slot 6) (root value 0.179). Top alternatives: Sweep 3 (light slot 6) (v=0.21, n=917); Sweep 1 (light slot 4) (v=-0.115, n=47); Sweep 2 (light slot 5) (v=-0.229, n=35)

### game 9002, ply 37, player 0: swing +0.82 (vs_opponent_view)
Situation:
Turn 19 of 20; log step; beam at slot 5.
Ring: 0: face-up Blue -2; 1: face-up Blue +1; 2: face-up Crimson -2; 3: face-up Amber -2; 4: face-up Blue +2; 5: face-up Crimson +2; 6: face-down
Your ledger: 0: Amber +4, 1: Blue +4, 2: Amber +1, 3: Blue +3
Opponent ledger: 4 face-down tiles.
Your charter: Blue
Your colour sums: Amber 5, Blue 7, Crimson 0
Chosen: Hold course (root value 0.441). Top alternatives: Hold course (v=0.472, n=942); Swap lit tile into ledger position 3 (v=0.051, n=32); Swap lit tile into ledger position 1 (v=-0.12, n=21); Swap lit tile into ledger position 0 (v=-0.757, n=2)

### game 9002, ply 39, player 1: swing +0.82 (vs_opponent_view)
Situation:
Turn 20 of 20; log step; beam at slot 1.
Ring: 0: face-up Blue -2; 1: face-up Blue +1; 2: face-up Crimson -2; 3: face-up Amber -2; 4: face-up Blue +2; 5: face-up Crimson +2; 6: face-down
Your ledger: 0: Amber +2, 1: Crimson +3, 2: Amber +3, 3: Crimson +4
Opponent ledger: 4 face-down tiles.
Your charter: Crimson
Your colour sums: Amber 5, Blue 0, Crimson 7
Chosen: Hold course (root value 0.374). Top alternatives: Hold course (v=0.402, n=922); Swap lit tile into ledger position 3 (v=0.112, n=43); Swap lit tile into ledger position 1 (v=-0.009, n=32); Swap lit tile into ledger position 0 (v=-0.792, n=1)

### game 9007, ply 38, player 1: swing +0.82 (vs_opponent_view)
Situation:
Turn 20 of 20; sweep step; beam at slot 6.
Ring: 0: face-up Amber +3; 1: face-up Amber +1; 2: face-up Crimson -2; 3: face-up Blue -2; 4: face-up Amber -2; 5: face-up Amber +2; 6: face-up Crimson +1
Your ledger: 0: Blue +4, 1: Crimson +4, 2: Amber +4, 3: Blue +1
Opponent ledger: 4 face-down tiles.
Your charter: Amber
Your colour sums: Amber 4, Blue 5, Crimson 4
Chosen: Sweep 1 (light slot 0) (root value 0.646). Top alternatives: Sweep 1 (light slot 0) (v=0.672, n=712); Sweep 2 (light slot 1) (v=0.594, n=158); Sweep 3 (light slot 2) (v=0.572, n=129)

### game 9007, ply 37, player 0: swing +0.81 (vs_opponent_view)
Situation:
Turn 19 of 20; log step; beam at slot 6.
Ring: 0: face-up Amber +3; 1: face-up Amber +1; 2: face-up Crimson -2; 3: face-up Blue -2; 4: face-up Amber -2; 5: face-up Amber +2; 6: face-up Crimson +1
Your ledger: 0: Crimson +2, 1: Crimson +3, 2: Blue +2, 3: Blue +3
Opponent ledger: 4 face-down tiles.
Your charter: Crimson
Your colour sums: Amber 0, Blue 5, Crimson 5
Chosen: Hold course (root value 0.169). Top alternatives: Hold course (v=0.182, n=985); Swap lit tile into ledger position 2 (v=-0.814, n=5); Swap lit tile into ledger position 0 (v=-0.354, n=4); Swap lit tile into ledger position 3 (v=-0.816, n=4)

### game 9009, ply 18, player 1: swing +0.81 (vs_opponent_view)
Situation:
Turn 10 of 20; sweep step; beam at slot 0.
Ring: 0: face-up Blue +1; 1: face-down; 2: face-up Amber +1; 3: face-down; 4: face-up Blue -2; 5: face-up Crimson -2; 6: face-down
Your ledger: 0: Blue +2, 1: Crimson +4, 2: Amber +2, 3: Crimson +3
Opponent ledger: 4 face-down tiles.
Your charter: Crimson
Your colour sums: Amber 2, Blue 2, Crimson 7
Chosen: Sweep 1 (light slot 1) (root value 0.194). Top alternatives: Sweep 1 (light slot 1) (v=0.225, n=883); Sweep 2 (light slot 2) (v=-0.036, n=64); Sweep 3 (light slot 3) (v=-0.06, n=52)

### game 9002, ply 35, player 1: swing +0.80 (vs_opponent_view)
Situation:
Turn 18 of 20; log step; beam at slot 3.
Ring: 0: face-up Blue -2; 1: face-up Blue +1; 2: face-up Crimson -2; 3: face-up Amber -2; 4: face-up Blue +2; 5: face-up Crimson +2; 6: face-down
Your ledger: 0: Amber +2, 1: Crimson +3, 2: Amber +3, 3: Crimson +4
Opponent ledger: 4 face-down tiles.
Your charter: Crimson
Your colour sums: Amber 5, Blue 0, Crimson 7
Chosen: Hold course (root value 0.376). Top alternatives: Hold course (v=0.383, n=992); Swap lit tile into ledger position 0 (v=-0.25, n=3); Swap lit tile into ledger position 2 (v=-0.882, n=2); Swap lit tile into ledger position 1 (v=-0.931, n=1)

### game 9002, ply 38, player 1: swing +0.79 (vs_opponent_view)
Situation:
Turn 20 of 20; sweep step; beam at slot 5.
Ring: 0: face-up Blue -2; 1: face-up Blue +1; 2: face-up Crimson -2; 3: face-up Amber -2; 4: face-up Blue +2; 5: face-up Crimson +2; 6: face-down
Your ledger: 0: Amber +2, 1: Crimson +3, 2: Amber +3, 3: Crimson +4
Opponent ledger: 4 face-down tiles.
Your charter: Crimson
Your colour sums: Amber 5, Blue 0, Crimson 7
Chosen: Sweep 3 (light slot 1) (root value 0.352). Top alternatives: Sweep 3 (light slot 1) (v=0.379, n=571); Sweep 1 (light slot 6) (v=0.323, n=238); Sweep 2 (light slot 0) (v=0.309, n=190)

### game 9007, ply 34, player 1: swing +0.79 (vs_opponent_view)
Situation:
Turn 18 of 20; sweep step; beam at slot 2.
Ring: 0: face-up Amber +3; 1: face-up Amber +1; 2: face-up Crimson -2; 3: face-up Blue -2; 4: face-up Amber -2; 5: face-up Amber +2; 6: face-up Crimson +1
Your ledger: 0: Blue +4, 1: Crimson +4, 2: Amber +4, 3: Blue +1
Opponent ledger: 4 face-down tiles.
Your charter: Amber
Your colour sums: Amber 4, Blue 5, Crimson 4
Chosen: Sweep 1 (light slot 3) (root value 0.603). Top alternatives: Sweep 1 (light slot 3) (v=0.629, n=721); Sweep 2 (light slot 4) (v=0.566, n=201); Sweep 3 (light slot 5) (v=0.448, n=77)

### game 9002, ply 36, player 0: swing +0.79 (vs_opponent_view)
Situation:
Turn 19 of 20; sweep step; beam at slot 3.
Ring: 0: face-up Blue -2; 1: face-up Blue +1; 2: face-up Crimson -2; 3: face-up Amber -2; 4: face-up Blue +2; 5: face-up Crimson +2; 6: face-down
Your ledger: 0: Amber +4, 1: Blue +4, 2: Amber +1, 3: Blue +3
Opponent ledger: 4 face-down tiles.
Your charter: Blue
Your colour sums: Amber 5, Blue 7, Crimson 0
Chosen: Sweep 2 (light slot 5) (root value 0.412). Top alternatives: Sweep 2 (light slot 5) (v=0.442, n=567); Sweep 1 (light slot 4) (v=0.379, n=251); Sweep 3 (light slot 6) (v=0.361, n=181)

### game 9002, ply 34, player 1: swing +0.78 (vs_opponent_view)
Situation:
Turn 18 of 20; sweep step; beam at slot 0.
Ring: 0: face-up Blue -2; 1: face-up Blue +1; 2: face-up Crimson -2; 3: face-up Amber -2; 4: face-up Blue +2; 5: face-up Crimson +2; 6: face-down
Your ledger: 0: Amber +2, 1: Crimson +3, 2: Amber +3, 3: Crimson +4
Opponent ledger: 4 face-down tiles.
Your charter: Crimson
Your colour sums: Amber 5, Blue 0, Crimson 7
Chosen: Sweep 3 (light slot 3) (root value 0.356). Top alternatives: Sweep 3 (light slot 3) (v=0.384, n=698); Sweep 2 (light slot 2) (v=0.297, n=173); Sweep 1 (light slot 1) (v=0.281, n=128)

### game 9011, ply 37, player 0: swing +0.76 (vs_opponent_view)
Situation:
Turn 19 of 20; log step; beam at slot 3.
Ring: 0: face-down; 1: face-down; 2: face-up Amber +1; 3: face-up Amber -2; 4: face-up Crimson -2; 5: face-up Blue +3; 6: face-up Blue -2
Your ledger: 0: Amber +2, 1: Crimson +2, 2: Crimson +3, 3: Amber +3
Opponent ledger: 4 face-down tiles.
Your charter: Amber
Your colour sums: Amber 5, Blue 0, Crimson 5
Chosen: Hold course (root value 0.178). Top alternatives: Hold course (v=0.184, n=993); Swap lit tile into ledger position 0 (v=-0.812, n=2); Swap lit tile into ledger position 2 (v=-0.903, n=2); Swap lit tile into ledger position 1 (v=-1.0, n=1)

### game 9001, ply 10, player 1: swing +0.76 (vs_opponent_view)
Situation:
Turn 6 of 20; sweep step; beam at slot 2.
Ring: 0: face-up Amber -2; 1: face-down; 2: face-up Crimson -2; 3: face-down; 4: face-down; 5: face-up Blue +1; 6: face-up Crimson +1
Your ledger: 0: Amber +2, 1: Blue +2, 2: Crimson +2, 3: Crimson +4
Opponent ledger: 4 face-down tiles.
Your charter: Crimson
Your colour sums: Amber 2, Blue 2, Crimson 6
Chosen: Sweep 2 (light slot 4) (root value 0.115). Top alternatives: Sweep 2 (light slot 4) (v=0.146, n=849); Sweep 3 (light slot 5) (v=-0.001, n=103); Sweep 1 (light slot 3) (v=-0.18, n=47)

### game 9002, ply 33, player 0: swing +0.74 (vs_opponent_view)
Situation:
Turn 17 of 20; log step; beam at slot 0.
Ring: 0: face-up Blue -2; 1: face-up Blue +1; 2: face-up Crimson -2; 3: face-up Amber -2; 4: face-up Blue +2; 5: face-up Crimson +2; 6: face-down
Your ledger: 0: Amber +4, 1: Blue +4, 2: Amber +1, 3: Blue +3
Opponent ledger: 4 face-down tiles.
Your charter: Blue
Your colour sums: Amber 5, Blue 7, Crimson 0
Chosen: Hold course (root value 0.425). Top alternatives: Hold course (v=0.452, n=956); Swap lit tile into ledger position 1 (v=0.02, n=26); Swap lit tile into ledger position 3 (v=-0.396, n=14); Swap lit tile into ledger position 2 (v=-0.75, n=2)

### game 9011, ply 36, player 0: swing +0.74 (vs_opponent_view)
Situation:
Turn 19 of 20; sweep step; beam at slot 0.
Ring: 0: face-down; 1: face-down; 2: face-up Amber +1; 3: face-up Amber -2; 4: face-up Crimson -2; 5: face-up Blue +3; 6: face-up Blue -2
Your ledger: 0: Amber +2, 1: Crimson +2, 2: Crimson +3, 3: Amber +3
Opponent ledger: 4 face-down tiles.
Your charter: Amber
Your colour sums: Amber 5, Blue 0, Crimson 5
Chosen: Sweep 3 (light slot 3) (root value 0.152). Top alternatives: Sweep 3 (light slot 3) (v=0.169, n=518); Sweep 2 (light slot 2) (v=0.163, n=444); Sweep 1 (light slot 1) (v=-0.23, n=37)

## Example complete games (move list with values)
### game 9000 result [-1.0, 1.0]
 0 P0: Sweep 1 (light slot 0)  (v=0.013)
 1 P0: Swap lit tile into ledger position 2  (v=0.168)
 2 P1: Sweep 1 (light slot 1)  (v=-0.139)
 3 P1: Swap lit tile into ledger position 3  (v=0.094)
 4 P0: Sweep 1 (light slot 2)  (v=0.158)
 5 P0: Swap lit tile into ledger position 0  (v=0.088)
 6 P1: Sweep 2 (light slot 4)  (v=0.097)
 7 P1: Swap lit tile into ledger position 0  (v=0.592)
 8 P0: Sweep 2 (light slot 6)  (v=0.114)
 9 P0: Hold course  (v=-0.061)
10 P1: Sweep 2 (light slot 1)  (v=0.533)
11 P1: Hold course  (v=0.513)
12 P0: Sweep 2 (light slot 3)  (v=0.024)
13 P0: Swap lit tile into ledger position 3  (v=-0.056)
14 P1: Sweep 1 (light slot 4)  (v=0.541)
15 P1: Hold course  (v=0.541)
16 P0: Sweep 1 (light slot 5)  (v=0.161)
17 P0: Hold course  (v=-0.272)
18 P1: Sweep 2 (light slot 0)  (v=0.528)
19 P1: Hold course  (v=0.543)
20 P0: Sweep 2 (light slot 2)  (v=-0.325)
21 P0: Hold course  (v=-0.343)
22 P1: Sweep 1 (light slot 3)  (v=0.595)
23 P1: Hold course  (v=0.627)
24 P0: Sweep 1 (light slot 4)  (v=-0.45)
25 P0: Hold course  (v=-0.437)
26 P1: Sweep 3 (light slot 0)  (v=0.629)
27 P1: Hold course  (v=0.683)
28 P0: Sweep 2 (light slot 2)  (v=-0.472)
29 P0: Hold course  (v=-0.494)
30 P1: Sweep 1 (light slot 3)  (v=0.743)
31 P1: Hold course  (v=0.775)
32 P0: Sweep 2 (light slot 5)  (v=-0.673)
33 P0: Swap lit tile into ledger position 0  (v=-0.683)
34 P1: Sweep 1 (light slot 6)  (v=0.829)
35 P1: Hold course  (v=0.846)
36 P0: Sweep 2 (light slot 1)  (v=-0.727)
37 P0: Hold course  (v=-0.732)
38 P1: Sweep 2 (light slot 3)  (v=0.884)
39 P1: Hold course  (v=0.888)
Final position:
history=[5, 9, 0, 2, 7, 12, 3, 6, 8, 14, 1, 13, 4, 11, 10, 1, 0, 0, 6, 0, 7, 0, 4, 1, 4, 1, 3, 1, 3, 1, 7, 0, 3, 0, 3, 1, 3, 1, 3, 0, 3, 0, 3, 2, 3, 1, 3, 0, 3, 1, 4, 0, 3, 1, 3, 1, 3]
P0 view:
Turn 20 of 20; sweep step; beam at slot 3.
Ring: 0: face-up Amber -2; 1: face-up Blue +1; 2: face-up Blue -2; 3: face-up Amber +2; 4: face-up Blue +2; 5: face-up Amber +1; 6: face-down
Your ledger: 0: Crimson +1, 1: Blue +4, 2: Blue +3, 3: Crimson +3
Opponent ledger: 4 face-down tiles.
Your charter: Blue
Your colour sums: Amber 0, Blue 7, Crimson 4
P1 view:
Turn 20 of 20; sweep step; beam at slot 3.
Ring: 0: face-up Amber -2; 1: face-up Blue +1; 2: face-up Blue -2; 3: face-up Amber +2; 4: face-up Blue +2; 5: face-up Amber +1; 6: face-down
Your ledger: 0: Amber +4, 1: Crimson +2, 2: Amber +3, 3: Crimson +4
Opponent ledger: 4 face-down tiles.
Your charter: Amber
Your colour sums: Amber 7, Blue 0, Crimson 6

### game 9001 result [1.0, -1.0]
 0 P0: Sweep 1 (light slot 0)  (v=0.435)
 1 P0: Swap lit tile into ledger position 0  (v=0.435)
 2 P1: Sweep 2 (light slot 2)  (v=0.178)
 3 P1: Swap lit tile into ledger position 0  (v=0.078)
 4 P0: Sweep 3 (light slot 5)  (v=0.428)
 5 P0: Swap lit tile into ledger position 0  (v=0.636)
 6 P1: Sweep 1 (light slot 6)  (v=0.097)
 7 P1: Swap lit tile into ledger position 0  (v=0.042)
 8 P0: Sweep 3 (light slot 2)  (v=0.606)
 9 P0: Hold course  (v=0.64)
10 P1: Sweep 2 (light slot 4)  (v=0.115)
11 P1: Hold course  (v=-0.024)
12 P0: Sweep 1 (light slot 5)  (v=0.616)
13 P0: Hold course  (v=0.638)
14 P1: Sweep 3 (light slot 1)  (v=0.082)
15 P1: Hold course  (v=-0.204)
16 P0: Sweep 1 (light slot 2)  (v=0.634)
17 P0: Hold course  (v=0.62)
18 P1: Sweep 1 (light slot 3)  (v=0.014)
19 P1: Hold course  (v=-0.458)
20 P0: Sweep 3 (light slot 6)  (v=0.665)
21 P0: Hold course  (v=0.665)
22 P1: Sweep 3 (light slot 2)  (v=-0.571)
23 P1: Hold course  (v=-0.467)
24 P0: Sweep 1 (light slot 3)  (v=0.662)
25 P0: Hold course  (v=0.766)
26 P1: Sweep 1 (light slot 4)  (v=-0.696)
27 P1: Hold course  (v=-0.617)
28 P0: Sweep 3 (light slot 0)  (v=0.786)
29 P0: Hold course  (v=0.822)
30 P1: Sweep 1 (light slot 1)  (v=-0.727)
31 P1: Hold course  (v=-0.616)
32 P0: Sweep 1 (light slot 2)  (v=0.844)
33 P0: Hold course  (v=0.902)
34 P1: Sweep 3 (light slot 5)  (v=-0.838)
35 P1: Swap lit tile into ledger position 2  (v=-0.838)
36 P0: Sweep 1 (light slot 6)  (v=0.939)
37 P0: Hold course  (v=0.957)
38 P1: Sweep 1 (light slot 0)  (v=-0.883)
39 P1: Hold course  (v=-0.874)
Final position:
history=[0, 4, 9, 8, 10, 7, 12, 14, 6, 5, 11, 13, 1, 3, 2, 1, 2, 0, 4, 1, 4, 2, 4, 0, 4, 2, 3, 1, 3, 0, 3, 2, 3, 0, 3, 0, 3, 2, 3, 2, 3, 0, 3, 0, 3, 2, 3, 0, 3, 0, 3, 2, 6, 0, 3, 0, 3]
P0 view:
Turn 20 of 20; sweep step; beam at slot 0.
Ring: 0: face-up Amber -2; 1: face-down; 2: face-up Crimson -2; 3: face-down; 4: face-down; 5: face-up Crimson +2; 6: face-up Crimson +1
Your ledger: 0: Amber +3, 1: Amber +4, 2: Blue +4, 3: Blue +3
Opponent ledger: 4 face-down tiles.
Your charter: Blue
Your colour sums: Amber 7, Blue 7, Crimson 0
P1 view:
Turn 20 of 20; sweep step; beam at slot 0.
Ring: 0: face-up Amber -2; 1: face-down; 2: face-up Crimson -2; 3: face-down; 4: face-down; 5: face-up Crimson +2; 6: face-up Crimson +1
Your ledger: 0: Amber +2, 1: Blue +2, 2: Blue +1, 3: Crimson +4
Opponent ledger: 4 face-down tiles.
Your charter: Crimson
Your colour sums: Amber 2, Blue 3, Crimson 4

### game 9002 result [0.0, 0.0]
 0 P0: Sweep 1 (light slot 0)  (v=0.001)
 1 P0: Swap lit tile into ledger position 1  (v=-0.163)
 2 P1: Sweep 2 (light slot 2)  (v=0.306)
 3 P1: Swap lit tile into ledger position 0  (v=0.212)
 4 P0: Sweep 1 (light slot 3)  (v=-0.055)
 5 P0: Swap lit tile into ledger position 1  (v=0.337)
 6 P1: Sweep 2 (light slot 5)  (v=0.224)
 7 P1: Hold course  (v=0.125)
 8 P0: Sweep 1 (light slot 6)  (v=0.386)
 9 P0: Hold course  (v=0.322)
10 P1: Sweep 2 (light slot 1)  (v=0.151)
11 P1: Swap lit tile into ledger position 0  (v=0.323)
12 P0: Sweep 3 (light slot 4)  (v=0.256)
13 P0: Swap lit tile into ledger position 3  (v=0.267)
14 P1: Sweep 1 (light slot 5)  (v=0.255)
15 P1: Swap lit tile into ledger position 1  (v=0.223)
16 P0: Sweep 1 (light slot 6)  (v=0.19)
17 P0: Hold course  (v=0.28)
18 P1: Sweep 2 (light slot 1)  (v=0.182)
19 P1: Hold course  (v=0.195)
20 P0: Sweep 2 (light slot 3)  (v=0.302)
21 P0: Hold course  (v=0.285)
22 P1: Sweep 3 (light slot 6)  (v=0.314)
23 P1: Hold course  (v=0.074)
24 P0: Sweep 2 (light slot 1)  (v=0.37)
25 P0: Hold course  (v=0.359)
26 P1: Sweep 1 (light slot 2)  (v=0.128)
27 P1: Hold course  (v=0.122)
28 P0: Sweep 1 (light slot 3)  (v=0.423)
29 P0: Hold course  (v=0.417)
30 P1: Sweep 2 (light slot 5)  (v=0.263)
31 P1: Swap lit tile into ledger position 1  (v=0.314)
32 P0: Sweep 2 (light slot 0)  (v=0.39)
33 P0: Hold course  (v=0.425)
34 P1: Sweep 3 (light slot 3)  (v=0.356)
35 P1: Hold course  (v=0.376)
36 P0: Sweep 2 (light slot 5)  (v=0.412)
37 P0: Hold course  (v=0.441)
38 P1: Sweep 3 (light slot 1)  (v=0.352)
39 P1: Hold course  (v=0.374)
Final position:
history=[4, 5, 1, 7, 10, 13, 3, 14, 0, 2, 6, 9, 8, 12, 11, 1, 2, 0, 5, 1, 4, 0, 5, 1, 3, 0, 3, 1, 4, 2, 7, 0, 5, 0, 3, 1, 3, 1, 3, 2, 3, 1, 3, 0, 3, 0, 3, 1, 5, 1, 3, 2, 3, 1, 3, 2, 3]
P0 view:
Turn 20 of 20; sweep step; beam at slot 1.
Ring: 0: face-up Blue -2; 1: face-up Blue +1; 2: face-up Crimson -2; 3: face-up Amber -2; 4: face-up Blue +2; 5: face-up Crimson +2; 6: face-down
Your ledger: 0: Amber +4, 1: Blue +4, 2: Amber +1, 3: Blue +3
Opponent ledger: 4 face-down tiles.
Your charter: Blue
Your colour sums: Amber 5, Blue 7, Crimson 0
P1 view:
Turn 20 of 20; sweep step; beam at slot 1.
Ring: 0: face-up Blue -2; 1: face-up Blue +1; 2: face-up Crimson -2; 3: face-up Amber -2; 4: face-up Blue +2; 5: face-up Crimson +2; 6: face-down
Your ledger: 0: Amber +2, 1: Crimson +3, 2: Amber +3, 3: Crimson +4
Opponent ledger: 4 face-down tiles.
Your charter: Crimson
Your colour sums: Amber 5, Blue 0, Crimson 7

