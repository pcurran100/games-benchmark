# Annotated self-play digest: lamplight_ledger
12 games of the strongest agent against itself. Seat-0 wins 7, draws 1, seat-1 wins 4. Mean decisions per game: 40.0.

## Most frequent moves by phase (move description: count)
- opening: Hold course: 26, Swap lit tile into ledger position 0: 18, Swap lit tile into ledger position 1: 17, Swap lit tile into ledger position 2: 13, Swap lit tile into ledger position 3: 10, Sweep 2 (light slot 1): 8, Sweep 1 (light slot 1): 7, Sweep 2 (light slot 4): 6, Sweep 3 (light slot 4): 6, Sweep 1 (light slot 0): 5, Sweep 2 (light slot 3): 5, Sweep 1 (light slot 2): 5
- middlegame: Hold course: 43, Sweep 2 (light slot 3): 12, Swap lit tile into ledger position 2: 10, Swap lit tile into ledger position 0: 9, Sweep 3 (light slot 6): 8, Swap lit tile into ledger position 3: 8, Sweep 3 (light slot 1): 7, Sweep 1 (light slot 0): 7, Sweep 2 (light slot 1): 6, Sweep 1 (light slot 1): 6, Sweep 2 (light slot 5): 5, Sweep 1 (light slot 6): 5
- endgame: Hold course: 49, Swap lit tile into ledger position 0: 11, Swap lit tile into ledger position 2: 10, Sweep 1 (light slot 2): 9, Swap lit tile into ledger position 3: 7, Swap lit tile into ledger position 1: 7, Sweep 2 (light slot 4): 7, Sweep 1 (light slot 5): 6, Sweep 3 (light slot 1): 5, Sweep 3 (light slot 6): 5, Sweep 1 (light slot 1): 4, Sweep 2 (light slot 3): 4

## Critical moments (largest value swings), with the mover's view
### game 9002, ply 39, player 1: swing +1.25 (vs_opponent_view)
Situation:
Turn 20 of 20; log step; beam at slot 6.
Ring: 0: face-down (you saw Amber -2); 1: face-up Crimson +1; 2: face-down (you saw Blue +1); 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (you saw Crimson +2); 6: face-up Blue +2
Your ledger: 0: Amber +2, 1: Crimson +3, 2: Amber +3, 3: Crimson +4
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: Blue +3, 3: Amber +1
Your charter: Crimson
Your colour sums: Amber 5, Blue 0, Crimson 7
Chosen: Hold course (root value 0.408). Top alternatives: Hold course (v=0.495, n=886); Swap lit tile into ledger position 1 (v=-0.106, n=47); Swap lit tile into ledger position 3 (v=-0.13, n=46); Swap lit tile into ledger position 0 (v=-1.0, n=10)

### game 9007, ply 39, player 1: swing +1.21 (vs_opponent_view)
Situation:
Turn 20 of 20; log step; beam at slot 3.
Ring: 0: face-up Amber +4; 1: face-up Amber -2; 2: face-up Crimson -2; 3: face-up Blue -2; 4: face-down (you saw Blue +2); 5: face-down (you saw Amber +1); 6: face-up Crimson +1
Your ledger: 0: Blue +4, 1: Crimson +4, 2: Amber +2, 3: Amber +3
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: Blue +1, 3: Crimson +2
Your charter: Amber
Your colour sums: Amber 5, Blue 4, Crimson 4
Chosen: Hold course (root value 0.952). Top alternatives: Hold course (v=1.0, n=975); Swap lit tile into ledger position 0 (v=-1.0, n=6); Swap lit tile into ledger position 1 (v=-1.0, n=6); Swap lit tile into ledger position 2 (v=-1.0, n=6)

### game 9002, ply 38, player 1: swing +1.20 (vs_opponent_view)
Situation:
Turn 20 of 20; sweep step; beam at slot 3.
Ring: 0: face-down (you saw Amber -2); 1: face-up Crimson +1; 2: face-down (you saw Blue +1); 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (you saw Crimson +2); 6: face-up Blue +2
Your ledger: 0: Amber +2, 1: Crimson +3, 2: Amber +3, 3: Crimson +4
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: Blue +3, 3: Amber +1
Your charter: Crimson
Your colour sums: Amber 5, Blue 0, Crimson 7
Chosen: Sweep 3 (light slot 6) (root value 0.363). Top alternatives: Sweep 3 (light slot 6) (v=0.41, n=424); Sweep 1 (light slot 4) (v=0.369, n=401); Sweep 2 (light slot 5) (v=0.236, n=174)

### game 9007, ply 38, player 1: swing +1.11 (vs_opponent_view)
Situation:
Turn 20 of 20; sweep step; beam at slot 0.
Ring: 0: face-up Amber +4; 1: face-up Amber -2; 2: face-up Crimson -2; 3: face-up Blue -2; 4: face-down (you saw Blue +2); 5: face-down (you saw Amber +1); 6: face-up Crimson +1
Your ledger: 0: Blue +4, 1: Crimson +4, 2: Amber +2, 3: Amber +3
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: Blue +1, 3: Crimson +2
Your charter: Amber
Your colour sums: Amber 5, Blue 4, Crimson 4
Chosen: Sweep 3 (light slot 3) (root value 0.854). Top alternatives: Sweep 3 (light slot 3) (v=0.915, n=568); Sweep 1 (light slot 1) (v=0.797, n=251); Sweep 2 (light slot 2) (v=0.739, n=180)

### game 9002, ply 37, player 0: swing +1.01 (vs_opponent_view)
Situation:
Turn 19 of 20; log step; beam at slot 3.
Ring: 0: face-down (unknown); 1: face-up Crimson +1; 2: face-down (you saw Blue +1); 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (you saw Crimson +2); 6: face-up Blue +2
Your ledger: 0: Amber +4, 1: Blue +4, 2: Blue +3, 3: Amber +1
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: unknown, 3: unknown
Your charter: Blue
Your colour sums: Amber 5, Blue 7, Crimson 0
Chosen: Hold course (root value 0.84). Top alternatives: Hold course (v=0.921, n=913); Swap lit tile into ledger position 1 (v=0.295, n=44); Swap lit tile into ledger position 2 (v=-0.167, n=18); Swap lit tile into ledger position 3 (v=-0.333, n=15)

### game 9002, ply 36, player 0: swing +0.92 (vs_opponent_view)
Situation:
Turn 19 of 20; sweep step; beam at slot 1.
Ring: 0: face-down (unknown); 1: face-up Crimson +1; 2: face-down (you saw Blue +1); 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (you saw Crimson +2); 6: face-up Blue +2
Your ledger: 0: Amber +4, 1: Blue +4, 2: Blue +3, 3: Amber +1
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: unknown, 3: unknown
Your charter: Blue
Your colour sums: Amber 5, Blue 7, Crimson 0
Chosen: Sweep 2 (light slot 3) (root value 0.749). Top alternatives: Sweep 2 (light slot 3) (v=0.791, n=487); Sweep 1 (light slot 2) (v=0.758, n=385); Sweep 3 (light slot 4) (v=0.559, n=127)

### game 9011, ply 39, player 1: swing +0.91 (vs_opponent_view)
Situation:
Turn 20 of 20; log step; beam at slot 5.
Ring: 0: face-down (you saw Blue +1); 1: face-up Blue +4; 2: face-up Amber +1; 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (you saw Crimson +2); 6: face-up Blue +2
Your ledger: 0: Crimson +3, 1: Amber -2, 2: Blue +3, 3: Amber +4
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: Crimson +1, 3: unknown
Your charter: Blue
Your colour sums: Amber 2, Blue 3, Crimson 3
Chosen: Swap lit tile into ledger position 1 (root value 0.948). Top alternatives: Swap lit tile into ledger position 1 (v=1.0, n=971); Swap lit tile into ledger position 3 (v=-0.6, n=10); Hold course (v=-1.0, n=6); Swap lit tile into ledger position 0 (v=-1.0, n=6)

### game 9002, ply 34, player 1: swing +0.90 (vs_opponent_view)
Situation:
Turn 18 of 20; sweep step; beam at slot 5.
Ring: 0: face-down (you saw Amber -2); 1: face-up Crimson +1; 2: face-down (you saw Blue +1); 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (you saw Crimson +2); 6: face-up Blue +2
Your ledger: 0: Amber +2, 1: Crimson +3, 2: Amber +3, 3: Crimson +4
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: Blue +3, 3: Amber +1
Your charter: Crimson
Your colour sums: Amber 5, Blue 0, Crimson 7
Chosen: Sweep 3 (light slot 1) (root value 0.298). Top alternatives: Sweep 3 (light slot 1) (v=0.318, n=384); Sweep 1 (light slot 6) (v=0.3, n=330); Sweep 2 (light slot 0) (v=0.27, n=285)

### game 9011, ply 38, player 1: swing +0.87 (vs_opponent_view)
Situation:
Turn 20 of 20; sweep step; beam at slot 2.
Ring: 0: face-down (you saw Blue +1); 1: face-up Blue +4; 2: face-up Amber +1; 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (you saw Crimson +2); 6: face-up Blue +2
Your ledger: 0: Crimson +3, 1: Amber -2, 2: Blue +3, 3: Amber +4
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: Crimson +1, 3: unknown
Your charter: Blue
Your colour sums: Amber 2, Blue 3, Crimson 3
Chosen: Sweep 3 (light slot 5) (root value 0.914). Top alternatives: Sweep 3 (light slot 5) (v=0.941, n=985); Sweep 1 (light slot 3) (v=-1.0, n=7); Sweep 2 (light slot 4) (v=-1.0, n=7)

### game 9002, ply 35, player 1: swing +0.77 (vs_opponent_view)
Situation:
Turn 18 of 20; log step; beam at slot 1.
Ring: 0: face-down (you saw Amber -2); 1: face-up Crimson +1; 2: face-down (you saw Blue +1); 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (you saw Crimson +2); 6: face-up Blue +2
Your ledger: 0: Amber +2, 1: Crimson +3, 2: Amber +3, 3: Crimson +4
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: Blue +3, 3: Amber +1
Your charter: Crimson
Your colour sums: Amber 5, Blue 0, Crimson 7
Chosen: Hold course (root value 0.167). Top alternatives: Hold course (v=0.275, n=597); Swap lit tile into ledger position 1 (v=0.112, n=205); Swap lit tile into ledger position 3 (v=0.052, n=153); Swap lit tile into ledger position 0 (v=-0.484, n=31)

### game 9002, ply 33, player 0: swing +0.77 (vs_opponent_view)
Situation:
Turn 17 of 20; log step; beam at slot 5.
Ring: 0: face-down (unknown); 1: face-up Crimson +1; 2: face-down (you saw Blue +1); 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (you saw Crimson +2); 6: face-up Blue +2
Your ledger: 0: Amber +4, 1: Blue +4, 2: Blue +3, 3: Amber +1
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: unknown, 3: unknown
Your charter: Blue
Your colour sums: Amber 5, Blue 7, Crimson 0
Chosen: Hold course (root value 0.603). Top alternatives: Hold course (v=0.691, n=857); Swap lit tile into ledger position 2 (v=0.333, n=99); Swap lit tile into ledger position 3 (v=-0.412, n=17); Swap lit tile into ledger position 1 (v=-0.533, n=15)

### game 9002, ply 32, player 0: swing +0.74 (vs_opponent_view)
Situation:
Turn 17 of 20; sweep step; beam at slot 3.
Ring: 0: face-down (unknown); 1: face-up Crimson +1; 2: face-down (you saw Blue +1); 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (unknown); 6: face-up Blue +2
Your ledger: 0: Amber +4, 1: Blue +4, 2: Blue +3, 3: Amber +1
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: unknown, 3: unknown
Your charter: Blue
Your colour sums: Amber 5, Blue 7, Crimson 0
Chosen: Sweep 2 (light slot 5) (root value 0.573). Top alternatives: Sweep 2 (light slot 5) (v=0.601, n=383); Sweep 1 (light slot 4) (v=0.567, n=335); Sweep 3 (light slot 6) (v=0.541, n=281)

### game 9011, ply 38, player 1: swing +0.70 (self)
Situation:
Turn 20 of 20; sweep step; beam at slot 2.
Ring: 0: face-down (you saw Blue +1); 1: face-up Blue +4; 2: face-up Amber +1; 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (you saw Crimson +2); 6: face-up Blue +2
Your ledger: 0: Crimson +3, 1: Amber -2, 2: Blue +3, 3: Amber +4
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: Crimson +1, 3: unknown
Your charter: Blue
Your colour sums: Amber 2, Blue 3, Crimson 3
Chosen: Sweep 3 (light slot 5) (root value 0.914). Top alternatives: Sweep 3 (light slot 5) (v=0.941, n=985); Sweep 1 (light slot 3) (v=-1.0, n=7); Sweep 2 (light slot 4) (v=-1.0, n=7)

### game 9002, ply 22, player 1: swing +0.70 (vs_opponent_view)
Situation:
Turn 12 of 20; sweep step; beam at slot 1.
Ring: 0: face-down (you saw Amber -2); 1: face-up Crimson +1; 2: face-down (unknown); 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (you saw Crimson +2); 6: face-up Blue +2
Your ledger: 0: Amber +2, 1: Crimson +3, 2: Amber +3, 3: Crimson +4
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: Blue +3, 3: Amber +1
Your charter: Crimson
Your colour sums: Amber 5, Blue 0, Crimson 7
Chosen: Sweep 1 (light slot 2) (root value 0.348). Top alternatives: Sweep 1 (light slot 2) (v=0.401, n=491); Sweep 2 (light slot 3) (v=0.316, n=288); Sweep 3 (light slot 4) (v=0.273, n=220)

### game 9002, ply 18, player 1: swing +0.68 (vs_opponent_view)
Situation:
Turn 10 of 20; sweep step; beam at slot 6.
Ring: 0: face-down (unknown); 1: face-up Crimson +1; 2: face-down (unknown); 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (you saw Crimson +2); 6: face-up Blue +2
Your ledger: 0: Amber +2, 1: Crimson +3, 2: Amber +3, 3: Crimson +4
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: Blue +3, 3: Amber +1
Your charter: Crimson
Your colour sums: Amber 5, Blue 0, Crimson 7
Chosen: Sweep 1 (light slot 0) (root value 0.335). Top alternatives: Sweep 1 (light slot 0) (v=0.376, n=449); Sweep 3 (light slot 2) (v=0.316, n=301); Sweep 2 (light slot 1) (v=0.285, n=249)

### game 9009, ply 18, player 1: swing +0.68 (vs_opponent_view)
Situation:
Turn 10 of 20; sweep step; beam at slot 1.
Ring: 0: face-up Crimson -2; 1: face-down (you saw Crimson +1); 2: face-up Amber +1; 3: face-down (unknown); 4: face-up Blue +1; 5: face-up Blue -2; 6: face-down (unknown)
Your ledger: 0: Blue +2, 1: Crimson +4, 2: Amber +2, 3: Crimson +3
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: unknown, 3: unknown
Your charter: Crimson
Your colour sums: Amber 2, Blue 2, Crimson 7
Chosen: Sweep 2 (light slot 3) (root value 0.011). Top alternatives: Sweep 2 (light slot 3) (v=0.087, n=713); Sweep 1 (light slot 2) (v=-0.164, n=152); Sweep 3 (light slot 4) (v=-0.194, n=134)

### game 9002, ply 17, player 0: swing +0.66 (vs_opponent_view)
Situation:
Turn 9 of 20; log step; beam at slot 6.
Ring: 0: face-down (unknown); 1: face-up Crimson +1; 2: face-down (you saw Blue +1); 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (unknown); 6: face-up Amber +1
Your ledger: 0: Amber +4, 1: Blue +4, 2: Blue +3, 3: Blue +2
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: unknown, 3: unknown
Your charter: Blue
Your colour sums: Amber 4, Blue 9, Crimson 0
Chosen: Swap lit tile into ledger position 3 (root value 0.345). Top alternatives: Swap lit tile into ledger position 3 (v=0.451, n=474); Swap lit tile into ledger position 2 (v=0.37, n=289); Hold course (v=0.16, n=106); Swap lit tile into ledger position 1 (v=0.158, n=101)

### game 9002, ply 30, player 1: swing +0.65 (vs_opponent_view)
Situation:
Turn 16 of 20; sweep step; beam at slot 1.
Ring: 0: face-down (you saw Amber -2); 1: face-up Crimson +1; 2: face-down (you saw Blue +1); 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (you saw Crimson +2); 6: face-up Blue +2
Your ledger: 0: Amber +2, 1: Crimson +3, 2: Amber +3, 3: Crimson +4
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: Blue +3, 3: Amber +1
Your charter: Crimson
Your colour sums: Amber 5, Blue 0, Crimson 7
Chosen: Sweep 2 (light slot 3) (root value 0.177). Top alternatives: Sweep 2 (light slot 3) (v=0.187, n=347); Sweep 3 (light slot 4) (v=0.176, n=335); Sweep 1 (light slot 2) (v=0.167, n=317)

### game 9002, ply 31, player 1: swing +0.64 (vs_opponent_view)
Situation:
Turn 16 of 20; log step; beam at slot 3.
Ring: 0: face-down (you saw Amber -2); 1: face-up Crimson +1; 2: face-down (you saw Blue +1); 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (you saw Crimson +2); 6: face-up Blue +2
Your ledger: 0: Amber +2, 1: Crimson +3, 2: Amber +3, 3: Crimson +4
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: Blue +3, 3: Amber +1
Your charter: Crimson
Your colour sums: Amber 5, Blue 0, Crimson 7
Chosen: Hold course (root value 0.166). Top alternatives: Hold course (v=0.28, n=514); Swap lit tile into ledger position 1 (v=0.131, n=198); Swap lit tile into ledger position 3 (v=0.097, n=165); Swap lit tile into ledger position 0 (v=-0.086, n=81)

### game 9011, ply 34, player 1: swing +0.63 (vs_opponent_view)
Situation:
Turn 18 of 20; sweep step; beam at slot 0.
Ring: 0: face-down (you saw Blue +1); 1: face-up Crimson +3; 2: face-up Crimson +1; 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (you saw Crimson +2); 6: face-up Blue +2
Your ledger: 0: Blue +4, 1: Amber -2, 2: Blue +3, 3: Amber +4
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: Amber +1, 3: unknown
Your charter: Blue
Your colour sums: Amber 2, Blue 7, Crimson 0
Chosen: Sweep 1 (light slot 1) (root value 0.454). Top alternatives: Sweep 1 (light slot 1) (v=0.537, n=943); Sweep 2 (light slot 2) (v=-0.875, n=32); Sweep 3 (light slot 3) (v=-1.0, n=24)

### game 9002, ply 26, player 1: swing +0.63 (vs_opponent_view)
Situation:
Turn 14 of 20; sweep step; beam at slot 3.
Ring: 0: face-down (you saw Amber -2); 1: face-up Crimson +1; 2: face-down (you saw Blue +1); 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (you saw Crimson +2); 6: face-up Blue +2
Your ledger: 0: Amber +2, 1: Crimson +3, 2: Amber +3, 3: Crimson +4
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: Blue +3, 3: Amber +1
Your charter: Crimson
Your colour sums: Amber 5, Blue 0, Crimson 7
Chosen: Sweep 2 (light slot 5) (root value 0.21). Top alternatives: Sweep 2 (light slot 5) (v=0.233, n=408); Sweep 1 (light slot 4) (v=0.209, n=345); Sweep 3 (light slot 6) (v=0.175, n=246)

### game 9009, ply 27, player 1: swing -0.62 (self)
Situation:
Turn 14 of 20; log step; beam at slot 6.
Ring: 0: face-up Crimson -2; 1: face-down (you saw Crimson +1); 2: face-up Blue +2; 3: face-down (you saw Amber -2); 4: face-up Blue +1; 5: face-up Blue -2; 6: face-down (you saw Crimson +2)
Your ledger: 0: Amber +1, 1: Crimson +4, 2: Amber +2, 3: Crimson +3
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: unknown, 3: unknown
Your charter: Crimson
Your colour sums: Amber 3, Blue 0, Crimson 7
Chosen: Swap lit tile into ledger position 3 (root value -0.733). Top alternatives: Swap lit tile into ledger position 3 (v=-0.629, n=442); Swap lit tile into ledger position 1 (v=-0.725, n=229); Swap lit tile into ledger position 0 (v=-0.818, n=143); Hold course (v=-0.888, n=107)

### game 9002, ply 28, player 0: swing +0.61 (vs_opponent_view)
Situation:
Turn 15 of 20; sweep step; beam at slot 5.
Ring: 0: face-down (unknown); 1: face-up Crimson +1; 2: face-down (you saw Blue +1); 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (unknown); 6: face-up Blue +2
Your ledger: 0: Amber +4, 1: Blue +4, 2: Blue +3, 3: Amber +1
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: unknown, 3: unknown
Your charter: Blue
Your colour sums: Amber 5, Blue 7, Crimson 0
Chosen: Sweep 3 (light slot 1) (root value 0.504). Top alternatives: Sweep 3 (light slot 1) (v=0.543, n=514); Sweep 2 (light slot 0) (v=0.517, n=424); Sweep 1 (light slot 6) (v=0.082, n=61)

### game 9002, ply 21, player 0: swing +0.59 (vs_opponent_view)
Situation:
Turn 11 of 20; log step; beam at slot 1.
Ring: 0: face-down (unknown); 1: face-up Crimson +1; 2: face-down (you saw Blue +1); 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (unknown); 6: face-up Blue +2
Your ledger: 0: Amber +4, 1: Blue +4, 2: Blue +3, 3: Amber +1
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: unknown, 3: unknown
Your charter: Blue
Your colour sums: Amber 5, Blue 7, Crimson 0
Chosen: Hold course (root value 0.355). Top alternatives: Hold course (v=0.471, n=561); Swap lit tile into ledger position 3 (v=0.287, n=174); Swap lit tile into ledger position 2 (v=0.284, n=169); Swap lit tile into ledger position 0 (v=0.0, n=58)

### game 9002, ply 19, player 1: swing +0.58 (vs_opponent_view)
Situation:
Turn 10 of 20; log step; beam at slot 0.
Ring: 0: face-down (you saw Amber -2); 1: face-up Crimson +1; 2: face-down (unknown); 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (you saw Crimson +2); 6: face-up Blue +2
Your ledger: 0: Amber +2, 1: Crimson +3, 2: Amber +3, 3: Crimson +4
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: Blue +3, 3: Amber +1
Your charter: Crimson
Your colour sums: Amber 5, Blue 0, Crimson 7
Chosen: Hold course (root value 0.234). Top alternatives: Hold course (v=0.323, n=381); Swap lit tile into ledger position 1 (v=0.266, n=241); Swap lit tile into ledger position 0 (v=0.175, n=160); Swap lit tile into ledger position 3 (v=0.091, n=110)

## Example complete games (move list with values)
### game 9000 result [1.0, -1.0]
 0 P0: Sweep 1 (light slot 0)  (v=-0.011)
 1 P0: Swap lit tile into ledger position 0  (v=-0.017)
 2 P1: Sweep 1 (light slot 1)  (v=-0.167)
 3 P1: Swap lit tile into ledger position 1  (v=0.039)
 4 P0: Sweep 2 (light slot 3)  (v=0.005)
 5 P0: Swap lit tile into ledger position 2  (v=0.111)
 6 P1: Sweep 3 (light slot 6)  (v=0.046)
 7 P1: Hold course  (v=-0.048)
 8 P0: Sweep 2 (light slot 1)  (v=0.202)
 9 P0: Swap lit tile into ledger position 3  (v=0.282)
10 P1: Sweep 1 (light slot 2)  (v=-0.039)
11 P1: Hold course  (v=-0.182)
12 P0: Sweep 2 (light slot 4)  (v=0.245)
13 P0: Swap lit tile into ledger position 3  (v=0.461)
14 P1: Sweep 1 (light slot 5)  (v=-0.154)
15 P1: Hold course  (v=-0.295)
16 P0: Sweep 3 (light slot 1)  (v=0.483)
17 P0: Swap lit tile into ledger position 2  (v=0.547)
18 P1: Sweep 2 (light slot 3)  (v=-0.445)
19 P1: Hold course  (v=-0.383)
20 P0: Sweep 3 (light slot 6)  (v=0.518)
21 P0: Hold course  (v=0.509)
22 P1: Sweep 2 (light slot 1)  (v=-0.505)
23 P1: Swap lit tile into ledger position 3  (v=-0.449)
24 P0: Sweep 3 (light slot 4)  (v=0.587)
25 P0: Hold course  (v=0.588)
26 P1: Sweep 3 (light slot 0)  (v=-0.563)
27 P1: Hold course  (v=-0.545)
28 P0: Sweep 1 (light slot 1)  (v=0.654)
29 P0: Hold course  (v=0.752)
30 P1: Sweep 1 (light slot 2)  (v=-0.577)
31 P1: Hold course  (v=-0.576)
32 P0: Sweep 3 (light slot 5)  (v=0.757)
33 P0: Hold course  (v=0.736)
34 P1: Sweep 3 (light slot 1)  (v=-0.762)
35 P1: Swap lit tile into ledger position 3  (v=-0.702)
36 P0: Sweep 1 (light slot 2)  (v=0.91)
37 P0: Hold course  (v=0.962)
38 P1: Sweep 1 (light slot 3)  (v=-1.0)
39 P1: Swap lit tile into ledger position 0  (v=-1.0)
Final position:
history=[5, 9, 0, 2, 7, 12, 3, 6, 8, 14, 1, 13, 4, 11, 10, 1, 0, 0, 4, 0, 5, 1, 6, 2, 3, 1, 7, 0, 3, 1, 7, 0, 3, 2, 6, 1, 3, 2, 3, 1, 7, 2, 3, 2, 3, 0, 3, 0, 3, 2, 3, 2, 7, 0, 3, 0, 4]
P0 view:
Turn 20 of 20; sweep step; beam at slot 3.
Ring: 0: face-up Blue -2; 1: face-up Crimson +3; 2: face-down (you saw Amber +1); 3: face-up Blue +2; 4: face-up Crimson +2; 5: face-down (you saw Crimson +1); 6: face-down (you saw Crimson -2)
Your ledger: 0: Blue +3, 1: Blue +4, 2: Amber +2, 3: Amber +4
Opponent ledger (what you can track): 0: Amber -2, 1: unknown, 2: unknown, 3: Blue +1
Your charter: Blue
Your colour sums: Amber 6, Blue 7, Crimson 0
P1 view:
Turn 20 of 20; sweep step; beam at slot 3.
Ring: 0: face-up Blue -2; 1: face-up Crimson +3; 2: face-down (you saw Amber +1); 3: face-up Blue +2; 4: face-up Crimson +2; 5: face-down (you saw Crimson +1); 6: face-down (you saw Crimson -2)
Your ledger: 0: Amber -2, 1: Crimson +4, 2: Amber +3, 3: Blue +1
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: Amber +2, 3: unknown
Your charter: Amber
Your colour sums: Amber 1, Blue 1, Crimson 4

### game 9001 result [1.0, -1.0]
 0 P0: Sweep 2 (light slot 1)  (v=0.317)
 1 P0: Swap lit tile into ledger position 0  (v=0.313)
 2 P1: Sweep 1 (light slot 2)  (v=0.037)
 3 P1: Swap lit tile into ledger position 0  (v=-0.026)
 4 P0: Sweep 3 (light slot 5)  (v=0.284)
 5 P0: Swap lit tile into ledger position 0  (v=0.483)
 6 P1: Sweep 2 (light slot 0)  (v=0.002)
 7 P1: Swap lit tile into ledger position 1  (v=-0.102)
 8 P0: Sweep 1 (light slot 1)  (v=0.419)
 9 P0: Hold course  (v=0.466)
10 P1: Sweep 3 (light slot 4)  (v=-0.084)
11 P1: Swap lit tile into ledger position 0  (v=-0.237)
12 P0: Sweep 3 (light slot 0)  (v=0.514)
13 P0: Hold course  (v=0.579)
14 P1: Sweep 3 (light slot 3)  (v=-0.19)
15 P1: Swap lit tile into ledger position 3  (v=-0.47)
16 P0: Sweep 3 (light slot 6)  (v=0.525)
17 P0: Hold course  (v=0.61)
18 P1: Sweep 2 (light slot 1)  (v=-0.474)
19 P1: Swap lit tile into ledger position 1  (v=-0.567)
20 P0: Sweep 2 (light slot 3)  (v=0.678)
21 P0: Hold course  (v=0.651)
22 P1: Sweep 3 (light slot 6)  (v=-0.388)
23 P1: Swap lit tile into ledger position 2  (v=-0.684)
24 P0: Sweep 1 (light slot 0)  (v=0.665)
25 P0: Hold course  (v=0.65)
26 P1: Sweep 1 (light slot 1)  (v=-0.819)
27 P1: Swap lit tile into ledger position 1  (v=-0.778)
28 P0: Sweep 2 (light slot 3)  (v=0.73)
29 P0: Swap lit tile into ledger position 3  (v=0.768)
30 P1: Sweep 3 (light slot 6)  (v=-0.673)
31 P1: Swap lit tile into ledger position 0  (v=-0.592)
32 P0: Sweep 1 (light slot 0)  (v=0.607)
33 P0: Swap lit tile into ledger position 3  (v=0.734)
34 P1: Sweep 3 (light slot 3)  (v=-0.638)
35 P1: Swap lit tile into ledger position 3  (v=-0.589)
36 P0: Sweep 1 (light slot 4)  (v=0.911)
37 P0: Hold course  (v=0.97)
38 P1: Sweep 1 (light slot 5)  (v=-1.0)
39 P1: Swap lit tile into ledger position 0  (v=-1.0)
Final position:
history=[0, 4, 9, 8, 10, 7, 12, 14, 6, 5, 11, 13, 1, 3, 2, 1, 2, 1, 4, 0, 4, 2, 4, 1, 5, 0, 3, 2, 4, 2, 3, 2, 7, 2, 3, 1, 5, 1, 3, 2, 6, 0, 3, 0, 5, 1, 7, 2, 4, 0, 7, 2, 7, 0, 3, 0, 4]
P0 view:
Turn 20 of 20; sweep step; beam at slot 5.
Ring: 0: face-up Crimson +4; 1: face-up Amber -2; 2: face-up Crimson -2; 3: face-up Crimson +3; 4: face-up Crimson +1; 5: face-up Crimson +2; 6: face-up Amber +1
Your ledger: 0: Amber +3, 1: Amber +4, 2: Blue +4, 3: Blue +2
Opponent ledger (what you can track): 0: Blue -2, 1: Blue +1, 2: Amber +2, 3: Blue +3
Your charter: Blue
Your colour sums: Amber 7, Blue 6, Crimson 0
P1 view:
Turn 20 of 20; sweep step; beam at slot 5.
Ring: 0: face-up Crimson +4; 1: face-up Amber -2; 2: face-up Crimson -2; 3: face-up Crimson +3; 4: face-up Crimson +1; 5: face-up Crimson +2; 6: face-up Amber +1
Your ledger: 0: Blue -2, 1: Blue +1, 2: Amber +2, 3: Blue +3
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: unknown, 3: Blue +2
Your charter: Crimson
Your colour sums: Amber 2, Blue 2, Crimson 0

### game 9002 result [0.0, 0.0]
 0 P0: Sweep 3 (light slot 2)  (v=-0.08)
 1 P0: Hold course  (v=-0.175)
 2 P1: Sweep 2 (light slot 4)  (v=0.154)
 3 P1: Swap lit tile into ledger position 0  (v=0.206)
 4 P0: Sweep 2 (light slot 6)  (v=-0.156)
 5 P0: Swap lit tile into ledger position 2  (v=-0.27)
 6 P1: Sweep 2 (light slot 1)  (v=0.267)
 7 P1: Swap lit tile into ledger position 0  (v=0.265)
 8 P0: Sweep 2 (light slot 3)  (v=-0.185)
 9 P0: Swap lit tile into ledger position 1  (v=0.215)
10 P1: Sweep 2 (light slot 5)  (v=0.22)
11 P1: Hold course  (v=0.359)
12 P0: Sweep 3 (light slot 1)  (v=0.219)
13 P0: Swap lit tile into ledger position 2  (v=0.168)
14 P1: Sweep 2 (light slot 3)  (v=0.324)
15 P1: Hold course  (v=0.315)
16 P0: Sweep 3 (light slot 6)  (v=0.232)
17 P0: Swap lit tile into ledger position 3  (v=0.345)
18 P1: Sweep 1 (light slot 0)  (v=0.335)
19 P1: Hold course  (v=0.234)
20 P0: Sweep 1 (light slot 1)  (v=0.326)
21 P0: Hold course  (v=0.355)
22 P1: Sweep 1 (light slot 2)  (v=0.348)
23 P1: Hold course  (v=0.075)
24 P0: Sweep 1 (light slot 3)  (v=0.388)
25 P0: Hold course  (v=0.415)
26 P1: Sweep 2 (light slot 5)  (v=0.21)
27 P1: Hold course  (v=0.109)
28 P0: Sweep 3 (light slot 1)  (v=0.504)
29 P0: Hold course  (v=0.468)
30 P1: Sweep 2 (light slot 3)  (v=0.177)
31 P1: Hold course  (v=0.166)
32 P0: Sweep 2 (light slot 5)  (v=0.573)
33 P0: Hold course  (v=0.603)
34 P1: Sweep 3 (light slot 1)  (v=0.298)
35 P1: Hold course  (v=0.167)
36 P0: Sweep 2 (light slot 3)  (v=0.749)
37 P0: Hold course  (v=0.84)
38 P1: Sweep 3 (light slot 6)  (v=0.363)
39 P1: Hold course  (v=0.408)
Final position:
history=[4, 5, 1, 7, 10, 13, 3, 14, 0, 2, 6, 9, 8, 12, 11, 1, 2, 2, 3, 1, 4, 1, 6, 1, 4, 1, 5, 1, 3, 2, 6, 1, 3, 2, 7, 0, 3, 0, 3, 0, 3, 0, 3, 1, 3, 2, 3, 1, 3, 1, 3, 2, 3, 1, 3, 2, 3]
P0 view:
Turn 20 of 20; sweep step; beam at slot 6.
Ring: 0: face-down (unknown); 1: face-up Crimson +1; 2: face-down (you saw Blue +1); 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (you saw Crimson +2); 6: face-up Blue +2
Your ledger: 0: Amber +4, 1: Blue +4, 2: Blue +3, 3: Amber +1
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: unknown, 3: unknown
Your charter: Blue
Your colour sums: Amber 5, Blue 7, Crimson 0
P1 view:
Turn 20 of 20; sweep step; beam at slot 6.
Ring: 0: face-down (you saw Amber -2); 1: face-up Crimson +1; 2: face-down (you saw Blue +1); 3: face-up Blue -2; 4: face-up Crimson -2; 5: face-down (you saw Crimson +2); 6: face-up Blue +2
Your ledger: 0: Amber +2, 1: Crimson +3, 2: Amber +3, 3: Crimson +4
Opponent ledger (what you can track): 0: unknown, 1: unknown, 2: Blue +3, 3: Amber +1
Your charter: Crimson
Your colour sums: Amber 5, Blue 0, Crimson 7
