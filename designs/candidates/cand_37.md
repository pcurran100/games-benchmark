# Fogline Exchange

## Pitch (2 sentences)
Two cartographers trade shares in five fog-shrouded coasts on a guild market where every purchase pushes the price up and every sale pushes it down, while each secretly holds survey reports that will fix what those coasts are really worth. Each round both must file one report publicly, so the game is a slow race to trade on what you know before your own filings, and your trades, give it away.

## Components
- 30 survey cards: five coasts (A, B, C, D, E), each with one card of every value 0, 1, 2, 3, 4, 5.
- Five price markers on a price track from 1 to 16.
- A guild ledger showing, for each coast, the total of its filed cards and how many have been filed.
- Coins, plus a holding counter (from -2 to +4) per player per coast.

## Rules
**Setup.** Shuffle the 30 survey cards. Deal 8 face-down to each player as their hand. The other 14 form the face-down fog bank. Every coast's price starts at 6. Each player starts with 30 coins and a holding of 0 in every coast. P1 leads in odd rounds and P2 leads in even rounds.

**Turn structure.** Play 8 rounds. Each round has three steps:
1. *Fog lifts:* the top fog-bank card is shown to both players, then removed from the game face-down.
2. *Trading:* 6 turns that alternate between the players, lead first, so each player gets 3.
3. *Filing:* the lead secretly picks one card from their hand. The other player then picks one without seeing it. Both cards are revealed, added to their coast's ledger and then archived face-down. In round 8 each player's last card is filed automatically.

**Trading actions (choose exactly one per turn).**
- *Buy X:* you need coins ≥ price(X), a holding of X below 4 and a price below 16. You pay the price, your holding goes up by 1 and the price goes up by 1.
- *Sell X:* you need a holding of X above -2 and a price of at least 2. You receive (price - 2), your holding goes down by 1 and the price goes down by 1. A negative holding is a short position.
- *Scout:* each player may scout at most twice per game, and it costs 1 coin. You privately look at the top fog-bank card, then remove it from the game face-down.
- *Pass.*

A buy followed by a sell, or a sell followed by a buy, always loses 1 coin, so trades cannot loop for free.

**Information.** These are public: every action, all prices, coins, holdings and scout counts, and each fog-lift card and filed card at the moment it is revealed. Afterwards the table shows only each coast's ledger total and its filed-card count. Individual filed cards and fog-lift cards are not displayed again. These are private: your own hand and the cards you scouted.

**Scoring and end.** The game ends after round 8's filing, which is a fixed 48 trading turns and 8 filings. A coast's value is its ledger total, which is the sum of all 16 dealt cards in that coast. Your score is your coins plus the sum over coasts of holding × value. Short positions therefore subtract. The higher score wins. If scores tie, P1 wins, because P2 led the final and best-informed trading round.

## Hidden information and chance
- **Hidden from the opponent:** your unfiled hand (8 cards at first, one fewer each round) and the identity of the fog cards you scouted.
- **Hidden from both:** the fog-bank cards that have not been revealed yet. Fog-bank cards never count toward any coast's value.
- **What chance decides:** the deal (which 16 of the 30 cards are live and who holds them) and the order of the fog bank.
- **Why chance mostly affects knowledge, not the outcome:** the coast values are fixed at the deal, and every live card is in some player's hand. No hidden card swings the result at the end. Uncertainty shrinks steadily: one fog card is revealed per round, two cards are filed per round and scouting removes more. By the final trading round each player is missing exactly one opponent card. Both players trade on the same market at the same prices, so a lucky hand is only an information edge. The opponent can partly copy it by reading your trades, and you can lose it by trading clumsily.

## Why it is strategically deep
- **Speed versus secrecy.** Prices are set only by the players' own trades. The first player to buy a strong coast pays the lowest price, but the buy signals strength. The opponent can follow at a slightly worse price, or fade you if they believe you are bluffing. Waiting hides your information but cedes the cheap prices.
- **Forced leaks you get to choose.** You must file one card every round, and you choose which. Filing your 5 in Coral confirms your Coral buying and invites the opponent to chase the price up. Filing a 0 in a coast you are shorting looks bearish but may be a decoy. A strong plan is to buy a coast, then file its high card, then sell into the opponent's chase. A weak plan is to file your best card before you have positioned yourself.
- **Two-sided positions.** Shorting lets negative knowledge (an empty or low-valued coast) be traded, not just positive knowledge. Holding caps (+4/-2) and coins limit how far one tip can be exploited, so you must spread across several coasts. That creates several roughly equal plans at most decision points: which coast, long or short, now or after the next filing.
- **Bluffing has a real cost.** Every round-trip trade loses at least 1 coin and moves the price by 1 each way, so faking interest is possible but priced. Reading whether a buy was genuine is a real inference problem.
- **Scouting trades tempo and coins for elimination information.** A scouted card is a card the opponent cannot hold, and it stays secret, so the scout also makes your later trades harder to read.
- **Greedy play is exploitable.** A player who buys every coast that looks underpriced reveals their whole hand by the end of round 2. An opponent who sells into those buys, or front-runs the coasts they reveal, wins.
- **No dominant strategy.** Always trading immediately leaks information. Never trading forfeits price edge. Always filing low first is easy to read, and the opponent prices it in. The right mix depends on the opponent's tendencies.

## What a player must remember
The current table shows prices, coins, holdings, scout counts and, for each coast, only a ledger total and a count. It does **not** show:
1. **Which individual cards were filed.** For example, "Coral: total 7 from 2 cards" could be 2+5 or 3+4. Knowing which values of each coast are used up is what lets you narrow the opponent's remaining hand. This is the single biggest memory dependency.
2. **The fog-lift cards** (8 of them, each shown once). Each one proves a card is dead, meaning it is not in the opponent's hand and does not count.
3. **Your own scouted cards** (up to 2, seen once). They are private eliminations that the opponent cannot account for.
4. **When the opponent traded relative to the filings.** A Coral buy in round 1, before any Coral information existed, means much more than the same buy after a public Coral 5. Holdings show the net position, not the order of the trades or any round-trip bluffs.
5. **Which coasts the opponent filed, and when.** Filing order versus trading order separates "positioned, then revealed" from "dumping a card they don't care about".

A player who remembers only the visible table can still estimate coast values from the ledger totals. However, they cannot run the card counting that, by rounds 5 to 8, usually narrows the opponent's remaining 1 to 4 cards to a handful of possibilities. They also misread the opponent's positions. We estimate that an otherwise equal player with perfect memory wins about 65-75% of games against a forgetful one. The final three trading rounds, where the most coins change hands, depend most on details from rounds 1 to 4.

## Closest existing game and how this differs
The closest games are **Stockpile** (insider information about stock movements, used in a stock market) and Jane Street's **Figgie** (trading to discover a hidden card distribution). The differences are concrete:
- Stockpile prices move by dealt or forecast price cards, and shares are acquired through bidding on piles. Here prices move only in response to the players' own buys and sells (+1 or -1 per trade with a 2-coin spread), so price discovery is entirely the result of what the players do. There are no auctions, no dice and no random price cards.
- Figgie trades the cards themselves in open outcry. Here the information cards cannot be traded: each must be publicly *filed* at a chosen time, one per round. This creates a schedule of forced, self-selected disclosures that players manipulate, which is not part of Figgie or Stockpile.
- Coast values are the exact sum of the cards the two players hold, so the whole outcome can be inferred from play. There is no settlement that depends on unseen cards.

## Determinization sampler
From player i's point of view, the "unknown pool" is the 30 cards minus i's own hand, all filed cards, all fog-lift cards and the cards i scouted. The opponent's hidden state is their unfiled hand (size known: 8 minus their filings) and the cards they scouted (count is public). The rest of the pool is the unrevealed fog bank. To sample, shuffle the unknown pool uniformly. Deal the opponent's hand size to their hand, the opponent's scout count to their scouted set, and the remainder as the fog bank in random order. Every such sample is consistent, because the observations impose only exclusion constraints, so no rejection is needed. An optional improvement is to weight samples by how likely the opponent's past trades and filings would be under that hand, for example with a softmax over a simple value-based trading policy, using importance resampling.

## Size estimate
- **Decisions:** 48 trading turns plus 15 filing choices (round-8 filings are forced), so about 63 decisions per game, a fixed length.
- **Branching:** trading turns offer up to 12 options (5 buys, 5 sells, scout and pass), typically 8 to 12. Filing offers the cards left in hand: 8 in round 1, falling to 2 in round 7.
- **Distinct action ids:** 42 (Buy A-E = 5, Sell A-E = 5, Scout = 1, Pass = 1, File card = 30).
- **State:** 5 prices, 10 holdings, 2 coin counts, 2 scout counts, card locations for 30 cards and a round/turn counter. It is small and fast for Monte-Carlo search.

## Mechanics tags
price-discovery, market-impact, insider-trading, hidden-hand, forced-disclosure, card-counting, deduction, bluffing, short-selling, tempo
