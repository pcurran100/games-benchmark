# Tollwater Delta

## Pitch (2 sentences)
Two barge houses secretly program three orders per round (ship a crate pile, build or erode a toll gate, lock a sluice, divert the flow), and the orders resolve interleaved across a six-channel river delta. Every pilot card is spent forever and filed face-down, so the player who keeps the better ledger of what the rival has left knows which channels are safe to let ripen and which gates nobody can touch any more.

## Components
- A delta board with 6 channels in a row, numbered 1-6. Channel c neighbours c-1 and c+1.
- 54 crate tokens (each channel starts with 2).
- 6 gate markers. Each gate is unowned or owned by one player with toll 1-3.
- Two identical 24-card Pilot decks, North and South. Each has four cards for each channel 1-6.
- Three face-down program slots per player, a score track, and a face-down spent pile per player.

## Rules
**Setup.** Put 2 crates in every channel and leave all gates unowned. Each player shuffles their own deck and draws 6 cards. Scores start at 0.

**Rounds.** Play exactly 8 rounds. North leads odd rounds and South leads even rounds.
1. *Programming.* The leader, then the follower, fills slots 1, 2 and 3 in order, face-down. Each slot takes one card from hand plus one verb: SHIP, GATE, LOCK, DIVERT-LEFT or DIVERT-RIGHT. An order always acts on the channel printed on its card. DIVERT may not point off the board (no LEFT on 1, no RIGHT on 6). The follower does not see the leader's slots.
2. *Execution.* Reveal and resolve one slot at a time in this order: leader 1, follower 1, leader 2, follower 2, leader 3, follower 3. After it resolves, each card goes face-down onto its owner's spent pile. Only the pile's size is public.
3. *Flow.* In rounds 1-7, each channel gains 1 crate.
4. *Draw.* In rounds 1-6, each player draws 3 cards. After round 6 the decks are empty: players play out their 6-card hands over rounds 7 and 8.

**Verbs** (acting on channel c):
- **SHIP:** Take every crate in c and score 1 point per crate. If the opponent owns gate c, transfer points equal to its toll from you to them. Your score may go negative. Fails if c is empty.
- **GATE:** If gate c is unowned, you own it at toll 1. If you own it, its toll rises by 1 (fails at 3). If the opponent owns it, its toll falls by 1, and at 0 the gate becomes unowned.
- **LOCK:** Channel c is locked until the end of the round.
- **DIVERT-LEFT/RIGHT:** Move every crate in c to c-1 or c+1. Fails if c is empty.

Any order naming a locked channel, or diverting into one, fails. A failed order has no effect, but its card is still spent.

**Information.** You see your own hand, draws and program. Both players see the board, the scores, each revealed order with whether it succeeded, and the hand, deck and spent-pile sizes. Spent piles are never re-examined.

**End.** After round 8, every card has been played (48 orders in all). Each player adds the toll value of each gate they own. The higher score wins. If scores are tied, the player owning more gates wins. If that is also tied, the game is a draw.

## Hidden information and chance
- **Hidden from the opponent:**
  - your current hand (6 cards, drawn from your unspent cards);
  - your 3 programmed orders until each one is revealed;
  - your deck order.
- **Chance:** only the two deck shuffles. The decks have identical, public contents (four of each channel), so over the game each player gets exactly the same cards. Chance only decides *when* each card arrives: which channels you can act on in a given round, and how much each side can deduce about the other's hand.
- **Why chance mostly shapes knowledge, not the outcome:** nothing is scored at random. There is no final reveal, and every order resolves face-up the moment it executes. Hidden information comes out gradually, three cards per round. By rounds 7-8 each hand is exactly determined by what has been played, for anyone who counted. A hand of 6 almost always covers 4-5 channels, and DIVERT lets crates be pulled into channels you can reach, so a bad draw costs flexibility rather than the game.

## Why it is strategically deep
- **Points now or position later.** SHIP banks points immediately. GATE earns toll income, makes the channel effectively yours (rivals pay to ship it), and is worth up to 3 points at the end. LOCK and DIVERT score nothing directly but deny the opponent or set up later plays. A greedy shipper loses the toll war and gets drained by diversions.
- **Ripening piles.** Crates accumulate. Waiting makes a pile bigger, but the rival may grab it first or divert it next to their own gate. Whether waiting is safe depends on whether the rival still holds cards for that channel and its neighbours. That is hidden, but it can be counted.
- **Interleaving.** Each slot is a guess about the rival's same-numbered and neighbouring slots. The leader gets first grab within each slot. The follower gets the last word: for example, follower slot 2 can ship the pile that leader slot 2 just diverted. Contested piles belong in early slots. Combos (DIVERT 3→4, then SHIP 4, ideally through your own gate 4) belong in later slots, and the rival can break them with one well-placed LOCK. That LOCK costs them a card of the right channel.
- **No dominant strategy.** Every verb counters another. SHIP is countered by an earlier opposing SHIP, a LOCK or a DIVERT. GATE is countered by erosion or by never shipping there. LOCK is countered by acting in another channel, and it wastes your own card if nobody came. DIVERT is countered by LOCKing the target channel or by an earlier SHIP. Several plans stay viable: a toll baron, a pile raider, and a disruptor who locks and diverts. In many positions two or three different orders are about equally good.
- **Inference and concealment.** A rival who ignores a 5-crate pile on channel 4 probably holds no 4. Your own spending tells them which gates you can still defend. Holding back channel-c cards keeps a threat alive but costs tempo.

## What a player must remember
- **The rival's spent cards per channel** (up to 24 cards over 8 rounds). The board shows only the size of the spent pile. Remembering it tells you how many cards for channel c the rival still has, and so whether:
  - a pile on c can safely ripen;
  - your gate on c can still be eroded;
  - a LOCK on c is wasted.

  In rounds 7-8 the rival's hand is exactly "24 minus everything revealed", so their legal orders are fully known. A player who forgets this either over-protects dead threats or leaves big piles to a rival who still holds the card. Expect roughly 15-25 percentage points of win rate lost against an equal opponent.
- **Your own spent cards.** These give the contents of your remaining deck, which is needed to plan which gates you can defend or raise in later rounds.
- **The rival's declined opportunities, and when they happened.** For example: "in round 3 they left a 4-crate pile on channel 2 untouched, and they have drawn 6 cards since." Combined with their spending, this sharpens the guess about their current hand well beyond the uniform odds.
- **The rival's slot habits.** These include whether they lead with SHIP or LOCK, whether they set up DIVERT→SHIP combos in late slots, and whether their LOCKs have been bluffs. None of this is visible on the board.
- **Which orders failed and why.** A failed SHIP or DIVERT shows what the rival tried to do. That reveals their plan, and possibly a second card of that channel still in hand.

The current position shows crates, gates, scores, and hand, deck and spent-pile sizes. It does **not** show which cards anyone has spent, which channels the rival can still reach, or how the rival has behaved.

## Closest existing game and how this differs
The closest is **Colt Express** (and, more distantly, RoboRally): orders are programmed in advance, then resolve interleaved.
- **Spatial movement.** In Colt Express players move bandits through a shared train and largely program face-up into a common pile. Tollwater has no avatar and no movement. Orders act directly on a shared economy of accumulating crate piles and ownable toll gates.
- **Orders tied to cards.** Every order is tied to a channel card from a fixed, public 24-card deck. Each card is consumed permanently and filed face-down. Card counting is therefore central to Tollwater; neither Colt Express nor RoboRally has anything comparable.
- **Gates.** The gate system (build, raise, erode, collect toll) and the DIVERT/LOCK interplay between neighbouring channels create denial, set-up and timing tensions that have no counterpart in those games.

It is not an auction, a bluff-calling game, a trick-taking game or a Blotto game. Orders are never compared by strength; they resolve in a fixed interleaved sequence.

## Determinization sampler
From player P's view, the rival R's unspent multiset is known exactly: four of each channel, minus every card R has revealed.
1. Shuffle that multiset. Deal R's hand (its size is public: 6, or 3 in round 8), and the remainder forms R's deck in random order.
2. If P is the follower and R has already programmed this round, also sample R's 3 orders. Draw them from the sampled hand: 3 distinct cards, each with a legal verb. Use a uniform or heuristic policy.

No rejection step is needed. Every observable fact (revealed cards, successes and failures) is already accounted for in the multiset, and failures are deterministic given public state. An optional importance weight can downweight hands in which R would clearly have taken an opportunity they declined.

## Size estimate
- **Decisions:** 8 rounds × 2 players × 3 slots = **48 decisions**. All of them are programming choices, and the execution phase is automatic.
- **Branching:** each slot chooses a card from 6, 5 or 4 remaining cards (1-6 distinct channels) times up to 5 verbs. That gives about 8-25 legal options early in a round and about 5-15 in rounds 7-8.
- **Distinct action ids:** 6 channels × 5 verbs = **30**.
- **State:** 6 crate counts, 6 gates (owner and toll), 2 scores, 2 hands, 2 deck orders, 2 spent multisets, and the current round's program slots. This is small enough for MCTS or IS-MCTS.
- **Termination:** after exactly 8 rounds.

## Mechanics tags
action-programming, interleaved-resolution, card-counting, hidden-hand, toll-economy, area-denial, accumulating-pots, combo-setup, tempo
