# Annotated self-play digest: silt_stargazers
12 games of the strongest agent against itself. Seat-0 wins 8, draws 1, seat-1 wins 3. Mean decisions per game: 28.0.

## Most frequent moves by phase (move description: count)
- opening: Sow a farm on field 5: 11, Sow a farm on field 2: 10, Sow a farm on field 7: 10, Sow a farm on field 3: 10, Sow a farm on field 4: 10, Sow a farm on field 6: 9, Pass: 9, Survey field 5 (privately learn its elevation): 7, Survey field 2 (privately learn its elevation): 6, Sow a farm on field 1: 6, Survey field 7 (privately learn its elevation): 6, Survey field 4 (privately learn its elevation): 5
- middlegame: Sow a farm on field 7: 7, Survey field 7 (privately learn its elevation): 6, Sow a farm on field 6: 5, Survey field 5 (privately learn its elevation): 5, Sow a farm on field 5: 5, Pass: 5, Sow a farm on field 3: 5, Harvest your farm on field 3 (growth 3 + silt 1 = 4 points): 4, Harvest your farm on field 7 (growth 3 + silt 2 = 5 points): 4, Survey field 6 (privately learn its elevation): 3, Survey field 3 (privately learn its elevation): 3, Harvest your farm on field 4 (growth 3 + silt 1 = 4 points): 3
- endgame: Pass: 44, Sow a farm on field 5: 8, Sow a farm on field 8: 4, Sow a farm on field 3: 4, Sow a farm on field 7: 4, Harvest your farm on field 7 (growth 1 + silt 0 = 1 points): 4, Harvest your farm on field 5 (growth 1 + silt 1 = 2 points): 3, Harvest your farm on field 5 (growth 1 + silt 0 = 1 points): 3, Survey field 6 (privately learn its elevation): 2, Sow a farm on field 6: 2, Harvest your farm on field 3 (growth 2 + silt 1 = 3 points): 2, Harvest your farm on field 4 (growth 1 + silt 1 = 2 points): 2

## Critical moments (largest value swings), with the mover's view
### game 9005, ply 17, player 1: swing +1.11 (self)
Situation:
Round 5 of 7, action 2 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 5 floods.
Scores: you (P1) 2, opponent (P0) 12.
Farms in supply: you 0, opponent 2. Farms lost to floods: you 1, opponent 1.
Field | elevation                   | farm                 | silt
  1   | FLOODED                         | -                  | -
  2   | ?                               | YOURS growth 3       | 2
  3   | FLOODED                         | -                  | -
  4   | ?                               | -                    | 1
  5   | FLOODED                         | -                  | -
  6   | FLOODED                         | -                  | -
  7   | ?                               | YOURS growth 1       | 1
  8   | ?                               | -                    | 0
Chosen: Harvest your farm on field 2 (growth 3 + silt 2 = 5 points) (root value 0.84). Top alternatives: Harvest your farm on field 2 (growth 3 + silt 2 = 5 points) (v=0.878, n=929); Survey field 2 (privately learn its elevation) (v=0.364, n=33); Pass (v=0.314, n=28); Harvest your farm on field 7 (growth 1 + silt 1 = 2 points) (v=0.256, n=9)

### game 9007, ply 17, player 1: swing -1.10 (self)
Situation:
Round 5 of 7, action 2 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 5 floods.
Scores: you (P1) 3, opponent (P0) 7.
Farms in supply: you 0, opponent 1. Farms lost to floods: you 2, opponent 0.
Field | elevation                   | farm                 | silt
  1   | FLOODED                         | -                  | -
  2   | ?                               | opponent growth 3    | 2
  3   | FLOODED                         | -                  | -
  4   | ?                               | YOURS growth 3       | 1
  5   | ?                               | -                    | 0
  6   | FLOODED                         | -                  | -
  7   | FLOODED                         | -                  | -
  8   | ?                               | opponent growth 3    | 1
Chosen: Harvest your farm on field 4 (growth 3 + silt 1 = 4 points) (root value -1.0). Top alternatives: Harvest your farm on field 4 (growth 3 + silt 1 = 4 points) (v=-1.0, n=283); Survey field 2 (privately learn its elevation) (v=-1.0, n=244); Survey field 8 (privately learn its elevation) (v=-1.0, n=244); Pass (v=-1.0, n=228)

### game 9007, ply 16, player 0: swing +1.09 (vs_opponent_view)
Situation:
Round 5 of 7, action 1 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 5 floods.
Scores: you (P0) 5, opponent (P1) 3.
Farms in supply: you 0, opponent 0. Farms lost to floods: you 0, opponent 2.
Field | elevation                   | farm                 | silt
  1   | FLOODED                         | -                  | -
  2   | ?                               | YOURS growth 3       | 2
  3   | FLOODED                         | -                  | -
  4   | ?                               | opponent growth 3    | 1
  5   | ?                               | YOURS growth 1       | 1
  6   | FLOODED                         | -                  | -
  7   | FLOODED                         | -                  | -
  8   | ?                               | YOURS growth 3       | 1
Chosen: Harvest your farm on field 5 (growth 1 + silt 1 = 2 points) (root value 0.998). Top alternatives: Harvest your farm on field 5 (growth 1 + silt 1 = 2 points) (v=0.999, n=409); Pass (v=0.998, n=240); Harvest your farm on field 8 (growth 3 + silt 1 = 4 points) (v=0.998, n=225); Harvest your farm on field 2 (growth 3 + silt 2 = 5 points) (v=0.997, n=125)

### game 9007, ply 15, player 1: swing +1.08 (vs_opponent_view)
Situation:
Round 4 of 7, action 4 of 4 (order this round: P1, P0, P0, P1). At the end of this round the field with elevation 4 floods.
Scores: you (P1) 3, opponent (P0) 5.
Farms in supply: you 0, opponent 0. Farms lost to floods: you 1, opponent 0.
Field | elevation                   | farm                 | silt
  1   | FLOODED                         | -                  | -
  2   | ?                               | opponent growth 3    | 2
  3   | FLOODED                         | -                  | -
  4   | ?                               | YOURS growth 3       | 1
  5   | ?                               | opponent growth 0    | 0
  6   | FLOODED                         | -                  | -
  7   | ?                               | YOURS growth 0       | 0
  8   | ?                               | opponent growth 2    | 0
Chosen: Survey field 7 (privately learn its elevation) (root value 0.096). Top alternatives: Survey field 7 (privately learn its elevation) (v=0.132, n=838); Survey field 8 (privately learn its elevation) (v=-0.003, n=72); Survey field 2 (privately learn its elevation) (v=-0.127, n=33); Harvest your farm on field 4 (growth 3 + silt 1 = 4 points) (v=-0.152, n=23)

### game 9008, ply 12, player 1: swing +1.02 (vs_opponent_view)
Situation:
Round 4 of 7, action 1 of 4 (order this round: P1, P0, P0, P1). At the end of this round the field with elevation 4 floods.
Scores: you (P1) 1, opponent (P0) 3.
Farms in supply: you 0, opponent 1. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | ?                               | YOURS growth 1       | 1
  2   | FLOODED                         | -                  | -
  3   | ?                               | YOURS growth 3       | 1
  4   | ?                               | YOURS growth 3       | 0
  5   | ?                               | opponent growth 1    | 0
  6   | ?                               | opponent growth 3    | 2
  7   | FLOODED                         | -                  | -
  8   | FLOODED                         | -                  | -
Chosen: Harvest your farm on field 3 (growth 3 + silt 1 = 4 points) (root value 0.622). Top alternatives: Harvest your farm on field 3 (growth 3 + silt 1 = 4 points) (v=0.662, n=786); Survey field 1 (privately learn its elevation) (v=0.519, n=83); Survey field 5 (privately learn its elevation) (v=0.549, n=72); Pass (v=0.488, n=34)

### game 9005, ply 11, player 0: swing -1.00 (self)
Situation:
Round 3 of 7, action 4 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 3 floods.
Scores: you (P0) 1, opponent (P1) 2.
Farms in supply: you 0, opponent 1. Farms lost to floods: you 0, opponent 1.
Field | elevation                   | farm                 | silt
  1   | ?                               | -                    | 0
  2   | ?                               | opponent growth 2    | 1
  3   | FLOODED                         | -                  | -
  4   | ?                               | YOURS growth 2       | 2
  5   | FLOODED                         | -                  | -
  6   | ?                               | YOURS growth 2       | 1
  7   | ?                               | -                    | 0
  8   | ?                               | YOURS growth 1       | 0
Chosen: Harvest your farm on field 6 (growth 2 + silt 1 = 3 points) (root value -0.416). Top alternatives: Harvest your farm on field 6 (growth 2 + silt 1 = 3 points) (v=-0.38, n=371); Harvest your farm on field 4 (growth 2 + silt 2 = 4 points) (v=-0.393, n=306); Pass (v=-0.408, n=156); Survey field 6 (privately learn its elevation) (v=-0.538, n=52)

### game 9008, ply 16, player 0: swing -0.99 (self)
Situation:
Round 5 of 7, action 1 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 5 floods.
Scores: you (P0) 8, opponent (P1) 5.
Farms in supply: you 1, opponent 0. Farms lost to floods: you 1, opponent 0.
Field | elevation                   | farm                 | silt
  1   | ?                               | opponent growth 2    | 2
  2   | FLOODED                         | -                  | -
  3   | FLOODED                         | -                  | -
  4   | ?                               | opponent growth 3    | 1
  5   | ?                               | YOURS growth 2       | 0
  6   | ?                               | opponent growth 1    | 0
  7   | FLOODED                         | -                  | -
  8   | FLOODED                         | -                  | -
Chosen: Harvest your farm on field 5 (growth 2 + silt 0 = 2 points) (root value -0.955). Top alternatives: Harvest your farm on field 5 (growth 2 + silt 0 = 2 points) (v=-0.949, n=421); Pass (v=-0.95, n=339); Survey field 4 (privately learn its elevation) (v=-0.972, n=239)

### game 9008, ply 11, player 0: swing +0.91 (vs_opponent_view)
Situation:
Round 3 of 7, action 4 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 3 floods.
Scores: you (P0) 3, opponent (P1) 1.
Farms in supply: you 1, opponent 0. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | ?                               | opponent growth 0    | 0
  2   | ?                               | -                    | 0
  3   | ?                               | opponent growth 2    | 0
  4   | ?                               | opponent growth 2    | 0
  5   | ?                               | YOURS growth 0       | 0
  6   | ?                               | YOURS growth 2       | 2
  7   | FLOODED                         | -                  | -
  8   | FLOODED                         | -                  | -
Chosen: Survey field 5 (privately learn its elevation) (root value 0.397). Top alternatives: Survey field 5 (privately learn its elevation) (v=0.411, n=344); Survey field 4 (privately learn its elevation) (v=0.411, n=225); Survey field 2 (privately learn its elevation) (v=0.438, n=224); Harvest your farm on field 5 (growth 0 + silt 0 = 0 points) (v=0.324, n=74)

### game 9004, ply 9, player 1: swing -0.90 (self)
Situation:
Round 3 of 7, action 2 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 3 floods.
Scores: you (P1) 0, opponent (P0) 1.
Farms in supply: you 0, opponent 0. Farms lost to floods: you 1, opponent 0.
Field | elevation                   | farm                 | silt
  1   | ?                               | opponent growth 2    | 0
  2   | ?                               | -                    | 0
  3   | ?                               | opponent growth 2    | 1
  4   | FLOODED                         | -                  | -
  5   | ?                               | YOURS growth 2       | 2
  6   | FLOODED                         | -                  | -
  7   | ?                               | YOURS growth 2       | 1
  8   | ?                               | opponent growth 1    | 0
Chosen: Survey field 3 (privately learn its elevation) (root value -0.733). Top alternatives: Survey field 3 (privately learn its elevation) (v=-0.713, n=344); Pass (v=-0.704, n=237); Harvest your farm on field 7 (growth 2 + silt 1 = 3 points) (v=-0.748, n=210); Survey field 8 (privately learn its elevation) (v=-0.764, n=105)

### game 9007, ply 8, player 0: swing +0.89 (vs_opponent_view)
Situation:
Round 3 of 7, action 1 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 3 floods.
Scores: you (P0) 1, opponent (P1) 0.
Farms in supply: you 0, opponent 0. Farms lost to floods: you 0, opponent 1.
Field | elevation                   | farm                 | silt
  1   | ?                               | -                    | 0
  2   | ?                               | YOURS growth 2       | 1
  3   | FLOODED                         | -                  | -
  4   | ?                               | opponent growth 2    | 1
  5   | ?                               | YOURS growth 2       | 1
  6   | FLOODED                         | -                  | -
  7   | ?                               | opponent growth 2    | 1
  8   | ?                               | YOURS growth 1       | 0
Chosen: Survey field 4 (privately learn its elevation) (root value 0.944). Top alternatives: Survey field 4 (privately learn its elevation) (v=0.967, n=350); Pass (v=0.94, n=178); Survey field 7 (privately learn its elevation) (v=0.927, n=154); Survey field 1 (privately learn its elevation) (v=0.93, n=142)

### game 9011, ply 8, player 0: swing +0.89 (vs_opponent_view)
Situation:
Round 3 of 7, action 1 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 3 floods.
Scores: you (P0) 1, opponent (P1) 0.
Farms in supply: you 1, opponent 0. Farms lost to floods: you 0, opponent 1.
Field | elevation                   | farm                 | silt
  1   | ?                               | YOURS growth 1       | 0
  2   | ?                               | -                    | 0
  3   | ?                               | YOURS growth 2       | 1
  4   | FLOODED                         | -                  | -
  5   | ?                               | opponent growth 2    | 2
  6   | FLOODED                         | -                  | -
  7   | ?                               | opponent growth 2    | 1
  8   | ?                               | -                    | 0
Chosen: Sow a farm on field 2 (root value 0.625). Top alternatives: Sow a farm on field 2 (v=0.657, n=900); Pass (v=0.404, n=28); Sow a farm on field 8 (v=0.477, n=26); Survey field 8 (privately learn its elevation) (v=0.376, n=25)

### game 9009, ply 8, player 0: swing -0.87 (self)
Situation:
Round 3 of 7, action 1 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 3 floods.
Scores: you (P0) 1, opponent (P1) 0.
Farms in supply: you 1, opponent 0. Farms lost to floods: you 1, opponent 0.
Field | elevation                   | farm                 | silt
  1   | ?                               | -                    | 1
  2   | FLOODED                         | -                  | -
  3   | ?                               | opponent growth 2    | 2
  4   | FLOODED                         | -                  | -
  5   | ?                               | YOURS growth 2       | 1
  6   | ?                               | opponent growth 1    | 0
  7   | ?                               | opponent growth 2    | 0
  8   | ?                               | -                    | 0
Chosen: Survey field 7 (privately learn its elevation) (root value -0.89). Top alternatives: Survey field 7 (privately learn its elevation) (v=-0.851, n=359); Sow a farm on field 1 (v=-0.897, n=184); Survey field 6 (privately learn its elevation) (v=-0.903, n=152); Pass (v=-0.901, n=150)

### game 9008, ply 15, player 1: swing +0.86 (vs_opponent_view)
Situation:
Round 4 of 7, action 4 of 4 (order this round: P1, P0, P0, P1). At the end of this round the field with elevation 4 floods.
Scores: you (P1) 5, opponent (P0) 8.
Farms in supply: you 1, opponent 1. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | ?                               | YOURS growth 1       | 1
  2   | FLOODED                         | -                  | -
  3   | ?                               | opponent growth 0    | 0
  4   | ?                               | YOURS growth 3       | 0
  5   | ?                               | opponent growth 1    | 0
  6   | ?                               | -                    | 0
  7   | FLOODED                         | -                  | -
  8   | FLOODED                         | -                  | -
Chosen: Sow a farm on field 6 (root value 0.825). Top alternatives: Sow a farm on field 6 (v=0.864, n=778); Pass (v=0.776, n=82); Survey field 5 (privately learn its elevation) (v=0.732, n=60); Survey field 1 (privately learn its elevation) (v=0.617, n=42)

### game 9007, ply 14, player 0: swing +0.85 (vs_opponent_view)
Situation:
Round 4 of 7, action 3 of 4 (order this round: P1, P0, P0, P1). At the end of this round the field with elevation 4 floods.
Scores: you (P0) 5, opponent (P1) 3.
Farms in supply: you 1, opponent 0. Farms lost to floods: you 0, opponent 1.
Field | elevation                   | farm                 | silt
  1   | FLOODED                         | -                  | -
  2   | ?                               | YOURS growth 3       | 2
  3   | FLOODED                         | -                  | -
  4   | ?                               | opponent growth 3    | 1
  5   | ?                               | -                    | 0
  6   | FLOODED                         | -                  | -
  7   | ?                               | opponent growth 0    | 0
  8   | ?                               | YOURS growth 2       | 0
Chosen: Sow a farm on field 5 (root value 0.988). Top alternatives: Sow a farm on field 5 (v=0.994, n=489); Pass (v=0.986, n=267); Harvest your farm on field 2 (growth 3 + silt 2 = 5 points) (v=0.982, n=152); Harvest your farm on field 8 (growth 2 + silt 0 = 2 points) (v=0.97, n=91)

### game 9007, ply 13, player 0: swing +0.84 (vs_opponent_view)
Situation:
Round 4 of 7, action 2 of 4 (order this round: P1, P0, P0, P1). At the end of this round the field with elevation 4 floods.
Scores: you (P0) 1, opponent (P1) 3.
Farms in supply: you 0, opponent 0. Farms lost to floods: you 0, opponent 1.
Field | elevation                   | farm                 | silt
  1   | FLOODED                         | -                  | -
  2   | ?                               | YOURS growth 3       | 2
  3   | FLOODED                         | -                  | -
  4   | ?                               | opponent growth 3    | 1
  5   | ?                               | YOURS growth 3       | 1
  6   | FLOODED                         | -                  | -
  7   | ?                               | opponent growth 0    | 0
  8   | ?                               | YOURS growth 2       | 0
Chosen: Harvest your farm on field 5 (growth 3 + silt 1 = 4 points) (root value 0.978). Top alternatives: Harvest your farm on field 5 (growth 3 + silt 1 = 4 points) (v=0.984, n=436); Pass (v=0.97, n=260); Harvest your farm on field 2 (growth 3 + silt 2 = 5 points) (v=0.978, n=188); Harvest your farm on field 8 (growth 2 + silt 0 = 2 points) (v=0.97, n=115)

### game 9010, ply 8, player 0: swing +0.84 (vs_opponent_view)
Situation:
Round 3 of 7, action 1 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 3 floods.
Scores: you (P0) 1, opponent (P1) 0.
Farms in supply: you 0, opponent 0. Farms lost to floods: you 0, opponent 1.
Field | elevation                   | farm                 | silt
  1   | FLOODED                         | -                  | -
  2   | ?                               | YOURS growth 1       | 1
  3   | ?                               | opponent growth 2    | 0
  4   | ?                               | opponent growth 1    | 0
  5   | ?                               | YOURS growth 2       | 1
  6   | FLOODED                         | -                  | -
  7   | ?                               | YOURS growth 2       | 1
  8   | ?                               | -                    | 0
Chosen: Survey field 4 (privately learn its elevation) (root value 0.828). Top alternatives: Survey field 4 (privately learn its elevation) (v=0.853, n=361); Harvest your farm on field 7 (growth 2 + silt 1 = 3 points) (v=0.82, n=235); Harvest your farm on field 2 (growth 1 + silt 1 = 2 points) (v=0.861, n=161); Survey field 3 (privately learn its elevation) (v=0.824, n=157)

### game 9007, ply 7, player 1: swing +0.84 (vs_opponent_view)
Situation:
Round 2 of 7, action 4 of 4 (order this round: P1, P0, P0, P1). At the end of this round the field with elevation 2 floods.
Scores: you (P1) 0, opponent (P0) 1.
Farms in supply: you 0, opponent 0. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | ?                               | -                    | 0
  2   | ?                               | opponent growth 1    | 0
  3   | ?                               | YOURS growth 0       | 0
  4   | ?                               | YOURS growth 1       | 0
  5   | ?                               | opponent growth 1    | 1
  6   | FLOODED                         | -                  | -
  7   | ?                               | YOURS growth 1       | 1
  8   | ?                               | opponent growth 0    | 0
Chosen: Pass (root value -0.052). Top alternatives: Pass (v=-0.034, n=396); Survey field 5 (privately learn its elevation) (v=0.002, n=207); Survey field 7 (privately learn its elevation) (v=-0.108, n=106); Harvest your farm on field 3 (growth 0 + silt 0 = 0 points) (v=0.001, n=87)

### game 9000, ply 8, player 0: swing +0.82 (vs_opponent_view)
Situation:
Round 3 of 7, action 1 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 3 floods.
Scores: you (P0) 1, opponent (P1) 0.
Farms in supply: you 0, opponent 0. Farms lost to floods: you 1, opponent 1.
Field | elevation                   | farm                 | silt
  1   | ?                               | -                    | 0
  2   | ?                               | YOURS growth 2       | 2
  3   | FLOODED                         | -                  | -
  4   | FLOODED                         | -                  | -
  5   | ?                               | YOURS growth 1       | 1
  6   | ?                               | opponent growth 2    | 0
  7   | ?                               | opponent growth 2    | 0
  8   | ?                               | -                    | 0
Chosen: Pass (root value 0.352). Top alternatives: Pass (v=0.344, n=326); Survey field 5 (privately learn its elevation) (v=0.365, n=234); Harvest your farm on field 5 (growth 1 + silt 1 = 2 points) (v=0.316, n=192); Harvest your farm on field 2 (growth 2 + silt 2 = 4 points) (v=0.481, n=162)

### game 9007, ply 12, player 1: swing +0.81 (vs_opponent_view)
Situation:
Round 4 of 7, action 1 of 4 (order this round: P1, P0, P0, P1). At the end of this round the field with elevation 4 floods.
Scores: you (P1) 3, opponent (P0) 1.
Farms in supply: you 1, opponent 0. Farms lost to floods: you 1, opponent 0.
Field | elevation                   | farm                 | silt
  1   | FLOODED                         | -                  | -
  2   | ?                               | opponent growth 3    | 2
  3   | FLOODED                         | -                  | -
  4   | ?                               | YOURS growth 3       | 1
  5   | ?                               | opponent growth 3    | 1
  6   | FLOODED                         | -                  | -
  7   | ?                               | -                    | 0
  8   | ?                               | opponent growth 2    | 0
Chosen: Sow a farm on field 7 (root value -0.139). Top alternatives: Sow a farm on field 7 (v=-0.096, n=906); Survey field 7 (privately learn its elevation) (v=-0.417, n=24); Harvest your farm on field 4 (growth 3 + silt 1 = 4 points) (v=-0.695, n=21); Survey field 8 (privately learn its elevation) (v=-0.471, n=21)

### game 9009, ply 7, player 1: swing +0.81 (vs_opponent_view)
Situation:
Round 2 of 7, action 4 of 4 (order this round: P1, P0, P0, P1). At the end of this round the field with elevation 2 floods.
Scores: you (P1) 0, opponent (P0) 1.
Farms in supply: you 0, opponent 1. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | ?                               | -                    | 0
  2   | ?                               | opponent growth 1    | 0
  3   | ?                               | YOURS growth 1       | 1
  4   | FLOODED                         | -                  | -
  5   | ?                               | opponent growth 1    | 1
  6   | ?                               | YOURS growth 0       | 0
  7   | ?                               | YOURS growth 1       | 0
  8   | ?                               | -                    | 0
Chosen: Pass (root value 0.828). Top alternatives: Pass (v=0.849, n=245); Survey field 6 (privately learn its elevation) (v=0.846, n=243); Survey field 7 (privately learn its elevation) (v=0.834, n=186); Survey field 5 (privately learn its elevation) (v=0.834, n=171)

### game 9003, ply 17, player 1: swing -0.80 (self)
Situation:
Round 5 of 7, action 2 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 5 floods.
Scores: you (P1) 5, opponent (P0) 11.
Farms in supply: you 2, opponent 1. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | ?                               | YOURS growth 3       | 0
  2   | ?                               | opponent growth 3    | 2
  3   | FLOODED                         | -                  | -
  4   | FLOODED                         | -                  | -
  5   | ?                               | -                    | 0
  6   | FLOODED                         | -                  | -
  7   | ?                               | opponent growth 1    | 0
  8   | FLOODED                         | -                  | -
Chosen: Harvest your farm on field 1 (growth 3 + silt 0 = 3 points) (root value -0.998). Top alternatives: Harvest your farm on field 1 (growth 3 + silt 0 = 3 points) (v=-0.999, n=354); Survey field 2 (privately learn its elevation) (v=-0.997, n=239); Pass (v=-0.999, n=215); Sow a farm on field 5 (v=-0.996, n=191)

### game 9011, ply 7, player 1: swing +0.80 (vs_opponent_view)
Situation:
Round 2 of 7, action 4 of 4 (order this round: P1, P0, P0, P1). At the end of this round the field with elevation 2 floods.
Scores: you (P1) 0, opponent (P0) 1.
Farms in supply: you 0, opponent 1. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | ?                               | opponent growth 0    | 0
  2   | ?                               | -                    | 0
  3   | ?                               | opponent growth 1    | 0
  4   | ?                               | YOURS growth 0       | 0
  5   | ?                               | YOURS growth 1       | 1
  6   | FLOODED                         | -                  | -
  7   | ?                               | YOURS growth 1       | 1
  8   | ?                               | -                    | 0
Chosen: Pass (root value 0.262). Top alternatives: Pass (v=0.288, n=566); Survey field 2 (privately learn its elevation) (v=0.343, n=207); Survey field 5 (privately learn its elevation) (v=0.246, n=133); Survey field 4 (privately learn its elevation) (v=0.111, n=56)

### game 9003, ply 16, player 0: swing +0.79 (vs_opponent_view)
Situation:
Round 5 of 7, action 1 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 5 floods.
Scores: you (P0) 6, opponent (P1) 5.
Farms in supply: you 0, opponent 2. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | ?                               | opponent growth 3    | 0
  2   | ?                               | YOURS growth 3       | 2
  3   | FLOODED                         | -                  | -
  4   | FLOODED                         | -                  | -
  5   | ?                               | YOURS growth 3       | 2
  6   | FLOODED                         | -                  | -
  7   | ?                               | YOURS growth 1       | 0
  8   | FLOODED                         | -                  | -
Chosen: Harvest your farm on field 5 (growth 3 + silt 2 = 5 points) (root value 0.997). Top alternatives: Harvest your farm on field 5 (growth 3 + silt 2 = 5 points) (v=0.999, n=471); Pass (v=1.0, n=197); Survey field 1 (privately learn its elevation) (v=0.999, n=195); Harvest your farm on field 7 (growth 1 + silt 0 = 1 points) (v=0.987, n=87)

### game 9003, ply 15, player 1: swing +0.78 (vs_opponent_view)
Situation:
Round 4 of 7, action 4 of 4 (order this round: P1, P0, P0, P1). At the end of this round the field with elevation 4 floods.
Scores: you (P1) 1, opponent (P0) 6.
Farms in supply: you 1, opponent 0. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | ?                               | YOURS growth 2       | 0
  2   | ?                               | opponent growth 3    | 1
  3   | FLOODED                         | -                  | -
  4   | ?                               | YOURS growth 3       | 1
  5   | ?                               | opponent growth 2    | 1
  6   | FLOODED                         | -                  | -
  7   | ?                               | opponent growth 0    | 0
  8   | FLOODED                         | -                  | -
Chosen: Harvest your farm on field 4 (growth 3 + silt 1 = 4 points) (root value -0.204). Top alternatives: Harvest your farm on field 4 (growth 3 + silt 1 = 4 points) (v=-0.194, n=981); Harvest your farm on field 1 (growth 2 + silt 0 = 2 points) (v=-0.617, n=6); Survey field 4 (privately learn its elevation) (v=-0.72, n=5); Survey field 2 (privately learn its elevation) (v=-0.85, n=4)

### game 9002, ply 8, player 0: swing +0.78 (vs_opponent_view)
Situation:
Round 3 of 7, action 1 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 3 floods.
Scores: you (P0) 1, opponent (P1) 0.
Farms in supply: you 1, opponent 0. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | ?                               | opponent growth 1    | 0
  2   | ?                               | YOURS growth 2       | 1
  3   | FLOODED                         | -                  | -
  4   | ?                               | opponent growth 2    | 1
  5   | ?                               | -                    | 0
  6   | ?                               | opponent growth 2    | 1
  7   | FLOODED                         | -                  | -
  8   | ?                               | YOURS growth 2       | 1
Chosen: Sow a farm on field 5 (root value 0.302). Top alternatives: Sow a farm on field 5 (v=0.323, n=967); Survey field 4 (privately learn its elevation) (v=-0.038, n=13); Harvest your farm on field 8 (growth 2 + silt 1 = 3 points) (v=-0.357, n=7); Pass (v=-0.4, n=6)

## Example complete games (move list with values)
### game 9000 result [1.0, -1.0]
 0 P0: Sow a farm on field 2  (v=-0.152)
 1 P1: Sow a farm on field 6  (v=0.057)
 2 P1: Sow a farm on field 7  (v=0.168)
 3 P0: Sow a farm on field 3  (v=0.176)
 4 P1: Sow a farm on field 4  (v=0.411)
 5 P0: Sow a farm on field 5  (v=0.231)
 6 P0: Survey field 2 (privately learn its elevation)  (v=0.222)
 7 P1: Survey field 5 (privately learn its elevation)  (v=0.473)
 8 P0: Pass  (v=0.352)
 9 P1: Harvest your farm on field 6 (growth 2 + silt 0 = 2 points)  (v=0.21)
10 P1: Sow a farm on field 6  (v=0.303)
11 P0: Survey field 5 (privately learn its elevation)  (v=0.294)
12 P1: Harvest your farm on field 7 (growth 3 + silt 0 = 3 points)  (v=0.329)
13 P0: Harvest your farm on field 5 (growth 2 + silt 1 = 3 points)  (v=0.351)
14 P0: Sow a farm on field 8  (v=0.357)
15 P1: Sow a farm on field 5  (v=-0.093)
16 P0: Pass  (v=0.282)
17 P1: Harvest your farm on field 5 (growth 1 + silt 0 = 1 points)  (v=-0.157)
18 P1: Harvest your farm on field 6 (growth 2 + silt 1 = 3 points)  (v=-0.181)
19 P0: Survey field 6 (privately learn its elevation)  (v=0.535)
20 P1: Sow a farm on field 6  (v=-0.435)
21 P0: Pass  (v=0.559)
22 P0: Harvest your farm on field 2 (growth 3 + silt 4 = 7 points)  (v=0.593)
23 P1: Pass  (v=-0.602)
24 P0: Harvest your farm on field 8 (growth 3 + silt 1 = 4 points)  (v=0.604)
25 P1: Pass  (v=-0.611)
26 P1: Sow a farm on field 8  (v=-0.604)
27 P0: Pass  (v=None)
Final position:
history=[2, 5, 0, 1, 4, 7, 3, 6, 3, 7, 0, 6, 1, 5, 1, 5, 6, 2, 3, 4, 17, 20, 24, 13, 5, 20, 14, 12, 7, 4, 24, 12, 13, 21, 5, 24, 9, 24, 15, 24, 7, 24]
P0 view:
Game over.
Scores: you (P0) 15, opponent (P1) 14.
Farms in supply: you 2, opponent 0. Farms lost to floods: you 1, opponent 2.
Field | elevation                   | farm                 | silt
  1   | FLOODED                         | -                  | -
  2   | FLOODED                         | -                  | -
  3   | FLOODED                         | -                  | -
  4   | FLOODED                         | -                  | -
  5   | FLOODED                         | -                  | -
  6   | ?                               | opponent growth 2    | 3
  7   | FLOODED                         | -                  | -
  8   | FLOODED                         | -                  | -
P1 view:
Game over.
Scores: you (P1) 14, opponent (P0) 15.
Farms in supply: you 0, opponent 2. Farms lost to floods: you 2, opponent 1.
Field | elevation                   | farm                 | silt
  1   | FLOODED                         | -                  | -
  2   | FLOODED                         | -                  | -
  3   | FLOODED                         | -                  | -
  4   | FLOODED                         | -                  | -
  5   | FLOODED                         | -                  | -
  6   | ?                               | YOURS growth 2       | 3
  7   | FLOODED                         | -                  | -
  8   | FLOODED                         | -                  | -

### game 9001 result [1.0, -1.0]
 0 P0: Sow a farm on field 7  (v=0.243)
 1 P1: Sow a farm on field 1  (v=-0.185)
 2 P1: Sow a farm on field 3  (v=-0.146)
 3 P0: Sow a farm on field 5  (v=0.657)
 4 P1: Sow a farm on field 6  (v=-0.663)
 5 P0: Sow a farm on field 4  (v=0.931)
 6 P0: Pass  (v=0.932)
 7 P1: Survey field 4 (privately learn its elevation)  (v=-0.567)
 8 P0: Survey field 2 (privately learn its elevation)  (v=0.938)
 9 P1: Harvest your farm on field 6 (growth 1 + silt 0 = 1 points)  (v=-0.564)
10 P1: Survey field 6 (privately learn its elevation)  (v=-0.513)
11 P0: Pass  (v=0.914)
12 P1: Harvest your farm on field 3 (growth 3 + silt 1 = 4 points)  (v=-0.93)
13 P0: Pass  (v=0.911)
14 P0: Survey field 3 (privately learn its elevation)  (v=0.932)
15 P1: Sow a farm on field 3  (v=-0.951)
16 P0: Harvest your farm on field 4 (growth 3 + silt 0 = 3 points)  (v=0.954)
17 P1: Survey field 5 (privately learn its elevation)  (v=-0.982)
18 P1: Survey field 7 (privately learn its elevation)  (v=-0.975)
19 P0: Pass  (v=0.958)
20 P1: Harvest your farm on field 3 (growth 2 + silt 1 = 3 points)  (v=-0.981)
21 P0: Harvest your farm on field 5 (growth 3 + silt 2 = 5 points)  (v=0.953)
22 P0: Sow a farm on field 5  (v=0.972)
23 P1: Sow a farm on field 3  (v=-0.997)
24 P0: Harvest your farm on field 5 (growth 1 + silt 1 = 2 points)  (v=0.996)
25 P1: Pass  (v=-1.0)
26 P1: Sow a farm on field 5  (v=-1.0)
27 P0: Harvest your farm on field 7 (growth 3 + silt 2 = 5 points)  (v=1.0)
Final position:
history=[0, 2, 5, 4, 6, 3, 7, 1, 4, 3, 6, 7, 1, 2, 6, 0, 2, 4, 5, 3, 24, 19, 17, 13, 21, 24, 10, 24, 18, 2, 11, 20, 22, 24, 10, 12, 4, 2, 12, 24, 4, 14]
P0 view:
Game over.
Scores: you (P0) 16, opponent (P1) 8.
Farms in supply: you 3, opponent 0. Farms lost to floods: you 0, opponent 3.
Field | elevation                   | farm                 | silt
  1   | FLOODED                         | -                  | -
  2   | FLOODED                         | -                  | -
  3   | FLOODED                         | -                  | -
  4   | FLOODED                         | -                  | -
  5   | FLOODED                         | -                  | -
  6   | FLOODED                         | -                  | -
  7   | ?                               | -                    | 1
  8   | FLOODED                         | -                  | -
P1 view:
Game over.
Scores: you (P1) 8, opponent (P0) 16.
Farms in supply: you 0, opponent 3. Farms lost to floods: you 3, opponent 0.
Field | elevation                   | farm                 | silt
  1   | FLOODED                         | -                  | -
  2   | FLOODED                         | -                  | -
  3   | FLOODED                         | -                  | -
  4   | FLOODED                         | -                  | -
  5   | FLOODED                         | -                  | -
  6   | FLOODED                         | -                  | -
  7   | ?                               | -                    | 1
  8   | FLOODED                         | -                  | -

### game 9002 result [1.0, -1.0]
 0 P0: Sow a farm on field 2  (v=-0.071)
 1 P1: Sow a farm on field 4  (v=0.387)
 2 P1: Sow a farm on field 6  (v=0.457)
 3 P0: Sow a farm on field 8  (v=-0.036)
 4 P1: Sow a farm on field 1  (v=0.376)
 5 P0: Survey field 5 (privately learn its elevation)  (v=0.129)
 6 P0: Survey field 8 (privately learn its elevation)  (v=0.262)
 7 P1: Survey field 5 (privately learn its elevation)  (v=0.475)
 8 P0: Sow a farm on field 5  (v=0.302)
 9 P1: Harvest your farm on field 6 (growth 2 + silt 1 = 3 points)  (v=0.167)
10 P1: Sow a farm on field 6  (v=0.224)
11 P0: Survey field 4 (privately learn its elevation)  (v=0.545)
12 P1: Harvest your farm on field 4 (growth 3 + silt 1 = 4 points)  (v=-0.444)
13 P0: Harvest your farm on field 2 (growth 3 + silt 2 = 5 points)  (v=0.676)
14 P0: Sow a farm on field 4  (v=0.712)
15 P1: Survey field 8 (privately learn its elevation)  (v=-0.119)
16 P0: Harvest your farm on field 8 (growth 3 + silt 1 = 4 points)  (v=0.746)
17 P1: Harvest your farm on field 6 (growth 2 + silt 0 = 2 points)  (v=-0.699)
18 P1: Sow a farm on field 6  (v=-0.689)
19 P0: Harvest your farm on field 4 (growth 1 + silt 1 = 2 points)  (v=0.722)
20 P1: Pass  (v=-0.722)
21 P0: Harvest your farm on field 5 (growth 3 + silt 1 = 4 points)  (v=0.753)
22 P0: Sow a farm on field 5  (v=0.78)
23 P1: Pass  (v=-0.803)
24 P0: Harvest your farm on field 5 (growth 1 + silt 0 = 1 points)  (v=0.808)
25 P1: Pass  (v=-0.811)
26 P1: Sow a farm on field 5  (v=-0.806)
27 P0: Pass  (v=0.8)
Final position:
history=[2, 3, 0, 4, 6, 7, 1, 5, 0, 1, 2, 5, 3, 6, 1, 3, 5, 7, 0, 20, 23, 20, 4, 13, 5, 19, 11, 9, 3, 23, 15, 13, 5, 11, 24, 12, 4, 24, 12, 24, 4, 24]
P0 view:
Game over.
Scores: you (P0) 17, opponent (P1) 14.
Farms in supply: you 3, opponent 0. Farms lost to floods: you 0, opponent 2.
Field | elevation                   | farm                 | silt
  1   | FLOODED                         | -                  | -
  2   | FLOODED                         | -                  | -
  3   | FLOODED                         | -                  | -
  4   | FLOODED                         | -                  | -
  5   | FLOODED                         | -                  | -
  6   | ?                               | opponent growth 3    | 2
  7   | FLOODED                         | -                  | -
  8   | FLOODED                         | -                  | -
P1 view:
Game over.
Scores: you (P1) 14, opponent (P0) 17.
Farms in supply: you 0, opponent 3. Farms lost to floods: you 2, opponent 0.
Field | elevation                   | farm                 | silt
  1   | FLOODED                         | -                  | -
  2   | FLOODED                         | -                  | -
  3   | FLOODED                         | -                  | -
  4   | FLOODED                         | -                  | -
  5   | FLOODED                         | -                  | -
  6   | ?                               | YOURS growth 3       | 2
  7   | FLOODED                         | -                  | -
  8   | FLOODED                         | -                  | -
