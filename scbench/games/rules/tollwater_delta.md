# Tollwater Delta

(Players are numbered Player 0, who leads round 1, and Player 1.)

## Components
- A river delta of 6 channels in a row, numbered 1-6. Channel c neighbours c-1 and c+1.
- Crates on each channel (2 per channel at the start).
- 6 gates, one per channel. Each gate is unowned or owned by one player with toll 1-3.
- Two identical 24-card Pilot decks, one per player: four cards for each channel 1-6.

## Setup
Each player shuffles their own deck and draws 6 cards. Scores start at 0; all gates unowned.

## Rounds
Play exactly 8 rounds. Player 0 leads rounds 1, 3, 5, 7; Player 1 leads rounds 2, 4, 6, 8.

1. **Programming.** The leader fills slots 1, 2 and 3 in order, then the follower fills slots 1, 2 and 3. Each slot takes one card from your hand plus one verb: SHIP, GATE, LOCK, DIVERT-LEFT or DIVERT-RIGHT. The order acts on the channel printed on the card. DIVERT may not point off the board (no LEFT on channel 1, no RIGHT on channel 6). Programmed orders are face-down: the opponent only sees that a slot was filled. You fill each slot in two steps: first choose the verb, then choose the card (channel) from your hand.
2. **Execution.** The six orders are revealed and resolved one at a time in this order: leader 1, follower 1, leader 2, follower 2, leader 3, follower 3. Each revealed order is announced with whether it succeeded. Its card then goes face-down onto its owner's spent pile, never to be examined again (only pile sizes are shown).
3. **Flow.** In rounds 1-7, every channel then gains 1 crate.
4. **Draw.** After rounds 1-6, each player draws 3 cards (Player 0 first). The decks are empty after round 6; rounds 7 and 8 use the 6 cards left in hand.

## Verbs (acting on channel c)
- **SHIP:** take every crate in c and score 1 point per crate. If the opponent owns gate c, you then pay them points equal to its toll (your score may go negative). Fails if c is empty (no toll is paid).
- **GATE:** if gate c is unowned, you own it at toll 1. If you own it, its toll rises by 1 (fails if already 3). If the opponent owns it, its toll falls by 1; at 0 it becomes unowned.
- **LOCK:** channel c is locked until the end of the round.
- **DIVERT-LEFT / DIVERT-RIGHT:** move every crate in c to channel c-1 / c+1. Fails if c is empty.

Any order that names a locked channel (including another LOCK, and including your own orders), or that diverts into a locked channel, fails. A failed order has no effect, but its card is still spent. Locks clear at the end of the round.

## Information
You see your own hand, draws and program. Both players see the board, the scores, every revealed order with its outcome, and both players' hand, deck and spent-pile sizes. Spent piles are never shown: which cards the opponent has used (and so which channels they can still act on) must be remembered from the revealed orders. The opponent's unspent cards are exactly 4 per channel minus the cards they have revealed.

## End
After round 8 every card has been played (48 orders). Each player adds the toll value of each gate they own to their score. The higher total wins. If tied, the player owning more gates wins; if that is also tied, the game is a draw.
