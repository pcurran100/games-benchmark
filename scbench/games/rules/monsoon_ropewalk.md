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
