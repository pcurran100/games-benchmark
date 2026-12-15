# Slag Ledger

## Pitch (2 sentences)
Two rival foundries cast ingots of four metals at falling prices, and every ingot cast goes onto a shared slag heap that feeds whoever has built furnaces for that metal. Players can also force a loan of metal out of the rival's hidden hand, so you have to track every card you have seen go in and out of their hand, because a later raid, race or denial depends on it.

## Components
- 40 ore cards: Iron, Copper, Tin, Silver (10 of each; cards of one metal are identical).
- 4 slag heaps (one per metal, face-up piles) and a 3-slot face-up market.
- 4 price markers, each on a track 5-4-3-2-1.
- 6 furnace tiles (3 per player), each placed showing a metal.
- Debt markers labelled by metal.

## Rules
**Setup.** Shuffle the ore into a face-down deck. Deal 4 hidden cards to P1 and 5 to P2 (the extra card offsets moving first). Turn 3 cards face-up into the market. All prices start at 5. P1 moves first; the game lasts exactly 22 rounds (44 turns).

**Turn structure.**
1. *Produce (automatic):* each of your furnaces takes one card of its metal from that metal's slag heap into your hand, if the heap has one (public).
2. *Repay (optional, repeatable):* for any open debt of metal X, give the opponent one X card from your hand and remove the marker.
3. *One main action:*
   - **Mine:** take 2 cards, each either a market card (public) or the top deck card (seen only by you). Choose from: 2 blind, 1 market + 1 blind, or 2 different market cards. Refill the market from the deck afterwards.
   - **Build:** reveal 2 cards of metal X, put them on X's slag heap, and place a furnace showing X. You can have at most 3 furnaces, and more than one may share a metal.
   - **Cast:** reveal 2 to 8 cards (k) of one metal X. Score k × price(X), put the cards on X's slag heap, then lower price(X) by 1 (it never goes below 1).
   - **Borrow:** name a metal X (you may hold at most 2 open debts). If the opponent holds any X, they must give you one X card and you take an X debt marker. Otherwise they announce "none". The result is public.
   - **Pass:** allowed only if no other main action is legal.
4. *Discard:* if you hold more than 8 cards, discard face-up one card at a time onto the matching slag heaps until you hold 8.

If the deck is empty, the market is not refilled and a blind draw is not allowed.

**Information.** Everything is public except: the cards in each hand that came from the deal or from blind draws, and the order of the deck. Hand sizes, slag heaps, prices, furnaces, debts, market takes, productions, transfers and all revealed cards are public.

**Scoring and end.** After 44 turns, each open debt costs its holder 3 points. The higher score wins. Cards left in hand and furnaces score nothing. An exact tie is a draw.

## Hidden information and chance
- **Hidden:** each player's dealt cards and blind draws (in practice about 30-60% of the opponent's hand), and the deck order.
- **Chance:** the shuffle decides which metals each player starts with, which cards turn up in the market and what blind draws give.
- **Why chance mostly affects knowledge:** each player sees the market before choosing, and furnaces turn the public slag into steady, predictable income. Every card any player gets from the market, a furnace or a loan is public when it moves, so luck mostly decides how much of the opponent's hand is unknown, not how much metal each player has. Scoring comes from 10-20 separate casts spread over the whole game, with no reveal at the end, so the luck of single draws averages out. Over the game, borrow answers ("none" or a forced give) and casts gradually reveal the unknown cards.

## Why it is strategically deep
- **Investment against scoring now.** A furnace costs 2 cards and a whole turn, and it is worth nothing at the end. Casting now gets the price-5 slot. Building early and casting late are both viable plans, and the right balance depends on what the opponent is doing.
- **Slag is shared.** Every cast or build of X feeds *every* X furnace, and the opponent's furnaces produce first on their next turn. Casting your Iron gives the rival Iron if they run Iron furnaces. Players weigh the price race (cast before the price drops) against starving the rival (hold Iron back). Furnaces on the same metal are a direct race for the same heap.
- **Big ingots against the price race.** k × price rewards collecting large sets. But every rival cast of that metal lowers your future value, and a large hidden set invites Borrow raids. Greedy play casts pairs at high prices and starves its own engine. A one-move lookahead cannot see that a cast hands slag to the opponent.
- **Loans as a weapon and as a probe.** Borrowing takes a card from the set the opponent is collecting, gains you a card, and confirms what they hold. Repaying lets you return the metal later, ideally after its price has fallen, or give it to a rival who has no furnace for it. A miss costs a whole turn. Borrowing well needs a good guess of the opponent's hidden cards, and holding a large set needs a guess of when you will be raided.
- **No dominant strategy.** A pure engine loses the price race. Pure fast casting runs dry, because mining gives only 2 cards per turn. Heavy borrowing piles up debts of 3 points each and spends turns. In many positions, Mine, Build and Cast are close in value and lead to different plans.
- **Managing what you reveal.** Market takes and furnaces signal which metal you are aiming for. Blind mining hides it but gives worse cards. Repaying with a metal reveals that you still hold it.

## What a player must remember
- **What the opponent has taken and still holds.** Market takes, furnace productions and cards received through loans or repayments each went into a hidden hand at a past moment. You cannot see from the current position whether those cards are still there; only the history shows which of them were later cast, built or discarded. For example, "they took 2 Tin on turn 6 and produced 3 Tin since, and have cast only 3 Tin" means at least 2 Tin are still in that hand. That count decides whether a Tin borrow will hit, and whether they are about to win the Tin price race.
- **"None" answers.** A borrow that came back "none" on turn t means the opponent held no X at that moment, so any X they hold now arrived after t. Forgetting this leads to wasted borrows, each costing a full turn and roughly 6-8 points of tempo.
- **Your own transfers.** Which cards you lent or repaid, and when.
- **Counting each metal.** There are 10 of each metal. The slag heaps show only the current piles, because furnaces keep emptying them. Telling how many X cards are still unseen (in the deck or in the opponent's unknown cards) needs the full history of casts, builds, productions and discards. This count tells you whether a large X set is still possible for either player and how likely a blind draw is to give a given metal.
- **Debt timing.** When each debt was taken and which metals the opponent can still repay with.
- **How much forgetting costs.** A player who keeps only the visible position (hand sizes, heaps, prices, furnaces, debts) cannot tell the opponent's hand apart from a random sample of the unseen cards. On average they mis-target borrows, misjudge price races, and feed opponent furnaces they thought were idle. We estimate this costs 10-20 points per game when typical winning scores are 60-90, which is enough to lose most games against an opponent who remembers.

## Closest existing game and how this differs
**Jaipur** is closest: players sell sets of one good, and the value of that good falls with each sale. The differences:
1. **Sold goods come back.** Cast cards go to a shared slag heap that furnaces turn back into income for *both* players. Every sale is therefore also an investment for whoever owns that metal's furnaces. Jaipur has no engine, and its goods leave the game when sold.
2. **Forced loans.** Borrowing takes a card from the opponent's hidden hand and creates a public debt that must be repaid in the same metal or cost 3 points. Jaipur only trades with a public market.
3. **Hands are tracked through the history.** Most card movements are public at the moment they happen. Hidden information therefore comes from memory and inference over the whole history, not from one private hand.
4. There are no camels and no fixed bonus tokens, and the game has a fixed 44-turn length instead of ending when the market runs out.

It is also not Splendor: furnaces do not give discounts, they compete for a shared, recycled pool.

## Determinization sampler
From the player's own observations, build:
- the multiset of *unseen* cards: 40 minus everything this player has seen (own hand, market, slag, cast and discarded cards, and cards seen when they moved);
- a model of the opponent's hand as **known cards** (by metal) plus **unknown tokens** (from the deal or blind draws), each token tagged with its draw time.

Replay the history:
- When the opponent reveals or gives a card of metal X, remove a known X if one exists. Cards of the same metal are identical, so this choice loses nothing. Otherwise *pin* one unknown token to X, chosen uniformly from tokens whose forbidden set does not contain X.
- When the opponent answers "none" to X, add X to the forbidden set of every token held at that moment.

At the root, deal identities to the unpinned tokens from the unseen pool, and reject the sample if any token gets a forbidden metal. With fewer than about 8 tokens and at most a few constraints, the acceptance rate is high. The remaining unseen cards, shuffled, become the deck.

## Size estimate
- **Turns:** 44 main-action turns, plus about 5-10 optional repay or discard decisions. That gives roughly 50-60 decisions per game.
- **Branching:** usually 6-15 legal moves (up to 7 Mine options, up to 4 Builds, several Cast sizes and metals, up to 4 Borrows, and the repay options).
- **Distinct action ids: 52.**
  - Mine: 7 (2 blind; market slot i + blind ×3; market pairs ×3)
  - Build: 4
  - Cast: 28 (4 metals × k from 2 to 8)
  - Borrow: 4
  - Repay: 4
  - Discard: 4
  - Pass: 1
- **State:** 40 cards in about 12 locations, plus prices, furnaces and debts. This is small.

## Mechanics tags
engine-building, shared-resource-recycling, set-collection, declining-prices, forced-lending, debt-ledger, card-counting, hand-inference, tempo, denial
