# Hock & Thaw

Two rival pawnbrokers buy goods at a shared Counter for six weeks and send them face-down across three ice lanes that thin every week. A lane that cracks sinks everyone's cargo on it.

## Components
40 goods cards, 8 of each kind (weight / value):
- Watch 1 / 2
- Silver 2 / 3
- Fur 3 / 4
- Rifle 4 / 4
- Stove 5 / 3

Three lanes: North, Middle and South. The Counter has a face-up row and a face-down sealed stack.

## Setup
Shuffle the goods. Deal 4 private cards to Player 0, then 4 to Player 1. Scores start at 0. The week leaders are, in order: Player 0, Player 1, Player 1, Player 0, Player 0, Player 1.

## Thaw schedule
In week t (1 to 6) North has strength 13−t, Middle 11−t and South 9−t: week 1 is 12/10/8, week 6 is 7/5/3.

## Each week
1. **Restock.** 3 cards from the deck go face-up onto the Counter row, then 2 go face-down onto the top of the sealed stack. Cards nobody takes stay for later weeks.
2. **Draft.** Four picks alternate, leader first (leader, other, leader, other). A pick takes either one face-up card of a named kind, or the top sealed card, which only the taker sees. Taken cards join your hand.
3. **Load.** Six turns alternate, leader first. On your turn choose one:
   - **Ship:** place one hand card face-down on a chosen lane. Everyone sees which lane; only you know the kind.
   - **Pawn:** put one hand card face-up into the Counter row and score 1 point. Either player may draft it later.
   - **Hold:** do nothing. Hold is always allowed; with an empty hand it is the only option.
4. **Thaw.** Each lane is checked on its own. If the total weight of all cards on it (both players) is greater than its strength, it **cracks**: its cards are discarded and nobody is shown them (only how many cards each player had there is announced). Otherwise the lane holds: all its cards are revealed, each owner scores the values of their own cards and gets credit for each card delivered, and the cards are discarded.

Hands carry over from week to week. A lane can hold any number of cards. Empty lanes are reported as empty.

## End
The game ends after the week 6 thaw. Cards still in hand score nothing. The higher score wins. If scores are tied, the player with more cards delivered (revealed on lanes that held) wins; if that is also tied, it is a draw. Every game has exactly 60 decisions (6 weeks × (4 picks + 6 load turns)).

## Information
- Public: the face-up Counter row, each pick (the kind, or "sealed"), the lane of each shipment, pawned cards, each thaw's results and the cards revealed on holding lanes, scores, hand sizes, and the sizes of the sealed stack and the deck.
- Private: your hand, the kinds of your own shipped cargo, and the sealed cards you drafted.
- Discards are face-down and can never be inspected again. Revealed cards are shown once, in the log.

The status display shows only the current situation (this week's lanes, the Counter, scores, hand sizes, your hand). What the opponent drafted, pawned, delivered or lost earlier appears only in the history: for example, face-up Rifles and Stoves they took and have not revealed may still be in their hand, ready to crack a thin lane.
