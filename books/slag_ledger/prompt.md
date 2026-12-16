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
Shuffle the deck. Deal 4 hidden cards to Player 0 and 5 to Player 1. Turn 3 cards face up into market slots 0, 1, 2. The game lasts exactly 44 turns (22 each), alternating, Player 0 first.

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
After 44 turns, each open debt costs its holder 3 points. Higher score wins; cards in hand and furnaces score nothing. An exact tie is a draw.

## Tips
Every cast or build of X feeds every X furnace, including the rival's. Each cast lowers the price for both players. A missed borrow wastes your turn.


# SELF-PLAY DIGEST
# Annotated self-play digest: slag_ledger
12 games of the strongest agent against itself. Seat-0 wins 4, draws 0, seat-1 wins 8. Mean decisions per game: 50.8.

## Most frequent moves by phase (move description: count)
- opening: Build a Tin furnace (2 Tin go to the Tin slag heap): 20, Build a Silver furnace (2 Silver go to the Silver slag heap): 18, Build a Copper furnace (2 Copper go to the Copper slag heap): 17, Build a Iron furnace (2 Iron go to the Iron slag heap): 16, Mine: draw 2 blind cards from the deck: 10, Cast 3 Iron at price 5 for 15 points: 7, Cast 4 Copper at price 5 for 20 points: 6, Borrow Silver from the opponent: 6, Cast 3 Silver at price 4 for 12 points: 5, Mine: take market slot 0 (Tin) + draw 1 blind card: 5, Cast 2 Tin at price 5 for 10 points: 5, Cast 4 Tin at price 4 for 16 points: 5
- middlegame: Mine: draw 2 blind cards from the deck: 14, Discard 1 Iron: 12, Discard 1 Copper: 10, Cast 4 Tin at price 1 for 4 points: 8, Cast 3 Tin at price 1 for 3 points: 7, Borrow Silver from the opponent: 7, Cast 4 Iron at price 1 for 4 points: 6, Discard 1 Tin: 6, Cast 3 Iron at price 1 for 3 points: 5, Cast 2 Copper at price 3 for 6 points: 5, Cast 3 Copper at price 1 for 3 points: 5, Repay a Silver debt (give 1 Silver to the opponent): 5
- endgame: Cast 4 Tin at price 1 for 4 points: 11, Cast 4 Copper at price 1 for 4 points: 10, Repay a Silver debt (give 1 Silver to the opponent): 8, Discard 1 Copper: 7, Cast 4 Silver at price 1 for 4 points: 7, Cast 5 Tin at price 1 for 5 points: 7, Cast 3 Iron at price 1 for 3 points: 6, Mine: draw 2 blind cards from the deck: 6, Cast 3 Silver at price 1 for 3 points: 6, Repay a Iron debt (give 1 Iron to the opponent): 5, Cast 4 Iron at price 1 for 4 points: 4, Cast 5 Silver at price 1 for 5 points: 4

## Critical moments (largest value swings), with the mover's view
### game 9007, ply 47, player 1: swing +0.69 (vs_opponent_view)
Situation:
Turn 44 of 44, your turn (you are Player 1); step: main action (you may repay debts first). You have 1 main action(s) left.
Scores: you 108, opponent 115.
Prices: Iron 1, Copper 1, Tin 1, Silver 1
Slag heaps: Iron 0, Copper 4, Tin 5, Silver 5
Market: slot 0 Iron, slot 1 Tin, slot 2 Tin. Deck: 12 cards.
Furnaces: yours Iron, Copper, Tin; opponent's Iron, Tin, Silver.
Open debts: you owe none; opponent owes Copper x1.
Your hand (8): Iron x5, Copper x1, Tin x2.
Opponent's hand: 3 hidden cards.
Chosen: Cast 5 Iron at price 1 for 5 points (root value 0.598). Top alternatives: Cast 5 Iron at price 1 for 5 points (v=0.616, n=980); Cast 4 Iron at price 1 for 4 points (v=0.087, n=7); Mine: draw 2 blind cards from the deck (v=-0.529, n=1); Mine: take market slot 0 (Iron) + draw 1 blind card (v=-0.529, n=1)

### game 9007, ply 46, player 0: swing +0.64 (vs_opponent_view)
Situation:
Turn 43 of 44, your turn (you are Player 0); step: main action (you may repay debts first). You have 1 main action(s) left.
Scores: you 112, opponent 108.
Prices: Iron 1, Copper 1, Tin 1, Silver 1
Slag heaps: Iron 1, Copper 5, Tin 3, Silver 5
Market: slot 0 Iron, slot 1 Tin, slot 2 Tin. Deck: 12 cards.
Furnaces: yours Iron, Tin, Silver; opponent's Iron, Copper, Tin.
Open debts: you owe Copper x1; opponent owes none.
Your hand (6): Iron x2, Tin x3, Silver x1.
Opponent's hand: 5 hidden cards.
Chosen: Cast 3 Tin at price 1 for 3 points (root value 0.09). Top alternatives: Cast 3 Tin at price 1 for 3 points (v=0.128, n=931); Cast 2 Iron at price 1 for 2 points (v=-0.16, n=18); Cast 2 Tin at price 1 for 2 points (v=-0.401, n=10); Mine: draw 2 blind cards from the deck (v=-0.358, n=8)

### game 9003, ply 22, player 0: swing +0.61 (vs_opponent_view)
Situation:
Turn 19 of 44, your turn (you are Player 0); step: main action (you may repay debts first). You have 13 main action(s) left.
Scores: you 39, opponent 40.
Prices: Iron 4, Copper 4, Tin 3, Silver 5
Slag heaps: Iron 0, Copper 2, Tin 2, Silver 0
Market: slot 0 Iron, slot 1 Iron, slot 2 Tin. Deck: 16 cards.
Furnaces: yours Iron, Tin, Silver; opponent's Copper, Tin, Silver.
Open debts: you owe none; opponent owes Silver x2.
Your hand (9): Iron x4, Copper x2, Tin x2, Silver x1.
Opponent's hand: 8 hidden cards.
Chosen: Cast 2 Copper at price 4 for 8 points (root value 0.414). Top alternatives: Cast 2 Copper at price 4 for 8 points (v=0.453, n=939); Borrow Silver from the opponent (v=-0.298, n=11); Cast 4 Iron at price 4 for 16 points (v=-0.063, n=10); Cast 2 Tin at price 3 for 6 points (v=-0.055, n=10)

### game 9011, ply 10, player 1: swing +0.60 (vs_opponent_view)
Situation:
Turn 10 of 44, your turn (you are Player 1); step: main action (you may repay debts first). You have 18 main action(s) left.
Scores: you 0, opponent 20.
Prices: Iron 5, Copper 5, Tin 4, Silver 5
Slag heaps: Iron 1, Copper 0, Tin 2, Silver 0
Market: slot 0 Iron, slot 1 Copper, slot 2 Silver. Deck: 20 cards.
Furnaces: yours Copper, Tin; opponent's Copper, Tin.
Open debts: you owe none; opponent owes none.
Your hand (9): Iron x2, Copper x4, Tin x3.
Opponent's hand: 5 hidden cards.
Chosen: Build a Iron furnace (2 Iron go to the Iron slag heap) (root value 0.094). Top alternatives: Build a Iron furnace (2 Iron go to the Iron slag heap) (v=0.114, n=964); Cast 3 Copper at price 5 for 15 points (v=0.04, n=12); Cast 4 Copper at price 5 for 20 points (v=-0.194, n=3); Mine: draw 2 blind cards from the deck (v=-0.545, n=2)

### game 9011, ply 9, player 0: swing +0.59 (vs_opponent_view)
Situation:
Turn 9 of 44, your turn (you are Player 0); step: main action (you may repay debts first). You have 18 main action(s) left.
Scores: you 20, opponent 0.
Prices: Iron 5, Copper 5, Tin 4, Silver 5
Slag heaps: Iron 1, Copper 0, Tin 3, Silver 0
Market: slot 0 Silver, slot 1 Copper, slot 2 Iron. Deck: 22 cards.
Furnaces: yours Copper, Tin; opponent's Copper, Tin.
Open debts: you owe none; opponent owes none.
Your hand (3): Copper x1, Tin x1, Silver x1.
Opponent's hand: 8 hidden cards.
Chosen: Mine: take market slot 0 (Silver) and slot 2 (Iron) (root value 0.503). Top alternatives: Mine: take market slot 0 (Silver) and slot 2 (Iron) (v=0.551, n=612); Mine: take market slot 0 (Silver) and slot 1 (Copper) (v=0.466, n=136); Mine: take market slot 2 (Iron) + draw 1 blind card (v=0.464, n=60); Mine: take market slot 0 (Silver) + draw 1 blind card (v=0.457, n=56)

### game 9001, ply 7, player 1: swing +0.50 (vs_opponent_view)
Situation:
Turn 8 of 44, your turn (you are Player 1); step: main action (you may repay debts first). You have 19 main action(s) left.
Scores: you 0, opponent 0.
Prices: Iron 5, Copper 5, Tin 5, Silver 5
Slag heaps: Iron 2, Copper 0, Tin 0, Silver 0
Market: slot 0 Iron, slot 1 Tin, slot 2 Tin. Deck: 22 cards.
Furnaces: yours Tin, Silver; opponent's Iron, Tin.
Open debts: you owe none; opponent owes none.
Your hand (7): Copper x2, Tin x2, Silver x3.
Opponent's hand: 6 hidden cards.
Chosen: Build a Copper furnace (2 Copper go to the Copper slag heap) (root value 0.464). Top alternatives: Build a Copper furnace (2 Copper go to the Copper slag heap) (v=0.483, n=950); Mine: draw 2 blind cards from the deck (v=0.301, n=9); Cast 2 Silver at price 5 for 10 points (v=0.351, n=8); Cast 3 Silver at price 5 for 15 points (v=0.347, n=8)

### game 9003, ply 5, player 1: swing +0.50 (vs_opponent_view)
Situation:
Turn 6 of 44, your turn (you are Player 1); step: main action (you may repay debts first). You have 20 main action(s) left.
Scores: you 0, opponent 0.
Prices: Iron 5, Copper 5, Tin 5, Silver 5
Slag heaps: Iron 2, Copper 1, Tin 0, Silver 0
Market: slot 0 Tin, slot 1 Copper, slot 2 Tin. Deck: 26 cards.
Furnaces: yours Copper, Tin; opponent's Iron, Tin.
Open debts: you owe none; opponent owes none.
Your hand (4): Copper x1, Tin x2, Silver x1.
Opponent's hand: 4 hidden cards.
Chosen: Mine: draw 2 blind cards from the deck (root value 0.218). Top alternatives: Mine: draw 2 blind cards from the deck (v=0.26, n=867); Mine: take market slot 0 (Tin) + draw 1 blind card (v=-0.002, n=28); Mine: take market slot 1 (Copper) + draw 1 blind card (v=0.052, n=24); Borrow Silver from the opponent (v=0.06, n=21)

### game 9003, ply 4, player 0: swing +0.49 (vs_opponent_view)
Situation:
Turn 5 of 44, your turn (you are Player 0); step: main action (you may repay debts first). You have 20 main action(s) left.
Scores: you 0, opponent 0.
Prices: Iron 5, Copper 5, Tin 5, Silver 5
Slag heaps: Iron 0, Copper 2, Tin 1, Silver 0
Market: slot 0 Tin, slot 1 Copper, slot 2 Tin. Deck: 26 cards.
Furnaces: yours Tin; opponent's Copper, Tin.
Open debts: you owe none; opponent owes none.
Your hand (6): Iron x2, Tin x2, Silver x2.
Opponent's hand: 2 hidden cards.
Chosen: Build a Iron furnace (2 Iron go to the Iron slag heap) (root value 0.282). Top alternatives: Build a Iron furnace (2 Iron go to the Iron slag heap) (v=0.302, n=571); Build a Silver furnace (2 Silver go to the Silver slag heap) (v=0.288, n=391); Borrow Copper from the opponent (v=0.177, n=8); Cast 2 Tin at price 5 for 10 points (v=-0.016, n=5)

### game 9003, ply 6, player 0: swing +0.48 (vs_opponent_view)
Situation:
Turn 7 of 44, your turn (you are Player 0); step: main action (you may repay debts first). You have 19 main action(s) left.
Scores: you 0, opponent 0.
Prices: Iron 5, Copper 5, Tin 5, Silver 5
Slag heaps: Iron 1, Copper 1, Tin 0, Silver 0
Market: slot 0 Tin, slot 1 Copper, slot 2 Tin. Deck: 24 cards.
Furnaces: yours Iron, Tin; opponent's Copper, Tin.
Open debts: you owe none; opponent owes none.
Your hand (5): Iron x1, Tin x2, Silver x2.
Opponent's hand: 6 hidden cards.
Chosen: Build a Silver furnace (2 Silver go to the Silver slag heap) (root value 0.263). Top alternatives: Build a Silver furnace (2 Silver go to the Silver slag heap) (v=0.282, n=951); Mine: take market slot 1 (Copper) + draw 1 blind card (v=0.018, n=13); Mine: take market slot 0 (Tin) + draw 1 blind card (v=0.101, n=10); Mine: draw 2 blind cards from the deck (v=0.055, n=7)

### game 9003, ply 7, player 1: swing -0.47 (self)
Situation:
Turn 8 of 44, your turn (you are Player 1); step: main action (you may repay debts first). You have 19 main action(s) left.
Scores: you 0, opponent 0.
Prices: Iron 5, Copper 5, Tin 5, Silver 5
Slag heaps: Iron 1, Copper 0, Tin 0, Silver 2
Market: slot 0 Tin, slot 1 Copper, slot 2 Tin. Deck: 24 cards.
Furnaces: yours Copper, Tin; opponent's Iron, Tin, Silver.
Open debts: you owe none; opponent owes none.
Your hand (7): Copper x4, Tin x2, Silver x1.
Opponent's hand: 3 hidden cards.
Chosen: Mine: take market slot 1 (Copper) + draw 1 blind card (root value -0.254). Top alternatives: Mine: take market slot 1 (Copper) + draw 1 blind card (v=-0.206, n=764); Mine: take market slot 0 (Tin) and slot 1 (Copper) (v=-0.352, n=72); Cast 3 Copper at price 5 for 15 points (v=-0.34, n=47); Borrow Iron from the opponent (v=-0.361, n=31)

### game 9007, ply 45, player 1: swing +0.45 (vs_opponent_view)
Situation:
Turn 42 of 44, your turn (you are Player 1); step: main action (you may repay debts first). You have 2 main action(s) left.
Scores: you 106, opponent 112.
Prices: Iron 1, Copper 1, Tin 1, Silver 1
Slag heaps: Iron 2, Copper 3, Tin 4, Silver 6
Market: slot 0 Iron, slot 1 Tin, slot 2 Tin. Deck: 12 cards.
Furnaces: yours Iron, Copper, Tin; opponent's Iron, Tin, Silver.
Open debts: you owe none; opponent owes Copper x1.
Your hand (7): Iron x4, Copper x2, Tin x1.
Opponent's hand: 3 hidden cards.
Chosen: Cast 2 Copper at price 1 for 2 points (root value 0.547). Top alternatives: Cast 2 Copper at price 1 for 2 points (v=0.586, n=943); Mine: take market slot 0 (Iron) and slot 1 (Tin) (v=0.241, n=11); Cast 4 Iron at price 1 for 4 points (v=0.069, n=10); Cast 3 Iron at price 1 for 3 points (v=0.076, n=8)

### game 9001, ply 40, player 1: swing -0.41 (self)
Situation:
Turn 34 of 44, your turn (you are Player 1); step: main action (you may repay debts first). You have 6 main action(s) left.
Scores: you 86, opponent 86.
Prices: Iron 2, Copper 1, Tin 1, Silver 1
Slag heaps: Iron 2, Copper 2, Tin 0, Silver 3
Market: slot 0 Copper, slot 1 Iron, slot 2 Tin. Deck: 16 cards.
Furnaces: yours Copper, Tin, Silver; opponent's Iron, Copper, Tin.
Open debts: you owe none; opponent owes none.
Your hand (8): Copper x2, Tin x3, Silver x3.
Opponent's hand: 6 hidden cards.
Chosen: Cast 2 Tin at price 1 for 2 points (root value -0.176). Top alternatives: Cast 2 Tin at price 1 for 2 points (v=-0.101, n=310); Mine: take market slot 1 (Iron) + draw 1 blind card (v=-0.181, n=145); Cast 3 Silver at price 1 for 3 points (v=-0.173, n=122); Cast 2 Copper at price 1 for 2 points (v=-0.179, n=98)

### game 9000, ply 8, player 0: swing +0.41 (vs_opponent_view)
Situation:
Turn 9 of 44, your turn (you are Player 0); step: main action (you may repay debts first). You have 18 main action(s) left.
Scores: you 0, opponent 0.
Prices: Iron 5, Copper 5, Tin 5, Silver 5
Slag heaps: Iron 1, Copper 0, Tin 0, Silver 1
Market: slot 0 Tin, slot 1 Iron, slot 2 Copper. Deck: 22 cards.
Furnaces: yours Iron, Silver; opponent's Iron, Copper, Silver.
Open debts: you owe none; opponent owes none.
Your hand (9): Iron x3, Copper x2, Tin x2, Silver x2.
Opponent's hand: 4 hidden cards.
Chosen: Build a Tin furnace (2 Tin go to the Tin slag heap) (root value 0.092). Top alternatives: Build a Tin furnace (2 Tin go to the Tin slag heap) (v=0.112, n=952); Mine: take market slot 0 (Tin) + draw 1 blind card (v=-0.022, n=10); Mine: take market slot 0 (Tin) and slot 2 (Copper) (v=0.001, n=8); Cast 2 Copper at price 5 for 10 points (v=-0.33, n=4)

### game 9005, ply 10, player 0: swing +0.41 (vs_opponent_view)
Situation:
Turn 11 of 44, your turn (you are Player 0); step: main action (you may repay debts first). You have 17 main action(s) left.
Scores: you 0, opponent 0.
Prices: Iron 5, Copper 5, Tin 5, Silver 5
Slag heaps: Iron 0, Copper 0, Tin 0, Silver 0
Market: slot 0 Copper, slot 1 Copper, slot 2 Copper. Deck: 24 cards.
Furnaces: yours Copper, Tin; opponent's Copper, Tin.
Open debts: you owe Silver x2; opponent owes Iron x1, Silver x1.
Your hand (6): Copper x2, Tin x2, Silver x2.
Opponent's hand: 7 hidden cards.
Chosen: Build a Silver furnace (2 Silver go to the Silver slag heap) (root value 0.156). Top alternatives: Build a Silver furnace (2 Silver go to the Silver slag heap) (v=0.171, n=924); Cast 2 Silver at price 5 for 10 points (v=0.12, n=23); Mine: take market slot 0 (Copper) and slot 1 (Copper) (v=-0.015, n=15); Mine: draw 2 blind cards from the deck (v=-0.165, n=9)

### game 9001, ply 5, player 1: swing +0.40 (vs_opponent_view)
Situation:
Turn 6 of 44, your turn (you are Player 1); step: main action (you may repay debts first). You have 20 main action(s) left.
Scores: you 0, opponent 0.
Prices: Iron 5, Copper 5, Tin 5, Silver 5
Slag heaps: Iron 0, Copper 0, Tin 0, Silver 1
Market: slot 0 Iron, slot 1 Copper, slot 2 Tin. Deck: 24 cards.
Furnaces: yours Tin, Silver; opponent's Tin.
Open debts: you owe none; opponent owes none.
Your hand (4): Copper x1, Tin x2, Silver x1.
Opponent's hand: 8 hidden cards.
Chosen: Mine: take market slot 1 (Copper) + draw 1 blind card (root value 0.348). Top alternatives: Mine: take market slot 1 (Copper) + draw 1 blind card (v=0.428, n=631); Cast 2 Tin at price 5 for 10 points (v=0.287, n=121); Mine: take market slot 1 (Copper) and slot 2 (Tin) (v=0.242, n=85); Borrow Copper from the opponent (v=0.25, n=43)

### game 9003, ply 23, player 1: swing -0.39 (self)
Situation:
Turn 20 of 44, your turn (you are Player 1); step: main action (you may repay debts first). You have 13 main action(s) left.
Scores: you 40, opponent 47.
Prices: Iron 4, Copper 3, Tin 3, Silver 5
Slag heaps: Iron 0, Copper 3, Tin 1, Silver 0
Market: slot 0 Iron, slot 1 Iron, slot 2 Tin. Deck: 16 cards.
Furnaces: yours Copper, Tin, Silver; opponent's Iron, Tin, Silver.
Open debts: you owe Silver x2; opponent owes none.
Your hand (10): Copper x4, Tin x4, Silver x2.
Opponent's hand: 7 hidden cards.
Chosen: Cast 4 Tin at price 3 for 12 points (root value -0.191). Top alternatives: Cast 4 Tin at price 3 for 12 points (v=-0.156, n=821); Cast 3 Tin at price 3 for 9 points (v=-0.265, n=64); Cast 4 Copper at price 3 for 12 points (v=-0.215, n=46); Cast 2 Silver at price 5 for 10 points (v=-0.271, n=20)

### game 9001, ply 6, player 0: swing +0.38 (vs_opponent_view)
Situation:
Turn 7 of 44, your turn (you are Player 0); step: main action (you may repay debts first). You have 19 main action(s) left.
Scores: you 0, opponent 0.
Prices: Iron 5, Copper 5, Tin 5, Silver 5
Slag heaps: Iron 0, Copper 0, Tin 0, Silver 1
Market: slot 0 Iron, slot 1 Tin, slot 2 Tin. Deck: 22 cards.
Furnaces: yours Tin; opponent's Tin, Silver.
Open debts: you owe none; opponent owes none.
Your hand (8): Iron x2, Copper x2, Tin x2, Silver x2.
Opponent's hand: 6 hidden cards.
Chosen: Build a Iron furnace (2 Iron go to the Iron slag heap) (root value 0.036). Top alternatives: Build a Iron furnace (2 Iron go to the Iron slag heap) (v=0.036, n=425); Build a Copper furnace (2 Copper go to the Copper slag heap) (v=0.066, n=302); Build a Silver furnace (2 Silver go to the Silver slag heap) (v=0.062, n=236); Cast 2 Tin at price 5 for 10 points (v=-0.115, n=8)

### game 9007, ply 43, player 1: swing +0.38 (vs_opponent_view)
Situation:
Turn 40 of 44, your turn (you are Player 1); step: main action (you may repay debts first). You have 3 main action(s) left.
Scores: you 101, opponent 107.
Prices: Iron 1, Copper 1, Tin 1, Silver 1
Slag heaps: Iron 4, Copper 4, Tin 1, Silver 2
Market: slot 0 Iron, slot 1 Tin, slot 2 Tin. Deck: 12 cards.
Furnaces: yours Iron, Copper, Tin; opponent's Iron, Tin, Silver.
Open debts: you owe none; opponent owes Copper x1.
Your hand (9): Iron x3, Copper x1, Tin x5.
Opponent's hand: 5 hidden cards.
Chosen: Cast 5 Tin at price 1 for 5 points (root value 0.399). Top alternatives: Cast 5 Tin at price 1 for 5 points (v=0.454, n=887); Cast 3 Iron at price 1 for 3 points (v=0.054, n=42); Cast 4 Tin at price 1 for 4 points (v=0.171, n=13); Cast 3 Tin at price 1 for 3 points (v=0.119, n=10)

### game 9003, ply 22, player 0: swing +0.38 (self)
Situation:
Turn 19 of 44, your turn (you are Player 0); step: main action (you may repay debts first). You have 13 main action(s) left.
Scores: you 39, opponent 40.
Prices: Iron 4, Copper 4, Tin 3, Silver 5
Slag heaps: Iron 0, Copper 2, Tin 2, Silver 0
Market: slot 0 Iron, slot 1 Iron, slot 2 Tin. Deck: 16 cards.
Furnaces: yours Iron, Tin, Silver; opponent's Copper, Tin, Silver.
Open debts: you owe none; opponent owes Silver x2.
Your hand (9): Iron x4, Copper x2, Tin x2, Silver x1.
Opponent's hand: 8 hidden cards.
Chosen: Cast 2 Copper at price 4 for 8 points (root value 0.414). Top alternatives: Cast 2 Copper at price 4 for 8 points (v=0.453, n=939); Borrow Silver from the opponent (v=-0.298, n=11); Cast 4 Iron at price 4 for 16 points (v=-0.063, n=10); Cast 2 Tin at price 3 for 6 points (v=-0.055, n=10)

### game 9011, ply 8, player 1: swing +0.37 (self)
Situation:
Turn 8 of 44, your turn (you are Player 1); step: discard down to 8. You have 18 main action(s) left.
Scores: you 0, opponent 20.
Prices: Iron 5, Copper 5, Tin 4, Silver 5
Slag heaps: Iron 0, Copper 0, Tin 4, Silver 0
Market: slot 0 Silver, slot 1 Copper, slot 2 Iron. Deck: 22 cards.
Furnaces: yours Copper, Tin; opponent's Copper, Tin.
Open debts: you owe none; opponent owes none.
Your hand (9): Iron x3, Copper x4, Tin x2.
Opponent's hand: 2 hidden cards.
Chosen: Discard 1 Iron (root value 0.085). Top alternatives: Discard 1 Iron (v=0.11, n=933); Discard 1 Tin (v=-0.27, n=46); Discard 1 Copper (v=-0.295, n=20)

### game 9008, ply 34, player 0: swing +0.37 (self)
Situation:
Turn 35 of 44, your turn (you are Player 0); step: main action (you may repay debts first). You have 5 main action(s) left.
Scores: you 93, opponent 95.
Prices: Iron 1, Copper 2, Tin 1, Silver 1
Slag heaps: Iron 3, Copper 0, Tin 2, Silver 1
Market: slot 0 Tin, slot 1 Tin, slot 2 Silver. Deck: 12 cards.
Furnaces: yours Copper, Tin, Silver; opponent's Iron, Tin, Silver.
Open debts: you owe Iron x1; opponent owes none.
Your hand (11): Iron x1, Copper x5, Tin x3, Silver x2.
Opponent's hand: 8 hidden cards.
Chosen: Repay a Iron debt (give 1 Iron to the opponent) (root value 0.228). Top alternatives: Repay a Iron debt (give 1 Iron to the opponent) (v=0.316, n=521); Cast 5 Copper at price 2 for 10 points (v=0.185, n=379); Cast 4 Copper at price 2 for 8 points (v=0.082, n=26); Cast 2 Silver at price 1 for 2 points (v=0.067, n=18)

### game 9000, ply 11, player 1: swing +0.37 (vs_opponent_view)
Situation:
Turn 12 of 44, your turn (you are Player 1); step: main action (you may repay debts first). You have 17 main action(s) left.
Scores: you 0, opponent 10.
Prices: Iron 4, Copper 5, Tin 5, Silver 5
Slag heaps: Iron 1, Copper 0, Tin 1, Silver 0
Market: slot 0 Tin, slot 1 Copper, slot 2 Iron. Deck: 20 cards.
Furnaces: yours Iron, Copper, Silver; opponent's Iron, Tin, Silver.
Open debts: you owe none; opponent owes none.
Your hand (9): Iron x3, Copper x4, Silver x2.
Opponent's hand: 6 hidden cards.
Chosen: Cast 4 Copper at price 5 for 20 points (root value 0.192). Top alternatives: Cast 4 Copper at price 5 for 20 points (v=0.239, n=823); Cast 2 Silver at price 5 for 10 points (v=0.142, n=85); Mine: take market slot 1 (Copper) + draw 1 blind card (v=0.011, n=15); Mine: take market slot 0 (Tin) and slot 1 (Copper) (v=-0.091, n=9)

### game 9009, ply 5, player 1: swing +0.36 (self)
Situation:
Turn 6 of 44, your turn (you are Player 1); step: main action (you may repay debts first). You have 20 main action(s) left.
Scores: you 0, opponent 0.
Prices: Iron 5, Copper 5, Tin 5, Silver 5
Slag heaps: Iron 0, Copper 0, Tin 0, Silver 0
Market: slot 0 Silver, slot 1 Tin, slot 2 Iron. Deck: 22 cards.
Furnaces: yours Copper; opponent's Iron.
Open debts: you owe none; opponent owes none.
Your hand (7): Copper x3, Tin x2, Silver x2.
Opponent's hand: 8 hidden cards.
Chosen: Build a Silver furnace (2 Silver go to the Silver slag heap) (root value 0.423). Top alternatives: Build a Silver furnace (2 Silver go to the Silver slag heap) (v=0.423, n=496); Build a Tin furnace (2 Tin go to the Tin slag heap) (v=0.462, n=462); Mine: take market slot 1 (Tin) + draw 1 blind card (v=0.215, n=8); Build a Copper furnace (2 Copper go to the Copper slag heap) (v=0.341, n=6)

### game 9001, ply 48, player 0: swing +0.35 (vs_opponent_view)
Situation:
Turn 41 of 44, your turn (you are Player 0); step: main action (you may repay debts first). You have 2 main action(s) left.
Scores: you 98, opponent 95.
Prices: Iron 1, Copper 1, Tin 1, Silver 1
Slag heaps: Iron 2, Copper 1, Tin 0, Silver 4
Market: slot 0 Iron, slot 1 Copper, slot 2 Copper. Deck: 12 cards.
Furnaces: yours Iron, Copper, Tin; opponent's Copper, Tin, Silver.
Open debts: you owe none; opponent owes none.
Your hand (10): Iron x3, Copper x4, Tin x2, Silver x1.
Opponent's hand: 8 hidden cards.
Chosen: Cast 4 Copper at price 1 for 4 points (root value 0.564). Top alternatives: Cast 4 Copper at price 1 for 4 points (v=0.602, n=939); Cast 3 Copper at price 1 for 3 points (v=0.266, n=11); Mine: take market slot 1 (Copper) and slot 2 (Copper) (v=0.111, n=9); Cast 2 Iron at price 1 for 2 points (v=0.207, n=9)

### game 9001, ply 8, player 0: swing +0.35 (vs_opponent_view)
Situation:
Turn 9 of 44, your turn (you are Player 0); step: main action (you may repay debts first). You have 18 main action(s) left.
Scores: you 0, opponent 0.
Prices: Iron 5, Copper 5, Tin 5, Silver 5
Slag heaps: Iron 1, Copper 2, Tin 0, Silver 0
Market: slot 0 Iron, slot 1 Tin, slot 2 Tin. Deck: 22 cards.
Furnaces: yours Iron, Tin; opponent's Copper, Tin, Silver.
Open debts: you owe none; opponent owes none.
Your hand (7): Iron x1, Copper x2, Tin x2, Silver x2.
Opponent's hand: 5 hidden cards.
Chosen: Build a Copper furnace (2 Copper go to the Copper slag heap) (root value -0.117). Top alternatives: Build a Copper furnace (2 Copper go to the Copper slag heap) (v=-0.093, n=931); Build a Silver furnace (2 Silver go to the Silver slag heap) (v=-0.315, n=20); Mine: draw 2 blind cards from the deck (v=-0.409, n=8); Mine: take market slot 0 (Iron) and slot 1 (Tin) (v=-0.369, n=7)

## Example complete games (move list with values)
### game 9000 result [-1.0, 1.0]
 0 P0: Build a Iron furnace (2 Iron go to the Iron slag heap)  (v=-0.113)
 1 P1: Build a Copper furnace (2 Copper go to the Copper slag heap)  (v=-0.006)
 2 P0: Mine: take market slot 0 (Silver) and slot 2 (Silver)  (v=-0.062)
 3 P1: Mine: take market slot 0 (Iron) and slot 2 (Silver)  (v=0.056)
 4 P0: Build a Silver furnace (2 Silver go to the Silver slag heap)  (v=0.051)
 5 P1: Build a Silver furnace (2 Silver go to the Silver slag heap)  (v=0.203)
 6 P0: Mine: take market slot 0 (Copper) and slot 2 (Tin)  (v=-0.022)
 7 P1: Build a Iron furnace (2 Iron go to the Iron slag heap)  (v=0.319)
 8 P0: Build a Tin furnace (2 Tin go to the Tin slag heap)  (v=0.092)
 9 P1: Mine: take market slot 1 (Iron) and slot 2 (Copper)  (v=0.118)
10 P0: Cast 2 Iron at price 5 for 10 points  (v=0.174)
11 P1: Cast 4 Copper at price 5 for 20 points  (v=0.192)
12 P0: Cast 2 Copper at price 4 for 8 points  (v=-0.019)
13 P1: Cast 3 Iron at price 4 for 12 points  (v=0.106)
14 P0: Cast 2 Silver at price 5 for 10 points  (v=-0.025)
15 P1: Cast 3 Silver at price 4 for 12 points  (v=0.124)
16 P0: Cast 4 Iron at price 3 for 12 points  (v=-0.131)
17 P1: Mine: take market slot 0 (Tin) + draw 1 blind card  (v=0.155)
18 P0: Mine: draw 2 blind cards from the deck  (v=-0.17)
19 P1: Cast 3 Iron at price 2 for 6 points  (v=0.217)
20 P0: Cast 3 Tin at price 5 for 15 points  (v=-0.241)
21 P1: Cast 3 Silver at price 3 for 9 points  (v=0.147)
22 P0: Cast 4 Iron at price 1 for 4 points  (v=-0.223)
23 P1: Cast 6 Copper at price 3 for 18 points  (v=0.403)
24 P0: Borrow Tin from the opponent  (v=-0.331)
25 P1: Mine: draw 2 blind cards from the deck  (v=0.346)
26 P0: Cast 4 Tin at price 4 for 16 points  (v=-0.22)
27 P1: Cast 2 Silver at price 2 for 4 points  (v=0.369)
28 P0: Cast 5 Silver at price 1 for 5 points  (v=-0.24)
29 P1: Cast 4 Iron at price 1 for 4 points  (v=0.413)
30 P0: Cast 3 Iron at price 1 for 3 points  (v=-0.358)
31 P1: Borrow Tin from the opponent  (v=0.461)
32 P1: Discard 1 Iron  (v=0.472)
33 P0: Mine: take market slot 0 (Copper) and slot 1 (Copper)  (v=-0.387)
34 P1: Cast 5 Copper at price 2 for 10 points  (v=0.563)
35 P0: Cast 3 Tin at price 3 for 9 points  (v=-0.451)
36 P1: Cast 2 Tin at price 2 for 4 points  (v=0.567)
37 P0: Cast 3 Iron at price 1 for 3 points  (v=-0.62)
38 P1: Mine: take market slot 0 (Iron) + draw 1 blind card  (v=0.572)
39 P1: Discard 1 Iron  (v=0.525)
40 P1: Discard 1 Iron  (v=0.53)
41 P0: Repay a Tin debt (give 1 Tin to the opponent)  (v=-0.572)
42 P0: Mine: take market slot 0 (Tin) and slot 1 (Silver)  (v=-0.549)
43 P0: Discard 1 Copper  (v=-0.608)
44 P1: Repay a Tin debt (give 1 Tin to the opponent)  (v=0.554)
45 P1: Cast 3 Iron at price 1 for 3 points  (v=0.641)
46 P0: Cast 4 Tin at price 1 for 4 points  (v=-0.657)
47 P1: Cast 4 Copper at price 1 for 4 points  (v=0.64)
48 P0: Cast 3 Iron at price 1 for 3 points  (v=-0.67)
49 P1: Cast 4 Silver at price 1 for 4 points  (v=0.698)
Final position:
history=[1, 2, 0, 0, 1, 3, 0, 1, 1, 3, 0, 3, 7, 8, 5, 0, 3, 5, 1, 2, 10, 10, 5, 2, 1, 7, 9, 6, 1, 0, 11, 20, 18, 12, 32, 33, 13, 1, 3, 1, 0, 0, 2, 12, 26, 33, 13, 22, 41, 0, 2, 3, 27, 32, 35, 13, 12, 41, 47, 4, 0, 3, 21, 26, 25, 12, 1, 3, 2, 47, 47, 45, 4, 0, 2, 48, 45, 12, 27, 20, 12, 34]
P0 view:
Game over. You are Player 0.
Scores: you 102, opponent 110.
Prices: Iron 1, Copper 1, Tin 1, Silver 1
Slag heaps: Iron 5, Copper 6, Tin 5, Silver 4
Market: slot 0 Iron, slot 1 Tin, slot 2 Iron. Deck: 8 cards.
Furnaces: yours Iron, Tin, Silver; opponent's Iron, Copper, Silver.
Open debts: you owe none; opponent owes none.
Your hand (6): Copper x1, Tin x1, Silver x4.
Opponent's hand: 3 hidden cards.
P1 view:
Game over. You are Player 1.
Scores: you 110, opponent 102.
Prices: Iron 1, Copper 1, Tin 1, Silver 1
Slag heaps: Iron 5, Copper 6, Tin 5, Silver 4
Market: slot 0 Iron, slot 1 Tin, slot 2 Iron. Deck: 8 cards.
Furnaces: yours Iron, Copper, Silver; opponent's Iron, Tin, Silver.
Open debts: you owe none; opponent owes none.
Your hand (3): Iron x2, Copper x1.
Opponent's hand: 6 hidden cards.

### game 9001 result [1.0, -1.0]
 0 P0: Build a Tin furnace (2 Tin go to the Tin slag heap)  (v=-0.043)
 1 P1: Build a Tin furnace (2 Tin go to the Tin slag heap)  (v=0.212)
 2 P0: Mine: take market slot 1 (Silver) and slot 2 (Silver)  (v=0.005)
 3 P1: Build a Silver furnace (2 Silver go to the Silver slag heap)  (v=0.25)
 4 P0: Mine: take market slot 0 (Copper) and slot 1 (Iron)  (v=0.054)
 5 P1: Mine: take market slot 1 (Copper) + draw 1 blind card  (v=0.348)
 6 P0: Build a Iron furnace (2 Iron go to the Iron slag heap)  (v=0.036)
 7 P1: Build a Copper furnace (2 Copper go to the Copper slag heap)  (v=0.464)
 8 P0: Build a Copper furnace (2 Copper go to the Copper slag heap)  (v=-0.117)
 9 P1: Borrow Silver from the opponent  (v=0.21)
10 P0: Mine: take market slot 0 (Iron) + draw 1 blind card  (v=-0.039)
11 P1: Cast 4 Silver at price 5 for 20 points  (v=0.257)
12 P0: Cast 3 Iron at price 5 for 15 points  (v=-0.273)
13 P1: Cast 2 Tin at price 5 for 10 points  (v=0.31)
14 P0: Cast 4 Tin at price 4 for 16 points  (v=-0.152)
15 P1: Cast 2 Copper at price 5 for 10 points  (v=0.271)
16 P0: Cast 3 Copper at price 4 for 12 points  (v=-0.172)
17 P1: Cast 2 Tin at price 3 for 6 points  (v=0.161)
18 P0: Cast 3 Iron at price 4 for 12 points  (v=-0.096)
19 P1: Cast 4 Silver at price 4 for 16 points  (v=0.155)
20 P0: Cast 3 Tin at price 2 for 6 points  (v=-0.076)
21 P1: Cast 2 Copper at price 3 for 6 points  (v=0.088)
22 P0: Cast 3 Copper at price 2 for 6 points  (v=-0.076)
23 P1: Cast 3 Tin at price 1 for 3 points  (v=0.156)
24 P0: Mine: draw 2 blind cards from the deck  (v=-0.105)
25 P0: Discard 1 Iron  (v=-0.0)
26 P1: Borrow Silver from the opponent  (v=0.163)
27 P0: Borrow Silver from the opponent  (v=-0.221)
28 P0: Discard 1 Copper  (v=-0.208)
29 P0: Discard 1 Copper  (v=-0.178)
30 P0: Discard 1 Tin  (v=-0.133)
31 P1: Cast 4 Silver at price 3 for 12 points  (v=0.324)
32 P0: Cast 4 Iron at price 3 for 12 points  (v=-0.216)
33 P1: Cast 3 Copper at price 1 for 3 points  (v=0.351)
34 P0: Cast 2 Silver at price 2 for 4 points  (v=-0.219)
35 P1: Repay a Silver debt (give 1 Silver to the opponent)  (v=0.195)
36 P1: Repay a Silver debt (give 1 Silver to the opponent)  (v=0.184)
37 P1: Mine: take market slot 1 (Tin) + draw 1 blind card  (v=0.239)
38 P0: Repay a Silver debt (give 1 Silver to the opponent)  (v=-0.011)
39 P0: Cast 3 Copper at price 1 for 3 points  (v=0.096)
40 P1: Cast 2 Tin at price 1 for 2 points  (v=-0.176)
41 P0: Cast 4 Tin at price 1 for 4 points  (v=0.355)
42 P1: Cast 4 Silver at price 1 for 4 points  (v=-0.303)
43 P0: Cast 4 Iron at price 2 for 8 points  (v=0.387)
44 P1: Cast 3 Copper at price 1 for 3 points  (v=-0.388)
45 P0: Mine: take market slot 0 (Copper) and slot 1 (Iron)  (v=0.367)
46 P1: Mine: take market slot 1 (Tin) and slot 2 (Tin)  (v=-0.39)
47 P1: Discard 1 Copper  (v=-0.208)
48 P0: Cast 4 Copper at price 1 for 4 points  (v=0.564)
49 P1: Cast 6 Tin at price 1 for 6 points  (v=-0.325)
50 P0: Cast 4 Iron at price 1 for 4 points  (v=0.593)
51 P1: Cast 4 Silver at price 1 for 4 points  (v=-0.57)
Final position:
history=[0, 1, 2, 2, 2, 1, 3, 3, 2, 1, 3, 3, 9, 9, 6, 0, 2, 10, 4, 0, 1, 2, 3, 2, 7, 8, 8, 42, 1, 2, 1, 34, 12, 25, 27, 18, 19, 25, 12, 34, 26, 18, 19, 26, 0, 3, 0, 47, 42, 42, 48, 48, 49, 34, 13, 19, 32, 46, 46, 2, 3, 0, 46, 19, 25, 27, 34, 13, 19, 4, 0, 2, 6, 1, 1, 48, 20, 29, 13, 34]
P0 view:
Game over. You are Player 0.
Scores: you 106, opponent 105.
Prices: Iron 1, Copper 1, Tin 1, Silver 1
Slag heaps: Iron 5, Copper 2, Tin 4, Silver 6
Market: slot 0 Iron, slot 1 Copper, slot 2 Copper. Deck: 12 cards.
Furnaces: yours Iron, Copper, Tin; opponent's Copper, Tin, Silver.
Open debts: you owe none; opponent owes none.
Your hand (5): Copper x1, Tin x3, Silver x1.
Opponent's hand: 3 hidden cards.
P1 view:
Game over. You are Player 1.
Scores: you 105, opponent 106.
Prices: Iron 1, Copper 1, Tin 1, Silver 1
Slag heaps: Iron 5, Copper 2, Tin 4, Silver 6
Market: slot 0 Iron, slot 1 Copper, slot 2 Copper. Deck: 12 cards.
Furnaces: yours Copper, Tin, Silver; opponent's Iron, Copper, Tin.
Open debts: you owe none; opponent owes none.
Your hand (3): Copper x2, Tin x1.
Opponent's hand: 5 hidden cards.

### game 9002 result [-1.0, 1.0]
 0 P0: Build a Copper furnace (2 Copper go to the Copper slag heap)  (v=-0.135)
 1 P1: Build a Iron furnace (2 Iron go to the Iron slag heap)  (v=0.23)
 2 P0: Mine: take market slot 2 (Tin) + draw 1 blind card  (v=-0.205)
 3 P1: Build a Silver furnace (2 Silver go to the Silver slag heap)  (v=0.215)
 4 P0: Mine: take market slot 0 (Iron) and slot 2 (Tin)  (v=-0.11)
 5 P1: Mine: take market slot 0 (Tin) and slot 2 (Tin)  (v=0.378)
 6 P0: Build a Tin furnace (2 Tin go to the Tin slag heap)  (v=-0.224)
 7 P1: Build a Tin furnace (2 Tin go to the Tin slag heap)  (v=0.455)
 8 P0: Build a Iron furnace (2 Iron go to the Iron slag heap)  (v=-0.267)
 9 P1: Cast 3 Iron at price 5 for 15 points  (v=0.491)
10 P0: Cast 2 Tin at price 5 for 10 points  (v=-0.429)
11 P1: Mine: take market slot 0 (Silver) + draw 1 blind card  (v=0.538)
12 P0: Cast 4 Copper at price 5 for 20 points  (v=-0.409)
13 P1: Cast 4 Tin at price 4 for 16 points  (v=0.362)
14 P0: Cast 2 Iron at price 4 for 8 points  (v=-0.374)
15 P1: Cast 3 Silver at price 5 for 15 points  (v=0.452)
16 P0: Cast 3 Tin at price 3 for 9 points  (v=-0.361)
17 P1: Mine: take market slot 0 (Silver) and slot 1 (Iron)  (v=0.376)
18 P1: Discard 1 Tin  (v=0.462)
19 P0: Mine: take market slot 0 (Silver) + draw 1 blind card  (v=-0.393)
20 P1: Cast 5 Iron at price 3 for 15 points  (v=0.494)
21 P0: Cast 5 Copper at price 4 for 20 points  (v=-0.245)
22 P1: Cast 4 Silver at price 4 for 16 points  (v=0.361)
23 P0: Cast 2 Tin at price 2 for 4 points  (v=-0.263)
24 P1: Cast 2 Iron at price 2 for 4 points  (v=0.358)
25 P0: Cast 4 Iron at price 1 for 4 points  (v=-0.307)
26 P1: Cast 4 Tin at price 1 for 4 points  (v=0.378)
27 P0: Mine: draw 2 blind cards from the deck  (v=-0.401)
28 P0: Discard 1 Iron  (v=-0.348)
29 P1: Borrow Silver from the opponent  (v=0.344)
30 P0: Mine: take market slot 0 (Copper) + draw 1 blind card  (v=-0.501)
31 P0: Discard 1 Tin  (v=-0.623)
32 P0: Discard 1 Tin  (v=-0.593)
33 P0: Discard 1 Iron  (v=-0.568)
34 P0: Discard 1 Tin  (v=-0.54)
35 P1: Cast 5 Silver at price 3 for 15 points  (v=0.485)
36 P0: Cast 6 Copper at price 3 for 18 points  (v=-0.59)
37 P1: Cast 4 Iron at price 1 for 4 points  (v=0.571)
38 P0: Cast 4 Tin at price 1 for 4 points  (v=-0.668)
39 P1: Cast 4 Tin at price 1 for 4 points  (v=0.662)
40 P0: Mine: draw 2 blind cards from the deck  (v=-0.682)
41 P0: Discard 1 Tin  (v=-0.63)
42 P1: Cast 3 Silver at price 2 for 6 points  (v=0.652)
43 P0: Cast 4 Iron at price 1 for 4 points  (v=-0.716)
44 P1: Repay a Silver debt (give 1 Silver to the opponent)  (v=0.629)
45 P1: Mine: take market slot 0 (Iron) and slot 1 (Iron)  (v=0.677)
46 P0: Cast 3 Silver at price 1 for 3 points  (v=-0.711)
47 P1: Cast 6 Iron at price 1 for 6 points  (v=0.65)
48 P0: Cast 5 Copper at price 2 for 10 points  (v=-0.711)
49 P1: Cast 4 Tin at price 1 for 4 points  (v=0.679)
50 P0: Cast 5 Tin at price 1 for 5 points  (v=-0.71)
51 P1: Cast 3 Silver at price 1 for 3 points  (v=0.694)
Final position:
history=[1, 1, 0, 1, 2, 3, 0, 3, 0, 0, 0, 2, 8, 7, 3, 1, 2, 10, 5, 2, 2, 5, 3, 2, 9, 9, 7, 12, 25, 1, 0, 3, 20, 27, 11, 33, 26, 4, 3, 0, 49, 1, 1, 1, 14, 21, 34, 25, 11, 13, 27, 0, 2, 3, 47, 42, 1, 2, 0, 49, 49, 47, 49, 35, 22, 13, 27, 27, 0, 3, 2, 49, 33, 13, 46, 4, 1, 0, 33, 15, 21, 27, 28, 33]
P0 view:
Game over. You are Player 0.
Scores: you 119, opponent 127.
Prices: Iron 1, Copper 1, Tin 1, Silver 1
Slag heaps: Iron 3, Copper 5, Tin 7, Silver 7
Market: slot 0 Copper, slot 1 Iron, slot 2 Tin. Deck: 8 cards.
Furnaces: yours Iron, Copper, Tin; opponent's Iron, Tin, Silver.
Open debts: you owe none; opponent owes none.
Your hand (4): Iron x3, Copper x1.
Opponent's hand: 3 hidden cards.
P1 view:
Game over. You are Player 1.
Scores: you 127, opponent 119.
Prices: Iron 1, Copper 1, Tin 1, Silver 1
Slag heaps: Iron 3, Copper 5, Tin 7, Silver 7
Market: slot 0 Copper, slot 1 Iron, slot 2 Tin. Deck: 8 cards.
Furnaces: yours Iron, Tin, Silver; opponent's Iron, Copper, Tin.
Open debts: you owe none; opponent owes none.
Your hand (3): Iron x2, Tin x1.
Opponent's hand: 4 hidden cards.

