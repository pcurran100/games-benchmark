## Core principles

- **Value is 5 minus that good's Sunk seals.** Every seal you see is *not* Sunk, so keep a ledger of each good's four seals (-4, -1, +1, +3) and strike them off as they appear.
- **Expected value ≈ 5 − f × (sum of that good's unseen seals),** where f = Sunk slots ÷ seals you haven't seen: about 0.3 in round 1, 0.8 in round 6. Holding the +3 makes a good worth about 6 early, while the -4 drops it to about 4.
- **Price is a toll, not a value.** Buy only when expected V > P, and sell only when expected V < P − 1. Final prices don't count.
- **Pass is the default move.** With prices near 6 and average V near 5.2, most actions have no edge. Passing reveals nothing.
- **Commit late, probe early.** Information sharpens every round, so keep positions small in rounds 1-3 and go large in rounds 5-6.
- **Every trade is public evidence.** Repeated buying of one good tells the opponent you hold its high seals.
- **Keep coins in reserve.** The best edges come in round 6, and a player with 0-5 coins can only sell.

## Openings

- Prices start at 6 and crates average about 5.2, so the opening is about your hand.
- **Sell your starting crate of a good you hold the -4 (or -1) in.** You get 5 for a crate worth about 4-4.8. This is the most common first move.
- **Buy a good you hold the +3 in** at 6, and at 7 if you also hold its +1.
- **Pick up cheap crates.** When the opponent sells a good down to 5 and your ledger is neutral or better, buy it. Their sale also hints that they hold its negative seal.
- Don't build past 2-3 crates of a good in round 1. Each buy costs 1 more, and later reveals may reverse your view.

## Key situations

1. **Rumour revealed (start of rounds 2-5).** It is shown once. Record it and recompute that good's expected V before your first action.
2. **A good whose four seals are all accounted for.** None can be Sunk, so V = 5 exactly. Sell at 7 or above, buy at 4 or below, and otherwise ignore it.
3. **One big seal unseen late.** In round 6, if a good's +3 is unseen and the opponent's play doesn't suggest they hold it, the +3 is almost surely Sunk and V ≈ 2, so dump that good. If its -4 is unseen, V ≈ 9, so buy up to 8.
4. **The opponent pumps a good you know is weak.** If they keep buying something you hold the -4 for, sell into their rising price and keep that -4 out of your declarations.
5. **Your own good runs above its value.** Sell even a good you hold the +3 for once P − 1 exceeds its realistic V. Prices of 8-9 often exceed even good values.
6. **Cash-starved.** Sell your most overpriced crate to fund the buy with the biggest edge.
7. **Declaration choice.** Declare the seal whose news costs you least, such as one for a good you have finished trading or one your trades already revealed. Hold back seals that would correct the opponent's mispricing or reveal the good you still plan to buy.

## Reading the opponent

- **Reconstruct their crates per good from the trade history.** Only the total is displayed. What they hold shows what they think is valuable.
- **Buying at rising prices shows high seals; quick early selling shows low seals.** A buy at 5 is weak evidence, but a third buy at 8 is strong evidence.
- **A seal in their hand can't be Sunk.** If their trades imply they hold a good's +3, that +3 is not dragging V down.
- **Their last seal.** They declare five of six, so by round 6 only one is hidden. Infer it from what they still trade heavily.
- **Assays show the slot, not the seal.** A sell-off right after an assay means they found a high seal Sunk.
- **What you reveal:** the same applies to you. Make small, value-justified trades rather than charging into one good early. Your declarations will eventually confirm your whole hand.

## Common mistakes

- **Forgetting one-time reveals.** Rumours, declarations and assay results are never shown again. Write them down.
- **Equating price with value.** A good at 9 is not worth 9, because only the seals decide V.
- **Chasing a good up the price ladder.** Stop when the next price passes expected V.
- **Declaring the wrong seal.** Revealing the -4 of the good the opponent is buying saves them from overpaying, so declare an irrelevant seal instead.
- **Arriving at round 6 broke.** Keep enough coins to act on the final information.
- **Using assays by reflex.** An assay costs 2 coins and a tempo. Use one only when a single unknown seal decides a large position.
- **Trading for the sake of it.** A buy-sell round trip nets 0 but leaks information.

## Endgame

- **Round 6 has no declaration and only 8 actions.** Only the four Sunk seals and the opponent's last seal are unseen, so each good's V is close to known. Compare P with V for every good.
- **Liquidate overpriced holdings and buy underpriced ones,** within your coins and the 5-crate cap. Final-round edges are often 2-4 points per crate.
- **Player 1 makes the last move** (action 8 of round 6), so they can exploit any price Player 0 leaves behind.
  - As Player 0, don't push a price far above V just before Player 1's turn, because they will sell into it.
  - As Player 1, pass until something beats your position, then strike on the last action.
- **Ties go to coins.** When it's close, prefer coins to a crate of equal value.
