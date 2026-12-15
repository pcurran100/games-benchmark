# Meridian Ledger

(Players are Player 0, who moves first, and Player 1.)

Two rival observatories buy sky cards from a sliding Horizon whose prices fall as cards drift west. Each card is secretly filed as a **Workshop** instrument (raises your hidden income) or a **Catalogue** entry (scores). Coins and filings are hidden; payments are public, so the opponent's spending is your evidence about their income.

## Components
- 24 sky cards: 3 constellations (Swan, Hound, Crown) x the same 8 cards, written Points/Lens: 0/3, 1/3, 1/2, 2/2, 2/1, 3/1, 4/1, 5/0.
- The Horizon: a west-to-east row of at most 5 cards. A card's cost is its slot number (1 = west, 5 = east).
- A face-down deck, coins, and two screens.

## Setup
Shuffle the cards. Deal 3 face down to each player; the order of the remaining 18 cards is the deck. Player 0 starts with 3 coins, Player 1 with 4. Player 0, then Player 1, makes one secret setup decision: discard one dealt card (it leaves the game unseen) and file each of the other two as Catalogue or Workshop. Then the top 2 deck cards open the Horizon (slots 1 and 2). 16 cards remain in the deck.

## Nights
There are exactly 8 nights. Each night:
1. **Rise.** The top 2 deck cards are added at the east end, one at a time. Whenever the Horizon holds 6 cards, the westmost card sets (is removed from the game). When a card leaves the Horizon, cards east of it shift one slot west.
2. **Income.** Each player secretly gains 1 coin plus the total Lens of their Workshop cards.
3. **Actions.** Four turns, alternating. Player 0 leads odd nights (turns: P0, P1, P0, P1); Player 1 leads even nights. On a turn you take one action you can pay for:
   - **Observe:** pay a Horizon card's cost, take it, and secretly file it as Catalogue or Workshop (one decision: slot plus filing).
   - **Scan** (only if the deck is not empty): pay 1 and secretly look at the top 3 deck cards (all of them if fewer remain). Then, as a second decision, either leave them, or move the card at position 1, 2 or 3 to the bottom of the deck (moving the card that is already at the bottom is not offered).
   - **Calibrate:** pay 2 and secretly move one of your Workshop cards to your Catalogue. Cards never move from Catalogue to Workshop.
   - **Rest:** gain 1 coin.

The deck is empty after night 8's rise, so Scan is not possible on night 8.

## Information
Public: every card entering or setting from the Horizon, every action taken, every payment, the identity of each Observed card and who took it, and which deck position (if any) a Scan moved to the bottom. Hidden from the opponent: dealt cards, the discard and both setup filings, the filing of every Observed card, which card each Calibrate moved, what a Scan showed, and coin totals. Your screen shows your own coins, Workshop and Catalogue. The board shows only the Horizon, the deck size and how many cards each player holds. Earlier events (what the opponent took, paid and did, what set, what you Scanned) are only in your history log, so remember them.

## Scoring and end
The game ends after night 8's fourth turn; everything is revealed. Each player scores:
- the sum of the Points on their Catalogue cards;
- +3 for each constellation in which they have strictly more Catalogue cards than the opponent;
- 1 point per 3 leftover coins, rounded down.

Higher score wins. If tied, the player with more leftover coins wins; if still tied, the game is a draw.

