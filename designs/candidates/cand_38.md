# Caravanserai Tolls

## Pitch (2 sentences)
Two merchants trade five goods in a caravanserai bazaar where every purchase raises a price, every sale or arriving caravan load lowers it, and the Tax Collector levies whichever good is dearest. Your warehouse is hidden, so you must reconstruct your rival's stock from their trades, their discards and the Collector's receipts, then pump the goods you hold more of and crash the ones they hold.

## Components
- 45 Goods cards: 9 each of Silk, Jade, Spice, Tea, Salt (Road order, in that sequence).
- 5 price markers on tracks 1-9; unlimited goods tokens; coins; a screen per player.

## Rules
**Setup.** Every price starts at 4. Shuffle the deck; set 5 cards aside face down, unseen for the whole game. Deal each player 4 cards secretly (each card = 1 unit of that good). Each player has 10 coins (coins are public). P2 starts odd rounds, P1 even rounds.

**Round (8 rounds).**
1. *Caravan.* Each player secretly draws 2 cards. Start player first, then the other: keep one card behind your screen, place the other face up as supply; that good's price drops 1 (min 1). Supply cards then leave play.
2. *Trading.* Six actions alternating, start player first (3 each). Choose one:
   - **Buy G**: needs coins >= price. Pay the price, take 1 G token, then price rises 1 (max 9).
   - **Sell G**: needs >= 1 unit of G. Return it, receive (price - 1) coins (the 1-coin toll is lost), then price drops 1 (min 1).
   - **Hold**: nothing.
3. *Levy.* The Collector levies the highest-priced good (ties: earliest in Road order). Each player pays 1 coin per unit of it held; a player who cannot pay in full pays all coins and surrenders 1 unit per unpaid coin. Each player's payment (coins and units) is announced, revealing their exact holding of that good.

**Actions are public**: all buys, sells, holds and supply cards are seen by both. Kept cards, the 5 set-aside cards and the deck are hidden.

**Information.** You see your own holdings; prices; both coin totals; the round. Opponent holdings are never displayed; only announced through levies and the history of trades.

**End.** After round 8's levy, each player scores coins + sum over goods of (units held x final price). Higher score wins. Tie: more coins wins; else draw. The game always ends after exactly 64 decisions (8 rounds x (2 keep choices + 6 trades)).

## Hidden information and chance
Hidden from the opponent: your 4 starting cards and the 8 cards you kept (one per round). Public: every trade and every supply card, plus one good's exact holding per player per round via the levy. Chance only decides which cards you are dealt and drawn. Since all goods start at 4 coins and both players get the same number of cards, a deal changes what you know and which goods you have reason to pump, not your starting wealth. Score is a deterministic function of play; there is no final random event, and opponent holdings are uncovered gradually by levies and deduction.

## Why it is strategically deep
- **Signed holdings decide every trade.** Relative to the opponent, a Buy of G gains 1 + (my G) - (their G); a Sell of G or a supply discard of G gains (their G) - (my G). So the right move depends on a hidden quantity that must be inferred. A player who could see it wins clearly more often.
- **Tax vs. pump timing.** Pumping your long good early makes it the levied good every round (1 coin per unit, per round). Strong play keeps your long good in second place and pumps it late. The opponent may deliberately buy *your* good to put it on top and tax you, which hurts them in market terms but works over several rounds.
- **Coin flow.** Buying needs coins, and coins come from selling, so you crash a rival's good partly to fund pumping your own. Several plans compete: early dumping for cash, slow accumulation of cheap goods, a late pump, or tax harassment.
- **Leakage.** Every buy shows that you are long; decoy buys of a good you are even in cost little and mislead. The supply card you discard reveals what you did *not* keep. Discarding the rival's good hurts them, but it also means you drew one, which changes what they can infer about you.
- Greedy mark-to-market play buys whatever it holds most of. It walks into the levy and shows its hand.

## What a player must remember
The current position shows only prices, coins, round and your own warehouse. It does NOT show the following, which decides most late-game choices:
1. **Every opponent Buy and Sell per good** (up to 24 actions). These are needed to track their holdings.
2. **Every levy announcement**: the exact count of one good they held at a specific round. Together with later trades, this pins that good down for the rest of the game.
3. **All 16 supply cards and your own draws** (card counting). With 9 of each good, the cards you have seen, minus your kept cards, limit how many of each good the opponent can hold. By round 8 only 5 set-aside cards remain uncertain, but only if you remember the whole sequence.
4. **Which goods the opponent discarded early** (a hint about what they kept instead), and which goods they bought decoy-style before selling.
A player who forgets the history plays as if the opponent's warehouse were uniformly unknown. That player gets the sign of (their G - my G) wrong on many trades and mistimes the levy. Estimated loss: about 70% of games against an equally skilled player who remembers.

## Closest existing game and how this differs
The closest game is **Stockpile** (hidden insider information plus stock prices that move). Stockpile's prices move through revealed forecast cards and player-placed bids in auctions. Here there are no auctions or bids. Prices move only through your own buys and sells and your choice of which card to put into supply. A Tax Collector levies the leading good every round, which punishes early pumping and gradually reveals holdings. The hidden information is the size of each warehouse, which can be deduced exactly by card counting, not a secret forecast. It is also not Acquire (no tile placement or majority bonuses) and not Pit (no open trading between players).

## Determinization sampler
Unseen pool = 45 cards minus your 12 dealt/kept cards and the 16 public supply cards (17 cards: the opponent's 12 hidden + 5 set aside). Sample by shuffling the pool: the first 4 go to their starting hand, the next 8 are their kept card in rounds 1-8, and the remaining 5 are set aside. Replay the public history and reject the sample if (a) a recorded Sell of G happened while the opponent's simulated holding of G was 0, or (b) a levy announcement differs from their simulated holding at that round. Sampling sequentially with constraint propagation (fixing counts implied by levies first) keeps rejection rates low, because the pool is only 17 cards.

## Size estimate
- Decisions: exactly 64 (16 keep choices with 1-2 options; 48 trades with up to 11 options, typically 6-10).
- Distinct action ids: 16 (Discard G x5, Buy G x5, Sell G x5, Hold). Chance nodes are dealing and draws.
- State: 5 prices, 2 coin totals, 2 x 5 holdings, deck order, round/step counter. It is small enough for MCTS/IS-MCTS.

## Mechanics tags
price-discovery, market-manipulation, hidden-holdings, card-counting, deduction, tax-timing, information-leakage, tempo
