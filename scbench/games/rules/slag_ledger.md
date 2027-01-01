# Slag Ledger

(Players are Player 0, who moves first, and Player 1.)

Two rival foundries cast ingots of four metals at falling prices. Every cast card goes onto a shared slag heap that feeds whoever has furnaces for that metal. You can also force a loan out of the rival's hidden hand.

## Components
- 40 ore cards: Iron, Copper, Tin, Silver (10 of each; cards of one metal are identical).
- 4 slag heaps (one per metal, public piles), a 3-slot face-up market, a face-down deck.
- A price per metal, starting at 5 and never below 1.
- Up to 3 furnaces per player, each for one metal (several may share a metal).
- Debt markers labelled by metal.

## Setup
Shuffle the deck. Deal 4 hidden cards to Player 0 and 5 to Player 1. Turn 3 cards face up into market slots 0, 1, 2. **Player 0 starts with 2 points (komi), Player 1 with 0.** The game lasts exactly 44 turns (22 each), alternating, Player 0 first.

## A turn
1. **Produce (automatic, public):** each of your furnaces takes one card of its metal from that metal's slag heap into your hand, if the heap has one.
2. **Repay (optional, repeatable, before your main action):** for an open debt of metal X, give the opponent one X card from your hand and remove that debt.
3. **One main action:**
   - **Mine:** take exactly 2 cards: 2 blind cards from the deck, or one market card plus 1 blind card, or two market cards. Blind draws are seen only by you. Afterwards empty market slots are refilled from the deck, left to right. If the deck is empty, blind draws are impossible; if the deck is empty and only one market card remains, you may take that card alone.
   - **Build:** put 2 cards of metal X on X's slag heap (public) and gain a furnace for X. At most 3 furnaces.
   - **Cast:** reveal k cards (2 to 8) of one metal X. Score k x price(X), put the cards on X's slag heap, then the price of X falls by 1 (minimum 1).
   - **Borrow:** name a metal X (only if you have fewer than 2 open debts; you may name a metal you already owe). If the opponent holds any X, they must give you one X and you take an X debt. Otherwise they answer "none". The result is public.
   - **Pass:** only if no Mine, Build, Cast or Borrow is possible.
4. **Discard:** if you now hold more than 8 cards, discard one card at a time (face up, onto its metal's slag heap) until you hold 8.

## Information
Public: hand sizes, market, deck size, slag heaps, prices, furnaces, debts, scores, every action, market take, production, loan and repayment, and every built, cast or discarded card. Hidden from the opponent: your dealt cards and blind draws. The board shows only the current position; what entered and left the opponent's hand earlier (market takes, productions, loans, casts, "none" answers) is only in your history log, so remember it. There are exactly 10 cards of each metal.

## End and scoring
After 44 turns, each open debt costs its holder 3 points. Higher score (including Player 0's 2-point komi) wins; cards in hand and furnaces score nothing. An exact tie is a draw.

## Tips
Every cast or build of X feeds every X furnace, including the rival's. Each cast lowers the price for both players. A missed borrow wastes your turn.
