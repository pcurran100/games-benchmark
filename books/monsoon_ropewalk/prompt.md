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
# Monsoon Ropewalk

Players are Player 0 (acts first in round 1) and Player 1.

## Components
- 5 sheds in a row: A B C D E (A-B, B-C, C-D, D-E are adjacent). Each shed holds at most 3 coils in total (both players' coils count).
- 30 cloud cards with identical backs: 5 each of A, B, C, D, E and 5 Clear.
- Each player owns 6 coils valued 1, 2, 3, 4, 5, 6. A hanging coil shows only its owner.

## Setup
Shuffle the clouds. Deal 4 face-down as the Sky (position 1 is the front). Player 0 privately looks at Sky positions 1 and 3; Player 1 at positions 2 and 4. Deal each player 3 clouds as a hidden hand. The other 20 form the face-down deck. Both players start with all six coils in hand and a score of 0.

## Rounds
The game lasts 28 rounds. Player 0 acts first in odd rounds, Player 1 in even rounds. In each round each player takes exactly one action, then **Rain** happens. After rounds 7, 14, 21 and 28 a **Market** follows the Rain.

## Actions
- **Hang** (two decisions): first choose a coil from your hand, then choose a shed that holds fewer than 3 coils and put it there face-down.
- **Shift** (two decisions): choose one of your hanging coils, then move it to an adjacent shed that holds fewer than 3 coils.
- **Seed:** put a cloud from your hand face-down at the back of the Sky. Then draw 1 cloud if the deck is not empty.
- **Peek** (two decisions, only if the Sky is not empty): decide to peek, then privately look at Sky position k (1 ≤ k ≤ min(10, Sky length)). The card does not move.
- **Pass:** always legal.

## Rain
If the Sky is empty, nothing happens. Otherwise its front card is revealed to both players and then put face-down in the gutter, where nobody may look at it again. Every other Sky card moves forward one position. A shed cloud (A-E) ruins every coil in that shed, of both players: each ruined coil is revealed and returns to its owner's hand. Clear does nothing.

## Market
Each player announces the total value of their coils now hanging and adds it to their score.

## Information
Each action is announced to both players with its hidden part masked:
- Hang shows the owner and the shed, not the coil's value.
- Shift shows the origin and destination sheds, not which coil moved.
- Seed shows that a card was seeded and its Sky position, not the card.
- Peek shows k, not the card.
- Draws show that a card was drawn, not the card.

The table shows only: the face-down coils with owner and shed (you see your own values), your own coils and clouds in hand, the number of opponent coils and clouds in hand, the Sky length, the deck and gutter sizes, the scores and the round.

The table never shows fallen clouds, which Sky card anyone seeded, peek or glimpse results, coil values revealed by Rain, or past Market totals. These are announced once; you must remember them, and track your own seeds and peeked cards as they move forward.

## End
The game ends after the round-28 Market. The higher score wins. If scores are tied, the player whose round-28 Market total was higher wins; if that is also tied, the game is a draw.

## Hints
- A card at Sky position n during round r falls at the end of round r + n − 1.
- Rain hits your own coils too. There are exactly 5 clouds per shed.


# SELF-PLAY DIGEST
# Annotated self-play digest: monsoon_ropewalk
12 games of the strongest agent against itself. Seat-0 wins 6, draws 0, seat-1 wins 6. Mean decisions per game: 96.6.

## Most frequent moves by phase (move description: count)
- opening: Hang (step 1): choose your coil 6 to hang: 43, Hang (step 2): put the chosen coil in shed A: 37, Hang (step 2): put the chosen coil in shed E: 34, Hang (step 1): choose your coil 5 to hang: 34, Hang (step 2): put the chosen coil in shed B: 31, Hang (step 2): put the chosen coil in shed C: 31, Hang (step 2): put the chosen coil in shed D: 30, Hang (step 1): choose your coil 4 to hang: 30, Hang (step 1): choose your coil 3 to hang: 29, Hang (step 1): choose your coil 2 to hang: 25, Hang (step 1): choose your coil 1 to hang: 6, Seed a Clear cloud at the back of the Sky (it becomes Sky position 1): 6
- middlegame: Hang (step 2): put the chosen coil in shed A: 29, Hang (step 1): choose your coil 5 to hang: 28, Hang (step 1): choose your coil 6 to hang: 26, Hang (step 2): put the chosen coil in shed C: 26, Hang (step 2): put the chosen coil in shed B: 26, Hang (step 2): put the chosen coil in shed D: 21, Hang (step 1): choose your coil 2 to hang: 18, Hang (step 1): choose your coil 4 to hang: 18, Seed cloud B at the back of the Sky (it becomes Sky position 1): 15, Hang (step 2): put the chosen coil in shed E: 14, Hang (step 1): choose your coil 3 to hang: 13, Hang (step 1): choose your coil 1 to hang: 13
- endgame: Hang (step 2): put the chosen coil in shed D: 25, Hang (step 1): choose your coil 2 to hang: 24, Hang (step 1): choose your coil 4 to hang: 21, Hang (step 2): put the chosen coil in shed E: 20, Hang (step 2): put the chosen coil in shed B: 20, Hang (step 2): put the chosen coil in shed A: 20, Hang (step 1): choose your coil 1 to hang: 15, Hang (step 2): put the chosen coil in shed C: 15, Hang (step 1): choose your coil 6 to hang: 15, Hang (step 1): choose your coil 3 to hang: 13, Seed cloud D at the back of the Sky (it becomes Sky position 1): 12, Pass: 10

## Critical moments (largest value swings), with the mover's view
### game 9006, ply 25, player 1: swing +1.22 (vs_opponent_view)
Situation:
Round 7 of 28. Opponent acts first this round. Next Market after round 7.
Hang in progress: you chose coil 2; now choose its shed.
Scores: you 0, opponent 0.
Sheds (capacity 3 coils each):
  A: your 5, opponent coil (face-down)  [2/3]
  B: your 3, opponent coil (face-down)  [2/3]
  C: your 4, your 6  [2/3]
  D: opponent coil (face-down)  [1/3]
  E: opponent coil (face-down)  [1/3]
Your coils in hand: 1
Opponent coils in hand: 2
Your cloud hand: C, C, D
Opponent cloud hand: 3 cards. Sky: 1 face-down clouds (position 1 falls next). Deck: 18. Gutter: 5.
Chosen: Hang (step 2): put the chosen coil in shed E (root value 0.592). Top alternatives: Hang (step 2): put the chosen coil in shed E (v=0.618, n=678); Hang (step 2): put the chosen coil in shed D (v=0.592, n=148); Hang (step 2): put the chosen coil in shed C (v=0.556, n=88); Hang (step 2): put the chosen coil in shed A (v=0.44, n=76)

### game 9006, ply 24, player 1: swing +1.18 (vs_opponent_view)
Situation:
Round 7 of 28. Opponent acts first this round. Next Market after round 7.
Scores: you 0, opponent 0.
Sheds (capacity 3 coils each):
  A: your 5, opponent coil (face-down)  [2/3]
  B: your 3, opponent coil (face-down)  [2/3]
  C: your 4, your 6  [2/3]
  D: opponent coil (face-down)  [1/3]
  E: opponent coil (face-down)  [1/3]
Your coils in hand: 1, 2
Opponent coils in hand: 2
Your cloud hand: C, C, D
Opponent cloud hand: 3 cards. Sky: 1 face-down clouds (position 1 falls next). Deck: 18. Gutter: 5.
Chosen: Hang (step 1): choose your coil 2 to hang (root value 0.556). Top alternatives: Hang (step 1): choose your coil 2 to hang (v=0.593, n=836); Seed cloud D at the back of the Sky (it becomes Sky position 2) (v=0.284, n=70); Hang (step 1): choose your coil 1 to hang (v=0.532, n=62); Shift (step 1): choose your coil 3 (now in shed B) to move (v=0.311, n=8)

### game 9005, ply 45, player 1: swing +1.18 (vs_opponent_view)
Situation:
Round 13 of 28. Opponent acts first this round. Next Market after round 14.
Scores: you 17, opponent 18.
Sheds (capacity 3 coils each):
  A: opponent coil (face-down)  [1/3]
  B: your 4, your 5  [2/3]
  C: opponent coil (face-down), opponent coil (face-down)  [2/3]
  D: your 6, opponent coil (face-down), opponent coil (face-down)  [3/3]
  E: your 2  [1/3]
Your coils in hand: 1, 3
Opponent coils in hand: 1
Your cloud hand: C, E, Clear
Opponent cloud hand: 3 cards. Sky: 1 face-down clouds (position 1 falls next). Deck: 15. Gutter: 8.
Chosen: Seed cloud C at the back of the Sky (it becomes Sky position 2) (root value 0.406). Top alternatives: Seed cloud C at the back of the Sky (it becomes Sky position 2) (v=0.448, n=924); Shift (step 1): choose your coil 5 (now in shed B) to move (v=-0.096, n=43); Shift (step 1): choose your coil 4 (now in shed B) to move (v=-0.087, n=15); Hang (step 1): choose your coil 3 to hang (v=0.054, n=7)

### game 9010, ply 50, player 0: swing -1.12 (self)
Situation:
Round 15 of 28. You act first this round. Next Market after round 21.
Scores: you 32, opponent 40.
Sheds (capacity 3 coils each):
  A: empty  [0/3]
  B: empty  [0/3]
  C: your 2, your 6, opponent coil (face-down)  [3/3]
  D: your 1, opponent coil (face-down), opponent coil (face-down)  [3/3]
  E: your 3, opponent coil (face-down), opponent coil (face-down)  [3/3]
Your coils in hand: 4, 5
Opponent coils in hand: 1
Your cloud hand: A, B, B
Opponent cloud hand: 3 cards. Sky: 0 face-down clouds (position 1 falls next). Deck: 14. Gutter: 10.
Chosen: Seed cloud A at the back of the Sky (it becomes Sky position 1) (root value -0.658). Top alternatives: Seed cloud A at the back of the Sky (it becomes Sky position 1) (v=-0.613, n=566); Hang (step 1): choose your coil 5 to hang (v=-0.703, n=244); Hang (step 1): choose your coil 4 to hang (v=-0.702, n=140); Shift (step 1): choose your coil 6 (now in shed C) to move (v=-0.771, n=17)

### game 9006, ply 26, player 1: swing -1.09 (self)
Situation:
Round 8 of 28. You act first this round. Next Market after round 14.
Scores: you 10, opponent 18.
Sheds (capacity 3 coils each):
  A: your 5, opponent coil (face-down)  [2/3]
  B: your 3, opponent coil (face-down)  [2/3]
  C: empty  [0/3]
  D: opponent coil (face-down)  [1/3]
  E: your 2, opponent coil (face-down)  [2/3]
Your coils in hand: 1, 4, 6
Opponent coils in hand: 2
Your cloud hand: C, C, D
Opponent cloud hand: 3 cards. Sky: 0 face-down clouds (position 1 falls next). Deck: 18. Gutter: 6.
Chosen: Hang (step 1): choose your coil 6 to hang (root value -0.499). Top alternatives: Hang (step 1): choose your coil 6 to hang (v=-0.487, n=849); Shift (step 1): choose your coil 3 (now in shed B) to move (v=-0.473, n=79); Hang (step 1): choose your coil 4 to hang (v=-0.589, n=41); Shift (step 1): choose your coil 2 (now in shed E) to move (v=-0.644, n=8)

### game 9011, ply 20, player 1: swing +1.08 (vs_opponent_view)
Situation:
Round 6 of 28. You act first this round. Next Market after round 7.
Hang in progress: you chose coil 5; now choose its shed.
Scores: you 0, opponent 0.
Sheds (capacity 3 coils each):
  A: your 4  [1/3]
  B: empty  [0/3]
  C: empty  [0/3]
  D: your 3, opponent coil (face-down)  [2/3]
  E: your 6  [1/3]
Your coils in hand: 1, 2
Opponent coils in hand: 5
Your cloud hand: B, B, C
Opponent cloud hand: 3 cards. Sky: 0 face-down clouds (position 1 falls next). Deck: 19. Gutter: 5.
Chosen: Hang (step 2): put the chosen coil in shed A (root value 0.731). Top alternatives: Hang (step 2): put the chosen coil in shed A (v=0.745, n=432); Hang (step 2): put the chosen coil in shed B (v=0.728, n=251); Hang (step 2): put the chosen coil in shed E (v=0.698, n=174); Hang (step 2): put the chosen coil in shed D (v=0.756, n=133)

### game 9011, ply 19, player 1: swing +1.07 (vs_opponent_view)
Situation:
Round 6 of 28. You act first this round. Next Market after round 7.
Scores: you 0, opponent 0.
Sheds (capacity 3 coils each):
  A: your 4  [1/3]
  B: empty  [0/3]
  C: empty  [0/3]
  D: your 3, opponent coil (face-down)  [2/3]
  E: your 6  [1/3]
Your coils in hand: 1, 2, 5
Opponent coils in hand: 5
Your cloud hand: B, B, C
Opponent cloud hand: 3 cards. Sky: 0 face-down clouds (position 1 falls next). Deck: 19. Gutter: 5.
Chosen: Hang (step 1): choose your coil 5 to hang (root value 0.726). Top alternatives: Hang (step 1): choose your coil 5 to hang (v=0.735, n=885); Shift (step 1): choose your coil 4 (now in shed A) to move (v=0.725, n=27); Hang (step 1): choose your coil 2 to hang (v=0.691, n=26); Seed cloud B at the back of the Sky (it becomes Sky position 1) (v=0.689, n=19)

### game 9001, ply 74, player 1: swing -1.06 (self)
Situation:
Round 22 of 28. You act first this round. Next Market after round 28.
Scores: you 47, opponent 51.
Sheds (capacity 3 coils each):
  A: your 1, opponent coil (face-down)  [2/3]
  B: your 4, your 5, opponent coil (face-down)  [3/3]
  C: your 3, opponent coil (face-down)  [2/3]
  D: empty  [0/3]
  E: opponent coil (face-down)  [1/3]
Your coils in hand: 2, 6
Opponent coils in hand: 2
Your cloud hand: C, C, E
Opponent cloud hand: 3 cards. Sky: 0 face-down clouds (position 1 falls next). Deck: 11. Gutter: 13.
Chosen: Shift (step 1): choose your coil 3 (now in shed C) to move (root value -0.297). Top alternatives: Shift (step 1): choose your coil 3 (now in shed C) to move (v=-0.24, n=487); Hang (step 1): choose your coil 2 to hang (v=-0.304, n=176); Hang (step 1): choose your coil 6 to hang (v=-0.37, n=144); Shift (step 1): choose your coil 5 (now in shed B) to move (v=-0.318, n=73)

### game 9007, ply 26, player 1: swing +1.06 (vs_opponent_view)
Situation:
Round 7 of 28. Opponent acts first this round. Next Market after round 7.
Hang in progress: you chose coil 3; now choose its shed.
Scores: you 0, opponent 0.
Sheds (capacity 3 coils each):
  A: empty  [0/3]
  B: your 6, opponent coil (face-down), opponent coil (face-down)  [3/3]
  C: your 5, opponent coil (face-down)  [2/3]
  D: your 4  [1/3]
  E: opponent coil (face-down)  [1/3]
Your coils in hand: 1, 2
Opponent coils in hand: 2
Your cloud hand: B, D, Clear
Opponent cloud hand: 3 cards. Sky: 0 face-down clouds (position 1 falls next). Deck: 19. Gutter: 5.
Chosen: Hang (step 2): put the chosen coil in shed E (root value 0.46). Top alternatives: Hang (step 2): put the chosen coil in shed E (v=0.473, n=661); Hang (step 2): put the chosen coil in shed D (v=0.45, n=135); Hang (step 2): put the chosen coil in shed A (v=0.444, n=123); Hang (step 2): put the chosen coil in shed C (v=0.398, n=80)

### game 9008, ply 25, player 1: swing +1.06 (vs_opponent_view)
Situation:
Round 7 of 28. Opponent acts first this round. Next Market after round 7.
Hang in progress: you chose coil 2; now choose its shed.
Scores: you 0, opponent 0.
Sheds (capacity 3 coils each):
  A: opponent coil (face-down)  [1/3]
  B: your 4, opponent coil (face-down)  [2/3]
  C: your 5, opponent coil (face-down), opponent coil (face-down)  [3/3]
  D: your 6  [1/3]
  E: opponent coil (face-down)  [1/3]
Your coils in hand: 1, 3
Opponent coils in hand: 1
Your cloud hand: A, E, E
Opponent cloud hand: 3 cards. Sky: 1 face-down clouds (position 1 falls next). Deck: 18. Gutter: 5.
Chosen: Hang (step 2): put the chosen coil in shed B (root value 0.212). Top alternatives: Hang (step 2): put the chosen coil in shed B (v=0.232, n=806); Hang (step 2): put the chosen coil in shed A (v=0.156, n=102); Hang (step 2): put the chosen coil in shed E (v=0.13, n=79); Hang (step 2): put the chosen coil in shed D (v=-0.106, n=12)

### game 9008, ply 24, player 1: swing +1.04 (vs_opponent_view)
Situation:
Round 7 of 28. Opponent acts first this round. Next Market after round 7.
Scores: you 0, opponent 0.
Sheds (capacity 3 coils each):
  A: opponent coil (face-down)  [1/3]
  B: your 4, opponent coil (face-down)  [2/3]
  C: your 5, opponent coil (face-down), opponent coil (face-down)  [3/3]
  D: your 6  [1/3]
  E: opponent coil (face-down)  [1/3]
Your coils in hand: 1, 2, 3
Opponent coils in hand: 1
Your cloud hand: A, E, E
Opponent cloud hand: 3 cards. Sky: 1 face-down clouds (position 1 falls next). Deck: 18. Gutter: 5.
Chosen: Hang (step 1): choose your coil 2 to hang (root value 0.193). Top alternatives: Hang (step 1): choose your coil 2 to hang (v=0.212, n=619); Hang (step 1): choose your coil 3 to hang (v=0.279, n=269); Shift (step 1): choose your coil 5 (now in shed C) to move (v=-0.15, n=83); Hang (step 1): choose your coil 1 to hang (v=0.112, n=20)

### game 9011, ply 18, player 1: swing +1.02 (vs_opponent_view)
Situation:
Round 5 of 28. Opponent acts first this round. Next Market after round 7.
Scores: you 0, opponent 0.
Sheds (capacity 3 coils each):
  A: your 4  [1/3]
  B: empty  [0/3]
  C: opponent coil (face-down), opponent coil (face-down), opponent coil (face-down)  [3/3]
  D: your 3, opponent coil (face-down)  [2/3]
  E: your 6  [1/3]
Your coils in hand: 1, 2, 5
Opponent coils in hand: 2
Your cloud hand: B, C, C
Opponent cloud hand: 3 cards. Sky: 0 face-down clouds (position 1 falls next). Deck: 20. Gutter: 4.
Chosen: Seed cloud C at the back of the Sky (it becomes Sky position 1) (root value 0.675). Top alternatives: Seed cloud C at the back of the Sky (it becomes Sky position 1) (v=0.695, n=850); Hang (step 1): choose your coil 5 to hang (v=0.62, n=139); Hang (step 1): choose your coil 1 to hang (v=0.333, n=3); Shift (step 1): choose your coil 4 (now in shed A) to move (v=0.123, n=2)

### game 9005, ply 42, player 0: swing +0.99 (vs_opponent_view)
Situation:
Round 12 of 28. Opponent acts first this round. Next Market after round 14.
Scores: you 18, opponent 17.
Sheds (capacity 3 coils each):
  A: your 5  [1/3]
  B: opponent coil (face-down), opponent coil (face-down)  [2/3]
  C: your 2, your 4  [2/3]
  D: your 3, your 6, opponent coil (face-down)  [3/3]
  E: opponent coil (face-down)  [1/3]
Your coils in hand: 1
Opponent coils in hand: 2
Your cloud hand: B, B, E
Opponent cloud hand: 3 cards. Sky: 1 face-down clouds (position 1 falls next). Deck: 16. Gutter: 7.
Chosen: Seed cloud B at the back of the Sky (it becomes Sky position 2) (root value 0.779). Top alternatives: Seed cloud B at the back of the Sky (it becomes Sky position 2) (v=0.79, n=961); Shift (step 1): choose your coil 4 (now in shed C) to move (v=0.683, n=10); Pass (v=0.648, n=7); Hang (step 1): choose your coil 1 to hang (v=0.559, n=5)

### game 9005, ply 44, player 0: swing +0.99 (vs_opponent_view)
Situation:
Round 13 of 28. You act first this round. Next Market after round 14.
Hang in progress: you chose coil 5; now choose its shed.
Scores: you 18, opponent 17.
Sheds (capacity 3 coils each):
  A: empty  [0/3]
  B: opponent coil (face-down), opponent coil (face-down)  [2/3]
  C: your 2, your 4  [2/3]
  D: your 3, your 6, opponent coil (face-down)  [3/3]
  E: opponent coil (face-down)  [1/3]
Your coils in hand: 1
Opponent coils in hand: 2
Your cloud hand: B, D, E
Opponent cloud hand: 3 cards. Sky: 1 face-down clouds (position 1 falls next). Deck: 15. Gutter: 8.
Chosen: Hang (step 2): put the chosen coil in shed A (root value 0.777). Top alternatives: Hang (step 2): put the chosen coil in shed A (v=0.803, n=864); Hang (step 2): put the chosen coil in shed C (v=0.644, n=111); Hang (step 2): put the chosen coil in shed E (v=0.545, n=16); Hang (step 2): put the chosen coil in shed B (v=0.346, n=8)

### game 9007, ply 72, player 1: swing +0.97 (vs_opponent_view)
Situation:
Round 21 of 28. Opponent acts first this round. Next Market after round 21.
Hang in progress: you chose coil 2; now choose its shed.
Scores: you 38, opponent 38.
Sheds (capacity 3 coils each):
  A: your 4  [1/3]
  B: opponent coil (face-down)  [1/3]
  C: your 5, opponent coil (face-down), opponent coil (face-down)  [3/3]
  D: your 6  [1/3]
  E: your 3, opponent coil (face-down)  [2/3]
Your coils in hand: 1
Opponent coils in hand: 2
Your cloud hand: D, E, E
Opponent cloud hand: 3 cards. Sky: 1 face-down clouds (position 1 falls next). Deck: 10. Gutter: 13.
Chosen: Hang (step 2): put the chosen coil in shed B (root value 0.427). Top alternatives: Hang (step 2): put the chosen coil in shed B (v=0.454, n=645); Hang (step 2): put the chosen coil in shed D (v=0.383, n=155); Hang (step 2): put the chosen coil in shed A (v=0.418, n=124); Hang (step 2): put the chosen coil in shed E (v=0.305, n=75)

### game 9007, ply 25, player 1: swing +0.97 (vs_opponent_view)
Situation:
Round 7 of 28. Opponent acts first this round. Next Market after round 7.
Scores: you 0, opponent 0.
Sheds (capacity 3 coils each):
  A: empty  [0/3]
  B: your 6, opponent coil (face-down), opponent coil (face-down)  [3/3]
  C: your 5, opponent coil (face-down)  [2/3]
  D: your 4  [1/3]
  E: opponent coil (face-down)  [1/3]
Your coils in hand: 1, 2, 3
Opponent coils in hand: 2
Your cloud hand: B, D, Clear
Opponent cloud hand: 3 cards. Sky: 0 face-down clouds (position 1 falls next). Deck: 19. Gutter: 5.
Chosen: Hang (step 1): choose your coil 3 to hang (root value 0.366). Top alternatives: Hang (step 1): choose your coil 3 to hang (v=0.387, n=921); Hang (step 1): choose your coil 2 to hang (v=0.236, n=37); Seed a Clear cloud at the back of the Sky (it becomes Sky position 1) (v=0.191, n=25); Hang (step 1): choose your coil 1 to hang (v=0.056, n=4)

### game 9005, ply 43, player 0: swing +0.96 (vs_opponent_view)
Situation:
Round 13 of 28. You act first this round. Next Market after round 14.
Scores: you 18, opponent 17.
Sheds (capacity 3 coils each):
  A: empty  [0/3]
  B: opponent coil (face-down), opponent coil (face-down)  [2/3]
  C: your 2, your 4  [2/3]
  D: your 3, your 6, opponent coil (face-down)  [3/3]
  E: opponent coil (face-down)  [1/3]
Your coils in hand: 1, 5
Opponent coils in hand: 2
Your cloud hand: B, D, E
Opponent cloud hand: 3 cards. Sky: 1 face-down clouds (position 1 falls next). Deck: 15. Gutter: 8.
Chosen: Hang (step 1): choose your coil 5 to hang (root value 0.751). Top alternatives: Hang (step 1): choose your coil 5 to hang (v=0.762, n=907); Seed cloud E at the back of the Sky (it becomes Sky position 2) (v=0.728, n=29); Shift (step 1): choose your coil 6 (now in shed D) to move (v=0.725, n=18); Pass (v=0.651, n=13)

### game 9011, ply 27, player 1: swing +0.93 (vs_opponent_view)
Situation:
Round 8 of 28. You act first this round. Next Market after round 14.
Hang in progress: you chose coil 2; now choose its shed.
Scores: you 18, opponent 4.
Sheds (capacity 3 coils each):
  A: your 4, your 5  [2/3]
  B: empty  [0/3]
  C: empty  [0/3]
  D: your 3, opponent coil (face-down)  [2/3]
  E: your 6  [1/3]
Your coils in hand: 1
Opponent coils in hand: 5
Your cloud hand: B, C, D
Opponent cloud hand: 3 cards. Sky: 0 face-down clouds (position 1 falls next). Deck: 18. Gutter: 6.
Chosen: Hang (step 2): put the chosen coil in shed E (root value 0.96). Top alternatives: Hang (step 2): put the chosen coil in shed E (v=0.977, n=355); Hang (step 2): put the chosen coil in shed B (v=0.955, n=215); Hang (step 2): put the chosen coil in shed C (v=0.955, n=215); Hang (step 2): put the chosen coil in shed D (v=0.955, n=125)

### game 9011, ply 25, player 1: swing +0.93 (vs_opponent_view)
Situation:
Round 7 of 28. Opponent acts first this round. Next Market after round 7.
Scores: you 0, opponent 0.
Sheds (capacity 3 coils each):
  A: your 4, your 5  [2/3]
  B: opponent coil (face-down), opponent coil (face-down)  [2/3]
  C: empty  [0/3]
  D: your 3, opponent coil (face-down)  [2/3]
  E: your 6  [1/3]
Your coils in hand: 1, 2
Opponent coils in hand: 3
Your cloud hand: B, B, C
Opponent cloud hand: 3 cards. Sky: 0 face-down clouds (position 1 falls next). Deck: 19. Gutter: 5.
Chosen: Seed cloud B at the back of the Sky (it becomes Sky position 1) (root value 0.957). Top alternatives: Seed cloud B at the back of the Sky (it becomes Sky position 1) (v=0.967, n=925); Hang (step 1): choose your coil 2 to hang (v=0.967, n=36); Seed cloud C at the back of the Sky (it becomes Sky position 1) (v=0.785, n=13); Shift (step 1): choose your coil 3 (now in shed D) to move (v=0.787, n=7)

### game 9011, ply 26, player 1: swing +0.92 (vs_opponent_view)
Situation:
Round 8 of 28. You act first this round. Next Market after round 14.
Scores: you 18, opponent 4.
Sheds (capacity 3 coils each):
  A: your 4, your 5  [2/3]
  B: empty  [0/3]
  C: empty  [0/3]
  D: your 3, opponent coil (face-down)  [2/3]
  E: your 6  [1/3]
Your coils in hand: 1, 2
Opponent coils in hand: 5
Your cloud hand: B, C, D
Opponent cloud hand: 3 cards. Sky: 0 face-down clouds (position 1 falls next). Deck: 18. Gutter: 6.
Chosen: Hang (step 1): choose your coil 2 to hang (root value 0.955). Top alternatives: Hang (step 1): choose your coil 2 to hang (v=0.953, n=284); Hang (step 1): choose your coil 1 to hang (v=0.964, n=155); Shift (step 1): choose your coil 4 (now in shed A) to move (v=0.98, n=130); Shift (step 1): choose your coil 3 (now in shed D) to move (v=0.976, n=127)

### game 9007, ply 73, player 1: swing -0.90 (self)
Situation:
Round 22 of 28. You act first this round. Next Market after round 28.
Scores: you 52, opponent 56.
Sheds (capacity 3 coils each):
  A: your 4  [1/3]
  B: your 2, opponent coil (face-down)  [2/3]
  C: your 5, opponent coil (face-down), opponent coil (face-down)  [3/3]
  D: empty  [0/3]
  E: your 3, opponent coil (face-down)  [2/3]
Your coils in hand: 1, 6
Opponent coils in hand: 2
Your cloud hand: D, E, E
Opponent cloud hand: 3 cards. Sky: 0 face-down clouds (position 1 falls next). Deck: 10. Gutter: 14.
Chosen: Hang (step 1): choose your coil 6 to hang (root value -0.468). Top alternatives: Hang (step 1): choose your coil 6 to hang (v=-0.451, n=505); Shift (step 1): choose your coil 2 (now in shed B) to move (v=-0.453, n=125); Hang (step 1): choose your coil 1 to hang (v=-0.474, n=87); Shift (step 1): choose your coil 3 (now in shed E) to move (v=-0.467, n=80)

### game 9007, ply 71, player 1: swing +0.89 (vs_opponent_view)
Situation:
Round 21 of 28. Opponent acts first this round. Next Market after round 21.
Scores: you 38, opponent 38.
Sheds (capacity 3 coils each):
  A: your 4  [1/3]
  B: opponent coil (face-down)  [1/3]
  C: your 5, opponent coil (face-down), opponent coil (face-down)  [3/3]
  D: your 6  [1/3]
  E: your 3, opponent coil (face-down)  [2/3]
Your coils in hand: 1, 2
Opponent coils in hand: 2
Your cloud hand: D, E, E
Opponent cloud hand: 3 cards. Sky: 1 face-down clouds (position 1 falls next). Deck: 10. Gutter: 13.
Chosen: Hang (step 1): choose your coil 2 to hang (root value 0.341). Top alternatives: Hang (step 1): choose your coil 2 to hang (v=0.414, n=453); Shift (step 1): choose your coil 5 (now in shed C) to move (v=0.295, n=404); Hang (step 1): choose your coil 1 to hang (v=0.289, n=36); Seed cloud E at the back of the Sky (it becomes Sky position 2) (v=0.253, n=31)

### game 9000, ply 27, player 1: swing -0.88 (self)
Situation:
Round 8 of 28. You act first this round. Next Market after round 14.
Scores: you 10, opponent 18.
Sheds (capacity 3 coils each):
  A: your 1, your 2, opponent coil (face-down)  [3/3]
  B: your 4, opponent coil (face-down), opponent coil (face-down)  [3/3]
  C: your 3, opponent coil (face-down)  [2/3]
  D: empty  [0/3]
  E: empty  [0/3]
Your coils in hand: 5, 6
Opponent coils in hand: 2
Your cloud hand: C, D, Clear
Opponent cloud hand: 3 cards. Sky: 0 face-down clouds (position 1 falls next). Deck: 19. Gutter: 5.
Chosen: Seed a Clear cloud at the back of the Sky (it becomes Sky position 1) (root value -0.318). Top alternatives: Seed a Clear cloud at the back of the Sky (it becomes Sky position 1) (v=-0.273, n=715); Hang (step 1): choose your coil 6 to hang (v=-0.514, n=103); Hang (step 1): choose your coil 5 to hang (v=-0.408, n=85); Pass (v=-0.314, n=57)

### game 9006, ply 93, player 1: swing +0.88 (vs_opponent_view)
Situation:
Round 27 of 28. Opponent acts first this round. Next Market after round 28.
Scores: you 42, opponent 44.
Sheds (capacity 3 coils each):
  A: opponent coil (face-down)  [1/3]
  B: your 1, your 6, opponent coil (face-down)  [3/3]
  C: your 3, your 5, opponent coil (face-down)  [3/3]
  D: your 4  [1/3]
  E: opponent coil (face-down)  [1/3]
Your coils in hand: 2
Opponent coils in hand: 2
Your cloud hand: A, E, E
Opponent cloud hand: 3 cards. Sky: 1 face-down clouds (position 1 falls next). Deck: 8. Gutter: 15.
Chosen: Seed cloud E at the back of the Sky (it becomes Sky position 2) (root value 0.541). Top alternatives: Seed cloud E at the back of the Sky (it becomes Sky position 2) (v=0.573, n=491); Seed cloud A at the back of the Sky (it becomes Sky position 2) (v=0.56, n=392); Hang (step 1): choose your coil 2 to hang (v=0.504, n=63); Peek (step 1): look at one Sky card (choose the position next) (v=0.318, n=14)

### game 9007, ply 48, player 1: swing +0.88 (vs_opponent_view)
Situation:
Round 14 of 28. You act first this round. Next Market after round 14.
Hang in progress: you chose coil 4; now choose its shed.
Scores: you 18, opponent 18.
Sheds (capacity 3 coils each):
  A: your 2, opponent coil (face-down)  [2/3]
  B: empty  [0/3]
  C: your 5, opponent coil (face-down), opponent coil (face-down)  [3/3]
  D: empty  [0/3]
  E: your 3, your 6, opponent coil (face-down)  [3/3]
Your coils in hand: 1
Opponent coils in hand: 2
Your cloud hand: B, D, E
Opponent cloud hand: 3 cards. Sky: 0 face-down clouds (position 1 falls next). Deck: 15. Gutter: 9.
Chosen: Hang (step 2): put the chosen coil in shed A (root value 0.341). Top alternatives: Hang (step 2): put the chosen coil in shed A (v=0.361, n=738); Hang (step 2): put the chosen coil in shed B (v=0.238, n=139); Hang (step 2): put the chosen coil in shed D (v=0.336, n=122)

## Example complete games (move list with values)
### game 9000 result [-1.0, 1.0]
 0 P0: Hang (step 1): choose your coil 6 to hang  (v=0.171)
 1 P0: Hang (step 2): put the chosen coil in shed D  (v=0.225)
 2 P1: Hang (step 1): choose your coil 6 to hang  (v=-0.006)
 3 P1: Hang (step 2): put the chosen coil in shed E  (v=0.016)
 4 P1: Hang (step 1): choose your coil 5 to hang  (v=0.132)
 5 P1: Hang (step 2): put the chosen coil in shed E  (v=0.017)
 6 P0: Hang (step 1): choose your coil 5 to hang  (v=0.159)
 7 P0: Hang (step 2): put the chosen coil in shed B  (v=0.222)
 8 P0: Hang (step 1): choose your coil 6 to hang  (v=0.146)
 9 P0: Hang (step 2): put the chosen coil in shed B  (v=0.095)
10 P1: Hang (step 1): choose your coil 4 to hang  (v=0.076)
11 P1: Hang (step 2): put the chosen coil in shed B  (v=0.097)
12 P1: Hang (step 1): choose your coil 3 to hang  (v=0.105)
13 P1: Hang (step 2): put the chosen coil in shed D  (v=0.148)
14 P0: Hang (step 1): choose your coil 4 to hang  (v=0.188)
15 P0: Hang (step 2): put the chosen coil in shed A  (v=0.174)
16 P0: Hang (step 1): choose your coil 3 to hang  (v=0.062)
17 P0: Hang (step 2): put the chosen coil in shed A  (v=0.112)
18 P1: Hang (step 1): choose your coil 2 to hang  (v=0.282)
19 P1: Hang (step 2): put the chosen coil in shed A  (v=0.25)
20 P1: Hang (step 1): choose your coil 1 to hang  (v=0.374)
21 P1: Hang (step 2): put the chosen coil in shed A  (v=0.396)
22 P0: Hang (step 1): choose your coil 4 to hang  (v=0.099)
23 P0: Hang (step 2): put the chosen coil in shed C  (v=0.053)
24 P0: Seed cloud E at the back of the Sky (it becomes Sky position 1)  (v=0.044)
25 P1: Shift (step 1): choose your coil 3 (now in shed D) to move  (v=0.565)
26 P1: Shift (step 2): move coil 3 from shed D to shed C  (v=0.566)
27 P1: Seed a Clear cloud at the back of the Sky (it becomes Sky position 1)  (v=-0.318)
28 P0: Hang (step 1): choose your coil 2 to hang  (v=0.706)
29 P0: Hang (step 2): put the chosen coil in shed D  (v=0.73)
30 P0: Seed cloud A at the back of the Sky (it becomes Sky position 1)  (v=0.722)
31 P1: Seed a Clear cloud at the back of the Sky (it becomes Sky position 2)  (v=-0.544)
32 P1: Hang (step 1): choose your coil 5 to hang  (v=-0.709)
33 P1: Hang (step 2): put the chosen coil in shed A  (v=-0.679)
34 P0: Hang (step 1): choose your coil 3 to hang  (v=0.795)
35 P0: Hang (step 2): put the chosen coil in shed D  (v=0.826)
36 P0: Hang (step 1): choose your coil 1 to hang  (v=0.816)
37 P0: Hang (step 2): put the chosen coil in shed E  (v=0.842)
38 P1: Hang (step 1): choose your coil 6 to hang  (v=-0.563)
39 P1: Hang (step 2): put the chosen coil in shed A  (v=-0.525)
40 P1: Hang (step 1): choose your coil 2 to hang  (v=-0.482)
41 P1: Hang (step 2): put the chosen coil in shed A  (v=-0.458)
42 P0: Seed cloud A at the back of the Sky (it becomes Sky position 1)  (v=0.945)
43 P0: Shift (step 1): choose your coil 5 (now in shed B) to move  (v=0.942)
44 P0: Shift (step 2): move coil 5 from shed B to shed A  (v=0.966)
45 P1: Hang (step 1): choose your coil 6 to hang  (v=-0.942)
46 P1: Hang (step 2): put the chosen coil in shed A  (v=-0.935)
47 P1: Hang (step 1): choose your coil 5 to hang  (v=-0.899)
48 P1: Hang (step 2): put the chosen coil in shed A  (v=-0.899)
49 P0: Seed cloud C at the back of the Sky (it becomes Sky position 1)  (v=0.95)
50 P0: Hang (step 1): choose your coil 4 to hang  (v=0.858)
51 P0: Hang (step 2): put the chosen coil in shed C  (v=0.86)
52 P1: Hang (step 1): choose your coil 3 to hang  (v=-0.813)
53 P1: Hang (step 2): put the chosen coil in shed E  (v=-0.815)
54 P1: Seed a Clear cloud at the back of the Sky (it becomes Sky position 1)  (v=-0.762)
55 P0: Shift (step 1): choose your coil 3 (now in shed D) to move  (v=0.836)
56 P0: Shift (step 2): move coil 3 from shed D to shed C  (v=0.867)
57 P0: Shift (step 1): choose your coil 6 (now in shed B) to move  (v=0.823)
58 P0: Shift (step 2): move coil 6 from shed B to shed C  (v=None)
59 P1: Seed cloud C at the back of the Sky (it becomes Sky position 1)  (v=-0.757)
60 P1: Hang (step 1): choose your coil 2 to hang  (v=-0.804)
61 P1: Hang (step 2): put the chosen coil in shed C  (v=-0.793)
62 P0: Hang (step 1): choose your coil 6 to hang  (v=0.835)
63 P0: Hang (step 2): put the chosen coil in shed C  (v=0.84)
64 P0: Hang (step 1): choose your coil 4 to hang  (v=0.867)
65 P0: Hang (step 2): put the chosen coil in shed D  (v=0.874)
66 P1: Shift (step 1): choose your coil 4 (now in shed B) to move  (v=-0.644)
67 P1: Shift (step 2): move coil 4 from shed B to shed C  (v=None)
68 P1: Seed cloud D at the back of the Sky (it becomes Sky position 1)  (v=-0.581)
69 P0: Hang (step 1): choose your coil 3 to hang  (v=0.87)
70 P0: Hang (step 2): put the chosen coil in shed E  (v=0.856)
71 P0: Hang (step 1): choose your coil 4 to hang  (v=0.837)
72 P0: Hang (step 2): put the chosen coil in shed D  (v=0.858)
73 P1: Seed cloud D at the back of the Sky (it becomes Sky position 1)  (v=-0.527)
74 P1: Shift (step 1): choose your coil 4 (now in shed C) to move  (v=-0.563)
75 P1: Shift (step 2): move coil 4 from shed C to shed D  (v=-0.585)
76 P0: Seed cloud D at the back of the Sky (it becomes Sky position 1)  (v=0.63)
77 P0: Hang (step 1): choose your coil 4 to hang  (v=0.6)
78 P0: Hang (step 2): put the chosen coil in shed D  (v=0.604)
79 P1: Shift (step 1): choose your coil 2 (now in shed C) to move  (v=-0.579)
80 P1: Shift (step 2): move coil 2 from shed C to shed D  (v=-0.541)
81 P1: Hang (step 1): choose your coil 4 to hang  (v=-0.525)
82 P1: Hang (step 2): put the chosen coil in shed D  (v=-0.491)
83 P0: Hang (step 1): choose your coil 2 to hang  (v=0.543)
84 P0: Hang (step 2): put the chosen coil in shed B  (v=0.586)
85 P0: Shift (step 1): choose your coil 2 (now in shed B) to move  (v=0.577)
86 P0: Shift (step 2): move coil 2 from shed B to shed C  (v=None)
87 P1: Hang (step 1): choose your coil 1 to hang  (v=-0.402)
88 P1: Hang (step 2): put the chosen coil in shed C  (v=-0.384)
89 P1: Pass  (v=-0.383)
90 P0: Pass  (v=0.597)
91 P0: Seed cloud B at the back of the Sky (it becomes Sky position 1)  (v=0.672)
92 P1: Seed cloud C at the back of the Sky (it becomes Sky position 2)  (v=-0.13)
93 P1: Shift (step 1): choose your coil 1 (now in shed C) to move  (v=-0.477)
94 P1: Shift (step 2): move coil 1 from shed C to shed B  (v=None)
95 P0: Pass  (v=0.722)
Final position:
history=[2, 3, 0, 0, 2, 4, 1, 2, 3, 5, 5, 9, 5, 10, 4, 10, 4, 7, 5, 7, 3, 7, 2, 9, 3, 6, 2, 6, 1, 6, 0, 6, 3, 8, 23, 0, 13, 17, 24, 5, 1, 9, 19, 0, 24, 5, 4, 6, 2, 9, 0, 10, 5, 6, 1, 6, 19, 2, 15, 17, 5, 6, 4, 6, 21, 3, 3, 8, 2, 10, 24, 3, 13, 17, 16, 18, 21, 1, 1, 8, 5, 8, 3, 9, 14, 18, 22, 2, 2, 10, 3, 9, 22, 0, 14, 18, 22, 4, 3, 9, 12, 18, 3, 9, 1, 7, 12, 18, 0, 8, 36, 36, 20, 1, 21, 1, 11, 17, 36]
P0 view:
The game is over.
Scores: you 63, opponent 66.
Sheds (capacity 3 coils each):
  A: your 5, opponent coil (face-down), opponent coil (face-down)  [3/3]
  B: opponent coil (face-down)  [1/3]
  C: empty  [0/3]
  D: your 4, opponent coil (face-down), opponent coil (face-down)  [3/3]
  E: your 1, your 3, opponent coil (face-down)  [3/3]
Your coils in hand: 2, 6
Opponent coils in hand: 0
Your cloud hand: B, C, E
Opponent cloud hand: 3 cards. Sky: 0 face-down clouds (position 1 falls next). Deck: 7. Gutter: 17.
P1 view:
The game is over.
Scores: you 66, opponent 63.
Sheds (capacity 3 coils each):
  A: your 5, your 6, opponent coil (face-down)  [3/3]
  B: your 1  [1/3]
  C: empty  [0/3]
  D: your 2, your 4, opponent coil (face-down)  [3/3]
  E: your 3, opponent coil (face-down), opponent coil (face-down)  [3/3]
Your coils in hand: none
Opponent coils in hand: 2
Your cloud hand: A, B, B
Opponent cloud hand: 3 cards. Sky: 0 face-down clouds (position 1 falls next). Deck: 7. Gutter: 17.

### game 9001 result [1.0, -1.0]
 0 P0: Hang (step 1): choose your coil 6 to hang  (v=0.188)
 1 P0: Hang (step 2): put the chosen coil in shed E  (v=-0.042)
 2 P1: Hang (step 1): choose your coil 6 to hang  (v=-0.156)
 3 P1: Hang (step 2): put the chosen coil in shed C  (v=-0.087)
 4 P1: Hang (step 1): choose your coil 5 to hang  (v=-0.076)
 5 P1: Hang (step 2): put the chosen coil in shed A  (v=-0.113)
 6 P0: Hang (step 1): choose your coil 4 to hang  (v=0.038)
 7 P0: Hang (step 2): put the chosen coil in shed A  (v=0.085)
 8 P0: Hang (step 1): choose your coil 5 to hang  (v=0.155)
 9 P0: Hang (step 2): put the chosen coil in shed A  (v=0.204)
10 P1: Hang (step 1): choose your coil 4 to hang  (v=0.026)
11 P1: Hang (step 2): put the chosen coil in shed B  (v=0.017)
12 P1: Hang (step 1): choose your coil 3 to hang  (v=-0.019)
13 P1: Hang (step 2): put the chosen coil in shed E  (v=0.043)
14 P0: Hang (step 1): choose your coil 3 to hang  (v=0.262)
15 P0: Hang (step 2): put the chosen coil in shed B  (v=0.269)
16 P0: Hang (step 1): choose your coil 1 to hang  (v=0.378)
17 P0: Hang (step 2): put the chosen coil in shed B  (v=0.459)
18 P1: Hang (step 1): choose your coil 2 to hang  (v=0.003)
19 P1: Hang (step 2): put the chosen coil in shed E  (v=-0.006)
20 P1: Seed a Clear cloud at the back of the Sky (it becomes Sky position 1)  (v=0.013)
21 P0: Seed cloud C at the back of the Sky (it becomes Sky position 2)  (v=0.478)
22 P0: Hang (step 1): choose your coil 2 to hang  (v=0.453)
23 P0: Hang (step 2): put the chosen coil in shed D  (v=0.489)
24 P1: Hang (step 1): choose your coil 1 to hang  (v=0.085)
25 P1: Hang (step 2): put the chosen coil in shed C  (v=0.076)
26 P1: Pass  (v=-0.53)
27 P0: Shift (step 1): choose your coil 6 (now in shed E) to move  (v=0.721)
28 P0: Shift (step 2): move coil 6 from shed E to shed D  (v=None)
29 P0: Seed cloud E at the back of the Sky (it becomes Sky position 1)  (v=0.742)
30 P1: Hang (step 1): choose your coil 6 to hang  (v=-0.562)
31 P1: Hang (step 2): put the chosen coil in shed C  (v=-0.553)
32 P1: Hang (step 1): choose your coil 3 to hang  (v=-0.638)
33 P1: Hang (step 2): put the chosen coil in shed C  (v=-0.631)
34 P0: Shift (step 1): choose your coil 3 (now in shed B) to move  (v=0.73)
35 P0: Shift (step 2): move coil 3 from shed B to shed C  (v=None)
36 P0: Seed cloud B at the back of the Sky (it becomes Sky position 1)  (v=0.758)
37 P1: Hang (step 1): choose your coil 2 to hang  (v=-0.549)
38 P1: Hang (step 2): put the chosen coil in shed B  (v=-0.519)
39 P1: Hang (step 1): choose your coil 4 to hang  (v=-0.612)
40 P1: Hang (step 2): put the chosen coil in shed B  (v=-0.564)
41 P0: Seed a Clear cloud at the back of the Sky (it becomes Sky position 1)  (v=0.813)
42 P0: Shift (step 1): choose your coil 4 (now in shed A) to move  (v=0.797)
43 P0: Shift (step 2): move coil 4 from shed A to shed B  (v=None)
44 P1: Hang (step 1): choose your coil 2 to hang  (v=-0.214)
45 P1: Hang (step 2): put the chosen coil in shed E  (v=-0.124)
46 P1: Seed cloud D at the back of the Sky (it becomes Sky position 1)  (v=-0.169)
47 P0: Seed cloud A at the back of the Sky (it becomes Sky position 2)  (v=0.842)
48 P0: Shift (step 1): choose your coil 5 (now in shed A) to move  (v=0.109)
49 P0: Shift (step 2): move coil 5 from shed A to shed B  (v=None)
50 P1: Shift (step 1): choose your coil 2 (now in shed E) to move  (v=0.164)
51 P1: Shift (step 2): move coil 2 from shed E to shed D  (v=None)
52 P1: Hang (step 1): choose your coil 5 to hang  (v=0.129)
53 P1: Hang (step 2): put the chosen coil in shed A  (v=0.17)
54 P0: Hang (step 1): choose your coil 6 to hang  (v=-0.131)
55 P0: Hang (step 2): put the chosen coil in shed D  (v=-0.132)
56 P0: Shift (step 1): choose your coil 4 (now in shed B) to move  (v=-0.19)
57 P0: Shift (step 2): move coil 4 from shed B to shed A  (v=None)
58 P1: Shift (step 1): choose your coil 6 (now in shed C) to move  (v=0.198)
59 P1: Shift (step 2): move coil 6 from shed C to shed D  (v=0.343)
60 P1: Hang (step 1): choose your coil 1 to hang  (v=0.321)
61 P1: Hang (step 2): put the chosen coil in shed A  (v=0.357)
62 P0: Seed cloud D at the back of the Sky (it becomes Sky position 1)  (v=-0.163)
63 P0: Hang (step 1): choose your coil 6 to hang  (v=-0.079)
64 P0: Hang (step 2): put the chosen coil in shed D  (v=-0.156)
65 P1: Hang (step 1): choose your coil 6 to hang  (v=0.393)
66 P1: Hang (step 2): put the chosen coil in shed D  (v=0.458)
67 P1: Hang (step 1): choose your coil 2 to hang  (v=0.504)
68 P1: Hang (step 2): put the chosen coil in shed D  (v=0.526)
69 P0: Shift (step 1): choose your coil 6 (now in shed D) to move  (v=-0.033)
70 P0: Shift (step 2): move coil 6 from shed D to shed E  (v=0.042)
71 P0: Seed cloud D at the back of the Sky (it becomes Sky position 1)  (v=0.043)
72 P1: Shift (step 1): choose your coil 5 (now in shed A) to move  (v=0.767)
73 P1: Shift (step 2): move coil 5 from shed A to shed B  (v=None)
74 P1: Shift (step 1): choose your coil 3 (now in shed C) to move  (v=-0.297)
75 P1: Shift (step 2): move coil 3 from shed C to shed D  (v=None)
76 P0: Shift (step 1): choose your coil 6 (now in shed E) to move  (v=0.578)
77 P0: Shift (step 2): move coil 6 from shed E to shed D  (v=None)
78 P0: Shift (step 1): choose your coil 3 (now in shed C) to move  (v=0.667)
79 P0: Shift (step 2): move coil 3 from shed C to shed D  (v=None)
80 P1: Hang (step 1): choose your coil 6 to hang  (v=-0.665)
81 P1: Hang (step 2): put the chosen coil in shed E  (v=-0.668)
82 P1: Hang (step 1): choose your coil 2 to hang  (v=-0.667)
83 P1: Hang (step 2): put the chosen coil in shed A  (v=-0.659)
84 P0: Hang (step 1): choose your coil 2 to hang  (v=0.705)
85 P0: Hang (step 2): put the chosen coil in shed E  (v=0.715)
86 P0: Pass  (v=0.713)
87 P1: Shift (step 1): choose your coil 3 (now in shed D) to move  (v=-0.707)
88 P1: Shift (step 2): move coil 3 from shed D to shed C  (v=-0.671)
89 P1: Shift (step 1): choose your coil 6 (now in shed E) to move  (v=-0.671)
90 P1: Shift (step 2): move coil 6 from shed E to shed D  (v=None)
91 P0: Hang (step 1): choose your coil 1 to hang  (v=0.762)
92 P0: Hang (step 2): put the chosen coil in shed E  (v=0.818)
93 P0: Seed cloud C at the back of the Sky (it becomes Sky position 1)  (v=0.845)
94 P1: Seed cloud E at the back of the Sky (it becomes Sky position 2)  (v=-0.535)
95 P1: Hang (step 1): choose your coil 3 to hang  (v=-0.61)
96 P1: Hang (step 2): put the chosen coil in shed C  (v=-0.58)
97 P0: Seed cloud B at the back of the Sky (it becomes Sky position 2)  (v=0.836)
Final position:
history=[0, 1, 3, 3, 3, 2, 4, 5, 3, 2, 5, 10, 5, 8, 4, 6, 3, 6, 4, 6, 3, 7, 2, 10, 2, 7, 0, 7, 1, 10, 24, 4, 21, 5, 1, 9, 0, 8, 36, 16, 17, 23, 1, 5, 8, 2, 8, 13, 18, 20, 3, 1, 7, 3, 7, 24, 0, 14, 18, 1, 10, 22, 2, 19, 4, 15, 18, 12, 17, 4, 6, 5, 9, 14, 17, 16, 18, 0, 6, 22, 2, 5, 9, 5, 9, 1, 9, 16, 18, 22, 4, 15, 18, 13, 18, 16, 17, 13, 18, 5, 10, 1, 6, 1, 10, 36, 13, 17, 16, 17, 0, 10, 21, 1, 23, 5, 2, 8, 20, 0]
P0 view:
The game is over.
Scores: you 69, opponent 68.
Sheds (capacity 3 coils each):
  A: your 4, opponent coil (face-down), opponent coil (face-down)  [3/3]
  B: your 5, opponent coil (face-down), opponent coil (face-down)  [3/3]
  C: opponent coil (face-down)  [1/3]
  D: your 3, your 6, opponent coil (face-down)  [3/3]
  E: empty  [0/3]
Your coils in hand: 1, 2
Opponent coils in hand: 0
Your cloud hand: A, E, E
Opponent cloud hand: 3 cards. Sky: 1 face-down clouds (position 1 falls next). Deck: 8. Gutter: 15.
P1 view:
The game is over.
Scores: you 68, opponent 69.
Sheds (capacity 3 coils each):
  A: your 1, your 2, opponent coil (face-down)  [3/3]
  B: your 4, your 5, opponent coil (face-down)  [3/3]
  C: your 3  [1/3]
  D: your 6, opponent coil (face-down), opponent coil (face-down)  [3/3]
  E: empty  [0/3]
Your coils in hand: none
Opponent coils in hand: 2
Your cloud hand: C, C, Clear
Opponent cloud hand: 3 cards. Sky: 1 face-down clouds (position 1 falls next). Deck: 8. Gutter: 15.

### game 9002 result [1.0, -1.0]
 0 P0: Hang (step 1): choose your coil 6 to hang  (v=-0.072)
 1 P0: Hang (step 2): put the chosen coil in shed C  (v=-0.042)
 2 P1: Hang (step 1): choose your coil 6 to hang  (v=-0.048)
 3 P1: Hang (step 2): put the chosen coil in shed B  (v=-0.008)
 4 P1: Hang (step 1): choose your coil 6 to hang  (v=-0.086)
 5 P1: Hang (step 2): put the chosen coil in shed A  (v=-0.165)
 6 P0: Hang (step 1): choose your coil 5 to hang  (v=0.161)
 7 P0: Hang (step 2): put the chosen coil in shed B  (v=0.18)
 8 P0: Hang (step 1): choose your coil 6 to hang  (v=0.165)
 9 P0: Hang (step 2): put the chosen coil in shed C  (v=0.177)
10 P1: Hang (step 1): choose your coil 4 to hang  (v=0.127)
11 P1: Hang (step 2): put the chosen coil in shed A  (v=0.207)
12 P1: Hang (step 1): choose your coil 6 to hang  (v=-0.21)
13 P1: Hang (step 2): put the chosen coil in shed B  (v=-0.267)
14 P0: Hang (step 1): choose your coil 4 to hang  (v=0.461)
15 P0: Hang (step 2): put the chosen coil in shed E  (v=0.419)
16 P0: Hang (step 1): choose your coil 6 to hang  (v=0.301)
17 P0: Hang (step 2): put the chosen coil in shed B  (v=0.33)
18 P1: Hang (step 1): choose your coil 4 to hang  (v=0.008)
19 P1: Hang (step 2): put the chosen coil in shed E  (v=-0.001)
20 P1: Hang (step 1): choose your coil 5 to hang  (v=0.048)
21 P1: Hang (step 2): put the chosen coil in shed A  (v=0.043)
22 P0: Hang (step 1): choose your coil 3 to hang  (v=0.5)
23 P0: Hang (step 2): put the chosen coil in shed A  (v=0.485)
24 P0: Hang (step 1): choose your coil 2 to hang  (v=0.509)
25 P0: Hang (step 2): put the chosen coil in shed D  (v=0.533)
26 P1: Hang (step 1): choose your coil 3 to hang  (v=0.116)
27 P1: Hang (step 2): put the chosen coil in shed D  (v=0.14)
28 P1: Seed a Clear cloud at the back of the Sky (it becomes Sky position 1)  (v=-0.096)
29 P0: Shift (step 1): choose your coil 6 (now in shed B) to move  (v=0.317)
30 P0: Shift (step 2): move coil 6 from shed B to shed A  (v=0.322)
31 P0: Seed a Clear cloud at the back of the Sky (it becomes Sky position 1)  (v=0.277)
32 P1: Seed cloud A at the back of the Sky (it becomes Sky position 2)  (v=-0.093)
33 P1: Shift (step 1): choose your coil 5 (now in shed A) to move  (v=-0.022)
34 P1: Shift (step 2): move coil 5 from shed A to shed B  (v=None)
35 P0: Seed cloud B at the back of the Sky (it becomes Sky position 2)  (v=0.448)
36 P0: Shift (step 1): choose your coil 5 (now in shed B) to move  (v=0.423)
37 P0: Shift (step 2): move coil 5 from shed B to shed C  (v=0.446)
38 P1: Shift (step 1): choose your coil 4 (now in shed E) to move  (v=-0.103)
39 P1: Shift (step 2): move coil 4 from shed E to shed D  (v=None)
40 P1: Hang (step 1): choose your coil 6 to hang  (v=-0.43)
41 P1: Hang (step 2): put the chosen coil in shed B  (v=-0.457)
42 P0: Hang (step 1): choose your coil 6 to hang  (v=0.679)
43 P0: Hang (step 2): put the chosen coil in shed B  (v=0.675)
44 P0: Seed cloud D at the back of the Sky (it becomes Sky position 1)  (v=0.726)
45 P1: Hang (step 1): choose your coil 5 to hang  (v=-0.007)
46 P1: Hang (step 2): put the chosen coil in shed A  (v=0.075)
47 P1: Hang (step 1): choose your coil 4 to hang  (v=-0.315)
48 P1: Hang (step 2): put the chosen coil in shed C  (v=-0.3)
49 P0: Hang (step 1): choose your coil 3 to hang  (v=0.823)
50 P0: Hang (step 2): put the chosen coil in shed E  (v=0.82)
51 P0: Hang (step 1): choose your coil 2 to hang  (v=0.544)
52 P0: Hang (step 2): put the chosen coil in shed A  (v=0.574)
53 P1: Hang (step 1): choose your coil 3 to hang  (v=-0.561)
54 P1: Hang (step 2): put the chosen coil in shed E  (v=-0.543)
55 P1: Seed cloud A at the back of the Sky (it becomes Sky position 1)  (v=-0.54)
56 P0: Shift (step 1): choose your coil 3 (now in shed E) to move  (v=0.53)
57 P0: Shift (step 2): move coil 3 from shed E to shed D  (v=None)
58 P0: Shift (step 1): choose your coil 4 (now in shed E) to move  (v=0.579)
59 P0: Shift (step 2): move coil 4 from shed E to shed D  (v=None)
60 P1: Hang (step 1): choose your coil 5 to hang  (v=-0.623)
61 P1: Hang (step 2): put the chosen coil in shed C  (v=-0.623)
62 P1: Shift (step 1): choose your coil 6 (now in shed B) to move  (v=-0.622)
63 P1: Shift (step 2): move coil 6 from shed B to shed A  (v=None)
64 P0: Hang (step 1): choose your coil 1 to hang  (v=0.595)
65 P0: Hang (step 2): put the chosen coil in shed A  (v=0.572)
66 P0: Shift (step 1): choose your coil 6 (now in shed B) to move  (v=0.628)
67 P0: Shift (step 2): move coil 6 from shed B to shed A  (v=None)
68 P1: Seed cloud A at the back of the Sky (it becomes Sky position 1)  (v=-0.582)
69 P1: Hang (step 1): choose your coil 6 to hang  (v=-0.575)
70 P1: Hang (step 2): put the chosen coil in shed D  (v=-0.537)
71 P0: Hang (step 1): choose your coil 6 to hang  (v=0.863)
72 P0: Hang (step 2): put the chosen coil in shed B  (v=0.83)
73 P0: Seed cloud E at the back of the Sky (it becomes Sky position 1)  (v=0.877)
74 P1: Shift (step 1): choose your coil 6 (now in shed D) to move  (v=-0.176)
75 P1: Shift (step 2): move coil 6 from shed D to shed E  (v=None)
76 P1: Seed cloud B at the back of the Sky (it becomes Sky position 1)  (v=-0.982)
77 P0: Shift (step 1): choose your coil 5 (now in shed C) to move  (v=0.972)
78 P0: Shift (step 2): move coil 5 from shed C to shed D  (v=0.953)
79 P0: Hang (step 1): choose your coil 6 to hang  (v=0.938)
80 P0: Hang (step 2): put the chosen coil in shed C  (v=0.935)
81 P1: Seed cloud B at the back of the Sky (it becomes Sky position 1)  (v=-0.961)
82 P1: Hang (step 1): choose your coil 6 to hang  (v=-0.968)
83 P1: Hang (step 2): put the chosen coil in shed B  (v=-0.962)
84 P0: Hang (step 1): choose your coil 2 to hang  (v=0.929)
85 P0: Hang (step 2): put the chosen coil in shed A  (v=0.939)
86 P0: Hang (step 1): choose your coil 1 to hang  (v=0.951)
87 P0: Hang (step 2): put the chosen coil in shed B  (v=0.943)
88 P1: Hang (step 1): choose your coil 3 to hang  (v=-0.976)
89 P1: Hang (step 2): put the chosen coil in shed A  (v=-0.965)
90 P1: Seed a Clear cloud at the back of the Sky (it becomes Sky position 1)  (v=-0.966)
91 P0: Shift (step 1): choose your coil 6 (now in shed C) to move  (v=0.951)
92 P0: Shift (step 2): move coil 6 from shed C to shed B  (v=None)
93 P0: Shift (step 1): choose your coil 5 (now in shed D) to move  (v=0.961)
94 P0: Shift (step 2): move coil 5 from shed D to shed C  (v=0.993)
95 P1: Hang (step 1): choose your coil 2 to hang  (v=-0.999)
96 P1: Hang (step 2): put the chosen coil in shed A  (v=-0.996)
97 P1: Hang (step 1): choose your coil 1 to hang  (v=-0.996)
98 P1: Hang (step 2): put the chosen coil in shed E  (v=-0.989)
99 P0: Shift (step 1): choose your coil 3 (now in shed D) to move  (v=1.0)
100 P0: Shift (step 2): move coil 3 from shed D to shed E  (v=None)
Final position:
history=[1, 2, 0, 2, 3, 5, 1, 5, 0, 0, 5, 8, 5, 7, 5, 6, 4, 7, 5, 8, 3, 6, 5, 7, 3, 10, 5, 7, 3, 10, 4, 6, 2, 6, 1, 9, 2, 9, 24, 0, 16, 17, 24, 3, 19, 1, 15, 18, 20, 3, 15, 18, 14, 17, 5, 7, 5, 7, 22, 4, 4, 6, 3, 8, 2, 10, 1, 6, 2, 10, 19, 4, 13, 17, 14, 17, 4, 8, 16, 17, 0, 6, 16, 17, 19, 4, 5, 9, 5, 7, 23, 4, 16, 18, 20, 1, 15, 18, 5, 8, 20, 5, 5, 7, 1, 6, 0, 7, 2, 6, 24, 4, 16, 17, 15, 17, 1, 6, 0, 10, 13, 18]
P0 view:
The game is over.
Scores: you 77, opponent 63.
Sheds (capacity 3 coils each):
  A: your 2, opponent coil (face-down), opponent coil (face-down)  [3/3]
  B: your 1, your 6, opponent coil (face-down)  [3/3]
  C: your 5, opponent coil (face-down), opponent coil (face-down)  [3/3]
  D: your 4  [1/3]
  E: your 3, opponent coil (face-down)  [2/3]
Your coils in hand: none
Opponent coils in hand: 0
Your cloud hand: D, D, E
Opponent cloud hand: 3 cards. Sky: 0 face-down clouds (position 1 falls next). Deck: 9. Gutter: 15.
P1 view:
The game is over.
Scores: you 63, opponent 77.
Sheds (capacity 3 coils each):
  A: your 2, your 3, opponent coil (face-down)  [3/3]
  B: your 6, opponent coil (face-down), opponent coil (face-down)  [3/3]
  C: your 4, your 5, opponent coil (face-down)  [3/3]
  D: opponent coil (face-down)  [1/3]
  E: your 1, opponent coil (face-down)  [2/3]
Your coils in hand: none
Opponent coils in hand: 0
Your cloud hand: E, E, E
Opponent cloud hand: 3 cards. Sky: 0 face-down clouds (position 1 falls next). Deck: 9. Gutter: 15.

