# Ferryman's Assay

## Pitch (2 sentences)
Two merchants trade five cargoes at a river ferry market whose prices rise when anyone buys and fall when anyone sells, while each privately holds assay seals that set what the cargo is really worth on the far bank, and some of those seals are counterfeit. Every purchase moves the price and leaks what you know, so you profit by reading the opponent's trading history, by trading against them, and by sometimes pushing a price up so they buy cargo you know is worthless.

## Components
- 5 goods: Salt, Wool, Tin, Amber, Spice. Each has a price track running 1 to 12 with a marker.
- 20 assay seals, 4 per good, with values **-4 (Counterfeit), -1, +1, +3**.
- Crates (unlimited) and coins.
- 4 face-down "Rumour" slots (R1-R4) and 4 face-down "Sunk" slots (S1-S4).

## Rules
**Setup.** Shuffle the seals. Deal 6 to each player as a private hand, 4 face-down to R1-R4 and 4 face-down to S1-S4. Set every price to 6. Each player gets 25 coins and 1 crate of each good. P1 leads round 1.

**True value.** At the end, each good's value is V = 6 + the sum of its seals in the two hands and the Rumour slots. **Sunk seals do not count.**

**Turn structure.** There are 6 rounds, and the leader alternates (P1 leads the odd rounds, P2 the even rounds). Each round runs as follows:
1. In rounds 2-5, reveal Rumour slot R(r-1) to both players, then place it in the face-down Settled pile.
2. **Trading:** 8 actions in the order L, O, O, L, L, O, O, L (L = leader, O = other player).
3. In rounds 1-5, the **Declaration** step: each player reveals one seal from hand to both players, then it goes to the Settled pile. The leader chooses first, and the other player chooses without seeing that choice.

**Trading actions** (choose one):
- **Buy g:** pay the price P, gain 1 crate, and P rises by 1. This is illegal if P = 12, if you lack the coins, or if you already hold 5 crates of g.
- **Sell g:** give up 1 crate of g, receive P-1 coins, and P falls by 1. This is illegal if P = 1 or if you hold no crate of g.
- **Assay Sk:** pay 2 coins and look privately at Sunk slot k. Each player may do this at most twice per game and at most once per round. The opponent sees which slot you looked at, but not the seal.
- **Pass.**

A buy followed by a sell of the same good returns the price to where it started and nets 0, so a round trip only profits when the other player traded in between.

**Information.** All trading actions and their prices are public. You always see your own hand, coins and crates, the current prices, and each Rumour or declared seal at the moment it is revealed. The board shows only the size of the Settled pile, not the seals in it. The opponent's crates sit in a covered hold, so only their total crate count is shown.

**Scoring and end.** The game ends after round 6 (58 decisions in total). Reveal all seals. Score = coins + the sum over goods of (crates x V). The higher score wins. If scores are tied, the player with more coins wins. If that is also tied, the game is a draw.

## Hidden information and chance
- **Hidden from the opponent:** your hand (6 seals, shrinking to 1 through the declarations), the seals you looked at with Assay, and in effect your holdings unless the opponent tracks your trades.
- **Hidden from both players:** the Rumour slots until they are revealed, and the Sunk slots except where a player assayed them.
- **What chance decides:** only the deal. It sets which seals are in play, which sets the five values, and who knows what. Every seal in play becomes public gradually: one Rumour per round in rounds 2-5, and two declarations per round in rounds 1-5. At the end each player has only 1 seal still private, so the final reveal shifts values by a few points at most. The outcome comes from trading well against the values, not from the deal itself, because both players trade against the same values. Uncertainty about the Sunk seals concerns what is *not* in play, so it affects knowledge only.

## Why it is strategically deep
- **Price discovery under asymmetric information.** Prices start at 6 and move only when someone trades. A player who knows Amber's Counterfeit is in play wants to sell Amber, but each sale lowers the price and announces that knowledge. An informed buyer faces the same problem: every purchase pushes the price toward the true value and signals it.
- **Exploiting versus hiding.** Trading hard on your information captures value now but teaches the opponent your hand. Spreading or delaying trades conceals the information but leaves room for the opponent to discover the price first.
- **Pump and dump.** Buying a good you know is worthless can bait the opponent, who infers that you hold positive seals and buys after you at a higher price, and then you sell into it. An opponent who remembers that you also bought early in round 1 before you declared can see through the bait.
- **Declaration timing.** Each round you must reveal one seal. Revealing a seal you have already traded on costs little. Revealing one you have not yet used makes the value public before you profit, so you trade on a seal before you are forced to reveal it. The ordering of the trading actions and the round-based leadership make that timing a constant tension.
- **Information as a purchase.** Assay costs coins and tempo but resolves the counting: if the +3 Tin seal is Sunk, Tin's value falls for both players, but only you know it. The opponent sees that you assayed and must watch what you trade next.
- **No dominant plan.** Several plans are viable: accumulate goods you know to be good, provide liquidity against an opponent you think is bluffing, trade aggressively in the first rounds before declarations reveal information, or wait for the Rumours. The right choice depends on the opponent's tendencies and earlier actions. Greedy play that buys anything below its expected value is exploited by pump-and-dump play and by opponents who remember its trades.

## What a player must remember
The current position shows only prices, your own hand, coins and crates, the opponent's total crate count, and the size of the Settled pile. It does NOT show:
1. **Every revealed seal**, both the Rumours and both players' declarations. Up to 14 seals end up in the face-down Settled pile, and the current value estimate for each good is 6 plus the sum of the known seals. Forgetting a single Counterfeit (-4) misprices a good by 4 per crate, which typically costs 8-20 points, usually the whole game.
2. **Card counting for the unknown seals.** Which seals of each good are still unseen determines what the opponent's last seals and the Sunk slots can be. This requires items 1 and 3.
3. **The opponent's holdings per good**, which can only be reconstructed from their whole trade history. This matters for knowing what they can still sell (no short sales), for working out their final exposure, and for spotting their bluffs.
4. **When and at what price the opponent traded each good**, especially trades made before a Rumour or declaration made the value public. Early trades on a good are the strongest evidence about their private seals. A player who forgets this can only infer from recent trades and loses most of the inference edge.
5. **The opponent's assays**: which Sunk slot they looked at, and how their trading changed afterwards.
6. **Your own assay results**, which are seen once and never shown again.

A player who keeps only the current board plays roughly like a player with no information beyond their own hand. Such a player should lose clearly to a player who remembers everything, through mispricing of the Settled seals and by being baited by pump-and-dump play.

## Closest existing game and how this differs
The closest existing game is a **stock-market game such as Stockpile or Acquire's share trading**, where players hold private tips about stock values and trade on a market with moving prices. Ferryman's Assay differs in four ways:
- Prices move by exactly ±1 for every trade, with a built-in spread, so the price path is a pure record of both players' informed trading rather than of auctions or event cards.
- There is no bidding and no auction lot. Every decision is an individual buy or sell against a shared, continuously moving price.
- True values are the sum of seals dealt among the hands, the Rumours and the Sunk slots, and the Sunk seals are excluded. This creates a card-counting and counterfeit-detection layer that Assay can explore.
- Hidden information is released on a schedule by forced declarations whose timing the player chooses.

There is no betting pot and no challenge or calling mechanic.

## Determinization sampler
Every seal's identity (good, value) is known as part of a fixed set of 20. Given player i's observations:
- **Known seals:** player i's own hand, all revealed Rumours, all declarations, and player i's own assay results.
- **Unknown pool:** the remaining seals.
- **Slots to fill:** the opponent's undeclared hand (6 minus the number of their declarations), the unrevealed Rumour slots, and the Sunk slots player i has not assayed.

The pool size always equals the number of slots, so a random permutation is always consistent. The opponent's assay results follow automatically from the Sunk seals that were sampled. Optional improvement: weight each sample by the likelihood of the opponent's observed trades under a simple policy model (for example, the opponent buys more readily when their hand implies V above the price), or reject samples in which the opponent made many clearly value-losing trades. The opponent's holdings and coins are not hidden in principle, because they follow deterministically from the public history.

## Size estimate
- **Decisions:** 6 rounds x 8 trading actions = 48, plus 5 rounds x 2 declarations = 10, for **58 decisions** per game. This is fixed, so the game always ends.
- **Branching:** trading offers about 7-16 legal actions (5 buys, up to 5 sells, up to 4 assays, and pass). A declaration offers 2-6 options.
- **Distinct action ids:** 5 buy + 5 sell + 4 assay + 1 pass + 20 declare-seal = **35**.
- **State:** 5 prices, 2 coin counts, 10 crate counts, the location of 20 seals, assay flags, and the round and step.

## Mechanics tags
price-discovery, market-impact, asymmetric-information, card-counting, deduction, bluffing-by-trading, forced-disclosure, information-purchase, memory
