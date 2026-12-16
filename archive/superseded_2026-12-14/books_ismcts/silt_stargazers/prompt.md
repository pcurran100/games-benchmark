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
# Silt & Stargazers

Players are numbered Player 0 (moves first) and Player 1.

## Components
- 8 fields in a row, numbered 1-8, each hiding an elevation tile. The tiles are a permutation of 1-8.
- 3 farm tokens per player. Each farm has a growth value (0-3), and each field has a silt count.

## Setup
3 random fields are shown privately to Player 0, and 3 of the other 5 are shown privately to Player 1. Nobody is shown the last 2. Each player has 3 farms in supply. **Komi:** Player 0 starts with 1 point and Player 1 with 0. (The design's komi went to Player 1, but self-play showed Player 1 is already slightly favoured.)

## Turn structure
There are 7 rounds. Player 0 starts the odd rounds and Player 1 starts the even rounds. Each round has 4 actions in snake order (Start, Other, Other, Start), so round 1 is P0, P1, P1, P0 and round 2 is P1, P0, P0, P1. Each player takes 14 actions.

After the 4th action of round r, the round ends:
1. **Flood:** the field with elevation r floods, and its elevation becomes public. Any farm on it is destroyed, and that token is lost for good. A flooded field can never be used again.
2. **Silt:** the nearest unflooded field on each side of the flooded field gains 1 silt, if such a field exists.
3. **Growth:** every surviving farm gains 1 growth, up to a maximum of 3.

## Actions (one per action slot)
- **Sow field f:** place a farm from your supply on f, which must be unflooded and empty (one farm per field). The farm starts at growth 0.
- **Harvest field f:** remove your farm from f and score its growth plus the silt on f. The silt on f resets to 0, and the farm goes back to your supply so you can sow it again.
- **Survey field f:** privately learn the elevation of f. The field must be unflooded and its elevation unknown to you (not shown to you at setup, not already surveyed).
- **Pass:** always legal.

## Information
All actions are public, including which field was surveyed (but not the result). So are floods, flooded elevations, growth, silt and scores. Each player privately knows only the fields shown to them at setup and their own survey results. You never learn which fields your opponent was shown, but nobody can survey a field they already know.

## End and scoring
After the round-7 end, only the elevation-8 field is left. A farm on it automatically scores its growth plus silt for its owner. The higher total wins, and equal totals are a draw.

## Notes
- A farm on elevation e can be harvested up to its owner's last action in round e.
- A farm needs 3 round-ends to reach full growth. Harvesting early wastes actions, and harvesting late loses the token.
- The elevation-8 field never floods and collects silt from many floods.
- Sowing a field blocks it from your opponent, and it also hints at what you know.


# SELF-PLAY DIGEST
# Annotated self-play digest: silt_stargazers
12 games of the strongest agent against itself. Seat-0 wins 8, draws 0, seat-1 wins 4. Mean decisions per game: 28.0.

## Most frequent moves by phase (move description: count)
- opening: Sow a farm on field 2: 12, Sow a farm on field 5: 11, Sow a farm on field 4: 11, Sow a farm on field 3: 11, Sow a farm on field 7: 10, Sow a farm on field 6: 7, Sow a farm on field 1: 7, Sow a farm on field 8: 6, Survey field 7 (privately learn its elevation): 6, Survey field 1 (privately learn its elevation): 5, Pass: 4, Survey field 2 (privately learn its elevation): 4
- middlegame: Pass: 15, Sow a farm on field 5: 5, Survey field 5 (privately learn its elevation): 5, Sow a farm on field 2: 4, Sow a farm on field 8: 4, Sow a farm on field 7: 4, Sow a farm on field 3: 4, Survey field 6 (privately learn its elevation): 3, Survey field 2 (privately learn its elevation): 3, Sow a farm on field 6: 3, Sow a farm on field 4: 3, Survey field 3 (privately learn its elevation): 3
- endgame: Pass: 24, Sow a farm on field 5: 9, Sow a farm on field 3: 5, Sow a farm on field 7: 5, Sow a farm on field 2: 4, Sow a farm on field 6: 3, Survey field 5 (privately learn its elevation): 3, Survey field 6 (privately learn its elevation): 3, Sow a farm on field 1: 3, Sow a farm on field 8: 3, Survey field 2 (privately learn its elevation): 2, Harvest your farm on field 5 (growth 3 + silt 2 = 5 points): 2

## Critical moments (largest value swings), with the mover's view
### game 9007, ply 11, player 0: swing +1.14 (vs_opponent_view)
Situation:
Round 3 of 7, action 4 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 3 floods.
Scores: you (P0) 2, opponent (P1) 0.
Farms in supply: you 0, opponent 0. Farms lost to floods: you 1, opponent 0.
Field | elevation                   | farm                 | silt
  1   | ?                               | -                    | 0
  2   | 8 (dealt to you) [opp surveyed] | YOURS growth 2       | 1
  3   | 2 (FLOODED)                     | -                  | -
  4   | ?                               | opponent growth 1    | 1
  5   | 5 (dealt to you)                | opponent growth 2    | 1
  6   | 1 (FLOODED)                     | -                  | -
  7   | ?                               | opponent growth 2    | 1
  8   | 7 (dealt to you) [opp surveyed] | YOURS growth 0       | 0
Elevations you have not located yet: 3, 4, 6.
Chosen: Harvest your farm on field 2 (growth 2 + silt 1 = 3 points) (root value 0.612). Top alternatives: Harvest your farm on field 2 (growth 2 + silt 1 = 3 points) (v=0.675, n=243); Survey field 7 (privately learn its elevation) (v=0.665, n=227); Pass (v=0.634, n=191); Survey field 1 (privately learn its elevation) (v=0.576, n=144)

### game 9002, ply 14, player 0: swing +1.13 (vs_opponent_view)
Situation:
Round 4 of 7, action 3 of 4 (order this round: P1, P0, P0, P1). At the end of this round the field with elevation 4 floods.
Scores: you (P0) 8, opponent (P1) 5.
Farms in supply: you 1, opponent 2. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | 3 (FLOODED)                     | -                  | -
  2   | 4 (dealt to you)                | -                    | 0
  3   | 1 (FLOODED)                     | -                  | -
  4   | ?                               | YOURS growth 1       | 0
  5   | 7 (you surveyed)                | YOURS growth 2       | 0
  6   | ?                               | opponent growth 3    | 1
  7   | 2 (FLOODED)                     | -                  | -
  8   | ? [opp surveyed]                | -                    | 0
Elevations you have not located yet: 5, 6, 8.
Chosen: Sow a farm on field 8 (root value 0.768). Top alternatives: Sow a farm on field 8 (v=0.952, n=478); Survey field 6 (privately learn its elevation) (v=0.687, n=115); Survey field 8 (privately learn its elevation) (v=0.679, n=106); Pass (v=0.679, n=106)

### game 9006, ply 9, player 1: swing -1.11 (self)
Situation:
Round 3 of 7, action 2 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 3 floods.
Scores: you (P1) 0, opponent (P0) 4.
Farms in supply: you 0, opponent 1. Farms lost to floods: you 1, opponent 0.
Field | elevation                   | farm                 | silt
  1   | 8 (dealt to you) [opp surveyed] | YOURS growth 2       | 0
  2   | 3 (dealt to you)                | YOURS growth 2       | 0
  3   | ?                               | -                    | 0
  4   | 2 (FLOODED)                     | -                  | -
  5   | ?                               | opponent growth 2    | 1
  6   | 4 (dealt to you)                | -                    | 0
  7   | 5 (you surveyed)                | opponent growth 1    | 1
  8   | 1 (FLOODED)                     | -                  | -
Elevations you have not located yet: 6, 7.
Chosen: Harvest your farm on field 2 (growth 2 + silt 0 = 2 points) (root value -0.992). Top alternatives: Harvest your farm on field 2 (growth 2 + silt 0 = 2 points) (v=-0.981, n=212); Survey field 5 (privately learn its elevation) (v=-0.99, n=202); Harvest your farm on field 1 (growth 2 + silt 0 = 2 points) (v=-0.995, n=197); Survey field 3 (privately learn its elevation) (v=-0.995, n=197)

### game 9002, ply 11, player 0: swing +1.08 (vs_opponent_view)
Situation:
Round 3 of 7, action 4 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 3 floods.
Scores: you (P0) 3, opponent (P1) 1.
Farms in supply: you 0, opponent 1. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | 3 (dealt to you)                | -                    | 0
  2   | 4 (dealt to you)                | YOURS growth 2       | 1
  3   | 1 (FLOODED)                     | -                  | -
  4   | ?                               | YOURS growth 0       | 0
  5   | ?                               | YOURS growth 1       | 0
  6   | ?                               | opponent growth 2    | 1
  7   | 2 (FLOODED)                     | -                  | -
  8   | ? [opp surveyed]                | opponent growth 2    | 1
Elevations you have not located yet: 5, 6, 7, 8.
Chosen: Survey field 5 (privately learn its elevation) (root value 0.533). Top alternatives: Survey field 5 (privately learn its elevation) (v=0.646, n=280); Survey field 4 (privately learn its elevation) (v=0.641, n=276); Harvest your farm on field 2 (growth 2 + silt 1 = 3 points) (v=0.532, n=154); Survey field 8 (privately learn its elevation) (v=0.475, n=118)

### game 9002, ply 13, player 0: swing +1.03 (vs_opponent_view)
Situation:
Round 4 of 7, action 2 of 4 (order this round: P1, P0, P0, P1). At the end of this round the field with elevation 4 floods.
Scores: you (P0) 3, opponent (P1) 5.
Farms in supply: you 0, opponent 2. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | 3 (FLOODED)                     | -                  | -
  2   | 4 (dealt to you)                | YOURS growth 3       | 2
  3   | 1 (FLOODED)                     | -                  | -
  4   | ?                               | YOURS growth 1       | 0
  5   | 7 (you surveyed)                | YOURS growth 2       | 0
  6   | ?                               | opponent growth 3    | 1
  7   | 2 (FLOODED)                     | -                  | -
  8   | ? [opp surveyed]                | -                    | 0
Elevations you have not located yet: 5, 6, 8.
Chosen: Harvest your farm on field 2 (growth 3 + silt 2 = 5 points) (root value 0.666). Top alternatives: Harvest your farm on field 2 (growth 3 + silt 2 = 5 points) (v=0.785, n=887); Survey field 4 (privately learn its elevation) (v=-0.12, n=25); Survey field 6 (privately learn its elevation) (v=-0.12, n=25); Survey field 8 (privately learn its elevation) (v=-0.263, n=19)

### game 9006, ply 8, player 0: swing +1.02 (vs_opponent_view)
Situation:
Round 3 of 7, action 1 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 3 floods.
Scores: you (P0) 1, opponent (P1) 0.
Farms in supply: you 0, opponent 0. Farms lost to floods: you 0, opponent 1.
Field | elevation                   | farm                 | silt
  1   | 8 (you surveyed)                | opponent growth 2    | 0
  2   | ?                               | opponent growth 2    | 0
  3   | ?                               | YOURS growth 2       | 1
  4   | 2 (FLOODED)                     | -                  | -
  5   | 6 (dealt to you)                | YOURS growth 2       | 1
  6   | ?                               | -                    | 0
  7   | 5 (dealt to you) [opp surveyed] | YOURS growth 1       | 1
  8   | 1 (FLOODED)                     | -                  | -
Elevations you have not located yet: 3, 4, 7.
Chosen: Harvest your farm on field 3 (growth 2 + silt 1 = 3 points) (root value 0.894). Top alternatives: Harvest your farm on field 3 (growth 2 + silt 1 = 3 points) (v=0.938, n=176); Survey field 3 (privately learn its elevation) (v=0.929, n=170); Survey field 2 (privately learn its elevation) (v=0.929, n=169); Pass (v=0.897, n=145)

### game 9002, ply 10, player 1: swing +0.99 (vs_opponent_view)
Situation:
Round 3 of 7, action 3 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 3 floods.
Scores: you (P1) 1, opponent (P0) 3.
Farms in supply: you 1, opponent 0. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | ?                               | -                    | 0
  2   | ?                               | opponent growth 2    | 1
  3   | 1 (FLOODED)                     | -                  | -
  4   | 5 (dealt to you)                | opponent growth 0    | 0
  5   | ?                               | opponent growth 1    | 0
  6   | 8 (dealt to you)                | YOURS growth 2       | 1
  7   | 2 (FLOODED)                     | -                  | -
  8   | 6 (you surveyed)                | YOURS growth 2       | 1
Elevations you have not located yet: 3, 4, 7.
Chosen: Pass (root value 0.547). Top alternatives: Pass (v=0.612, n=196); Survey field 2 (privately learn its elevation) (v=0.578, n=173); Survey field 5 (privately learn its elevation) (v=0.578, n=166); Survey field 1 (privately learn its elevation) (v=0.533, n=135)

### game 9004, ply 19, player 0: swing -0.98 (self)
Situation:
Round 5 of 7, action 4 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 5 floods.
Scores: you (P0) 6, opponent (P1) 8.
Farms in supply: you 1, opponent 1. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | 8 (dealt to you) [opp surveyed] | YOURS growth 3       | 1
  2   | 4 (FLOODED)                     | -                  | -
  3   | 7 (dealt to you) [opp surveyed] | opponent growth 3    | 2
  4   | 2 (FLOODED)                     | -                  | -
  5   | 6 (you surveyed)                | opponent growth 0    | 0
  6   | 1 (FLOODED)                     | -                  | -
  7   | 3 (FLOODED)                     | -                  | -
  8   | ?                               | YOURS growth 1       | 0
Elevations you have not located yet: 5.
Chosen: Harvest your farm on field 1 (growth 3 + silt 1 = 4 points) (root value -0.904). Top alternatives: Harvest your farm on field 1 (growth 3 + silt 1 = 4 points) (v=-0.854, n=356); Harvest your farm on field 8 (growth 1 + silt 0 = 1 points) (v=-0.888, n=277); Survey field 8 (privately learn its elevation) (v=-0.962, n=185); Pass (v=-0.967, n=181)

### game 9004, ply 18, player 1: swing +0.93 (vs_opponent_view)
Situation:
Round 5 of 7, action 3 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 5 floods.
Scores: you (P1) 8, opponent (P0) 6.
Farms in supply: you 2, opponent 1. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | 8 (you surveyed)                | opponent growth 3    | 1
  2   | 4 (FLOODED)                     | -                  | -
  3   | 7 (you surveyed)                | YOURS growth 3       | 2
  4   | 2 (FLOODED)                     | -                  | -
  5   | 6 (dealt to you) [opp surveyed] | -                    | 0
  6   | 1 (FLOODED)                     | -                  | -
  7   | 3 (FLOODED)                     | -                  | -
  8   | ?                               | opponent growth 1    | 0
Elevations you have not located yet: 5.
Chosen: Sow a farm on field 5 (root value 0.852). Top alternatives: Sow a farm on field 5 (v=0.927, n=893); Pass (v=0.286, n=42); Harvest your farm on field 3 (growth 3 + silt 2 = 5 points) (v=0.222, n=36); Survey field 8 (privately learn its elevation) (v=0.107, n=28)

### game 9007, ply 12, player 1: swing -0.91 (self)
Situation:
Round 4 of 7, action 1 of 4 (order this round: P1, P0, P0, P1). At the end of this round the field with elevation 4 floods.
Scores: you (P1) 0, opponent (P0) 5.
Farms in supply: you 0, opponent 1. Farms lost to floods: you 0, opponent 1.
Field | elevation                   | farm                 | silt
  1   | 3 (FLOODED)                     | -                  | -
  2   | 8 (you surveyed)                | -                    | 1
  3   | 2 (FLOODED)                     | -                  | -
  4   | 6 (dealt to you)                | YOURS growth 2       | 1
  5   | ?                               | YOURS growth 3       | 1
  6   | 1 (FLOODED)                     | -                  | -
  7   | ?                               | YOURS growth 3       | 1
  8   | 7 (you surveyed)                | opponent growth 1    | 0
Elevations you have not located yet: 4, 5.
Chosen: Harvest your farm on field 7 (growth 3 + silt 1 = 4 points) (root value -0.383). Top alternatives: Harvest your farm on field 7 (growth 3 + silt 1 = 4 points) (v=-0.232, n=482); Harvest your farm on field 4 (growth 2 + silt 1 = 3 points) (v=-0.423, n=163); Survey field 5 (privately learn its elevation) (v=-0.518, n=110); Harvest your farm on field 5 (growth 3 + silt 1 = 4 points) (v=-0.553, n=94)

### game 9002, ply 12, player 1: swing +0.89 (vs_opponent_view)
Situation:
Round 4 of 7, action 1 of 4 (order this round: P1, P0, P0, P1). At the end of this round the field with elevation 4 floods.
Scores: you (P1) 1, opponent (P0) 3.
Farms in supply: you 1, opponent 0. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | 3 (FLOODED)                     | -                  | -
  2   | ?                               | opponent growth 3    | 2
  3   | 1 (FLOODED)                     | -                  | -
  4   | 5 (dealt to you)                | opponent growth 1    | 0
  5   | ? [opp surveyed]                | opponent growth 2    | 0
  6   | 8 (dealt to you)                | YOURS growth 3       | 1
  7   | 2 (FLOODED)                     | -                  | -
  8   | 6 (you surveyed)                | YOURS growth 3       | 1
Elevations you have not located yet: 4, 7.
Chosen: Harvest your farm on field 8 (growth 3 + silt 1 = 4 points) (root value 0.361). Top alternatives: Harvest your farm on field 8 (growth 3 + silt 1 = 4 points) (v=0.491, n=647); Survey field 5 (privately learn its elevation) (v=0.171, n=105); Survey field 2 (privately learn its elevation) (v=0.122, n=90); Harvest your farm on field 6 (growth 3 + silt 1 = 4 points) (v=0.098, n=82)

### game 9011, ply 8, player 0: swing +0.88 (vs_opponent_view)
Situation:
Round 3 of 7, action 1 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 3 floods.
Scores: you (P0) 1, opponent (P1) 0.
Farms in supply: you 1, opponent 0. Farms lost to floods: you 0, opponent 1.
Field | elevation                   | farm                 | silt
  1   | 5 (you surveyed)                | YOURS growth 1       | 0
  2   | 7 (you surveyed)                | -                    | 0
  3   | 8 (dealt to you)                | YOURS growth 2       | 1
  4   | 2 (FLOODED)                     | -                  | -
  5   | 3 (dealt to you)                | opponent growth 2    | 2
  6   | 1 (FLOODED)                     | -                  | -
  7   | ?                               | opponent growth 2    | 1
  8   | ?                               | -                    | 0
Elevations you have not located yet: 4, 6.
Chosen: Sow a farm on field 2 (root value 0.589). Top alternatives: Sow a farm on field 2 (v=0.753, n=588); Survey field 8 (privately learn its elevation) (v=0.469, n=113); Harvest your farm on field 1 (growth 1 + silt 0 = 1 points) (v=0.449, n=107); Survey field 7 (privately learn its elevation) (v=0.427, n=96)

### game 9002, ply 9, player 1: swing +0.88 (vs_opponent_view)
Situation:
Round 3 of 7, action 2 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 3 floods.
Scores: you (P1) 0, opponent (P0) 3.
Farms in supply: you 0, opponent 0. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | ?                               | YOURS growth 1       | 0
  2   | ?                               | opponent growth 2    | 1
  3   | 1 (FLOODED)                     | -                  | -
  4   | 5 (dealt to you)                | opponent growth 0    | 0
  5   | ?                               | opponent growth 1    | 0
  6   | 8 (dealt to you)                | YOURS growth 2       | 1
  7   | 2 (FLOODED)                     | -                  | -
  8   | 6 (you surveyed)                | YOURS growth 2       | 1
Elevations you have not located yet: 3, 4, 7.
Chosen: Harvest your farm on field 1 (growth 1 + silt 0 = 1 points) (root value 0.438). Top alternatives: Harvest your farm on field 1 (growth 1 + silt 0 = 1 points) (v=0.52, n=229); Harvest your farm on field 6 (growth 2 + silt 1 = 3 points) (v=0.52, n=225); Survey field 1 (privately learn its elevation) (v=0.5, n=204); Survey field 5 (privately learn its elevation) (v=0.382, n=123)

### game 9006, ply 7, player 1: swing +0.88 (vs_opponent_view)
Situation:
Round 2 of 7, action 4 of 4 (order this round: P1, P0, P0, P1). At the end of this round the field with elevation 2 floods.
Scores: you (P1) 0, opponent (P0) 1.
Farms in supply: you 0, opponent 0. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | 8 (dealt to you) [opp surveyed] | YOURS growth 1       | 0
  2   | 3 (dealt to you)                | YOURS growth 1       | 0
  3   | ?                               | opponent growth 1    | 0
  4   | ?                               | YOURS growth 0       | 0
  5   | ?                               | opponent growth 1    | 0
  6   | 4 (dealt to you)                | -                    | 0
  7   | ?                               | opponent growth 0    | 1
  8   | 1 (FLOODED)                     | -                  | -
Elevations you have not located yet: 2, 5, 6, 7.
Chosen: Survey field 7 (privately learn its elevation) (root value 0.122). Top alternatives: Survey field 7 (privately learn its elevation) (v=0.225, n=249); Survey field 4 (privately learn its elevation) (v=0.246, n=207); Survey field 5 (privately learn its elevation) (v=0.131, n=153); Pass (v=0.122, n=147)

### game 9009, ply 13, player 0: swing -0.87 (self)
Situation:
Round 4 of 7, action 2 of 4 (order this round: P1, P0, P0, P1). At the end of this round the field with elevation 4 floods.
Scores: you (P0) 4, opponent (P1) 6.
Farms in supply: you 1, opponent 1. Farms lost to floods: you 1, opponent 0.
Field | elevation                   | farm                 | silt
  1   | 3 (FLOODED)                     | -                  | -
  2   | 2 (FLOODED)                     | -                  | -
  3   | 5 (dealt to you) [opp surveyed] | -                    | 0
  4   | 1 (FLOODED)                     | -                  | -
  5   | 6 (dealt to you)                | opponent growth 1    | 0
  6   | ? [opp surveyed]                | opponent growth 3    | 0
  7   | 7 (you surveyed)                | YOURS growth 3       | 0
  8   | 4 (you surveyed)                | -                    | 0
Elevations you have not located yet: 8.
Chosen: Harvest your farm on field 7 (growth 3 + silt 0 = 3 points) (root value -0.929). Top alternatives: Harvest your farm on field 7 (growth 3 + silt 0 = 3 points) (v=-0.88, n=267); Survey field 6 (privately learn its elevation) (v=-0.938, n=192); Sow a farm on field 3 (v=-0.946, n=184); Pass (v=-0.95, n=180)

### game 9004, ply 17, player 1: swing +0.87 (self)
Situation:
Round 5 of 7, action 2 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 5 floods.
Scores: you (P1) 2, opponent (P0) 6.
Farms in supply: you 1, opponent 1. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | 8 (you surveyed)                | opponent growth 3    | 1
  2   | 4 (FLOODED)                     | -                  | -
  3   | 7 (you surveyed)                | YOURS growth 3       | 2
  4   | 2 (FLOODED)                     | -                  | -
  5   | 6 (dealt to you) [opp surveyed] | YOURS growth 3       | 3
  6   | 1 (FLOODED)                     | -                  | -
  7   | 3 (FLOODED)                     | -                  | -
  8   | ?                               | opponent growth 1    | 0
Elevations you have not located yet: 5.
Chosen: Harvest your farm on field 5 (growth 3 + silt 3 = 6 points) (root value 0.747). Top alternatives: Harvest your farm on field 5 (growth 3 + silt 3 = 6 points) (v=0.795, n=327); Harvest your farm on field 3 (growth 3 + silt 2 = 5 points) (v=0.729, n=229); Pass (v=0.726, n=226); Survey field 8 (privately learn its elevation) (v=0.714, n=217)

### game 9011, ply 7, player 1: swing +0.84 (vs_opponent_view)
Situation:
Round 2 of 7, action 4 of 4 (order this round: P1, P0, P0, P1). At the end of this round the field with elevation 2 floods.
Scores: you (P1) 0, opponent (P0) 1.
Farms in supply: you 0, opponent 1. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | ? [opp surveyed]                | opponent growth 0    | 0
  2   | ? [opp surveyed]                | -                    | 0
  3   | ?                               | opponent growth 1    | 0
  4   | ?                               | YOURS growth 0       | 0
  5   | ?                               | YOURS growth 1       | 1
  6   | 1 (FLOODED)                     | -                  | -
  7   | 6 (dealt to you)                | YOURS growth 1       | 1
  8   | 4 (dealt to you)                | -                    | 0
Elevations you have not located yet: 2, 3, 5, 7, 8.
Chosen: Pass (root value 0.295). Top alternatives: Pass (v=0.417, n=211); Survey field 3 (privately learn its elevation) (v=0.382, n=173); Survey field 1 (privately learn its elevation) (v=0.35, n=140); Survey field 4 (privately learn its elevation) (v=0.275, n=109)

### game 9002, ply 7, player 1: swing +0.83 (vs_opponent_view)
Situation:
Round 2 of 7, action 4 of 4 (order this round: P1, P0, P0, P1). At the end of this round the field with elevation 2 floods.
Scores: you (P1) 0, opponent (P0) 3.
Farms in supply: you 0, opponent 1. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | ?                               | YOURS growth 0       | 0
  2   | ?                               | opponent growth 1    | 1
  3   | 1 (FLOODED)                     | -                  | -
  4   | 5 (dealt to you)                | -                    | 0
  5   | ?                               | opponent growth 0    | 0
  6   | 8 (dealt to you)                | YOURS growth 1       | 0
  7   | 2 (dealt to you)                | -                    | 0
  8   | ?                               | YOURS growth 1       | 0
Elevations you have not located yet: 3, 4, 6, 7.
Chosen: Survey field 8 (privately learn its elevation) (root value 0.326). Top alternatives: Survey field 8 (privately learn its elevation) (v=0.426, n=223); Survey field 5 (privately learn its elevation) (v=0.386, n=184); Survey field 2 (privately learn its elevation) (v=0.356, n=149); Harvest your farm on field 1 (growth 0 + silt 0 = 0 points) (v=0.294, n=119)

### game 9004, ply 17, player 1: swing +0.82 (vs_opponent_view)
Situation:
Round 5 of 7, action 2 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 5 floods.
Scores: you (P1) 2, opponent (P0) 6.
Farms in supply: you 1, opponent 1. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | 8 (you surveyed)                | opponent growth 3    | 1
  2   | 4 (FLOODED)                     | -                  | -
  3   | 7 (you surveyed)                | YOURS growth 3       | 2
  4   | 2 (FLOODED)                     | -                  | -
  5   | 6 (dealt to you) [opp surveyed] | YOURS growth 3       | 3
  6   | 1 (FLOODED)                     | -                  | -
  7   | 3 (FLOODED)                     | -                  | -
  8   | ?                               | opponent growth 1    | 0
Elevations you have not located yet: 5.
Chosen: Harvest your farm on field 5 (growth 3 + silt 3 = 6 points) (root value 0.747). Top alternatives: Harvest your farm on field 5 (growth 3 + silt 3 = 6 points) (v=0.795, n=327); Harvest your farm on field 3 (growth 3 + silt 2 = 5 points) (v=0.729, n=229); Pass (v=0.726, n=226); Survey field 8 (privately learn its elevation) (v=0.714, n=217)

### game 9005, ply 15, player 1: swing -0.81 (self)
Situation:
Round 4 of 7, action 4 of 4 (order this round: P1, P0, P0, P1). At the end of this round the field with elevation 4 floods.
Scores: you (P1) 6, opponent (P0) 6.
Farms in supply: you 1, opponent 0. Farms lost to floods: you 1, opponent 0.
Field | elevation                   | farm                 | silt
  1   | 3 (FLOODED)                     | -                  | -
  2   | ? [opp surveyed]                | YOURS growth 1       | 1
  3   | 2 (FLOODED)                     | -                  | -
  4   | 5 (dealt to you)                | -                    | 0
  5   | 1 (FLOODED)                     | -                  | -
  6   | 4 (you surveyed)                | opponent growth 3    | 1
  7   | 7 (dealt to you) [opp surveyed] | opponent growth 0    | 0
  8   | ?                               | opponent growth 2    | 0
Elevations you have not located yet: 6, 8.
Chosen: Pass (root value -0.727). Top alternatives: Pass (v=-0.679, n=265); Survey field 8 (privately learn its elevation) (v=-0.712, n=219); Sow a farm on field 4 (v=-0.719, n=210); Survey field 2 (privately learn its elevation) (v=-0.777, n=157)

### game 9009, ply 12, player 1: swing +0.77 (vs_opponent_view)
Situation:
Round 4 of 7, action 1 of 4 (order this round: P1, P0, P0, P1). At the end of this round the field with elevation 4 floods.
Scores: you (P1) 0, opponent (P0) 4.
Farms in supply: you 0, opponent 1. Farms lost to floods: you 0, opponent 1.
Field | elevation                   | farm                 | silt
  1   | 3 (FLOODED)                     | -                  | -
  2   | 2 (FLOODED)                     | -                  | -
  3   | 5 (you surveyed)                | YOURS growth 3       | 3
  4   | 1 (FLOODED)                     | -                  | -
  5   | ?                               | YOURS growth 1       | 0
  6   | 8 (you surveyed)                | YOURS growth 3       | 0
  7   | ? [opp surveyed]                | opponent growth 3    | 0
  8   | 4 (dealt to you) [opp surveyed] | -                    | 0
Elevations you have not located yet: 6, 7.
Chosen: Harvest your farm on field 3 (growth 3 + silt 3 = 6 points) (root value 0.829). Top alternatives: Harvest your farm on field 3 (growth 3 + silt 3 = 6 points) (v=0.924, n=330); Survey field 7 (privately learn its elevation) (v=0.896, n=280); Pass (v=0.807, n=176); Harvest your farm on field 5 (growth 1 + silt 0 = 1 points) (v=0.674, n=95)

### game 9002, ply 8, player 0: swing +0.77 (vs_opponent_view)
Situation:
Round 3 of 7, action 1 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 3 floods.
Scores: you (P0) 3, opponent (P1) 0.
Farms in supply: you 1, opponent 0. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | 3 (dealt to you)                | opponent growth 1    | 0
  2   | 4 (dealt to you)                | YOURS growth 2       | 1
  3   | 1 (FLOODED)                     | -                  | -
  4   | ?                               | -                    | 0
  5   | ?                               | YOURS growth 1       | 0
  6   | ?                               | opponent growth 2    | 1
  7   | 2 (FLOODED)                     | -                  | -
  8   | ? [opp surveyed]                | opponent growth 2    | 1
Elevations you have not located yet: 5, 6, 7, 8.
Chosen: Sow a farm on field 4 (root value 0.441). Top alternatives: Sow a farm on field 4 (v=0.615, n=771); Survey field 6 (privately learn its elevation) (v=-0.023, n=43); Survey field 4 (privately learn its elevation) (v=-0.079, n=38); Survey field 8 (privately learn its elevation) (v=-0.152, n=33)

### game 9003, ply 4, player 1: swing -0.77 (self)
Situation:
Round 2 of 7, action 1 of 4 (order this round: P1, P0, P0, P1). At the end of this round the field with elevation 2 floods.
Scores: you (P1) 0, opponent (P0) 1.
Farms in supply: you 2, opponent 1. Farms lost to floods: you 1, opponent 0.
Field | elevation                   | farm                 | silt
  1   | 5 (dealt to you)                | -                    | 0
  2   | 8 (you surveyed)                | opponent growth 1    | 1
  3   | 1 (FLOODED)                     | -                  | -
  4   | ?                               | opponent growth 1    | 1
  5   | ?                               | -                    | 0
  6   | ?                               | -                    | 0
  7   | 7 (dealt to you)                | -                    | 0
  8   | 2 (dealt to you)                | -                    | 0
Elevations you have not located yet: 3, 4, 6.
Chosen: Sow a farm on field 5 (root value -0.931). Top alternatives: Sow a farm on field 5 (v=-0.879, n=140); Sow a farm on field 6 (v=-0.879, n=140); Survey field 4 (privately learn its elevation) (v=-0.916, n=119); Sow a farm on field 1 (v=-0.943, n=106)

### game 9007, ply 10, player 1: swing +0.76 (vs_opponent_view)
Situation:
Round 3 of 7, action 3 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 3 floods.
Scores: you (P1) 0, opponent (P0) 2.
Farms in supply: you 0, opponent 0. Farms lost to floods: you 0, opponent 1.
Field | elevation                   | farm                 | silt
  1   | 3 (dealt to you)                | -                    | 0
  2   | ?                               | opponent growth 2    | 1
  3   | 2 (FLOODED)                     | -                  | -
  4   | 6 (dealt to you)                | YOURS growth 1       | 1
  5   | ?                               | YOURS growth 2       | 1
  6   | 1 (FLOODED)                     | -                  | -
  7   | ?                               | YOURS growth 2       | 1
  8   | 7 (you surveyed)                | opponent growth 0    | 0
Elevations you have not located yet: 4, 5, 8.
Chosen: Survey field 2 (privately learn its elevation) (root value 0.528). Top alternatives: Survey field 2 (privately learn its elevation) (v=0.621, n=243); Survey field 7 (privately learn its elevation) (v=0.584, n=197); Pass (v=0.507, n=136); Harvest your farm on field 5 (growth 2 + silt 1 = 3 points) (v=0.492, n=128)

### game 9003, ply 3, player 0: swing +0.75 (self)
Situation:
Round 1 of 7, action 4 of 4 (order this round: P0, P1, P1, P0). At the end of this round the field with elevation 1 floods.
Scores: you (P0) 1, opponent (P1) 0.
Farms in supply: you 2, opponent 2. Farms lost to floods: you 0, opponent 0.
Field | elevation                   | farm                 | silt
  1   | ?                               | -                    | 0
  2   | 8 (dealt to you) [opp surveyed] | YOURS growth 0       | 0
  3   | 1 (dealt to you)                | opponent growth 0    | 0
  4   | ?                               | -                    | 0
  5   | ?                               | -                    | 0
  6   | 3 (dealt to you)                | -                    | 0
  7   | ?                               | -                    | 0
  8   | ?                               | -                    | 0
Elevations you have not located yet: 2, 4, 5, 6, 7.
Chosen: Sow a farm on field 4 (root value 0.798). Top alternatives: Sow a farm on field 4 (v=0.883, n=103); Sow a farm on field 7 (v=0.865, n=96); Sow a farm on field 8 (v=0.835, n=91); Sow a farm on field 6 (v=0.841, n=88)

## Example complete games (move list with values)
### game 9000 result [-1.0, 1.0]
 0 P0: Sow a farm on field 5  (v=-0.237)
 1 P1: Sow a farm on field 6  (v=-0.01)
 2 P1: Sow a farm on field 2  (v=0.349)
 3 P0: Sow a farm on field 1  (v=-0.058)
 4 P1: Sow a farm on field 4  (v=0.613)
 5 P0: Sow a farm on field 7  (v=-0.156)
 6 P0: Survey field 5 (privately learn its elevation)  (v=-0.123)
 7 P1: Harvest your farm on field 4 (growth 0 + silt 1 = 1 points)  (v=0.791)
 8 P0: Harvest your farm on field 1 (growth 2 + silt 0 = 2 points)  (v=-0.277)
 9 P1: Sow a farm on field 8  (v=0.643)
10 P1: Survey field 1 (privately learn its elevation)  (v=0.717)
11 P0: Survey field 6 (privately learn its elevation)  (v=-0.262)
12 P1: Harvest your farm on field 2 (growth 3 + silt 3 = 6 points)  (v=0.916)
13 P0: Harvest your farm on field 5 (growth 3 + silt 1 = 4 points)  (v=-0.894)
14 P0: Sow a farm on field 5  (v=-0.859)
15 P1: Pass  (v=0.852)
16 P0: Sow a farm on field 2  (v=-1.0)
17 P1: Harvest your farm on field 8 (growth 2 + silt 1 = 3 points)  (v=0.881)
18 P1: Sow a farm on field 8  (v=0.947)
19 P0: Harvest your farm on field 2 (growth 0 + silt 0 = 0 points)  (v=-1.0)
20 P1: Sow a farm on field 2  (v=1.0)
21 P0: Survey field 2 (privately learn its elevation)  (v=-1.0)
22 P0: Pass  (v=None)
23 P1: Harvest your farm on field 2 (growth 0 + silt 1 = 1 points)  (v=1.0)
24 P0: Pass  (v=None)
25 P1: Harvest your farm on field 6 (growth 3 + silt 3 = 6 points)  (v=1.0)
26 P1: Sow a farm on field 6  (v=1.0)
27 P0: Pass  (v=None)
Final position:
history=[2, 5, 0, 1, 4, 7, 3, 6, 3, 7, 0, 6, 1, 5, 4, 5, 1, 0, 3, 6, 20, 11, 8, 7, 16, 21, 9, 12, 4, 24, 1, 15, 7, 9, 1, 17, 24, 9, 24, 13, 5, 24]
P0 view:
Game over.
Scores: you (P0) 7, opponent (P1) 19.
Farms in supply: you 1, opponent 1. Farms lost to floods: you 2, opponent 1.
Field | elevation                   | farm                 | silt
  1   | 3 (FLOODED)                     | -                  | -
  2   | 6 (FLOODED)                     | -                  | -
  3   | 1 (FLOODED)                     | -                  | -
  4   | 2 (FLOODED)                     | -                  | -
  5   | 5 (FLOODED)                     | -                  | -
  6   | 8 (you surveyed)                | opponent growth 1    | 1
  7   | 4 (FLOODED)                     | -                  | -
  8   | 7 (FLOODED)                     | -                  | -
P1 view:
Game over.
Scores: you (P1) 19, opponent (P0) 7.
Farms in supply: you 1, opponent 1. Farms lost to floods: you 1, opponent 2.
Field | elevation                   | farm                 | silt
  1   | 3 (FLOODED)                     | -                  | -
  2   | 6 (FLOODED)                     | -                  | -
  3   | 1 (FLOODED)                     | -                  | -
  4   | 2 (FLOODED)                     | -                  | -
  5   | 5 (FLOODED)                     | -                  | -
  6   | 8 (dealt to you) [opp surveyed] | YOURS growth 1       | 1
  7   | 4 (FLOODED)                     | -                  | -
  8   | 7 (FLOODED)                     | -                  | -

### game 9001 result [1.0, -1.0]
 0 P0: Sow a farm on field 7  (v=0.088)
 1 P1: Sow a farm on field 3  (v=-0.339)
 2 P1: Sow a farm on field 4  (v=-0.122)
 3 P0: Sow a farm on field 5  (v=0.397)
 4 P1: Sow a farm on field 6  (v=-0.269)
 5 P0: Sow a farm on field 2  (v=0.687)
 6 P0: Survey field 3 (privately learn its elevation)  (v=0.754)
 7 P1: Pass  (v=-0.075)
 8 P0: Harvest your farm on field 2 (growth 1 + silt 1 = 2 points)  (v=0.805)
 9 P1: Survey field 7 (privately learn its elevation)  (v=-0.24)
10 P1: Survey field 6 (privately learn its elevation)  (v=-0.408)
11 P0: Survey field 2 (privately learn its elevation)  (v=0.873)
12 P1: Harvest your farm on field 6 (growth 2 + silt 0 = 2 points)  (v=-0.865)
13 P0: Survey field 6 (privately learn its elevation)  (v=0.663)
14 P0: Sow a farm on field 6  (v=0.799)
15 P1: Harvest your farm on field 4 (growth 3 + silt 0 = 3 points)  (v=-0.693)
16 P0: Pass  (v=0.828)
17 P1: Harvest your farm on field 3 (growth 3 + silt 1 = 4 points)  (v=-0.537)
18 P1: Sow a farm on field 4  (v=-0.455)
19 P0: Pass  (v=0.924)
20 P1: Survey field 5 (privately learn its elevation)  (v=-0.978)
21 P0: Harvest your farm on field 5 (growth 3 + silt 2 = 5 points)  (v=0.926)
22 P0: Sow a farm on field 5  (v=0.966)
23 P1: Sow a farm on field 3  (v=-1.0)
24 P0: Harvest your farm on field 5 (growth 1 + silt 1 = 2 points)  (v=1.0)
25 P1: Sow a farm on field 5  (v=-1.0)
26 P1: Harvest your farm on field 5 (growth 0 + silt 0 = 0 points)  (v=-1.0)
27 P0: Sow a farm on field 5  (v=1.0)
Final position:
history=[0, 2, 5, 4, 6, 3, 7, 1, 4, 3, 6, 7, 1, 2, 6, 2, 3, 4, 5, 1, 18, 24, 9, 22, 21, 17, 13, 21, 5, 11, 24, 10, 3, 24, 20, 12, 4, 2, 12, 4, 12, 4]
P0 view:
Game over.
Scores: you (P0) 16, opponent (P1) 9.
Farms in supply: you 0, opponent 1. Farms lost to floods: you 2, opponent 2.
Field | elevation                   | farm                 | silt
  1   | 1 (FLOODED)                     | -                  | -
  2   | 3 (FLOODED)                     | -                  | -
  3   | 6 (FLOODED)                     | -                  | -
  4   | 5 (FLOODED)                     | -                  | -
  5   | 7 (FLOODED)                     | -                  | -
  6   | 4 (FLOODED)                     | -                  | -
  7   | 8 (dealt to you) [opp surveyed] | YOURS growth 3       | 3
  8   | 2 (FLOODED)                     | -                  | -
P1 view:
Game over.
Scores: you (P1) 9, opponent (P0) 16.
Farms in supply: you 1, opponent 0. Farms lost to floods: you 2, opponent 2.
Field | elevation                   | farm                 | silt
  1   | 1 (FLOODED)                     | -                  | -
  2   | 3 (FLOODED)                     | -                  | -
  3   | 6 (FLOODED)                     | -                  | -
  4   | 5 (FLOODED)                     | -                  | -
  5   | 7 (FLOODED)                     | -                  | -
  6   | 4 (FLOODED)                     | -                  | -
  7   | 8 (you surveyed)                | opponent growth 3    | 3
  8   | 2 (FLOODED)                     | -                  | -

### game 9002 result [1.0, -1.0]
 0 P0: Sow a farm on field 4  (v=-0.159)
 1 P1: Sow a farm on field 6  (v=-0.134)
 2 P1: Sow a farm on field 8  (v=0.167)
 3 P0: Sow a farm on field 2  (v=0.152)
 4 P1: Sow a farm on field 1  (v=0.057)
 5 P0: Sow a farm on field 5  (v=0.537)
 6 P0: Harvest your farm on field 4 (growth 1 + silt 1 = 2 points)  (v=0.503)
 7 P1: Survey field 8 (privately learn its elevation)  (v=0.326)
 8 P0: Sow a farm on field 4  (v=0.441)
 9 P1: Harvest your farm on field 1 (growth 1 + silt 0 = 1 points)  (v=0.438)
10 P1: Pass  (v=0.547)
11 P0: Survey field 5 (privately learn its elevation)  (v=0.533)
12 P1: Harvest your farm on field 8 (growth 3 + silt 1 = 4 points)  (v=0.361)
13 P0: Harvest your farm on field 2 (growth 3 + silt 2 = 5 points)  (v=0.666)
14 P0: Sow a farm on field 8  (v=0.768)
15 P1: Harvest your farm on field 6 (growth 3 + silt 1 = 4 points)  (v=-0.194)
16 P0: Harvest your farm on field 4 (growth 2 + silt 1 = 3 points)  (v=0.85)
17 P1: Sow a farm on field 6  (v=-0.938)
18 P1: Survey field 5 (privately learn its elevation)  (v=-0.931)
19 P0: Survey field 4 (privately learn its elevation)  (v=0.891)
20 P1: Pass  (v=-0.905)
21 P0: Harvest your farm on field 8 (growth 2 + silt 0 = 2 points)  (v=0.938)
22 P0: Harvest your farm on field 5 (growth 3 + silt 1 = 4 points)  (v=0.971)
23 P1: Sow a farm on field 5  (v=-1.0)
24 P0: Pass  (v=1.0)
25 P1: Harvest your farm on field 5 (growth 1 + silt 0 = 1 points)  (v=-1.0)
26 P1: Sow a farm on field 5  (v=-1.0)
27 P0: Survey field 6 (privately learn its elevation)  (v=1.0)
Final position:
history=[2, 3, 0, 4, 6, 7, 1, 5, 0, 1, 2, 5, 3, 6, 3, 5, 7, 1, 0, 4, 11, 23, 3, 8, 24, 20, 15, 9, 7, 13, 11, 5, 20, 19, 24, 15, 12, 4, 24, 12, 4, 21]
P0 view:
Game over.
Scores: you (P0) 17, opponent (P1) 15.
Farms in supply: you 3, opponent 1. Farms lost to floods: you 0, opponent 1.
Field | elevation                   | farm                 | silt
  1   | 3 (FLOODED)                     | -                  | -
  2   | 4 (FLOODED)                     | -                  | -
  3   | 1 (FLOODED)                     | -                  | -
  4   | 5 (FLOODED)                     | -                  | -
  5   | 7 (FLOODED)                     | -                  | -
  6   | 8 (you surveyed)                | opponent growth 3    | 2
  7   | 2 (FLOODED)                     | -                  | -
  8   | 6 (FLOODED)                     | -                  | -
P1 view:
Game over.
Scores: you (P1) 15, opponent (P0) 17.
Farms in supply: you 1, opponent 3. Farms lost to floods: you 1, opponent 0.
Field | elevation                   | farm                 | silt
  1   | 3 (FLOODED)                     | -                  | -
  2   | 4 (FLOODED)                     | -                  | -
  3   | 1 (FLOODED)                     | -                  | -
  4   | 5 (FLOODED)                     | -                  | -
  5   | 7 (FLOODED)                     | -                  | -
  6   | 8 (dealt to you) [opp surveyed] | YOURS growth 3       | 2
  7   | 2 (FLOODED)                     | -                  | -
  8   | 6 (FLOODED)                     | -                  | -

