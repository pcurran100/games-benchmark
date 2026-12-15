# Solstice Tannery

## Pitch (2 sentences)
Two rival tanneries build bark mills and soaking vats through a summer whose days grow longer and then shorter, curing calf, goat and ox hides face-down and racing each other to market before each sale drags the price down. Your engine is public but what fills your vats is not, so winning means remembering what your rival bought, what they threw back and when each vat was filled, and selling just before they do.

## Components
- 24 hide cards: 3 kinds (Calf, Goat, Ox) x 8 cards each, with grades 1,1,1,2,2,2,3,3.
- Per player: bark counter (0-10), mill counter (1-4), 4 vat slots (2 open at start), a score counter, and a face-down ledger pile.
- 3 price markers on a shared track. Calf starts at 4 (cap 4), Goat at 5 (cap 5) and Ox at 7 (cap 7).
- A round track showing daylight: 2,2,3,3,4,4,3,3,2,2.

## Rules
**Setup.** Shuffle the hides. Deal each player 2 hides in secret. Turn 3 hides face up to form the Yard. Each player starts with 3 bark, 1 mill, 2 open vats and 0 points.

**Turn structure.** There are 10 rounds. P1 starts the odd rounds and P2 starts the even rounds. At the start of a round, each player gains bark equal to their mills. Then players alternate single actions, starter first, until each player has taken as many actions as that round's daylight value. At the end of the round, every kind that was not sold during the round gains +1 price, up to its cap.

**Actions** (each one uses one action; bark is capped at 10 and any excess is lost):
- **Gather:** gain 2 bark. This is always legal.
- **Build Mill:** pay 3 bark to gain 1 mill (max 4).
- **Build Vat:** pay 3 bark to open 1 vat (max 4).
- **Buy:** take a Yard hide into your hand and pay bark equal to its grade.
- **Draw:** draw 2 hides from the deck, keep 1 in secret and put the other face up in the Yard. If the deck has only 1 hide, take it.
- **Soak:** put a hide from your hand face down into your lowest-numbered empty vat. Pay 1 bark for a Calf or Goat, or 2 bark for an Ox.
- **Sell:** choose one of your vats whose hide is cured. A hide soaked in round r is cured from round r+1 if it is a Calf, r+2 if a Goat, and r+3 if an Ox. Reveal the hide and score its kind's current price plus its grade. That price then drops by 2 (minimum 1). Put the hide face down in your ledger.

Your hand holds at most 3 hides, so Buy and Draw are illegal when your hand is full. Draw is illegal when the deck is empty. If the Yard would ever hold 5 hides, its oldest hide is scrapped face down.

**Information.** Everything is public except the following:
- Hand contents.
- Which hide a drawer kept. The rejected hide is shown.
- Which hand hide was soaked. Only the bark paid is shown, so an Ox is distinguishable from a Calf or Goat.
- The identity of vat hides until they are sold.

You know your own vat contents and soak rounds. Your opponent sees only which of your vats are full. Ledgers and scrapped hides are face down, and the board records neither soak rounds nor revealed hides.

**Scoring and end.** After round 10, each player scores +3 for each complete trio (Calf + Goat + Ox) in their ledger. Unsold hides score 0. The higher total wins. If totals are tied, the player with more bark wins. If that is also tied, the game is a draw.

## Hidden information and chance
- **Hidden from the opponent:**
  - Your hand: the kept draw cards, plus Yard buys whose position (hand or vat) has become ambiguous.
  - The kind and grade of each hide in your vats. The only partial clue is the Ox/non-Ox bark tell at soak time.
  - Your ledger's composition after the moment of sale.
- **What chance decides:** the initial deal, the Yard and the order of draws. This mostly determines what each player knows, not who wins:
  - Draws are keep-1-of-2, which halves grade variance.
  - Grades (1-3) are small next to prices (4-7) and to the trio bonus.
  - Every hide passes through the same public price markets.
- **Why the outcome is not luck-driven:** points arrive steadily through ~10-16 sales across the game, with no big final reveal. The trio bonus at the end is computable from the sales you witnessed.

## Why it is strategically deep
- **Engine vs. points now:**
  - A mill built in round 1 returns about 10 bark, but one built in round 7 returns about 3.
  - A vat bought before the solstice (rounds 5-6, 4 actions each) carries several Ox cycles, but after round 7 an Ox can no longer cure in time.
  - Every Build is an action not spent selling while prices are high.
- **Two viable engines:**
  - *Calf cycling* is action-hungry: quick cures and low prices, so it needs many actions and few vats.
  - *Ox banking* is vat- and bark-hungry: high prices but 3-round cures, so it needs vats and bark.
  - Goat sits between the two, and the trio bonus pulls players toward diversity.
  - Several plans are comparably good in most positions, so many positions have more than one reasonable move.
- **Racing and denial:**
  - Each sale drops that kind's price by 2, so when both players hold a cured Goat, the first seller gains roughly 2 more points than the second.
  - You want to sell just before your rival, or avoid their kind entirely. That requires inferring what their vats hold and when those hides cure.
  - Buying from the Yard denies hides, and rejected draws feed the Yard to your rival, so every Draw both reveals information and gives something away.
- **Managing what you reveal:**
  - Paying 2 bark announces an Ox.
  - Leaving a non-Ox in a vat past round r+1 hints that it is a Goat.
  - Buying a visible Yard hide tells your rival exactly what you hold.
  - Strong players sometimes delay a sale or soak a lower-value kind to stay ambiguous.
- **Greedy play loses:** a one-ply greedy player never builds mills or vats and sells into crashed prices. It loses clearly to a player who invests early and times sales around the rival.
- **No dominant strategy:** price recovery (+1 per quiet round) punishes everyone piling into one kind. Alternating starters keep the right to sell first balanced between seats.

## What a player must remember
The current position shows prices, the Yard, counters, which vats are occupied, hand sizes, deck size and scores. It does **not** show the following:
1. **Soak round and Ox flag of each opposing vat.** This tells you when that hide can be sold and of which kind, and it is the core of sale timing. Forgetting it means guessing races blind. Estimated loss: 3-6 points per game, roughly one or two lost price races.
2. **Hides the opponent bought from the Yard.** Their kind and grade were seen once and then went into the hand or a vat. If the opponent's hand was otherwise empty, you know a vat's exact content.
3. **Hides the opponent rejected on each Draw.** These reveal their preferences: for example, rejecting an Ox-3 means they likely kept a kind they need for a trio.
4. **Every hide ever revealed** (sales, the Yard, scrapped Yard hides, your own discards). This is card counting over 24 cards. It bounds what the opponent's hidden hand and vats can contain and what is left in the deck.
5. **The opponent's ledger composition** (kinds sold). This lets you predict their trio needs, and hence their future buys and soaks, and the end bonus, worth up to about 9 points. Forgetting it misjudges the final race and which Yard hides to deny.
6. **Your own soak rounds are visible to you, but the opponent's history is not.** A player who remembers nothing about the opponent plays essentially against an unknown opponent. We estimate they lose about 60-70% against an equally skilled player who tracks the history.

## Closest existing game and how this differs
The closest is **Bohnanza**, where crops are planted in fields and later cashed for coins, and extra fields can be bought. The structure differs in these ways:
- There is no trading and no forced hand order.
- Each kind has its own curing time, and the timer is hidden from the rival.
- Shared market prices fall when anyone sells and recover when a round passes without a sale of that kind, which creates head-to-head sale races instead of beanometer set sizes.
- There is a two-part engine (mills for income, vats for capacity) on a rising-then-falling action schedule.
- Information comes from bark payments and rejected draws.

It also resembles generic engine builders such as Splendor in its income-versus-points tension. However, scoring here comes from timed, contested sales of face-down goods, not from buying visible cards.

## Determinization sampler
To sample what the opponent holds, from the observing player's perspective, replay the history chronologically:
1. **Build the unseen pool.** Start with all 24 hides. Remove every hide the observer has seen: their own hides, Yard hides, rejected draws, scrapped hides, sold hides and hides the opponent bought from the Yard. The opponent's Yard buys are tracked as known cards entering the opponent's hand.
2. **Sample opponent draws.** At each Draw, sample the kept card uniformly from the current unseen pool and remove it. The rejected card is already known. Sample the opponent's initial 2 hides the same way.
3. **Sample opponent soaks.** At each Soak, choose uniformly among the hides in the opponent's sampled hand that match the bark paid: Ox for 2 bark, Calf or Goat for 1. Move it to that vat with its soak round. If no hide matches, reject the sample and restart.
4. **Check sales.** At each opponent Sale, the revealed card must equal the card sampled in that vat, and it must be cured. If not, reject and restart. Since samples are drawn forward, it is more efficient to pre-assign revealed sold cards to the soak that filled their vat, then sample the rest.
5. **Fill the deck.** Shuffle the remaining unseen hides into the deck.

The state is tiny (at most 24 cards and about 7 hidden slots), so rejection rates stay low and sampling is fast.

## Size estimate
- **Decisions:** each player takes 28 actions (2+2+3+3+4+4+3+3+2+2). Each Draw adds one keep decision (about 3-6 per player). That gives about 62-68 decisions per game, with a hard bound of 56 + 34 = 90.
- **Branching:**
  - Typically 4-10 legal actions.
  - Keep decisions have 2 options.
  - The maximum is around 14.
- **Action ids:** 60 in total.

| Action | Ids | Count |
|---|---|---|
| Gather | 0 | 1 |
| Build Mill | 1 | 1 |
| Build Vat | 2 | 1 |
| Buy Yard slot 1-4 | 3-6 | 4 |
| Draw | 7 | 1 |
| Keep hide by card id | 8-31 | 24 |
| Soak hand hide by card id | 32-55 | 24 |
| Sell vat 1-4 | 56-59 | 4 |

- **Chance nodes:** the initial deal and the deck draws.

## Mechanics tags
engine-building, timed-production, shared-price-market, sale-racing, hidden-hand, face-down-storage, card-counting, signalling, variable-action-schedule, set-collection
