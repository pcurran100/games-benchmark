# Monsoon Forwards

(Players are Player 0, who moves first, and Player 1.)

## Components
- 32 unique tea cards: 4 estates (Hill, Valley, Coast, Delta) x values 1-8 (36 points per estate).
- A rain level (0-3) per estate, a market of 3 face-up slots, a face-down deck, a face-down spent pile.
- Two contract slots per player. A contract has an estate, a target (8, 11, 14 or 17), a term and up to 4 face-down consigned cards. Each signed contract gets a serial number (#1, #2, ...).

## Setup
Shuffle. Player 0 gets 5 hidden cards, Player 1 gets 6. Three cards go face up to the market; the other 18 form the deck. All rain is 0. There are 32 turns, alternating, starting with Player 0 (16 turns each).

## Turn
Choose exactly one action:
1. **Gather**: take a market card into your hand (the slot is refilled from the deck), or draw the top 2 deck cards blind (1 if only 1 is left; the opponent only learns how many).
2. **Sign**: needs a free slot, a card in hand, and at least 4 of your own turns after this one (your turns 1-12). Choose an estate, then a target, then consign 1 card from your hand face-down. Term 4.
3. **Ship**: choose one of your contracts with fewer than 4 cards, ship 1 card face-down to it, then optionally a second card (max 4 per contract).
4. **Deliver**: settle one of your pending contracts now.
5. **Rain**: choose an estate whose rain is below 3 and discard 1 card from your hand face up. That estate's rain rises by 1, every market card of that estate is swept to the spent pile, and the emptied slots are refilled from the deck.
6. **Pass**.

**End of your turn**: each of your contracts not signed this turn loses 1 term; a contract reaching 0 settles. Then, if you hold more than 8 cards, discard face up one at a time down to 8.

A contract signed on your turn k settles at the end of your turn k+4 at the latest, so all contracts settle before the game ends.

## Settlement
Reveal the consignment. Only cards of the contract's estate count, at face value. Requirement R = target + 2 x rain of that estate at the moment of settlement. If the sum is at least R, score +target; otherwise score -ceil(target/2) (8 -> -4, 11 -> -6, 14 -> -7, 17 -> -9). Overshooting earns nothing.

## Spent pile
Every revealed card (settled consignments, rain discards, hand-limit discards, swept market cards) is shown once and then placed face down in the spent pile. Nobody may look at it again and it is never reshuffled. When the deck is empty, market slots are no longer refilled.

## Information
You see your own hand and your own consignments. Both players see the market, rain levels, each pending contract's estate, target, card count and term, hand sizes, deck and spent-pile sizes, scores, and every public event as it happens: which market card was taken, blind draw counts, each sign (estate and target) and each shipped card (count only), every discard and every revealed card.

The current position does not show the spent pile's contents, which cards the opponent took from the market and when, or which turns the cards of a consignment arrived on. You must remember these from the game log.

## End
After 32 turns the higher score wins. Ties: more successful contracts wins; if still tied, draw.
