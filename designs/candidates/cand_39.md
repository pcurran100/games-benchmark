# Meridian Ledger

## Pitch (2 sentences)
Two rival observatories buy sightings from a sliding horizon of sky cards that get cheaper as they sink toward setting. Behind a screen, each one secretly files every card either as an instrument that raises its hidden income or as a catalogue entry that scores, so each side has to work out the other's purse and plan from what it spends.

## Components
- 24 sky cards: 3 constellations (Swan, Hound, Crown), 8 cards each. Each card shows Points/Lens. Every constellation has the same eight cards: 0/3, 1/3, 1/2, 2/2, 2/1, 3/1, 4/1, 5/0.
- A Horizon strip with 5 slots, costed 1 (west) to 5 (east).
- Coins, and two player screens.

## Rules
**Setup.** Shuffle the 24 cards. Deal each player 3 cards face down. Each player secretly discards 1 of them (it leaves the game unseen) and secretly files each of the other 2 as *Catalogue* or *Workshop* behind their screen. Reveal 2 deck cards into the Horizon. P1 takes 3 coins and P2 takes 4. Coins stay hidden behind screens. 16 cards remain in the deck.

**Horizon.** The Horizon is a west-to-east line of at most 5 cards. A card's cost is its position counted from the west (1-5). When a card leaves, every card east of it shifts one place west.

**Nights.** There are exactly 8 nights. Each night:
1. *Rise:* reveal the top 2 deck cards and add each one at the east end. Whenever the Horizon holds 6 cards, the westmost card *sets* and is removed from the game.
2. *Income:* each player secretly gains 1 coin plus the total Lens of their Workshop cards.
3. *Actions:* four turns that alternate between the players. P1 leads on odd nights and P2 leads on even nights. On each turn a player takes one action they can pay for:
   - **Observe:** pay a Horizon card's cost, take the card, then secretly file it as Catalogue or Workshop.
   - **Scan** (only if the deck is not empty): pay 1 and secretly look at the top 3 deck cards (or all of them, if fewer remain). Then either leave them as they are or move one of them, chosen by its position, to the bottom of the deck.
   - **Calibrate:** pay 2 and secretly move one of your Workshop cards to your Catalogue. A card can never move from Catalogue back to Workshop.
   - **Rest:** gain 1 coin.

**Information.** Public: every card revealed into the Horizon, every payment, every action taken, each Observed card and who took it, and, for a Scan, which position (if any) was moved to the bottom. Hidden: setup hands and discards, all filings, which card was Calibrated, what a Scan showed, coin totals and the deck order. Acquired cards sit face down behind screens, and set cards leave the game. The visible board shows only the Horizon, the deck size and each player's card count.

**Scoring and end.** The game ends after night 8's fourth turn. Both players then reveal everything. Each player scores:
- the sum of the Points on their Catalogue cards;
- +3 for each constellation in which they have strictly more Catalogue cards than the opponent;
- 1 point per 3 leftover coins, rounded down.

The higher score wins. If the scores are tied, the player with more leftover coins wins. If that is also tied, the game is a draw.

## Hidden information and chance
- **Hidden from the opponent:**
  - the 3 cards each player was dealt at setup, which one was discarded, and how the other 2 were filed;
  - the Catalogue or Workshop filing of every card Observed later;
  - which card each Calibrate moved;
  - the coin stock;
  - what each Scan showed.
- **Hidden from both players:** the deck order, apart from what each player has Scanned.
- **What follows from that:** a player's income (1 + Workshop Lens) and their current score are both private. The only evidence the opponent gets is the player's spending, resting and timing.
- **What chance decides:** the setup deal and the order in which cards rise. Both players see the same Horizon and pay the same prices, so the deck order is a shared market, not a private windfall. The setup deal mostly decides what each player knows: their own 3 cards, plus the fact that those cards are missing from what can rise for anyone. Keep-2-of-3 with a hidden filing choice limits how much a lucky deal is worth.
- **Why chance does not decide the winner:** nothing is resolved by a random draw at the end. The final reveal only confirms filings that a careful opponent has been narrowing down for 8 nights. Every filing, every bit of income and every score swing comes from a player decision made over about 25 turns each, so skill compounds.

## Why it is strategically deep
- **Points now or income later.** A 2/2 card in the Catalogue is worth 2 points. In the Workshop on night 2 it is worth about 12 coins over the rest of the game. A greedy player who catalogues every high-point card starves its own economy; a player who over-invests ends up rich with nothing to score. The best switch-over point depends on the opponent's hidden plan.
- **Waiting versus sniping on the sliding market.** Each card gets cheaper as it drifts west and then sets. Whether you can wait depends on whether the opponent can afford the card at its current price, and that depends on their hidden coins. Buying a western card also makes every card east of it cheaper for the opponent's next turn.
- **Signalling through your purse.** Every payment caps what you could have had. Resting suggests you are poor or hoarding. A big purchase proves your income was large, which in turn suggests that your earlier cards went to the Workshop. Players manage this by:
  - mixing purchases so their spending pattern is ambiguous;
  - hoarding to threaten snipes;
  - Calibrating late, which converts hidden income into points the opponent cannot locate.
- **Hidden majorities.** The +3 constellation bonuses depend on filings the opponent cannot see, so you have to judge whether a rival's Hound cards are instruments or entries. You can contest a majority, concede it, or deny a card by buying it as a cheap Workshop instrument.
- **Several viable plans:**
  - an early-economy rush that Calibrates late;
  - a lean points-first plan that sweeps cheap west cards;
  - a constellation-majority plan;
  - a denial plan using Scan to push key cards to the bottom of the deck.

  In many positions two or three different moves are close in value.
- **No dominant strategy.** Always Workshop scores 0. Always Catalogue earns only about 12 coins over the whole game. Always buying the cheapest card hands the expensive premium cards to the opponent. Always resting falls behind on cards and majorities.

## What a player must remember
The current position shows only the Horizon, the deck size and the card counts. It does **not** show:
1. **The identity of every card the opponent Observed.** You see each one once, when it is taken, and it then disappears behind their screen. Without this list you cannot bound their income (the Lens values they could have filed), their maximum score or their majority counts. Forgetting it reduces inference to guessing, which is a large loss: majorities alone swing up to 9 points.
2. **The opponent's full payment history** (costs, Scans, Calibrates and Rests) together with which nights they had which cards. Their stock equals their starting coins, plus their income, minus their payments. Every purchase they could afford is a lower bound on their income. A player who forgets this cannot tell whether the opponent can afford a card at cost 4 now, which is the main timing decision every night.
3. **How many Calibrates the opponent has made, and when.** Each one moves a probably high-Lens card into their score late in the game, after they had already "spent like an investor."
4. **Which cards have set or been taken.** This tells you which cards are still unseen, and therefore which cards could be in the opponent's 3-card setup deal or still in the deck. It also tells you which constellation majorities are still contestable.
5. **Your own Scan knowledge**, including which card you pushed to the bottom of the deck and which cards will rise in the coming nights, and any bottom moves the opponent made.
6. **Your own past filings and income timeline.** In a real game this sits behind your screen, but it is still history.

A player who keeps the full record can tighten its estimate of the opponent's coins to a few coins and its estimate of their Catalogue to a few points. A player who remembers only the current board plays essentially blind on both. Expect a clear win-rate gap, since roughly 15-20 timing and majority decisions per game depend on these estimates.

## Closest existing game and how this differs
The closest game is **Splendor**: you buy cards from a market, and each card either builds your economy or scores. A secondary influence is the sliding, aging card row of *Through the Ages*. The structure here differs in these ways:
1. **Hidden dual use.** Each card's role (income or points) is chosen secretly by its owner, is irreversible except one way at a cost, and is never displayed. In Splendor, both a card's bonus and its points are public.
2. **Private purse and income.** Coins and income are hidden. Payments are public, so opponent modelling is about deducing a budget from spending.
3. **Decaying, setting market.** Prices fall as cards drift west and the cards eventually expire. Removing a card re-prices the rest for the opponent, which creates timing races that depend on the opponent's hidden ability to pay.
4. **Scan as manipulation.** Scan lets a player privately see the upcoming market and push a card to the bottom of the deck, with the action's position visible.

There is no betting, bidding, trick-taking or bluff-calling.

## Determinization sampler
The sampler draws the opponent's hidden information from the viewpoint of player X:
1. **Find the unseen pool.** Start from all 24 cards. Remove every card that has been revealed in the Horizon, X's own 3 setup cards, and every card X has Scanned (record its known deck position, updated by every bottom move, which are public by position).
2. **Deal the opponent's setup.** Draw 3 cards from the unseen pool as the opponent's setup hand, and choose 2 of them as kept, uniformly at random.
3. **Draw filings and Calibrate targets.** For each kept card and each card the opponent Observed, draw a filing bit. For each opponent Calibrate, in chronological order, draw a target card from among the cards that were in their Workshop at that moment.
4. **Replay the opponent's coin history.** Use the starting coins, the nightly income implied by the sampled filings and the public payments. Reject the sample if any payment exceeds the stock at that moment.
5. **Fill the deck.** Place the remaining unseen cards into the deck positions X does not know, uniformly at random.

Notes:
- There are at most about 14 filing bits, and the affordability check is a linear replay, so rejection sampling is cheap.
- For more efficiency, sample the filings chronologically and backtrack when a stock would go negative.
- Optionally, weight the samples by a behavioural model; for example, Rests are more likely when the stock is low.

## Size estimate
- **Decisions per game:**
  - setup: 6 (a discard plus 2 filings per player);
  - main turns: 32 (8 nights × 4 turns);
  - filings after Observe: about 12-16;
  - Scan resolutions: about 2-6.

  The total is about **52-60 decisions** per game, at most about 75.
- **Branching:**
  - main turn: up to 5 Observe options, plus Scan, plus up to about 6 Calibrate targets, plus Rest, typically 4-12;
  - filing: 2;
  - Scan resolution: 4;
  - setup discard: 3.
- **Distinct action ids (61 in total):**
  - 24 discard-card ids;
  - 2 filing ids;
  - 5 Observe-slot ids;
  - 1 Scan id;
  - 4 Scan-resolution ids (keep, bottom 1, bottom 2, bottom 3);
  - 24 Calibrate-card ids;
  - 1 Rest id.
- **State:** card locations (24 cards × a few zones), 2 coin counts and a night/turn counter. The game always ends after 8 nights.

## Mechanics tags
hidden-income economy, dual-use cards, hidden filing, decaying market, tempo, budget inference, deduction, constellation majorities, deck manipulation, memory-of-history
