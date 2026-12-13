# Rumour Rose

Two players: Player 0 (plays the first card, wins ties) and Player 1 (places the starting needle).

## Components
- A compass rose of 8 bearings in a ring, numbered 0-7 clockwise: 0=N, 1=NE, 2=E, 3=SE, 4=S, 5=SW, 6=W, 7=NW. One needle.
- 8 lodestar tiles, one per bearing.
- 32 cards: 4 copies of each bearing.

## Setup
Each player is dealt one secret lodestar (the two are always different). Each player is dealt a hidden hand of 8 cards; the other 16 cards are boxed and never seen. Player 1 then places the needle on any bearing.

## Card play (16 turns)
Players alternate, starting with Player 0, until each has played all 8 cards. On your turn play one card of bearing b from your hand, either:
- **Steer (face-up):** the needle moves one step toward b the shorter way round. If the needle points at b or at the bearing opposite b (4 steps away), it does not move.
- **Rumour (face-down):** the card goes into your rumour row. You may hold at most 3 rumours; once you have 3, you must Steer.

## Guess phase
Player 0 secretly names a bearing (not their own lodestar) as Player 1's lodestar. Then Player 1 does the same for Player 0, without seeing Player 0's guess.

## Resolution
Reveal everything. Let N be the needle's position after turn 16. Each rumour card (both players') of bearing b counts +1 if b is 1-3 steps clockwise of N, -1 if b is 1-3 steps counter-clockwise of N, and 0 if b equals N or is opposite it. Let S be the sum of all rumour values; the needle moves |S| steps (clockwise if S > 0, counter-clockwise if S < 0) to the final bearing F. All rumours are evaluated against N, not one after another.

## Scoring
Let d be the ring distance (0-4) from F to your lodestar. Your score is 8 - 2d, plus 3 if you named the opponent's lodestar correctly. Higher score wins. Equal scores: Player 0 wins (Player 1 chose the needle's start). There are no draws. The game has exactly 19 decisions (1 placement, 16 card plays, 2 guesses).

## Information
- **Public:** the needle position, every Steer card, the number of rumours each player holds and the turn each was placed, and that a guess was made.
- **Private:** your own lodestar, hand, rumour cards and guess.
- **Never seen:** the 16 boxed cards (so the cards you have not seen could be in the opponent's hand, rumours, or the box).
