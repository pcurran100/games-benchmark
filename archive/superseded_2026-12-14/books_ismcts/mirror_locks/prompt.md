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
# Mirror Locks

Two players: Player 0 (moves first) and Player 1.

## Components
- A canal of 7 chambers in a row, numbered 0-6 (west to east). Each chamber has a water level from 0 to 4.
- 4 barges, A, B, C and D.
- 8 charter cards, one for each barge and direction: A-West, A-East, B-West, ..., D-East.

## Rules
**Setup.** Chamber levels start at [2,3,1,2,3,1,2]. All four barges start in chamber 3. The 8 charters are shuffled and each player is dealt 2 secret charters (Player 0 first). The other 4 stay hidden from both players for the whole game.

**Turn structure.** Players alternate single actions, Player 0 first, for 12 actions each (24 in total). Then the game is scored.

**Actions** (choose exactly one per turn):
1. **Pump i** (i in {0,1,2,4,5,6}). Raise chamber i by 1 and lower its mirror chamber 6-i by 1. Legal only if level(i) < 4 and level(6-i) > 0. The centre chamber 3 has no pump.
2. **Sluice g** (g = 0..5, the gate between chambers g and g+1). The higher of the two chambers drops by 1 and the lower rises by 1. Legal only if the two levels differ by 2 or more.
3. **Pass X West / Pass X East** (X = A..D). Move barge X one chamber in that direction. Legal only if that neighbouring chamber exists and has exactly the same water level as the barge's current chamber. Any number of barges may share a chamber. Either player may move any barge.
4. **Moor** (pass). Always legal.

Total water never changes. Every action is public.

**Information.** Each player sees the canal, the barges, every action taken, and their own 2 charters. They never see the opponent's charters or the 4 undealt cards until the game ends.

**Scoring and end.** After action 24, the charters are revealed. Let p be a barge's final chamber, and let V = [0,1,2,4,6,8,10] (indexed by chamber, 0 to 6).
- An **East** charter on barge X scores V[p(X)].
- A **West** charter on barge X scores V[6 - p(X)].

Each player adds up their two charters. The higher total wins. If the totals are tied, the player whose single best charter scored more wins. If that is also tied, the game is a draw.

At the start every charter is worth 4 (barges in chamber 3). A player can hold both charters of the same barge. That pair scores V[p] + V[6-p], so it rewards driving that barge to either end of the canal (10 points) rather than leaving it in the middle (8 points).

Note: opening a gate for your barge opens it for your opponent too, and every pump changes chambers at both ends of the canal. Your barge moves reveal hints about your charters.


# SELF-PLAY DIGEST
# Annotated self-play digest: mirror_locks
12 games of the strongest agent against itself. Seat-0 wins 4, draws 3, seat-1 wins 5. Mean decisions per game: 24.0.

## Most frequent moves by phase (move description: count)
- opening: Pump chamber 2 (chamber 2: 2->3, mirror chamber 4: 3->2): 10, Pump chamber 4 (chamber 4: 2->3, mirror chamber 2: 3->2): 7, Pass barge A East (chamber 3 -> 4): 5, Sluice gate 1 between chambers 1 and 2 (chamber 1: 3->2, chamber 2: 1->2): 5, Pass barge A East (chamber 4 -> 5): 4, Pump chamber 0 (chamber 0: 2->3, mirror chamber 6: 2->1): 4, Pass barge D East (chamber 3 -> 4): 4, Sluice gate 4 between chambers 4 and 5 (chamber 4: 3->2, chamber 5: 1->2): 3, Pass barge A West (chamber 3 -> 2): 3, Pass barge A West (chamber 2 -> 1): 3, Pump chamber 2 (chamber 2: 1->2, mirror chamber 4: 3->2): 3, Pump chamber 1 (chamber 1: 3->4, mirror chamber 5: 1->0): 3
- middlegame: Pump chamber 4 (chamber 4: 2->3, mirror chamber 2: 3->2): 8, Pump chamber 2 (chamber 2: 2->3, mirror chamber 4: 3->2): 8, Pass barge A East (chamber 5 -> 6): 4, Pump chamber 1 (chamber 1: 3->4, mirror chamber 5: 2->1): 3, Pump chamber 6 (chamber 6: 2->3, mirror chamber 0: 2->1): 3, Sluice gate 1 between chambers 1 and 2 (chamber 1: 4->3, chamber 2: 2->3): 2, Pump chamber 6 (chamber 6: 3->4, mirror chamber 0: 1->0): 2, Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 4->3): 2, Pass barge A West (chamber 1 -> 0): 2, Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 3->2): 2, Pump chamber 0 (chamber 0: 3->4, mirror chamber 6: 1->0): 2, Pass barge A West (chamber 3 -> 2): 2
- endgame: Pump chamber 4 (chamber 4: 2->3, mirror chamber 2: 3->2): 8, Pump chamber 2 (chamber 2: 2->3, mirror chamber 4: 3->2): 7, Moor (pass, change nothing): 5, Pass barge A West (chamber 6 -> 5): 5, Pump chamber 0 (chamber 0: 3->4, mirror chamber 6: 1->0): 4, Pass barge D East (chamber 3 -> 4): 4, Pass barge D West (chamber 4 -> 3): 4, Pass barge A East (chamber 5 -> 6): 4, Pump chamber 1 (chamber 1: 3->4, mirror chamber 5: 1->0): 3, Pump chamber 0 (chamber 0: 2->3, mirror chamber 6: 2->1): 3, Pump chamber 4 (chamber 4: 1->2, mirror chamber 2: 3->2): 3, Pump chamber 2 (chamber 2: 3->4, mirror chamber 4: 1->0): 3

## Critical moments (largest value swings), with the mover's view
### game 9005, ply 23, player 1: swing +1.90 (vs_opponent_view)
Situation:
Action 24 of 24; Player 1 to move (you). You are Player 1. Your actions left: 1.
Chamber levels (0..6 west->east): [0,4,4,1,1,1,3]
Barges: A in chamber 6, B in chamber 1, C in chamber 2, D in chamber 5
Passable gates (equal levels): 1(1-2), 3(3-4), 4(4-5)
Your charters: A-East (now worth 10), C-West (now worth 6); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-West, B-West, B-East, C-East, D-West, D-East.
You have moved barges: A East x3, C West x1.
Opponent has moved barges: B West x2, D East x2.
Chosen: Pump chamber 4 (chamber 4: 1->2, mirror chamber 2: 4->3) (root value 1.0). Top alternatives: Pump chamber 4 (chamber 4: 1->2, mirror chamber 2: 4->3) (v=1.0, n=100); Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 4->3) (v=1.0, n=100); Sluice gate 0 between chambers 0 and 1 (chamber 1: 4->3, chamber 0: 0->1) (v=1.0, n=100); Sluice gate 2 between chambers 2 and 3 (chamber 2: 4->3, chamber 3: 1->2) (v=1.0, n=100)

### game 9005, ply 22, player 0: swing +1.89 (vs_opponent_view)
Situation:
Action 23 of 24; Player 0 to move (you). You are Player 0. Your actions left: 1.
Chamber levels (0..6 west->east): [0,4,4,1,0,2,3]
Barges: A in chamber 6, B in chamber 1, C in chamber 2, D in chamber 5
Passable gates (equal levels): 1(1-2)
Your charters: B-West (now worth 8), D-East (now worth 8); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-West, A-East, B-East, C-West, C-East, D-West.
You have moved barges: B West x2, D East x2.
Opponent has moved barges: A East x3, C West x1.
Chosen: Sluice gate 4 between chambers 4 and 5 (chamber 5: 2->1, chamber 4: 0->1) (root value 0.896). Top alternatives: Sluice gate 4 between chambers 4 and 5 (chamber 5: 2->1, chamber 4: 0->1) (v=0.942, n=138); Pump chamber 0 (chamber 0: 0->1, mirror chamber 6: 3->2) (v=0.92, n=125); Pump chamber 4 (chamber 4: 0->1, mirror chamber 2: 4->3) (v=0.897, n=117); Sluice gate 0 between chambers 0 and 1 (chamber 1: 4->3, chamber 0: 0->1) (v=0.915, n=117)

### game 9005, ply 21, player 1: swing +1.89 (vs_opponent_view)
Situation:
Action 22 of 24; Player 1 to move (you). You are Player 1. Your actions left: 2.
Chamber levels (0..6 west->east): [0,4,3,1,1,2,3]
Barges: A in chamber 6, B in chamber 1, C in chamber 2, D in chamber 5
Passable gates (equal levels): 3(3-4)
Your charters: A-East (now worth 10), C-West (now worth 6); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-West, B-West, B-East, C-East, D-West, D-East.
You have moved barges: A East x3, C West x1.
Opponent has moved barges: B West x2, D East x2.
Chosen: Pump chamber 2 (chamber 2: 3->4, mirror chamber 4: 1->0) (root value 0.992). Top alternatives: Pump chamber 2 (chamber 2: 3->4, mirror chamber 4: 1->0) (v=1.0, n=148); Pump chamber 5 (chamber 5: 2->3, mirror chamber 1: 4->3) (v=1.0, n=148); Sluice gate 0 between chambers 0 and 1 (chamber 1: 4->3, chamber 0: 0->1) (v=1.0, n=148); Sluice gate 2 between chambers 2 and 3 (chamber 2: 3->2, chamber 3: 1->2) (v=1.0, n=148)

### game 9005, ply 20, player 0: swing +1.88 (vs_opponent_view)
Situation:
Action 21 of 24; Player 0 to move (you). You are Player 0. Your actions left: 2.
Chamber levels (0..6 west->east): [0,4,3,2,0,2,3]
Barges: A in chamber 6, B in chamber 1, C in chamber 2, D in chamber 5
Passable gates (equal levels): none
Your charters: B-West (now worth 8), D-East (now worth 8); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-West, A-East, B-East, C-West, C-East, D-West.
You have moved barges: B West x2, D East x2.
Opponent has moved barges: A East x3, C West x1.
Chosen: Sluice gate 3 between chambers 3 and 4 (chamber 3: 2->1, chamber 4: 0->1) (root value 0.895). Top alternatives: Sluice gate 3 between chambers 3 and 4 (chamber 3: 2->1, chamber 4: 0->1) (v=0.926, n=163); Moor (pass, change nothing) (v=0.913, n=161); Pump chamber 0 (chamber 0: 0->1, mirror chamber 6: 3->2) (v=0.905, n=148); Pump chamber 4 (chamber 4: 0->1, mirror chamber 2: 3->2) (v=0.905, n=148)

### game 9003, ply 22, player 0: swing +1.86 (vs_opponent_view)
Situation:
Action 23 of 24; Player 0 to move (you). You are Player 0. Your actions left: 1.
Chamber levels (0..6 west->east): [4,3,3,2,1,1,0]
Barges: A in chamber 0, B in chamber 6, C in chamber 0, D in chamber 4
Passable gates (equal levels): 1(1-2), 4(4-5)
Your charters: C-West (now worth 10), D-East (now worth 6); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-West, A-East, B-West, B-East, C-East, D-West.
You have moved barges: B East x1, C West x3, D East x2.
Opponent has moved barges: A West x3, B East x2, D West x1.
Chosen: Pump chamber 6 (chamber 6: 0->1, mirror chamber 0: 4->3) (root value 0.859). Top alternatives: Pump chamber 6 (chamber 6: 0->1, mirror chamber 0: 4->3) (v=0.913, n=184); Pump chamber 1 (chamber 1: 3->4, mirror chamber 5: 1->0) (v=0.89, n=164); Moor (pass, change nothing) (v=0.89, n=164); Pump chamber 4 (chamber 4: 1->2, mirror chamber 2: 3->2) (v=0.852, n=142)

### game 9003, ply 23, player 1: swing +1.86 (vs_opponent_view)
Situation:
Action 24 of 24; Player 1 to move (you). You are Player 1. Your actions left: 1.
Chamber levels (0..6 west->east): [3,3,3,2,1,1,1]
Barges: A in chamber 0, B in chamber 6, C in chamber 0, D in chamber 4
Passable gates (equal levels): 0(0-1), 1(1-2), 4(4-5), 5(5-6)
Your charters: A-West (now worth 10), B-East (now worth 10); your total now 20.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-East, B-West, C-West, C-East, D-West, D-East.
You have moved barges: A West x3, B East x2, D West x1.
Opponent has moved barges: B East x1, C West x3, D East x2.
Chosen: Pump chamber 0 (chamber 0: 3->4, mirror chamber 6: 1->0) (root value 1.0). Top alternatives: Pump chamber 0 (chamber 0: 3->4, mirror chamber 6: 1->0) (v=1.0, n=91); Pump chamber 1 (chamber 1: 3->4, mirror chamber 5: 1->0) (v=1.0, n=91); Pump chamber 4 (chamber 4: 1->2, mirror chamber 2: 3->2) (v=1.0, n=91); Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 3->2) (v=1.0, n=91)

### game 9005, ply 18, player 0: swing +1.85 (vs_opponent_view)
Situation:
Action 19 of 24; Player 0 to move (you). You are Player 0. Your actions left: 3.
Chamber levels (0..6 west->east): [0,4,4,1,0,1,4]
Barges: A in chamber 6, B in chamber 1, C in chamber 2, D in chamber 5
Passable gates (equal levels): 1(1-2)
Your charters: B-West (now worth 8), D-East (now worth 8); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-West, A-East, B-East, C-West, C-East, D-West.
You have moved barges: B West x2, D East x2.
Opponent has moved barges: A East x3, C West x1.
Chosen: Sluice gate 5 between chambers 5 and 6 (chamber 6: 4->3, chamber 5: 1->2) (root value 0.858). Top alternatives: Sluice gate 5 between chambers 5 and 6 (chamber 6: 4->3, chamber 5: 1->2) (v=0.913, n=138); Sluice gate 0 between chambers 0 and 1 (chamber 1: 4->3, chamber 0: 0->1) (v=0.888, n=125); Pump chamber 0 (chamber 0: 0->1, mirror chamber 6: 4->3) (v=0.886, n=123); Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 4->3) (v=0.886, n=123)

### game 9005, ply 19, player 1: swing +1.84 (vs_opponent_view)
Situation:
Action 20 of 24; Player 1 to move (you). You are Player 1. Your actions left: 3.
Chamber levels (0..6 west->east): [0,4,4,1,0,2,3]
Barges: A in chamber 6, B in chamber 1, C in chamber 2, D in chamber 5
Passable gates (equal levels): 1(1-2)
Your charters: A-East (now worth 10), C-West (now worth 6); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-West, B-West, B-East, C-East, D-West, D-East.
You have moved barges: A East x3, C West x1.
Opponent has moved barges: B West x2, D East x2.
Chosen: Sluice gate 2 between chambers 2 and 3 (chamber 2: 4->3, chamber 3: 1->2) (root value 0.983). Top alternatives: Sluice gate 2 between chambers 2 and 3 (chamber 2: 4->3, chamber 3: 1->2) (v=0.983, n=119); Sluice gate 4 between chambers 4 and 5 (chamber 5: 2->1, chamber 4: 0->1) (v=1.0, n=118); Pass barge B East (chamber 1 -> 2) (v=1.0, n=118); Moor (pass, change nothing) (v=1.0, n=118)

### game 9003, ply 21, player 1: swing +1.84 (vs_opponent_view)
Situation:
Action 22 of 24; Player 1 to move (you). You are Player 1. Your actions left: 2.
Chamber levels (0..6 west->east): [4,2,3,2,1,2,0]
Barges: A in chamber 0, B in chamber 6, C in chamber 0, D in chamber 4
Passable gates (equal levels): none
Your charters: A-West (now worth 10), B-East (now worth 10); your total now 20.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-East, B-West, C-West, C-East, D-West, D-East.
You have moved barges: A West x3, B East x2, D West x1.
Opponent has moved barges: B East x1, C West x3, D East x2.
Chosen: Pump chamber 1 (chamber 1: 2->3, mirror chamber 5: 2->1) (root value 1.0). Top alternatives: Pump chamber 1 (chamber 1: 2->3, mirror chamber 5: 2->1) (v=1.0, n=125); Pump chamber 2 (chamber 2: 3->4, mirror chamber 4: 1->0) (v=1.0, n=125); Pump chamber 4 (chamber 4: 1->2, mirror chamber 2: 3->2) (v=1.0, n=125); Pump chamber 5 (chamber 5: 2->3, mirror chamber 1: 2->1) (v=1.0, n=125)

### game 9003, ply 19, player 1: swing +1.84 (vs_opponent_view)
Situation:
Action 20 of 24; Player 1 to move (you). You are Player 1. Your actions left: 3.
Chamber levels (0..6 west->east): [3,3,3,2,1,1,1]
Barges: A in chamber 0, B in chamber 6, C in chamber 0, D in chamber 4
Passable gates (equal levels): 0(0-1), 1(1-2), 4(4-5), 5(5-6)
Your charters: A-West (now worth 10), B-East (now worth 10); your total now 20.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-East, B-West, C-West, C-East, D-West, D-East.
You have moved barges: A West x3, B East x2, D West x1.
Opponent has moved barges: B East x1, C West x3, D East x2.
Chosen: Pump chamber 0 (chamber 0: 3->4, mirror chamber 6: 1->0) (root value 0.992). Top alternatives: Pump chamber 0 (chamber 0: 3->4, mirror chamber 6: 1->0) (v=1.0, n=94); Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 3->2) (v=1.0, n=94); Pass barge C East (chamber 0 -> 1) (v=1.0, n=94); Pump chamber 1 (chamber 1: 3->4, mirror chamber 5: 1->0) (v=1.0, n=93)

### game 9003, ply 17, player 1: swing +1.83 (vs_opponent_view)
Situation:
Action 18 of 24; Player 1 to move (you). You are Player 1. Your actions left: 4.
Chamber levels (0..6 west->east): [3,3,3,2,1,1,1]
Barges: A in chamber 0, B in chamber 5, C in chamber 0, D in chamber 5
Passable gates (equal levels): 0(0-1), 1(1-2), 4(4-5), 5(5-6)
Your charters: A-West (now worth 10), B-East (now worth 8); your total now 18.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-East, B-West, C-West, C-East, D-West, D-East.
You have moved barges: A West x3, B East x2.
Opponent has moved barges: C West x3, D East x2.
Chosen: Pass barge D West (chamber 5 -> 4) (root value 0.924). Top alternatives: Pass barge D West (chamber 5 -> 4) (v=0.978, n=93); Pump chamber 6 (chamber 6: 1->2, mirror chamber 0: 3->2) (v=0.978, n=92); Pass barge C East (chamber 0 -> 1) (v=0.966, n=88); Pump chamber 1 (chamber 1: 3->4, mirror chamber 5: 1->0) (v=0.952, n=84)

### game 9003, ply 20, player 0: swing +1.83 (vs_opponent_view)
Situation:
Action 21 of 24; Player 0 to move (you). You are Player 0. Your actions left: 2.
Chamber levels (0..6 west->east): [4,3,3,2,1,1,0]
Barges: A in chamber 0, B in chamber 6, C in chamber 0, D in chamber 4
Passable gates (equal levels): 1(1-2), 4(4-5)
Your charters: C-West (now worth 10), D-East (now worth 6); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-West, A-East, B-West, B-East, C-East, D-West.
You have moved barges: B East x1, C West x3, D East x2.
Opponent has moved barges: A West x3, B East x2, D West x1.
Chosen: Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 3->2) (root value 0.837). Top alternatives: Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 3->2) (v=0.911, n=203); Pass barge D East (chamber 4 -> 5) (v=0.834, n=145); Pump chamber 6 (chamber 6: 0->1, mirror chamber 0: 4->3) (v=0.837, n=141); Pump chamber 4 (chamber 4: 1->2, mirror chamber 2: 3->2) (v=0.824, n=136)

### game 9003, ply 15, player 1: swing +1.82 (vs_opponent_view)
Situation:
Action 16 of 24; Player 1 to move (you). You are Player 1. Your actions left: 5.
Chamber levels (0..6 west->east): [3,3,3,2,2,0,1]
Barges: A in chamber 1, B in chamber 5, C in chamber 0, D in chamber 5
Passable gates (equal levels): 0(0-1), 1(1-2), 3(3-4)
Your charters: A-West (now worth 8), B-East (now worth 8); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-East, B-West, C-West, C-East, D-West, D-East.
You have moved barges: A West x2, B East x2.
Opponent has moved barges: C West x3, D East x2.
Chosen: Pass barge A West (chamber 1 -> 0) (root value 0.908). Top alternatives: Pass barge A West (chamber 1 -> 0) (v=0.969, n=128); Sluice gate 4 between chambers 4 and 5 (chamber 4: 2->1, chamber 5: 0->1) (v=0.926, n=108); Pass barge C East (chamber 0 -> 1) (v=0.925, n=107); Pump chamber 0 (chamber 0: 3->4, mirror chamber 6: 1->0) (v=0.911, n=101)

### game 9003, ply 16, player 0: swing +1.81 (vs_opponent_view)
Situation:
Action 17 of 24; Player 0 to move (you). You are Player 0. Your actions left: 4.
Chamber levels (0..6 west->east): [3,3,3,2,2,0,1]
Barges: A in chamber 0, B in chamber 5, C in chamber 0, D in chamber 5
Passable gates (equal levels): 0(0-1), 1(1-2), 3(3-4)
Your charters: C-West (now worth 10), D-East (now worth 8); your total now 18.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-West, A-East, B-West, B-East, C-East, D-West.
You have moved barges: C West x3, D East x2.
Opponent has moved barges: A West x3, B East x2.
Chosen: Sluice gate 4 between chambers 4 and 5 (chamber 4: 2->1, chamber 5: 0->1) (root value 0.906). Top alternatives: Sluice gate 4 between chambers 4 and 5 (chamber 4: 2->1, chamber 5: 0->1) (v=0.94, n=133); Pass barge A East (chamber 0 -> 1) (v=0.947, n=131); Pump chamber 4 (chamber 4: 2->3, mirror chamber 2: 3->2) (v=0.924, n=119); Moor (pass, change nothing) (v=0.924, n=119)

### game 9003, ply 14, player 0: swing +1.79 (vs_opponent_view)
Situation:
Action 15 of 24; Player 0 to move (you). You are Player 0. Your actions left: 5.
Chamber levels (0..6 west->east): [3,3,3,2,2,0,1]
Barges: A in chamber 1, B in chamber 5, C in chamber 1, D in chamber 5
Passable gates (equal levels): 0(0-1), 1(1-2), 3(3-4)
Your charters: C-West (now worth 8), D-East (now worth 8); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-West, A-East, B-West, B-East, C-East, D-West.
You have moved barges: C West x2, D East x2.
Opponent has moved barges: A West x2, B East x2.
Chosen: Pass barge C West (chamber 1 -> 0) (root value 0.909). Top alternatives: Pass barge C West (chamber 1 -> 0) (v=0.964, n=111); Moor (pass, change nothing) (v=0.953, n=106); Pump chamber 2 (chamber 2: 3->4, mirror chamber 4: 2->1) (v=0.941, n=101); Pass barge A East (chamber 1 -> 2) (v=0.941, n=101)

### game 9003, ply 18, player 0: swing +1.77 (vs_opponent_view)
Situation:
Action 19 of 24; Player 0 to move (you). You are Player 0. Your actions left: 3.
Chamber levels (0..6 west->east): [3,3,3,2,1,1,1]
Barges: A in chamber 0, B in chamber 5, C in chamber 0, D in chamber 4
Passable gates (equal levels): 0(0-1), 1(1-2), 4(4-5), 5(5-6)
Your charters: C-West (now worth 10), D-East (now worth 6); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-West, A-East, B-West, B-East, C-East, D-West.
You have moved barges: C West x3, D East x2.
Opponent has moved barges: A West x3, B East x2, D West x1.
Chosen: Pass barge B East (chamber 5 -> 6) (root value 0.844). Top alternatives: Pass barge B East (chamber 5 -> 6) (v=0.94, n=117); Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 3->2) (v=0.915, n=106); Pass barge B West (chamber 5 -> 4) (v=0.904, n=104); Pass barge A East (chamber 0 -> 1) (v=0.882, n=93)

### game 9003, ply 12, player 0: swing +1.75 (vs_opponent_view)
Situation:
Action 13 of 24; Player 0 to move (you). You are Player 0. Your actions left: 6.
Chamber levels (0..6 west->east): [3,3,3,2,2,0,1]
Barges: A in chamber 2, B in chamber 5, C in chamber 2, D in chamber 5
Passable gates (equal levels): 0(0-1), 1(1-2), 3(3-4)
Your charters: C-West (now worth 6), D-East (now worth 8); your total now 14.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-West, A-East, B-West, B-East, C-East, D-West.
You have moved barges: C West x1, D East x2.
Opponent has moved barges: A West x1, B East x2.
Chosen: Pass barge C West (chamber 2 -> 1) (root value 0.864). Top alternatives: Pass barge C West (chamber 2 -> 1) (v=0.933, n=149); Moor (pass, change nothing) (v=0.923, n=142); Pass barge A West (chamber 2 -> 1) (v=0.898, n=128); Pump chamber 2 (chamber 2: 3->4, mirror chamber 4: 2->1) (v=0.898, n=127)

### game 9003, ply 13, player 1: swing +1.74 (vs_opponent_view)
Situation:
Action 14 of 24; Player 1 to move (you). You are Player 1. Your actions left: 6.
Chamber levels (0..6 west->east): [3,3,3,2,2,0,1]
Barges: A in chamber 2, B in chamber 5, C in chamber 1, D in chamber 5
Passable gates (equal levels): 0(0-1), 1(1-2), 3(3-4)
Your charters: A-West (now worth 6), B-East (now worth 8); your total now 14.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-East, B-West, C-West, C-East, D-West, D-East.
You have moved barges: A West x1, B East x2.
Opponent has moved barges: C West x2, D East x2.
Chosen: Pass barge A West (chamber 2 -> 1) (root value 0.878). Top alternatives: Pass barge A West (chamber 2 -> 1) (v=0.938, n=129); Pump chamber 0 (chamber 0: 3->4, mirror chamber 6: 1->0) (v=0.937, n=127); Sluice gate 4 between chambers 4 and 5 (chamber 4: 2->1, chamber 5: 0->1) (v=0.899, n=109); Pump chamber 6 (chamber 6: 1->2, mirror chamber 0: 3->2) (v=0.875, n=104)

### game 9005, ply 12, player 0: swing +1.71 (vs_opponent_view)
Situation:
Action 13 of 24; Player 0 to move (you). You are Player 0. Your actions left: 6.
Chamber levels (0..6 west->east): [1,4,3,2,0,1,3]
Barges: A in chamber 6, B in chamber 1, C in chamber 2, D in chamber 4
Passable gates (equal levels): none
Your charters: B-West (now worth 8), D-East (now worth 6); your total now 14.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-West, A-East, B-East, C-West, C-East, D-West.
You have moved barges: B West x2, D East x1.
Opponent has moved barges: A East x3, C West x1.
Chosen: Sluice gate 3 between chambers 3 and 4 (chamber 3: 2->1, chamber 4: 0->1) (root value 0.732). Top alternatives: Sluice gate 3 between chambers 3 and 4 (chamber 3: 2->1, chamber 4: 0->1) (v=0.764, n=148); Sluice gate 5 between chambers 5 and 6 (chamber 6: 3->2, chamber 5: 1->2) (v=0.759, n=145); Pump chamber 6 (chamber 6: 3->4, mirror chamber 0: 1->0) (v=0.762, n=143); Pump chamber 4 (chamber 4: 0->1, mirror chamber 2: 3->2) (v=0.75, n=136)

### game 9005, ply 13, player 1: swing +1.71 (vs_opponent_view)
Situation:
Action 14 of 24; Player 1 to move (you). You are Player 1. Your actions left: 6.
Chamber levels (0..6 west->east): [1,4,3,1,1,1,3]
Barges: A in chamber 6, B in chamber 1, C in chamber 2, D in chamber 4
Passable gates (equal levels): 3(3-4), 4(4-5)
Your charters: A-East (now worth 10), C-West (now worth 6); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-West, B-West, B-East, C-East, D-West, D-East.
You have moved barges: A East x3, C West x1.
Opponent has moved barges: B West x2, D East x1.
Chosen: Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 4->3) (root value 0.975). Top alternatives: Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 4->3) (v=1.0, n=99); Pass barge D West (chamber 4 -> 3) (v=1.0, n=99); Pump chamber 0 (chamber 0: 1->2, mirror chamber 6: 3->2) (v=0.989, n=95); Pump chamber 2 (chamber 2: 3->4, mirror chamber 4: 1->0) (v=0.978, n=91)

### game 9005, ply 11, player 1: swing +1.69 (vs_opponent_view)
Situation:
Action 12 of 24; Player 1 to move (you). You are Player 1. Your actions left: 7.
Chamber levels (0..6 west->east): [2,4,3,2,0,1,2]
Barges: A in chamber 6, B in chamber 1, C in chamber 2, D in chamber 4
Passable gates (equal levels): none
Your charters: A-East (now worth 10), C-West (now worth 6); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-West, B-West, B-East, C-East, D-West, D-East.
You have moved barges: A East x3, C West x1.
Opponent has moved barges: B West x2, D East x1.
Chosen: Pump chamber 6 (chamber 6: 2->3, mirror chamber 0: 2->1) (root value 0.979). Top alternatives: Pump chamber 6 (chamber 6: 2->3, mirror chamber 0: 2->1) (v=0.993, n=151); Sluice gate 3 between chambers 3 and 4 (chamber 3: 2->1, chamber 4: 0->1) (v=0.993, n=151); Pump chamber 0 (chamber 0: 2->3, mirror chamber 6: 2->1) (v=0.979, n=142); Pump chamber 4 (chamber 4: 0->1, mirror chamber 2: 3->2) (v=0.979, n=142)

### game 9007, ply 22, player 0: swing +1.67 (vs_opponent_view)
Situation:
Action 23 of 24; Player 0 to move (you). You are Player 0. Your actions left: 1.
Chamber levels (0..6 west->east): [3,2,1,2,2,2,2]
Barges: A in chamber 6, B in chamber 2, C in chamber 3, D in chamber 6
Passable gates (equal levels): 3(3-4), 4(4-5), 5(5-6)
Your charters: B-West (now worth 6), D-East (now worth 10); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-West, A-East, B-East, C-West, C-East, D-West.
You have moved barges: A West x2, D East x3.
Opponent has moved barges: A East x5, B West x1.
Chosen: Pass barge A West (chamber 6 -> 5) (root value 0.955). Top alternatives: Pass barge A West (chamber 6 -> 5) (v=1.0, n=120); Pump chamber 5 (chamber 5: 2->3, mirror chamber 1: 2->1) (v=0.991, n=116); Pump chamber 0 (chamber 0: 3->4, mirror chamber 6: 2->1) (v=0.991, n=115); Pump chamber 1 (chamber 1: 2->3, mirror chamber 5: 2->1) (v=0.972, n=107)

### game 9005, ply 17, player 1: swing +1.67 (vs_opponent_view)
Situation:
Action 18 of 24; Player 1 to move (you). You are Player 1. Your actions left: 4.
Chamber levels (0..6 west->east): [0,4,3,1,1,1,4]
Barges: A in chamber 6, B in chamber 1, C in chamber 2, D in chamber 5
Passable gates (equal levels): 3(3-4), 4(4-5)
Your charters: A-East (now worth 10), C-West (now worth 6); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-West, B-West, B-East, C-East, D-West, D-East.
You have moved barges: A East x3, C West x1.
Opponent has moved barges: B West x2, D East x2.
Chosen: Pump chamber 2 (chamber 2: 3->4, mirror chamber 4: 1->0) (root value 0.99). Top alternatives: Pump chamber 2 (chamber 2: 3->4, mirror chamber 4: 1->0) (v=1.0, n=115); Pump chamber 4 (chamber 4: 1->2, mirror chamber 2: 3->2) (v=1.0, n=115); Sluice gate 2 between chambers 2 and 3 (chamber 2: 3->2, chamber 3: 1->2) (v=1.0, n=115); Pass barge D West (chamber 5 -> 4) (v=1.0, n=115)

### game 9010, ply 20, player 0: swing +1.67 (vs_opponent_view)
Situation:
Action 21 of 24; Player 0 to move (you). You are Player 0. Your actions left: 2.
Chamber levels (0..6 west->east): [2,2,2,2,3,1,2]
Barges: A in chamber 3, B in chamber 0, C in chamber 1, D in chamber 1
Passable gates (equal levels): 0(0-1), 1(1-2), 2(2-3)
Your charters: A-West (now worth 4), B-West (now worth 10); your total now 14.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-East, B-East, C-West, C-East, D-West, D-East.
You have moved barges: A West x1, B West x5, D East x2.
Opponent has moved barges: A East x1, B East x2, C West x2, D West x4.
Chosen: Pass barge C East (chamber 1 -> 2) (root value 0.833). Top alternatives: Pass barge C East (chamber 1 -> 2) (v=0.944, n=107); Pass barge D East (chamber 1 -> 2) (v=0.918, n=97); Pump chamber 0 (chamber 0: 2->3, mirror chamber 6: 2->1) (v=0.903, n=93); Pump chamber 1 (chamber 1: 2->3, mirror chamber 5: 1->0) (v=0.882, n=85)

### game 9005, ply 16, player 0: swing +1.66 (vs_opponent_view)
Situation:
Action 17 of 24; Player 0 to move (you). You are Player 0. Your actions left: 4.
Chamber levels (0..6 west->east): [0,4,3,1,1,1,4]
Barges: A in chamber 6, B in chamber 1, C in chamber 2, D in chamber 4
Passable gates (equal levels): 3(3-4), 4(4-5)
Your charters: B-West (now worth 8), D-East (now worth 6); your total now 14.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-West, A-East, B-East, C-West, C-East, D-West.
You have moved barges: B West x2, D East x1.
Opponent has moved barges: A East x3, C West x1.
Chosen: Pass barge D East (chamber 4 -> 5) (root value 0.677). Top alternatives: Pass barge D East (chamber 4 -> 5) (v=0.806, n=180); Pump chamber 4 (chamber 4: 1->2, mirror chamber 2: 3->2) (v=0.765, n=153); Sluice gate 2 between chambers 2 and 3 (chamber 2: 3->2, chamber 3: 1->2) (v=0.702, n=114); Sluice gate 5 between chambers 5 and 6 (chamber 6: 4->3, chamber 5: 1->2) (v=0.676, n=105)

## Example complete games (move list with values)
### game 9000 result [1.0, -1.0]
 0 P0: Moor (pass, change nothing)  (v=-0.121)
 1 P1: Pump chamber 4 (chamber 4: 3->4, mirror chamber 2: 1->0)  (v=0.117)
 2 P0: Moor (pass, change nothing)  (v=-0.123)
 3 P1: Sluice gate 3 between chambers 3 and 4 (chamber 4: 4->3, chamber 3: 2->3)  (v=0.133)
 4 P0: Pass barge C East (chamber 3 -> 4)  (v=-0.116)
 5 P1: Pass barge A East (chamber 3 -> 4)  (v=0.115)
 6 P0: Sluice gate 4 between chambers 4 and 5 (chamber 4: 3->2, chamber 5: 1->2)  (v=0.221)
 7 P1: Pass barge A East (chamber 4 -> 5)  (v=0.241)
 8 P0: Pass barge C East (chamber 4 -> 5)  (v=0.343)
 9 P1: Pass barge A East (chamber 5 -> 6)  (v=0.356)
10 P0: Pass barge C East (chamber 5 -> 6)  (v=0.519)
11 P1: Pass barge C West (chamber 6 -> 5)  (v=0.409)
12 P0: Pump chamber 2 (chamber 2: 0->1, mirror chamber 4: 2->1)  (v=0.523)
13 P1: Pump chamber 1 (chamber 1: 3->4, mirror chamber 5: 2->1)  (v=0.487)
14 P0: Pump chamber 2 (chamber 2: 1->2, mirror chamber 4: 1->0)  (v=0.428)
15 P1: Sluice gate 1 between chambers 1 and 2 (chamber 1: 4->3, chamber 2: 2->3)  (v=0.577)
16 P0: Pass barge B West (chamber 3 -> 2)  (v=0.576)
17 P1: Pump chamber 1 (chamber 1: 3->4, mirror chamber 5: 1->0)  (v=0.518)
18 P0: Pump chamber 5 (chamber 5: 0->1, mirror chamber 1: 4->3)  (v=0.622)
19 P1: Pump chamber 1 (chamber 1: 3->4, mirror chamber 5: 1->0)  (v=0.566)
20 P0: Sluice gate 3 between chambers 3 and 4 (chamber 3: 3->2, chamber 4: 0->1)  (v=0.637)
21 P1: Moor (pass, change nothing)  (v=0.619)
22 P0: Pump chamber 6 (chamber 6: 2->3, mirror chamber 0: 2->1)  (v=0.716)
23 P1: Sluice gate 0 between chambers 0 and 1 (chamber 1: 4->3, chamber 0: 1->2)  (v=0.578)
Final position:
history=[2, 5, 0, 1, 20, 3, 20, 9, 17, 13, 10, 13, 17, 13, 17, 16, 2, 1, 2, 7, 14, 1, 4, 1, 9, 20, 5, 6]
P0 view:
Game over.
Chamber levels (0..6 west->east): [2,3,3,2,1,0,3]
Barges: A in chamber 6, B in chamber 2, C in chamber 5, D in chamber 3
Passable gates (equal levels): 1(1-2)
Your charters: B-West (now worth 6), C-East (now worth 8); your total now 14.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-West, A-East, B-East, C-West, D-West, D-East.
You have moved barges: B West x1, C East x3.
Opponent has moved barges: A East x3, C West x1.
P1 view:
Game over.
Chamber levels (0..6 west->east): [2,3,3,2,1,0,3]
Barges: A in chamber 6, B in chamber 2, C in chamber 5, D in chamber 3
Passable gates (equal levels): 1(1-2)
Your charters: A-West (now worth 0), A-East (now worth 10); your total now 10.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): B-West, B-East, C-West, C-East, D-West, D-East.
You have moved barges: A East x3, C West x1.
Opponent has moved barges: B West x1, C East x3.

### game 9001 result [1.0, -1.0]
 0 P0: Sluice gate 1 between chambers 1 and 2 (chamber 1: 3->2, chamber 2: 1->2)  (v=-0.111)
 1 P1: Pump chamber 2 (chamber 2: 2->3, mirror chamber 4: 3->2)  (v=0.15)
 2 P0: Pump chamber 4 (chamber 4: 2->3, mirror chamber 2: 3->2)  (v=-0.206)
 3 P1: Pass barge A West (chamber 3 -> 2)  (v=0.066)
 4 P0: Pass barge A West (chamber 2 -> 1)  (v=0.511)
 5 P1: Pump chamber 2 (chamber 2: 2->3, mirror chamber 4: 3->2)  (v=0.005)
 6 P0: Pump chamber 2 (chamber 2: 3->4, mirror chamber 4: 2->1)  (v=0.669)
 7 P1: Pass barge A West (chamber 1 -> 0)  (v=0.0)
 8 P0: Sluice gate 1 between chambers 1 and 2 (chamber 2: 4->3, chamber 1: 2->3)  (v=0.896)
 9 P1: Pump chamber 1 (chamber 1: 3->4, mirror chamber 5: 1->0)  (v=-0.039)
10 P0: Pump chamber 6 (chamber 6: 2->3, mirror chamber 0: 2->1)  (v=0.958)
11 P1: Pump chamber 6 (chamber 6: 3->4, mirror chamber 0: 1->0)  (v=-0.039)
12 P0: Sluice gate 5 between chambers 5 and 6 (chamber 6: 4->3, chamber 5: 0->1)  (v=0.976)
13 P1: Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 4->3)  (v=-0.022)
14 P0: Pump chamber 0 (chamber 0: 0->1, mirror chamber 6: 3->2)  (v=0.964)
15 P1: Sluice gate 0 between chambers 0 and 1 (chamber 1: 3->2, chamber 0: 1->2)  (v=0.013)
16 P0: Pump chamber 0 (chamber 0: 2->3, mirror chamber 6: 2->1)  (v=0.968)
17 P1: Moor (pass, change nothing)  (v=-0.036)
18 P0: Pump chamber 5 (chamber 5: 2->3, mirror chamber 1: 2->1)  (v=0.986)
19 P1: Moor (pass, change nothing)  (v=-0.003)
20 P0: Pump chamber 0 (chamber 0: 3->4, mirror chamber 6: 1->0)  (v=1.0)
21 P1: Moor (pass, change nothing)  (v=-0.013)
22 P0: Pump chamber 1 (chamber 1: 1->2, mirror chamber 5: 3->2)  (v=1.0)
23 P1: Pump chamber 4 (chamber 4: 1->2, mirror chamber 2: 3->2)  (v=-0.107)
Final position:
history=[0, 2, 5, 4, 7, 2, 3, 12, 12, 2, 2, 12, 7, 1, 5, 5, 11, 4, 0, 6, 0, 20, 4, 20, 0, 20, 1, 3]
P0 view:
Game over.
Chamber levels (0..6 west->east): [4,2,2,2,2,2,0]
Barges: A in chamber 0, B in chamber 3, C in chamber 3, D in chamber 3
Passable gates (equal levels): 1(1-2), 2(2-3), 3(3-4), 4(4-5)
Your charters: A-West (now worth 10), B-West (now worth 4); your total now 14.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-East, B-East, C-West, C-East, D-West, D-East.
You have moved barges: A West x1.
Opponent has moved barges: A West x2.
P1 view:
Game over.
Chamber levels (0..6 west->east): [4,2,2,2,2,2,0]
Barges: A in chamber 0, B in chamber 3, C in chamber 3, D in chamber 3
Passable gates (equal levels): 1(1-2), 2(2-3), 3(3-4), 4(4-5)
Your charters: C-East (now worth 4), C-West (now worth 4); your total now 8.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-West, A-East, B-West, B-East, D-West, D-East.
You have moved barges: A West x2.
Opponent has moved barges: A West x1.

### game 9002 result [-1.0, 1.0]
 0 P0: Pump chamber 2 (chamber 2: 1->2, mirror chamber 4: 3->2)  (v=-0.136)
 1 P1: Pass barge A West (chamber 3 -> 2)  (v=0.109)
 2 P0: Pump chamber 2 (chamber 2: 2->3, mirror chamber 4: 2->1)  (v=-0.16)
 3 P1: Pass barge A West (chamber 2 -> 1)  (v=0.648)
 4 P0: Pump chamber 1 (chamber 1: 3->4, mirror chamber 5: 1->0)  (v=-0.165)
 5 P1: Pump chamber 0 (chamber 0: 2->3, mirror chamber 6: 2->1)  (v=0.895)
 6 P0: Pump chamber 6 (chamber 6: 1->2, mirror chamber 0: 3->2)  (v=-0.19)
 7 P1: Pump chamber 6 (chamber 6: 2->3, mirror chamber 0: 2->1)  (v=0.881)
 8 P0: Pump chamber 0 (chamber 0: 1->2, mirror chamber 6: 3->2)  (v=-0.214)
 9 P1: Pump chamber 5 (chamber 5: 0->1, mirror chamber 1: 4->3)  (v=0.91)
10 P0: Pump chamber 0 (chamber 0: 2->3, mirror chamber 6: 2->1)  (v=-0.172)
11 P1: Pass barge A West (chamber 1 -> 0)  (v=0.908)
12 P0: Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 3->2)  (v=-0.177)
13 P1: Pump chamber 0 (chamber 0: 3->4, mirror chamber 6: 1->0)  (v=0.989)
14 P0: Pump chamber 6 (chamber 6: 0->1, mirror chamber 0: 4->3)  (v=-0.184)
15 P1: Pump chamber 0 (chamber 0: 3->4, mirror chamber 6: 1->0)  (v=0.985)
16 P0: Pump chamber 1 (chamber 1: 2->3, mirror chamber 5: 2->1)  (v=-0.221)
17 P1: Pump chamber 1 (chamber 1: 3->4, mirror chamber 5: 1->0)  (v=0.996)
18 P0: Pump chamber 4 (chamber 4: 1->2, mirror chamber 2: 3->2)  (v=-0.185)
19 P1: Pump chamber 2 (chamber 2: 2->3, mirror chamber 4: 2->1)  (v=0.994)
20 P0: Pump chamber 2 (chamber 2: 3->4, mirror chamber 4: 1->0)  (v=-0.162)
21 P1: Pump chamber 4 (chamber 4: 0->1, mirror chamber 2: 4->3)  (v=1.0)
22 P0: Pump chamber 4 (chamber 4: 1->2, mirror chamber 2: 3->2)  (v=-0.042)
23 P1: Pass barge B West (chamber 3 -> 2)  (v=1.0)
Final position:
history=[2, 3, 0, 4, 2, 12, 2, 12, 1, 0, 5, 5, 0, 4, 0, 12, 4, 0, 5, 0, 1, 1, 3, 2, 2, 3, 3, 14]
P0 view:
Game over.
Chamber levels (0..6 west->east): [4,4,2,2,2,0,0]
Barges: A in chamber 0, B in chamber 2, C in chamber 3, D in chamber 3
Passable gates (equal levels): 0(0-1), 2(2-3), 3(3-4), 5(5-6)
Your charters: B-West (now worth 6), B-East (now worth 2); your total now 8.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-West, A-East, C-West, C-East, D-West, D-East.
You have moved barges: none.
Opponent has moved barges: A West x3, B West x1.
P1 view:
Game over.
Chamber levels (0..6 west->east): [4,4,2,2,2,0,0]
Barges: A in chamber 0, B in chamber 2, C in chamber 3, D in chamber 3
Passable gates (equal levels): 0(0-1), 2(2-3), 3(3-4), 5(5-6)
Your charters: A-West (now worth 10), C-West (now worth 4); your total now 14.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Opponent holds 2 of these 6 charters (unknown which): A-East, B-West, B-East, C-East, D-West, D-East.
You have moved barges: A West x3, B West x1.
Opponent has moved barges: none.

