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
12 games of the strongest agent against itself. Seat-0 wins 1, draws 9, seat-1 wins 2. Mean decisions per game: 24.0.

## Most frequent moves by phase (move description: count)
- opening: Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 3->2): 9, Pump chamber 2 (chamber 2: 2->3, mirror chamber 4: 3->2): 9, Moor (pass, change nothing): 7, Pump chamber 4 (chamber 4: 2->3, mirror chamber 2: 3->2): 7, Pump chamber 4 (chamber 4: 3->4, mirror chamber 2: 1->0): 6, Sluice gate 1 between chambers 1 and 2 (chamber 1: 3->2, chamber 2: 1->2): 5, Pump chamber 6 (chamber 6: 2->3, mirror chamber 0: 2->1): 4, Pass barge B West (chamber 3 -> 2): 4, Pass barge A West (chamber 3 -> 2): 4, Pass barge C West (chamber 3 -> 2): 4, Pump chamber 0 (chamber 0: 2->3, mirror chamber 6: 2->1): 4, Pump chamber 5 (chamber 5: 2->3, mirror chamber 1: 2->1): 3
- middlegame: Pump chamber 2 (chamber 2: 2->3, mirror chamber 4: 3->2): 9, Pump chamber 4 (chamber 4: 2->3, mirror chamber 2: 3->2): 7, Moor (pass, change nothing): 6, Pump chamber 0 (chamber 0: 2->3, mirror chamber 6: 2->1): 5, Pump chamber 6 (chamber 6: 1->2, mirror chamber 0: 3->2): 5, Pump chamber 4 (chamber 4: 3->4, mirror chamber 2: 1->0): 4, Sluice gate 3 between chambers 3 and 4 (chamber 4: 4->3, chamber 3: 2->3): 3, Pump chamber 6 (chamber 6: 3->4, mirror chamber 0: 1->0): 2, Pump chamber 0 (chamber 0: 1->2, mirror chamber 6: 3->2): 2, Pump chamber 0 (chamber 0: 3->4, mirror chamber 6: 1->0): 2, Pump chamber 6 (chamber 6: 0->1, mirror chamber 0: 4->3): 2, Pass barge A West (chamber 2 -> 1): 2
- endgame: Moor (pass, change nothing): 15, Pump chamber 0 (chamber 0: 2->3, mirror chamber 6: 2->1): 6, Pump chamber 4 (chamber 4: 2->3, mirror chamber 2: 3->2): 6, Pump chamber 2 (chamber 2: 2->3, mirror chamber 4: 3->2): 5, Pump chamber 2 (chamber 2: 3->4, mirror chamber 4: 2->1): 4, Pump chamber 4 (chamber 4: 3->4, mirror chamber 2: 1->0): 3, Pump chamber 0 (chamber 0: 0->1, mirror chamber 6: 3->2): 3, Pump chamber 4 (chamber 4: 1->2, mirror chamber 2: 4->3): 3, Pump chamber 0 (chamber 0: 3->4, mirror chamber 6: 1->0): 2, Pump chamber 2 (chamber 2: 0->1, mirror chamber 4: 4->3): 2, Pump chamber 1 (chamber 1: 2->3, mirror chamber 5: 1->0): 2, Pump chamber 0 (chamber 0: 0->1, mirror chamber 6: 2->1): 2

## Critical moments (largest value swings), with the mover's view
### game 9010, ply 21, player 1: swing +1.81 (vs_opponent_view)
Situation:
Action 22 of 24; Player 1 to move (you). You are Player 1. Your actions left: 2.
Chamber levels (0..6 west->east): [1,3,4,2,1,1,2]
Barges: A in chamber 2, B in chamber 1, C in chamber 0, D in chamber 2
Passable gates (equal levels): 4(4-5)
Your charters: D-West (now worth 6), C-West (now worth 10); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Pump chamber 4 (chamber 4: 1->2, mirror chamber 2: 4->3) (root value 0.981). Top alternatives: Pump chamber 4 (chamber 4: 1->2, mirror chamber 2: 4->3) (v=0.991, n=160); Moor (pass, change nothing) (v=0.987, n=141); Pump chamber 6 (chamber 6: 2->3, mirror chamber 0: 1->0) (v=0.987, n=138); Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 3->2) (v=0.984, n=132)

### game 9010, ply 22, player 0: swing +1.81 (vs_opponent_view)
Situation:
Action 23 of 24; Player 0 to move (you). You are Player 0. Your actions left: 1.
Chamber levels (0..6 west->east): [1,3,3,2,2,1,2]
Barges: A in chamber 2, B in chamber 1, C in chamber 0, D in chamber 2
Passable gates (equal levels): 1(1-2), 3(3-4)
Your charters: A-West (now worth 6), B-West (now worth 8); your total now 14.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Pass barge A West (chamber 2 -> 1) (root value 0.831). Top alternatives: Pass barge A West (chamber 2 -> 1) (v=0.852, n=567); Sluice gate 0 between chambers 0 and 1 (chamber 1: 3->2, chamber 0: 1->2) (v=0.859, n=234); Pump chamber 1 (chamber 1: 3->4, mirror chamber 5: 1->0) (v=0.833, n=96); Pass barge D West (chamber 2 -> 1) (v=0.743, n=54)

### game 9010, ply 20, player 0: swing +1.81 (vs_opponent_view)
Situation:
Action 21 of 24; Player 0 to move (you). You are Player 0. Your actions left: 2.
Chamber levels (0..6 west->east): [0,3,4,2,1,1,3]
Barges: A in chamber 2, B in chamber 1, C in chamber 0, D in chamber 2
Passable gates (equal levels): 4(4-5)
Your charters: A-West (now worth 6), B-West (now worth 8); your total now 14.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Pump chamber 0 (chamber 0: 0->1, mirror chamber 6: 3->2) (root value 0.831). Top alternatives: Pump chamber 0 (chamber 0: 0->1, mirror chamber 6: 3->2) (v=0.862, n=362); Sluice gate 0 between chambers 0 and 1 (chamber 1: 3->2, chamber 0: 0->1) (v=0.858, n=272); Sluice gate 5 between chambers 5 and 6 (chamber 6: 3->2, chamber 5: 1->2) (v=0.838, n=139); Moor (pass, change nothing) (v=0.803, n=83)

### game 9010, ply 23, player 1: swing +1.80 (vs_opponent_view)
Situation:
Action 24 of 24; Player 1 to move (you). You are Player 1. Your actions left: 1.
Chamber levels (0..6 west->east): [1,3,3,2,2,1,2]
Barges: A in chamber 1, B in chamber 1, C in chamber 0, D in chamber 2
Passable gates (equal levels): 1(1-2), 3(3-4)
Your charters: D-West (now worth 6), C-West (now worth 10); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Pass barge B East (chamber 1 -> 2) (root value 0.971). Top alternatives: Pass barge B East (chamber 1 -> 2) (v=0.99, n=148); Pass barge A East (chamber 1 -> 2) (v=0.986, n=129); Pass barge D West (chamber 2 -> 1) (v=0.98, n=109); Pump chamber 0 (chamber 0: 1->2, mirror chamber 6: 2->1) (v=0.977, n=102)

### game 9010, ply 19, player 1: swing +1.78 (vs_opponent_view)
Situation:
Action 20 of 24; Player 1 to move (you). You are Player 1. Your actions left: 3.
Chamber levels (0..6 west->east): [1,3,4,2,1,1,2]
Barges: A in chamber 2, B in chamber 1, C in chamber 0, D in chamber 2
Passable gates (equal levels): 4(4-5)
Your charters: D-West (now worth 6), C-West (now worth 10); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Pump chamber 6 (chamber 6: 2->3, mirror chamber 0: 1->0) (root value 0.976). Top alternatives: Pump chamber 6 (chamber 6: 2->3, mirror chamber 0: 1->0) (v=0.985, n=154); Pump chamber 0 (chamber 0: 1->2, mirror chamber 6: 2->1) (v=0.983, n=143); Pump chamber 4 (chamber 4: 1->2, mirror chamber 2: 4->3) (v=0.981, n=137); Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 3->2) (v=0.98, n=135)

### game 9010, ply 17, player 1: swing +1.77 (vs_opponent_view)
Situation:
Action 18 of 24; Player 1 to move (you). You are Player 1. Your actions left: 4.
Chamber levels (0..6 west->east): [1,3,4,2,1,0,3]
Barges: A in chamber 2, B in chamber 1, C in chamber 0, D in chamber 2
Passable gates (equal levels): none
Your charters: D-West (now worth 6), C-West (now worth 10); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Sluice gate 5 between chambers 5 and 6 (chamber 6: 3->2, chamber 5: 0->1) (root value 0.964). Top alternatives: Sluice gate 5 between chambers 5 and 6 (chamber 6: 3->2, chamber 5: 0->1) (v=0.988, n=243); Pump chamber 6 (chamber 6: 3->4, mirror chamber 0: 1->0) (v=0.981, n=187); Pump chamber 4 (chamber 4: 1->2, mirror chamber 2: 4->3) (v=0.971, n=140); Pump chamber 0 (chamber 0: 1->2, mirror chamber 6: 3->2) (v=0.962, n=116)

### game 9010, ply 16, player 0: swing +1.77 (vs_opponent_view)
Situation:
Action 17 of 24; Player 0 to move (you). You are Player 0. Your actions left: 4.
Chamber levels (0..6 west->east): [2,3,4,2,1,0,2]
Barges: A in chamber 2, B in chamber 1, C in chamber 0, D in chamber 2
Passable gates (equal levels): none
Your charters: A-West (now worth 6), B-West (now worth 8); your total now 14.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Pump chamber 6 (chamber 6: 2->3, mirror chamber 0: 2->1) (root value 0.805). Top alternatives: Pump chamber 6 (chamber 6: 2->3, mirror chamber 0: 2->1) (v=0.839, n=518); Moor (pass, change nothing) (v=0.83, n=308); Pump chamber 0 (chamber 0: 2->3, mirror chamber 6: 2->1) (v=0.756, n=66); Pump chamber 4 (chamber 4: 1->2, mirror chamber 2: 4->3) (v=0.652, n=34)

### game 9010, ply 18, player 0: swing +1.76 (vs_opponent_view)
Situation:
Action 19 of 24; Player 0 to move (you). You are Player 0. Your actions left: 3.
Chamber levels (0..6 west->east): [1,3,4,2,1,1,2]
Barges: A in chamber 2, B in chamber 1, C in chamber 0, D in chamber 2
Passable gates (equal levels): 4(4-5)
Your charters: A-West (now worth 6), B-West (now worth 8); your total now 14.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Moor (pass, change nothing) (root value 0.8). Top alternatives: Moor (pass, change nothing) (v=0.827, n=335); Pump chamber 0 (chamber 0: 1->2, mirror chamber 6: 2->1) (v=0.819, n=221); Sluice gate 0 between chambers 0 and 1 (chamber 1: 3->2, chamber 0: 1->2) (v=0.802, n=157); Pump chamber 6 (chamber 6: 2->3, mirror chamber 0: 1->0) (v=0.824, n=94)

### game 9010, ply 15, player 1: swing +1.76 (vs_opponent_view)
Situation:
Action 16 of 24; Player 1 to move (you). You are Player 1. Your actions left: 5.
Chamber levels (0..6 west->east): [3,3,4,2,1,0,1]
Barges: A in chamber 2, B in chamber 1, C in chamber 0, D in chamber 2
Passable gates (equal levels): 0(0-1)
Your charters: D-West (now worth 6), C-West (now worth 10); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Pump chamber 6 (chamber 6: 1->2, mirror chamber 0: 3->2) (root value 0.964). Top alternatives: Pump chamber 6 (chamber 6: 1->2, mirror chamber 0: 3->2) (v=0.983, n=231); Pump chamber 0 (chamber 0: 3->4, mirror chamber 6: 1->0) (v=0.982, n=222); Pump chamber 4 (chamber 4: 1->2, mirror chamber 2: 4->3) (v=0.96, n=157); Pump chamber 5 (chamber 5: 0->1, mirror chamber 1: 3->2) (v=0.96, n=131)

### game 9010, ply 14, player 0: swing +1.73 (vs_opponent_view)
Situation:
Action 15 of 24; Player 0 to move (you). You are Player 0. Your actions left: 5.
Chamber levels (0..6 west->east): [3,2,4,2,1,1,1]
Barges: A in chamber 2, B in chamber 1, C in chamber 0, D in chamber 2
Passable gates (equal levels): 4(4-5), 5(5-6)
Your charters: A-West (now worth 6), B-West (now worth 8); your total now 14.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Pump chamber 1 (chamber 1: 2->3, mirror chamber 5: 1->0) (root value 0.8). Top alternatives: Pump chamber 1 (chamber 1: 2->3, mirror chamber 5: 1->0) (v=0.835, n=532); Pump chamber 6 (chamber 6: 1->2, mirror chamber 0: 3->2) (v=0.812, n=178); Moor (pass, change nothing) (v=0.772, n=90); Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 2->1) (v=0.762, n=78)

### game 9010, ply 12, player 0: swing +1.71 (vs_opponent_view)
Situation:
Action 13 of 24; Player 0 to move (you). You are Player 0. Your actions left: 6.
Chamber levels (0..6 west->east): [3,2,3,2,2,1,1]
Barges: A in chamber 2, B in chamber 1, C in chamber 0, D in chamber 2
Passable gates (equal levels): 3(3-4), 5(5-6)
Your charters: A-West (now worth 6), B-West (now worth 8); your total now 14.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Pump chamber 2 (chamber 2: 3->4, mirror chamber 4: 2->1) (root value 0.772). Top alternatives: Pump chamber 2 (chamber 2: 3->4, mirror chamber 4: 2->1) (v=0.812, n=727); Moor (pass, change nothing) (v=0.762, n=122); Pump chamber 1 (chamber 1: 2->3, mirror chamber 5: 1->0) (v=0.679, n=54); Pump chamber 0 (chamber 0: 3->4, mirror chamber 6: 1->0) (v=0.609, n=32)

### game 9010, ply 13, player 1: swing +1.70 (vs_opponent_view)
Situation:
Action 14 of 24; Player 1 to move (you). You are Player 1. Your actions left: 6.
Chamber levels (0..6 west->east): [3,2,4,2,1,1,1]
Barges: A in chamber 2, B in chamber 1, C in chamber 0, D in chamber 2
Passable gates (equal levels): 4(4-5), 5(5-6)
Your charters: D-West (now worth 6), C-West (now worth 10); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Moor (pass, change nothing) (root value 0.93). Top alternatives: Moor (pass, change nothing) (v=0.95, n=209); Pump chamber 0 (chamber 0: 3->4, mirror chamber 6: 1->0) (v=0.947, n=182); Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 2->1) (v=0.933, n=129); Pump chamber 1 (chamber 1: 2->3, mirror chamber 5: 1->0) (v=0.935, n=121)

### game 9010, ply 9, player 1: swing +1.68 (vs_opponent_view)
Situation:
Action 10 of 24; Player 1 to move (you). You are Player 1. Your actions left: 8.
Chamber levels (0..6 west->east): [2,2,3,2,2,1,2]
Barges: A in chamber 2, B in chamber 1, C in chamber 0, D in chamber 2
Passable gates (equal levels): 0(0-1), 3(3-4)
Your charters: D-West (now worth 6), C-West (now worth 10); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Pump chamber 0 (chamber 0: 2->3, mirror chamber 6: 2->1) (root value 0.923). Top alternatives: Pump chamber 0 (chamber 0: 2->3, mirror chamber 6: 2->1) (v=0.946, n=197); Pump chamber 1 (chamber 1: 2->3, mirror chamber 5: 1->0) (v=0.936, n=192); Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 2->1) (v=0.935, n=177); Pump chamber 2 (chamber 2: 3->4, mirror chamber 4: 2->1) (v=0.922, n=116)

### game 9010, ply 11, player 1: swing +1.67 (vs_opponent_view)
Situation:
Action 12 of 24; Player 1 to move (you). You are Player 1. Your actions left: 7.
Chamber levels (0..6 west->east): [4,2,3,2,2,1,0]
Barges: A in chamber 2, B in chamber 1, C in chamber 0, D in chamber 2
Passable gates (equal levels): 3(3-4)
Your charters: D-West (now worth 6), C-West (now worth 10); your total now 16.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Pump chamber 6 (chamber 6: 0->1, mirror chamber 0: 4->3) (root value 0.941). Top alternatives: Pump chamber 6 (chamber 6: 0->1, mirror chamber 0: 4->3) (v=0.964, n=239); Moor (pass, change nothing) (v=0.95, n=174); Pump chamber 1 (chamber 1: 2->3, mirror chamber 5: 1->0) (v=0.946, n=139); Sluice gate 0 between chambers 0 and 1 (chamber 0: 4->3, chamber 1: 2->3) (v=0.932, n=135)

### game 9010, ply 10, player 0: swing +1.65 (vs_opponent_view)
Situation:
Action 11 of 24; Player 0 to move (you). You are Player 0. Your actions left: 7.
Chamber levels (0..6 west->east): [3,2,3,2,2,1,1]
Barges: A in chamber 2, B in chamber 1, C in chamber 0, D in chamber 2
Passable gates (equal levels): 3(3-4), 5(5-6)
Your charters: A-West (now worth 6), B-West (now worth 8); your total now 14.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Pump chamber 0 (chamber 0: 3->4, mirror chamber 6: 1->0) (root value 0.727). Top alternatives: Pump chamber 0 (chamber 0: 3->4, mirror chamber 6: 1->0) (v=0.746, n=311); Moor (pass, change nothing) (v=0.761, n=245); Pump chamber 2 (chamber 2: 3->4, mirror chamber 4: 2->1) (v=0.738, n=229); Pump chamber 1 (chamber 1: 2->3, mirror chamber 5: 1->0) (v=0.703, n=102)

### game 9007, ply 22, player 0: swing +1.57 (vs_opponent_view)
Situation:
Action 23 of 24; Player 0 to move (you). You are Player 0. Your actions left: 1.
Chamber levels (0..6 west->east): [2,3,1,2,4,0,2]
Barges: A in chamber 5, B in chamber 3, C in chamber 3, D in chamber 5
Passable gates (equal levels): none
Your charters: B-West (now worth 4), D-East (now worth 8); your total now 12.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Sluice gate 4 between chambers 4 and 5 (chamber 4: 4->3, chamber 5: 0->1) (root value 0.781). Top alternatives: Sluice gate 4 between chambers 4 and 5 (chamber 4: 4->3, chamber 5: 0->1) (v=0.811, n=341); Pump chamber 0 (chamber 0: 2->3, mirror chamber 6: 2->1) (v=0.816, n=250); Pump chamber 2 (chamber 2: 1->2, mirror chamber 4: 4->3) (v=0.765, n=91); Sluice gate 1 between chambers 1 and 2 (chamber 1: 3->2, chamber 2: 1->2) (v=0.765, n=86)

### game 9010, ply 8, player 0: swing +1.57 (vs_opponent_view)
Situation:
Action 9 of 24; Player 0 to move (you). You are Player 0. Your actions left: 8.
Chamber levels (0..6 west->east): [2,2,2,2,3,1,2]
Barges: A in chamber 2, B in chamber 1, C in chamber 0, D in chamber 2
Passable gates (equal levels): 0(0-1), 1(1-2), 2(2-3)
Your charters: A-West (now worth 6), B-West (now worth 8); your total now 14.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Pump chamber 2 (chamber 2: 2->3, mirror chamber 4: 3->2) (root value 0.76). Top alternatives: Pump chamber 2 (chamber 2: 2->3, mirror chamber 4: 3->2) (v=0.806, n=309); Pass barge A West (chamber 2 -> 1) (v=0.734, n=231); Pump chamber 4 (chamber 4: 3->4, mirror chamber 2: 2->1) (v=0.793, n=142); Pass barge B West (chamber 1 -> 0) (v=0.746, n=116)

### game 9007, ply 23, player 1: swing +1.56 (vs_opponent_view)
Situation:
Action 24 of 24; Player 1 to move (you). You are Player 1. Your actions left: 1.
Chamber levels (0..6 west->east): [2,3,1,2,3,1,2]
Barges: A in chamber 5, B in chamber 3, C in chamber 3, D in chamber 5
Passable gates (equal levels): none
Your charters: A-East (now worth 8), C-East (now worth 4); your total now 12.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Pump chamber 4 (chamber 4: 3->4, mirror chamber 2: 1->0) (root value 0.782). Top alternatives: Pump chamber 4 (chamber 4: 3->4, mirror chamber 2: 1->0) (v=0.807, n=225); Pump chamber 1 (chamber 1: 3->4, mirror chamber 5: 1->0) (v=0.802, n=189); Pump chamber 0 (chamber 0: 2->3, mirror chamber 6: 2->1) (v=0.792, n=155); Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 3->2) (v=0.792, n=136)

### game 9007, ply 21, player 1: swing +1.51 (vs_opponent_view)
Situation:
Action 22 of 24; Player 1 to move (you). You are Player 1. Your actions left: 2.
Chamber levels (0..6 west->east): [2,2,1,2,4,1,2]
Barges: A in chamber 5, B in chamber 3, C in chamber 3, D in chamber 5
Passable gates (equal levels): 0(0-1)
Your charters: A-East (now worth 8), C-East (now worth 4); your total now 12.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Pump chamber 1 (chamber 1: 2->3, mirror chamber 5: 1->0) (root value 0.787). Top alternatives: Pump chamber 1 (chamber 1: 2->3, mirror chamber 5: 1->0) (v=0.809, n=256); Pump chamber 6 (chamber 6: 2->3, mirror chamber 0: 2->1) (v=0.808, n=233); Sluice gate 4 between chambers 4 and 5 (chamber 4: 4->3, chamber 5: 1->2) (v=0.781, n=112); Moor (pass, change nothing) (v=0.784, n=110)

### game 9009, ply 22, player 0: swing +1.49 (vs_opponent_view)
Situation:
Action 23 of 24; Player 0 to move (you). You are Player 0. Your actions left: 1.
Chamber levels (0..6 west->east): [1,3,1,2,3,2,2]
Barges: A in chamber 3, B in chamber 2, C in chamber 2, D in chamber 3
Passable gates (equal levels): 5(5-6)
Your charters: B-West (now worth 6), A-East (now worth 4); your total now 10.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Pump chamber 5 (chamber 5: 2->3, mirror chamber 1: 3->2) (root value 0.73). Top alternatives: Pump chamber 5 (chamber 5: 2->3, mirror chamber 1: 3->2) (v=0.758, n=268); Pump chamber 4 (chamber 4: 3->4, mirror chamber 2: 1->0) (v=0.745, n=166); Pump chamber 1 (chamber 1: 3->4, mirror chamber 5: 2->1) (v=0.735, n=126); Sluice gate 0 between chambers 0 and 1 (chamber 1: 3->2, chamber 0: 1->2) (v=0.741, n=118)

### game 9009, ply 23, player 1: swing +1.48 (vs_opponent_view)
Situation:
Action 24 of 24; Player 1 to move (you). You are Player 1. Your actions left: 1.
Chamber levels (0..6 west->east): [1,2,1,2,3,3,2]
Barges: A in chamber 3, B in chamber 2, C in chamber 2, D in chamber 3
Passable gates (equal levels): 4(4-5)
Your charters: C-West (now worth 6), A-West (now worth 4); your total now 10.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Pump chamber 1 (chamber 1: 2->3, mirror chamber 5: 3->2) (root value 0.746). Top alternatives: Pump chamber 1 (chamber 1: 2->3, mirror chamber 5: 3->2) (v=0.778, n=332); Pump chamber 5 (chamber 5: 3->4, mirror chamber 1: 2->1) (v=0.748, n=163); Pump chamber 6 (chamber 6: 2->3, mirror chamber 0: 1->0) (v=0.749, n=156); Moor (pass, change nothing) (v=0.73, n=109)

### game 9004, ply 22, player 0: swing +1.47 (vs_opponent_view)
Situation:
Action 23 of 24; Player 0 to move (you). You are Player 0. Your actions left: 1.
Chamber levels (0..6 west->east): [2,1,1,2,3,4,1]
Barges: A in chamber 4, B in chamber 4, C in chamber 3, D in chamber 3
Passable gates (equal levels): 1(1-2)
Your charters: D-East (now worth 4), B-East (now worth 6); your total now 10.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Pump chamber 0 (chamber 0: 2->3, mirror chamber 6: 1->0) (root value 0.719). Top alternatives: Pump chamber 0 (chamber 0: 2->3, mirror chamber 6: 1->0) (v=0.754, n=539); Pump chamber 6 (chamber 6: 1->2, mirror chamber 0: 2->1) (v=0.744, n=290); Moor (pass, change nothing) (v=0.682, n=80); Sluice gate 5 between chambers 5 and 6 (chamber 5: 4->3, chamber 6: 1->2) (v=0.591, n=36)

### game 9007, ply 20, player 0: swing +1.47 (vs_opponent_view)
Situation:
Action 21 of 24; Player 0 to move (you). You are Player 0. Your actions left: 2.
Chamber levels (0..6 west->east): [2,2,1,2,4,1,2]
Barges: A in chamber 5, B in chamber 3, C in chamber 3, D in chamber 5
Passable gates (equal levels): 0(0-1)
Your charters: B-West (now worth 4), D-East (now worth 8); your total now 12.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Moor (pass, change nothing) (root value 0.725). Top alternatives: Moor (pass, change nothing) (v=0.752, n=338); Pump chamber 6 (chamber 6: 2->3, mirror chamber 0: 2->1) (v=0.772, n=162); Pump chamber 2 (chamber 2: 1->2, mirror chamber 4: 4->3) (v=0.725, n=148); Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 2->1) (v=0.712, n=100)

### game 9007, ply 17, player 1: swing +1.46 (vs_opponent_view)
Situation:
Action 18 of 24; Player 1 to move (you). You are Player 1. Your actions left: 4.
Chamber levels (0..6 west->east): [2,2,2,2,3,1,2]
Barges: A in chamber 5, B in chamber 3, C in chamber 3, D in chamber 5
Passable gates (equal levels): 0(0-1), 1(1-2), 2(2-3)
Your charters: A-East (now worth 8), C-East (now worth 4); your total now 12.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Pump chamber 2 (chamber 2: 2->3, mirror chamber 4: 3->2) (root value 0.767). Top alternatives: Pump chamber 2 (chamber 2: 2->3, mirror chamber 4: 3->2) (v=0.81, n=581); Pump chamber 4 (chamber 4: 3->4, mirror chamber 2: 2->1) (v=0.773, n=145); Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 2->1) (v=0.74, n=72); Pump chamber 0 (chamber 0: 2->3, mirror chamber 6: 2->1) (v=0.716, n=56)

### game 9004, ply 23, player 1: swing +1.45 (vs_opponent_view)
Situation:
Action 24 of 24; Player 1 to move (you). You are Player 1. Your actions left: 1.
Chamber levels (0..6 west->east): [3,1,1,2,3,4,0]
Barges: A in chamber 4, B in chamber 4, C in chamber 3, D in chamber 3
Passable gates (equal levels): 1(1-2)
Your charters: D-West (now worth 4), A-East (now worth 6); your total now 10.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
Chosen: Pump chamber 1 (chamber 1: 1->2, mirror chamber 5: 4->3) (root value 0.732). Top alternatives: Pump chamber 1 (chamber 1: 1->2, mirror chamber 5: 4->3) (v=0.749, n=245); Pump chamber 4 (chamber 4: 3->4, mirror chamber 2: 1->0) (v=0.739, n=183); Moor (pass, change nothing) (v=0.735, n=165); Pump chamber 2 (chamber 2: 1->2, mirror chamber 4: 3->2) (v=0.748, n=131)

## Example complete games (move list with values)
### game 9000 result [0.0, 0.0]
 0 P0: Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 3->2)  (v=0.069)
 1 P1: Pump chamber 6 (chamber 6: 2->3, mirror chamber 0: 2->1)  (v=0.031)
 2 P0: Pump chamber 6 (chamber 6: 3->4, mirror chamber 0: 1->0)  (v=-0.084)
 3 P1: Pump chamber 5 (chamber 5: 2->3, mirror chamber 1: 2->1)  (v=0.031)
 4 P0: Moor (pass, change nothing)  (v=-0.117)
 5 P1: Pump chamber 5 (chamber 5: 3->4, mirror chamber 1: 1->0)  (v=0.048)
 6 P0: Pump chamber 0 (chamber 0: 0->1, mirror chamber 6: 4->3)  (v=-0.108)
 7 P1: Moor (pass, change nothing)  (v=0.039)
 8 P0: Pump chamber 6 (chamber 6: 3->4, mirror chamber 0: 1->0)  (v=-0.132)
 9 P1: Pump chamber 0 (chamber 0: 0->1, mirror chamber 6: 4->3)  (v=0.049)
10 P0: Pump chamber 0 (chamber 0: 1->2, mirror chamber 6: 3->2)  (v=-0.14)
11 P1: Pump chamber 4 (chamber 4: 3->4, mirror chamber 2: 1->0)  (v=0.069)
12 P0: Pump chamber 0 (chamber 0: 2->3, mirror chamber 6: 2->1)  (v=-0.121)
13 P1: Moor (pass, change nothing)  (v=0.074)
14 P0: Pump chamber 0 (chamber 0: 3->4, mirror chamber 6: 1->0)  (v=-0.123)
15 P1: Pump chamber 6 (chamber 6: 0->1, mirror chamber 0: 4->3)  (v=0.071)
16 P0: Moor (pass, change nothing)  (v=-0.149)
17 P1: Pump chamber 0 (chamber 0: 3->4, mirror chamber 6: 1->0)  (v=0.056)
18 P0: Pump chamber 1 (chamber 1: 0->1, mirror chamber 5: 4->3)  (v=-0.082)
19 P1: Pump chamber 6 (chamber 6: 0->1, mirror chamber 0: 4->3)  (v=0.058)
20 P0: Pump chamber 2 (chamber 2: 0->1, mirror chamber 4: 4->3)  (v=-0.076)
21 P1: Pump chamber 4 (chamber 4: 3->4, mirror chamber 2: 1->0)  (v=0.04)
22 P0: Pump chamber 0 (chamber 0: 3->4, mirror chamber 6: 1->0)  (v=-0.008)
23 P1: Pump chamber 1 (chamber 1: 1->2, mirror chamber 5: 3->2)  (v=0.0)
Final position:
history=[2, 5, 0, 1, 4, 5, 5, 4, 20, 4, 0, 20, 5, 0, 0, 3, 0, 20, 0, 5, 20, 0, 1, 5, 2, 3, 0, 1]
P0 view:
Game over.
Chamber levels (0..6 west->east): [4,2,0,2,4,2,0]
Barges: A in chamber 3, B in chamber 3, C in chamber 3, D in chamber 3
Passable gates (equal levels): none
Your charters: B-West (now worth 4), C-East (now worth 4); your total now 8.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
P1 view:
Game over.
Chamber levels (0..6 west->east): [4,2,0,2,4,2,0]
Barges: A in chamber 3, B in chamber 3, C in chamber 3, D in chamber 3
Passable gates (equal levels): none
Your charters: A-West (now worth 4), A-East (now worth 4); your total now 8.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).

### game 9001 result [1.0, -1.0]
 0 P0: Sluice gate 1 between chambers 1 and 2 (chamber 1: 3->2, chamber 2: 1->2)  (v=0.15)
 1 P1: Pump chamber 4 (chamber 4: 3->4, mirror chamber 2: 2->1)  (v=-0.039)
 2 P0: Pump chamber 2 (chamber 2: 1->2, mirror chamber 4: 4->3)  (v=0.135)
 3 P1: Pump chamber 2 (chamber 2: 2->3, mirror chamber 4: 3->2)  (v=-0.078)
 4 P0: Pump chamber 4 (chamber 4: 2->3, mirror chamber 2: 3->2)  (v=0.122)
 5 P1: Pass barge B West (chamber 3 -> 2)  (v=-0.123)
 6 P0: Pass barge A West (chamber 3 -> 2)  (v=0.617)
 7 P1: Pass barge C West (chamber 3 -> 2)  (v=-0.097)
 8 P0: Pass barge A West (chamber 2 -> 1)  (v=0.803)
 9 P1: Pass barge A East (chamber 1 -> 2)  (v=-0.038)
10 P0: Pass barge A West (chamber 2 -> 1)  (v=0.788)
11 P1: Pump chamber 2 (chamber 2: 2->3, mirror chamber 4: 3->2)  (v=-0.101)
12 P0: Pass barge A West (chamber 1 -> 0)  (v=0.955)
13 P1: Pass barge A East (chamber 0 -> 1)  (v=-0.085)
14 P0: Pass barge A West (chamber 1 -> 0)  (v=0.967)
15 P1: Pass barge A East (chamber 0 -> 1)  (v=-0.082)
16 P0: Pass barge A West (chamber 1 -> 0)  (v=0.985)
17 P1: Pass barge D East (chamber 3 -> 4)  (v=-0.042)
18 P0: Pump chamber 0 (chamber 0: 2->3, mirror chamber 6: 2->1)  (v=0.984)
19 P1: Pump chamber 1 (chamber 1: 2->3, mirror chamber 5: 1->0)  (v=-0.14)
20 P0: Pass barge D West (chamber 4 -> 3)  (v=0.995)
21 P1: Pass barge C West (chamber 2 -> 1)  (v=-0.018)
22 P0: Pass barge B West (chamber 2 -> 1)  (v=0.992)
23 P1: Pass barge C West (chamber 1 -> 0)  (v=0.056)
Final position:
history=[0, 2, 5, 4, 7, 3, 2, 2, 3, 14, 12, 16, 12, 13, 12, 2, 12, 13, 12, 13, 12, 19, 0, 1, 18, 16, 14, 16]
P0 view:
Game over.
Chamber levels (0..6 west->east): [3,3,3,2,2,0,1]
Barges: A in chamber 0, B in chamber 1, C in chamber 0, D in chamber 3
Passable gates (equal levels): 0(0-1), 1(1-2), 3(3-4)
Your charters: A-West (now worth 10), B-West (now worth 8); your total now 18.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
P1 view:
Game over.
Chamber levels (0..6 west->east): [3,3,3,2,2,0,1]
Barges: A in chamber 0, B in chamber 1, C in chamber 0, D in chamber 3
Passable gates (equal levels): 0(0-1), 1(1-2), 3(3-4)
Your charters: C-East (now worth 0), C-West (now worth 10); your total now 10.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).

### game 9002 result [-1.0, 1.0]
 0 P0: Pump chamber 5 (chamber 5: 1->2, mirror chamber 1: 3->2)  (v=0.053)
 1 P1: Pump chamber 6 (chamber 6: 2->3, mirror chamber 0: 2->1)  (v=0.091)
 2 P0: Pump chamber 4 (chamber 4: 3->4, mirror chamber 2: 1->0)  (v=-0.085)
 3 P1: Sluice gate 2 between chambers 2 and 3 (chamber 3: 2->1, chamber 2: 0->1)  (v=0.326)
 4 P0: Pass barge B West (chamber 3 -> 2)  (v=-0.17)
 5 P1: Pass barge C West (chamber 3 -> 2)  (v=0.509)
 6 P0: Pass barge A West (chamber 3 -> 2)  (v=-0.104)
 7 P1: Sluice gate 3 between chambers 3 and 4 (chamber 4: 4->3, chamber 3: 1->2)  (v=0.766)
 8 P0: Pump chamber 6 (chamber 6: 3->4, mirror chamber 0: 1->0)  (v=-0.098)
 9 P1: Pump chamber 4 (chamber 4: 3->4, mirror chamber 2: 1->0)  (v=0.837)
10 P0: Pump chamber 1 (chamber 1: 2->3, mirror chamber 5: 2->1)  (v=-0.011)
11 P1: Sluice gate 5 between chambers 5 and 6 (chamber 6: 4->3, chamber 5: 1->2)  (v=0.837)
12 P0: Pump chamber 1 (chamber 1: 3->4, mirror chamber 5: 2->1)  (v=0.012)
13 P1: Sluice gate 5 between chambers 5 and 6 (chamber 6: 3->2, chamber 5: 1->2)  (v=0.871)
14 P0: Moor (pass, change nothing)  (v=-0.04)
15 P1: Sluice gate 3 between chambers 3 and 4 (chamber 4: 4->3, chamber 3: 2->3)  (v=0.879)
16 P0: Moor (pass, change nothing)  (v=-0.09)
17 P1: Pump chamber 0 (chamber 0: 0->1, mirror chamber 6: 2->1)  (v=0.907)
18 P0: Pump chamber 2 (chamber 2: 0->1, mirror chamber 4: 3->2)  (v=-0.116)
19 P1: Sluice gate 1 between chambers 1 and 2 (chamber 1: 4->3, chamber 2: 1->2)  (v=0.934)
20 P0: Moor (pass, change nothing)  (v=-0.022)
21 P1: Pump chamber 6 (chamber 6: 1->2, mirror chamber 0: 1->0)  (v=0.954)
22 P0: Moor (pass, change nothing)  (v=-0.002)
23 P1: Pump chamber 0 (chamber 0: 0->1, mirror chamber 6: 2->1)  (v=0.969)
Final position:
history=[2, 3, 0, 4, 4, 5, 3, 8, 14, 16, 12, 9, 5, 3, 1, 11, 1, 11, 20, 9, 20, 0, 2, 7, 20, 5, 20, 0]
P0 view:
Game over.
Chamber levels (0..6 west->east): [1,3,2,3,2,2,1]
Barges: A in chamber 2, B in chamber 2, C in chamber 2, D in chamber 3
Passable gates (equal levels): 4(4-5)
Your charters: B-West (now worth 6), B-East (now worth 2); your total now 8.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).
P1 view:
Game over.
Chamber levels (0..6 west->east): [1,3,2,3,2,2,1]
Barges: A in chamber 2, B in chamber 2, C in chamber 2, D in chamber 3
Passable gates (equal levels): 4(4-5)
Your charters: A-West (now worth 6), C-West (now worth 6); your total now 12.
Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).

