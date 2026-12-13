# Heirloom Strings

## Pitch (2 sentences)
Two rival heirs fly kites over three lanes. A kite is a stack of cards with only its newest card hidden. Low, compact kites hunt tall ones, a cut kite becomes the winner's trophy, and any kite still flying when the day ends goes back to its owner's hand as an "inheritance" that both players can see.

## Components
- 24 string cards: values 1-6, four copies of each.
- 3 lanes: Low (prize 4), Mid (prize 6), High (prize 8).
- A face-down draw pile (the "attic") and one trophy pile per player.

## Rules
**Setup.** Shuffle the 24 cards and deal 6 face-down to each player. The other 12 form the attic. Player 1 starts round 1 and Player 2 starts round 2. The game has exactly two rounds.

**Kites.** Each player may have at most one kite per lane. A kite is a stack of that player's cards. Altitude is the number of cards in the stack (maximum 4). Strength is the sum of the card values. The top card is face-down and only its owner knows it. Every card beneath the top is face-up.

**Turn.** Players alternate turns, and each turn the active player takes exactly one action:
- **Fly(L, v):** Place a card of value v from your hand face-down on top of your kite in lane L. If you have no kite there, this starts one. Your previous top card in that lane, if any, turns face-up. You may not fly on a kite that already has altitude 4.
- **Cut(L):** Legal only if both players have a kite in L and your kite's altitude is less than or equal to your opponent's. Both top cards are revealed. The kite with higher strength wins, and the defender wins ties. All cards of the losing kite go face-up into the winner's trophy pile. The winning kite stays where it is, fully face-up, until its owner next flies on it.
- **Pass.** You may always pass.

**Round end.** A round ends right after two consecutive passes. Each lane is then scored. The player whose kite there has the higher altitude scores the lane prize. If altitudes are equal, higher strength wins. If strength is also equal, or neither player has a kite there, nobody scores. Next, every kite card is revealed and each player takes their own surviving kite cards back into hand. These inherited cards are now known to both players. Cards left in hand at the end of a round stay there, still hidden. Trophy cards stay out of play for the rest of the game.

**Round 2.** Starting with Player 1, each player who holds fewer than 6 cards draws privately from the attic until they hold 6. Then play round 2 under the same rules, with Player 2 moving first. The game ends after round 2's lane scoring.

**Information.** Each player sees:
- their own hand and their own face-down tops;
- every face-up card and both trophy piles;
- the opponent's hand size and the attic size;
- the full action history, except that the value in an opponent's Fly is hidden (only the lane is shown).

**Scoring.** Your score is the total face value of your trophy pile plus your lane prizes from both rounds. The higher score wins. If scores are tied, the player with more trophy cards wins. If that is also tied, the game is a draw.

**Bound.** Within a round, every action other than Pass either removes a card from a hand (Fly) or moves at least one card permanently from a kite to a trophy pile (Cut). At most 24 cards are in play, so a round has at most 48 non-pass actions. A pass can only fall between them, so a round is at most 97 turns and the whole game is under 200. Typical games take 30-45 decisions.

## Hidden information and chance
- **What is hidden.** Each player hides their hand and the top card of each of their kites. The attic is hidden from both players.
- **What chance decides.** Chance only decides the initial deal and the round-2 draws, which means it decides who knows what.
- **How hidden cards come out.** They surface gradually:
  - flying on a kite turns the previous top face-up;
  - every cut reveals two tops;
  - the end of round 1 reveals every surviving kite;
  - inherited cards stay known in round 2.
- **Why the end is not a reveal-driven swing.** No single reveal settles the game. Lane prizes are decided by altitude, which is public, and strength only breaks altitude ties. A fight's result is mostly predictable from card counting: there are 24 cards, at most one hidden card per kite, and the unseen pool keeps shrinking. A strong player wins by choosing which fights to take, what to bury, and when to grow tall.
- **Effect of the deal.** A good deal (several 6s) helps. But a 6 is equally strong as a hunter, as a protector, or as a trophy for the opponent, so how you use it matters more than drawing it.

## Why it is strategically deep
- **Height versus exposure.** Lane prizes reward the tallest kite. A tall kite, though, can be attacked by any kite at its altitude or lower, and each card it holds is a trophy point it can lose. A short kite holding a single 6 is a deadly hunter, yet it can never win the lane against a taller kite.
- **Burying leaks information.** Adding a card to a kite reveals the card under it. You must choose between growing a kite and keeping your strong hidden top secret. Sometimes the right move is to fly in a different lane only to avoid exposing a top.
- **Winning exposes you.** After a cut the winning kite is fully face-up, so any lower kite whose strength is known to beat it can attack it with certainty. A greedy player who takes every positive-expectation cut is left with readable kites and gets picked apart.
- **Inheritance across rounds.** Kites that survive round 1 come back as cards both players know. Keeping strong cards alive keeps your strength but reveals your round-2 hand. Losing a kite costs points and also takes cards out of your next round.
- **Tempo and passing.** A round only ends on two consecutive passes, so every action gets a reply. Holding a hunter card in hand is a threat, but cards still in hand never win a lane. Judging when to stop committing cards decides each round.
- **Inference.** Which lane an opponent flies in, which tops they protect, and when they pass all carry information about their hidden values. Because the unknown pool is small, Bayesian reading of these choices pays off.
- **No dominant strategy.** Each pure plan has a counter. Always going tall feeds hunters. Always hunting gives up lanes worth 18 points per round. Always holding cards wins nothing.

## Closest existing game and how this differs
- **Battle Line / Schotten Totten** (cards committed to contested lanes). In those games the formations are fixed, cards are fully visible once placed, and a flag resolves once by comparing hands. Here a kite has exactly one hidden card that moves up as the kite grows. Combat is initiated, and only kites of equal or lower altitude may attack. The loser's cards are captured as points. Surviving kites carry over as known cards for the next round.
- **Stratego** (attacking reveals hidden strength). Heirloom Strings has no board movement and no fixed piece ranks. Strength is a growing sum that is partly visible.
- **Bluff-calling and betting games.** There are no claims or bets, so it is not in that family.

## Determinization sampler
For the observer:
1. Compute the unseen pool: the 24 cards minus every card the observer has seen (own hand, own tops, all face-up and trophy cards).
2. The opponent's private holdings H are their hand plus their face-down tops, with a known size n. H must contain the multiset K of the opponent's inherited cards that have not yet reappeared face-up. Whenever a card of value v leaves H face-up and v is in K, remove one v from K. This is exact because cards of equal value are identical.
3. Sample H as K plus (n − |K|) cards drawn uniformly from the unseen pool. Put the rest of the pool into the attic in random order.
4. Assign which cards of H are the opponent's tops, one per opponent kite, by choosing uniformly among H. The rest are the opponent's hand.

Every sample is consistent, so no rejection is needed. To weight samples by behaviour, add importance weights or rejection based on the opponent's past choices.

## Size estimate
- **Decisions:** about 15-22 per round, 30-45 per game. The hard bound is under 200.
- **Branching:** up to 22, typically 6-12. Fly gives up to 3 lanes × 6 distinct values, Cut up to 3, plus Pass.
- **Distinct action ids:** 22. That is Fly(lane, value) 18, Cut(lane) 3, Pass 1.
- **State:** three lanes × two stacks of at most 4 cards, plus hands, trophy piles and the attic. This is small enough for MCTS.

## Mechanics tags
stacked-progressive-reveal, hidden-strength-combat, altitude-gated-attack, area-majority, capture-as-score, cross-round-inheritance, card-counting, tempo-passing
