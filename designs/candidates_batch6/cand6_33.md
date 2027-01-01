# Letterwind Exchange

## Pitch (2 sentences)
Two merchant banks trade four colonial markets on an Exchange whose prices are pushed by both banks' orders and pulled, one tick per round, toward a hidden true value. Each bank secretly holds letters from abroad that will move those true values. It must choose which letters to post and when, how to position across the markets, and how to read the Exchange's ticks to deduce the packets of news that nobody has seen.

## Components
- Four markets: Pepper, Indigo, Silk, Tea. Each has a price track from 4 to 16 with one price marker.
- 32 letters, 8 per market, with values −3, −2, −1, −1, +1, +1, +2, +3. The market is printed on each letter's back, so everyone can see it.
- Two Mail Slot boards, one per player, with ten round spaces each.
- Position and cash tracks for both players.

## Rules
**Setup.** Each price marker starts at 10. Shuffle each market's 8 letters separately and place one face-down beside that market as its **Packet**. Nobody looks at a Packet until the game ends. Shuffle the remaining 28 letters together and deal 4 to each player. Players see their own letter values. Everyone sees the market on the back of every letter. Both players start with cash 0 and position 0 in every market. Player A is chosen at random; the other player is B.

**Round** (ten rounds; A acts first in odd rounds, B in even rounds):
1. **Draw.** Each player draws one letter.
2. **Turns.** Each player in turn order takes two Trade steps, then one Post step.
   - **Trade:** choose one of three actions.
     - *Buy* one lot: pay the current price, then that price rises by 1.
     - *Sell* one lot: that price falls by 1, then receive the new price.
     - *Pass.*
     - Limits: each market position must stay between −3 and +3, and the sum of absolute positions must stay at most 6. Prices never leave 4–16; a trade at a bound is still allowed and simply does not move the price.
   - **Post:** put one letter from your hand face-down on your Mail Slot space for this round.
3. **Mail.** Every letter posted two rounds ago (in round r−2) opens. Its value is revealed, and its market's price moves by that value, clamped to 4–16.
4. **Tick.** For each market, the **True Value** is T = 10 + Packet + every posted letter for that market, whether opened or not. The price moves one step toward T (clamped). The Exchange announces the direction as Up, Down or Level, even when a clamp stops the move.

**End.** After round 10, all posted letters open without moving prices, and the Packets are revealed. Letters still in hand never count and stay hidden. Each player's score is cash + Σ(position × T). The higher score wins. Ties go to B.

**Observations.** The following are public:
- all prices, positions, cash and trades;
- the market of every hand letter, draw and post, including which round each post was made;
- every opened letter, with its poster;
- every tick direction.

Privately, each player knows only their own letter values.

## Hidden information and chance
Chance acts only at the start (Packets and the deal) and at the 20 draw nodes, each with at most 28 outcomes. Each player hides:
- the values of their hand letters (markets public);
- the values of their unopened posts (two rounds' worth at most);
- the four letters they never post.

The four Packets are hidden from both players until the final reveal. They never open, so each market keeps a permanent unknown offset that only ticks and card-counting can uncover.

Chance mainly decides what each bank knows. Because shorting is as easy as going long, a −3 letter is as useful as a +3. Every market's letters sum to zero, so a bad draw in one market is offset by the information it gives about the rest of that market.

## Market dynamics
**What moves prices.**
- *Both players' trades:* each lot shifts the price by 1, with no spread, so a round trip earns nothing.
- *Openings:* when a letter opens, the price jumps by its value.
- *The tick:* a public rule that pulls each price one step per round toward the hidden T.

The gap T − price therefore comes from three sources:
- unopened posts (two-round insider windows);
- the Packet (permanent);
- accumulated trading pressure.

**Hidden valuations and speculation.** The letters in your hand are private forecasts of future T. Your unopened posts are private knowledge of current T. A posted letter changes the final score by v × (my position − opponent position) in its market. Positions are public, so posting is directly a weapon against the opponent's book.

Late posts in rounds 9 and 10 never open before settlement. They are pure settlement shocks that the price never reflects. The opponent sees only the market on the envelope.

**Pricing of information.** No action buys information. Information arrives as a by-product of trading:
- Pushing a price up with two buys and then watching the tick go Down proves T is below the pushed price.
- That probe also leaves you holding a real position with real profit or loss.

**Inventories and settlement.** There are two decisions here:
- *Hold or close.* Closing early locks in today's price. Holding bets on T and exposes you to the opponent's future posts.
- *Gross capital.* The total limit of 6 lots forces a choice: concentrate or spread, hedge (long one market, short another, so that posts hurt less), or use the full limit.

**Structural limits, handled honestly.** The banks never trade with each other, and there are no gains from trade between them. Each bank trades with the Exchange, a simulated third side that follows public rules only. The game is zero-sum by comparing scores.

The interaction between the banks is real, though:
- My buys worsen your entry price and improve your exit.
- My posts move the value of your positions.
- Your public exposure tells me which of my letters hurt you most.
- When both banks are long the same market, a big + letter helps both, and in relative terms helps whoever holds more.

Profit therefore requires private letters or a different position, as the brief demands. Prices cannot settle into one equilibrium, for three reasons:
- T moves every round by two new posts.
- The Packets stay unknown.
- Each player's trades move the opponent's prices.

The tick rule is not filler. Every tick line is a hard inequality that stays relevant for the rest of the game (see the sampler).

**Hard constraints a search sampler sees:**
1. **Tick directions.** Each tick gives sign(10 + Packet + posted letters − price) in one market. When those letters later open, an old tick becomes a constraint on the Packet alone. Old lines are re-read as letters open.
2. **Zero-sum decks.** Each market's 8 values are fixed. Opened letters and your own letters shrink the pool of values the Packet and the opponent's letters can take.
3. **Public markets on envelopes.** You know exactly how many letters the opponent holds and has posted in each market. A market where the opponent holds no letters is safe from sabotage until they draw one.

## Why it is strategically deep
Every turn ties three linked decisions together:
- where to hold exposure;
- which letter to release, and when;
- how far to push a price to learn from the next tick.

Several features make these decisions hard:
- *The two-round window.* A posted letter's value is private for two rounds and then becomes public with a price jump. Trading before and after the opening, and against the opponent's openings, is a timing game.
- *Hand as a public threat.* The opponent's hand markets are public, so every position has visible "letter risk". A large Silk position facing an opponent with three Silk letters is fragile.
- *Withholding.* Each player posts 10 of their 14 letters. Choosing which 4 never count matters as much as choosing which to send.
- *Shrinking information.* Packet inference accumulates over ten rounds of ticks. A player who tracks it can concentrate late with confidence; one who does not faces ±3 of unknown value in every market.
- *Tempo.* The total limit of 6 lots and the impact of each lot make tempo valuable. Building a position over two rounds costs less than building it in one turn, but it reveals intent and gives the opponent time to post against it.

## Competing plans and room for creativity
Four plans stay viable deep into the game:

1. **Courier.** Concentrate in the markets where your own big letters are. Buy, post the +3, and ride the opening jump. Close before the opponent can retaliate.
2. **Tape-reader.** Trade mainly on ticks and Packet inference, in markets where the opponent holds few or no letters. Probe with pushes and keep a hedged, spread book.
3. **Counterparty.** Stay light and take positions opposite the opponent's public exposure. Spend letters to widen v × (difference in positions). This plan profits from the opponent's concentration.
4. **Late book.** Stay nearly flat through round 7, collecting tick constraints. Then commit fully in rounds 8–10, using posts that open only at settlement and so are never priced.

**Typical open positions.**
- In round 4 you hold Pepper +3 and Tea −2. The opponent is long Tea 2 and holds no Pepper letters. Two Post moves are about equally good:
  - Post Pepper +3 now and buy Pepper: courier profit, safe from sabotage.
  - Post Tea −2 against the opponent's Tea long: a direct swing of 4+.
- A Trade choice can be equally open. The options are a second Pepper lot, a probing Silk buy to test a suspected high Packet, or Pass to save capital for a late book.
- A clearly bad move is usually easy to spot. Examples: buying into a market the opponent can post against while that letter stays in your hand; posting a letter that helps the opponent's larger position.

**Where strong players deviate from the obvious.**
- They withhold a strong letter for a round-9 or round-10 post that the price never reflects.
- They deliberately take the same side as the opponent at a smaller size, then post against both positions. They lose a little in absolute terms but win the relative swing.
- They push a price past T on purpose. The resulting Down tick both proves the Packet and lures the opponent into a losing chase.

## What a strategy book would say
1. **Trade before your letter opens.**
   - *Wrong* when the opponent is longer in that market: your +3 pays them more than you. Post elsewhere, or withhold.
2. **Spread exposure across markets.**
   - *Wrong* late, once ticks have pinned a Packet. Then put 3 lots on the near-certain gap.
   - *Wrong* in markets where the opponent holds no letters.
3. **Follow your signals.**
   - *Wrong* when the opponent's open position makes your letter worth more as a weapon against them than as a forecast for you.
4. **Close a winning position after the opening jump.**
   - *Wrong* if the tick history says the Packet still favours you. In that case hold to settlement.
5. **Post big letters, withhold small ones.**
   - *Wrong* when a big letter would help both books. A small letter in a market where the difference in positions is large swings more.
6. **Do not fight the tick.**
   - *Wrong* when a tick reflects the opponent's unopened letter, which opens next round with a jump that overwhelms one tick.
7. **Probe with pushes when a market's T is unclear.**
   - *Wrong* when the opponent moves next and can fade (trade against) your pushed price at a better fill.
8. **Keep your gross limit free for opportunities.**
   - *Wrong* when the opponent holds letters in every market you might enter late. Then commit early, while their letters are still unaimed.

## Learnable structure
**What a first-time player gets wrong:**
- ignores the difference in positions when posting, and so helps the opponent;
- forgets that the opponent's hand markets are public threats;
- treats the price as the value and ignores the Packet;
- posts strong letters in round 10 without positioning first.

**What 3–10 games teach** (these are rules of the game, not facts about one deal, so they transfer):
- tick bookkeeping;
- the two-round window;
- the "late shock" trick;
- crowding: if you are both long, the larger holder loses the relative race.

**Opponent exploitation.** Records show who posted every opened letter and when. Fixed habits are visible and exploitable. For example, a script that always posts its largest letter into its own long market can be piggybacked: buy alongside its posts. Its never-withheld letters also narrow the remaining pool.

**Record size.** A full record is about 3–4k tokens.

## Reference player and the value of information
**Reference player:** plain IS-MCTS with the exact per-market sampler below. A behaviour-aware sampler would add strength, by reading signal from where the opponent posts, but it is not required.

**How information value shows up for search:**
- Nothing is bought, so there is no information purchase to credit.
- Information comes from ticks after trades that have their own value, and from openings.
- That value shows up as better mechanical outcomes in later rounds: tighter samples lead to concentrated, correct positions. Search sees the cash.

**What search will undervalue:** concealment, such as timing posts so that envelope markets reveal little.

## Tracks served
- **Creativity: 4/5.** Four plans, and posting choices where several letters are about equally good. The book's principles have sharp, situational exceptions.
- **Learning: 4/5.** A clear skill curve: tick bookkeeping, the two-round window and late shocks. Habits are visible in records because each opened letter shows its poster.
- **Memory: 2/5.** About 4k tokens. Old ticks are re-read as letters open, but the game has no natural long form beyond chaining rounds; one could add a 30-round, three-Packet variant.

## Seat balance
- A acts first in round 1 and last in round 10, giving A the final trade.
- B acts first after each odd round's tick and wins ties.
- If self-play shows A above 55%, give B one starting cash. This is a tunable komi; prices are about 10, so one cash is a fine-grained adjustment.

## Why simple play loses
**Greedy one-move player**, even with a correct posterior:
- buys whenever expected T exceeds the price;
- ignores that its own impact worsens later fills;
- ignores its public letter risk;
- ignores the coming openings;
- posts for immediate v × (difference in positions), wasting late shocks and walking into crowded positions.

**Random and first-legal play** burn the gross limit and post helpful letters to the opponent.

Search exploits the windows and Packet inference over several rounds.

## Closest existing games and how this differs
- **Stock-market games** (Wall Street style, Stockpile) use insider cards that move public prices once. Here:
  - prices are a shared impact market pulled by a hidden true value through a sign-revealing tick;
  - insider letters move value first and price two rounds later;
  - the permanent Packets can only be deduced from inequality histories.
- **Ferryman's Assay** (this benchmark) also has goods with price impact and hidden final values. Here:
  - both players author the hidden values with chosen posts aimed at the opponent's public positions;
  - each tick reveals only the sign of the gap between true value and price;
  - the game is about portfolio limits across four markets, not individual goods.
- **Monsoon Forwards** and **Millrace Writs** (this benchmark) use contracts and writs. This game has none: it uses continuous positions instead.

## Determinization sampler
The sampler is exact and runs separately for each market. For each market:
1. **Build the pool:** the 8 values minus your own letters and all opened letters.
2. **List the hidden slots:**
   - the Packet;
   - the opponent's unopened posts (at most 2);
   - the opponent's hand letters in that market (count public).
3. **Enumerate** assignments to the Packet and the unopened posts: at most 8·7·6 combinations.
   - Weight each assignment by its multiset multiplicity.
   - Reject any assignment that violates a recorded tick. Each tick is a linear sign test on a known sum.
   - Sample one surviving assignment.
4. **Deal** the remaining pool uniformly to the opponent's hand slots.

There is no global rejection, and the work is microseconds per market.

## Size estimate
- **Decisions:** 60 (10 rounds × 2 players × 3 steps).
- **Branching:** trade steps up to 9; post steps up to 5.
- **Action ids:** 33 player actions (Buy ×4, Sell ×4, Pass, Post by market-value ×24) plus 32 chance outcomes for letters.
- **Playout:** about 1 ms in Python.
- **Record:** about 140 event lines, roughly 3–4k tokens.

## Risks
- **Greedy posting may be too strong.** The difference in positions is public, so posting by immediate v × (difference) could be close to optimal. Mitigation: late shocks and visible envelopes should create alternatives; measure the share of open positions.
- **Tick information may resolve T too early.** Tunable by limiting the tick to markets with a gap of at least 2, or by adding a second Packet.
- **Draw luck in |v| may be too large.** Tunable by changing letter values (for example ±1/±2 only).
- **Clamping at 4/16** rarely distorts the tick; it is announced explicitly.

## Mechanics tags
portfolio, multi-market, price impact, hidden fundamentals, insider signals, delayed news, sign-revealing market maker, short selling, position limits, card counting, inequality deduction, settlement
