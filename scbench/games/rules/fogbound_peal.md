# Fogbound Peal

Two players, Player 0 (moves first) and Player 1, share one row of five bells.

## Components
- A public **row**: an ordering of bells 1-5 in places 1-5. It starts as rounds, 1-2-3-4-5.
- A public **record** of every row rung so far (it starts holding rounds).
- 20 **Call cards**, one per (bell b, place p) with b != p. A card is *satisfied* when bell b is in place p, and *near* when bell b is exactly one place away from place p.

## Setup
Shuffle the 20 cards. Deal 4 face down to Player 0, then 4 to Player 1. The other 12 form the face-down deck.

## Turns
There are 17 turns, numbered 0-16; turn t belongs to Player t mod 2. Each turn is a **Toll phase** followed by a **Change**, except that turn 0 (Player 0) has no Toll phase and turn 16 (Player 0) is only the **final Toll phase**. So there are 16 changes and each player gets 8 Toll phases and 8 changes.

## Toll phase
The active player does exactly one of:
- **Toll a chord:** choose a set of hand cards that are each satisfied or near right now, with at least one satisfied card. Score T(e) + n, where e is the number of satisfied cards, n the number of near cards, and T(e) = 1, 3, 6, 10 for e = 1, 2, 3, 4. E.g. 2 satisfied + 1 near = 4. Tolled cards are revealed and stay face up. Then draw back to 4 cards, as far as the deck allows (no draw after the final Toll phase).
  Encoding: pick cards one at a time with "toll card c" (in increasing card order; once you have picked a card you may only pick more or ring), then "ring". A near card can be picked only if a satisfied card is already picked or still pickable (higher id); "ring" needs a satisfied card in the chord.
- **Recast c:** discard hand card c face down and draw one card. Only allowed if the deck is not empty.
- **Keep silence:** do nothing.

## Change
The active player chooses one of 7 changes and swaps those adjacent pairs at once: (1-2), (2-3), (3-4), (4-5), (1-2)+(3-4), (1-2)+(4-5), (2-3)+(4-5). **The new row must not already be in the record**; it is then added to the record. Rows can therefore never repeat, and you can never undo the last change.

If no change is legal, the player automatically skips the change (the skip still uses up that change). If two changes in a row are skipped, the next Toll phase (by the other player) is the final one.

## Information
Both players see the row, the record, every picked and tolled card, both scores, both hand sizes, the deck size and the number of face-down discards. You see your own hand, your own draws and your own discards. You never see the deck, the opponent's hand, the opponent's draws or which card the opponent recast.

## End and scoring
The game ends after the final Toll phase. Higher score wins. On a tie, the player whose largest single chord (number of cards, satisfied or near) was bigger wins; if that is also equal, it is a draw. Cards left in hand score nothing.

## Tips
You toll at the start of your own turn, so a satisfied card must survive the opponent's change first. Holding satisfied cards to build a bigger chord pays much more (T grows quickly) but risks disruption. A near card adds only 1 now but could be worth much more once it is satisfied. Your changes hint at your targets; the opponent's tolls, silences and changes hint at theirs.
