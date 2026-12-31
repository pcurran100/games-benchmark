# Gangplank Marks

## Pitch (2 sentences)
Two card sharps work the passengers in a riverboat saloon. Each passenger carries a face-down purse, which may be rich, thin or a disguised Pinkerton. The sharps sit chips beside passengers, steal each other's marks by shifting chips, and fleece purses before the steam whistle puts the passengers ashore. What each sharp has secretly glanced at shows up in where it sits, how hard it presses and when it gets up, and those tells are both the main source of information and the main weapon.

## Components
- 20 purse cards: values 0, 1, 1, 2, 2, 3, 3, 3, 4, 4, 5, 5, 6, 7, 8, plus five **Pinkertons** (worth −4).
- 6 seats in a row, numbered 1 to 6.
- 5 chips per player.
- Glance tokens: 4 for the Starter, 5 for the other player.
- A Gangway marker, a turn counter (1 to 70) and score tracks.

## Rules
**Setup.** Shuffle the purses. Deal one face-down purse to each seat; the remaining 14 form the Boarding deck. Put the Gangway on seat 1. The Starter alternates from game to game. Chance publicly assigns each player a **tip seat**, and each player privately looks at the purse on their own tip seat.

**Turn.** Players alternate turns, starting with the Starter. On your turn take exactly one action:
- **Sit s:** move one chip from your supply to seat s.
- **Move s→t:** move all your chips at seat s to another seat t, or back to your supply. This is two decisions: first choose s, then choose t. You may not move chips onto a seat you moved chips off on your previous turn.
- **Glance s:** spend one glance token and privately look at the purse on seat s. You may not glance at a purse you have already seen.
- **Fleece s:** allowed only if you have at least 2 chips at s and strictly more chips there than your opponent. Reveal the purse and add its value to your score (a Pinkerton scores −4). Return all chips on s to their owners. Refill s face-down from the Boarding deck. If the deck is empty, s is closed for the rest of the game.

**Whistle.** After every 7th turn (turns 7, 14, 21 and so on), the boat lands:
- The open seat with the fewest total chips disembarks its passenger.
- If several seats are tied, the first tied seat at or after the Gangway (counting cyclically) disembarks.
- The disembarking purse is revealed and discarded, all chips on it are returned, and the seat is refilled as above.
- The Gangway then advances one seat.

**Observations.** Every action is announced publicly as one line, including the seat numbers involved. Glance results are private. Every fleeced or disembarked purse is revealed publicly. When the game ends, all purses still on seats are revealed.

**End.** The game ends immediately when all seats are closed, or at the end of turn 70.
- The higher score wins.
- If scores are tied, the player who fleeced fewer Pinkertons wins.
- If still tied, the non-Starter wins.

## Hidden information and chance
- **What each player knows privately:** the value on their tip seat and the results of their own glances. The opponent sees *which* seats you glanced at, but never *what* you saw.
- **Where chance acts:** only in the order of the purses (setup and each refill) and in the choice of tip seats. Chance does not resolve any contest; every point is taken deliberately.
- **What the deck composition gives you:** the composition is public, so card counting from revealed purses tightens your estimate of the unseen ones as the game goes on.
- **What is not known:** each side typically knows 5–6 of the 20 purses outright. Everything else must be inferred from the opponent's behaviour after glances and from whom they contest, press or abandon.

## Why it is strategically deep
- **Three linked trade-offs.** Information comes from glances, which are scarce and conspicuous. Tempo comes from chips: fleecing needs 2 or more chips and a majority, and a Move can redeploy a whole stack in one turn. The clock comes from the Whistle, whose victim is predictable from the chip counts and the Gangway position.
- **Every action is also a signal.**
  - Sitting right after a glance announces a rich purse.
  - Getting up announces a poor one.
  - Leaving a known 8 bare, so that it does not draw attention, risks losing it to the Whistle.
- **The usual skill gradient.** Strong players manage what their actions reveal, read what the opponent's actions reveal, and play the Whistle like a tide.
- **Bluffing is woven into ordinary actions rather than being a separate betting layer.** Pressing a known Pinkerton with exactly 2 chips invites a blind cut-in.

## Competing plans and room for creativity
1. **Scout-and-strike.** Spend glances early and fleece only known purses worth 4 or more.
2. **Shadowing.** Save glances. Park a 2–3 chip stack, then Move it onto whatever the opponent presses after a glance, and fleece the next turn.
3. **Baiting.** Glance, find a Pinkerton, and sit 2 chips on it. Rise only when the opponent cuts in, or never rise at all.
4. **Whistle farming.** Steer landings so that seats you know are bad disembark, and seats you know are rich stay. Late in the game, blind-fleece using card counting.

**Typical open positions.**
- *Two attacks of similar value.* The opponent glanced seat 4 and then sat there. You hold a 3-chip stack on a seat you know is worth 5. Two moves are close in value:
  - Fleece your 5 now.
  - Move your stack onto seat 4, betting that their glance found something better.
  A clearly bad move is to glance seat 4 yourself, which costs a tempo while they reach 2 chips.
- *A Whistle decision.* The Whistle falls in 2 turns and your known 7 sits on a bare seat at the Gangway. Two moves are close in value:
  - Sit there, which reveals interest.
  - Sit on the competing seats instead, so the Whistle targets the seat you want to keep.

**Exceptions to obvious principles.**
- "Never fleece blind" fails late in the game, once four Pinkertons have been revealed.
- "Follow their glance" fails against a player who just glanced a seat that disembarks next.

## What a strategy book would say
1. **Don't fleece blind early.** A quarter of the purses are Pinkertons. *Wrong when* counting shows that few Pinkertons remain, or when the opponent's escalation all but certifies the purse.
2. **Never sit on a seat immediately after glancing it.** Glance elsewhere first, or sit first and glance later. *Wrong when* the Whistle or a rival cut-in forces you to act at once.
3. **Keep a 2-chip reserve for a Move.** *Wrong when* you are ahead late in the game; then spread your chips to block ties instead.
4. **Protect a rich known seat from the Whistle with one chip.** *Wrong when* other zero-chip seats lie before it from the Gangway; then the chip only flags the seat.
5. **Contest with at most 3 chips.** *Wrong for* a confirmed 7 or 8, or when your opponent's supply is empty.
6. **Bait Pinkertons with exactly 2 chips.** *Wrong against* opponents who glance every contested seat; there the bait just strands your chips.
7. **Spend a glance on seats your opponent presses.** *Wrong against* honest opponents, whose pressing is itself the information.
8. **When ahead, run out the clock.** Avoid contests and let Whistles clear the board. *Wrong when* the remaining deck is rich and the opponent has unspent glances.

## Learnable structure and skill curve
**First-game mistakes and their costs:**
- Fleecing blind and hitting Pinkertons: −4 each, often twice per game.
- Glancing at seats that are about to disembark, which wastes a glance.
- Telegraphing: glance, then sit, then get robbed by a Move.
- Following obvious baits.
- Forgetting the Whistle, so a known rich purse walks off the boat.
- Not counting Pinkertons, so playing too timidly late in the game.

Together these typically cost 8–15 points against a decent scripted player.

**Lessons that 3–10 games teach:**
- The Pinkerton density and the shape of the value distribution.
- The Whistle cadence, and how to predict its victim several turns ahead.
- The value of a parked reserve stack.
- When blind fleecing becomes profitable.
- Most importantly, the specific opponent's post-glance habits.

**Why the lessons transfer.** The purse multiset, the Whistle rule and the opponent's habits are the same in every game; only the order of the purses changes. So the lessons are not facts about one deal.

**What a record shows.** A record (~1,500 tokens) lists every action line ("T23 B glance 4", "T24 B sit 4 [B1 A0]", "T26 A fleece 4: 6") and, at the end, every purse. A reader can therefore match each opponent glance to the purse later revealed and to the opponent's behaviour in between. That matching is how tells are found: for example, "after glancing a Pinkerton it always sat exactly twice, then never fleeced."

**Why the rules alone don't give the lessons away.** The rules say nothing about how bold the timing should be, how the Whistle should be steered, or what any opponent does.

**Measurement:**
- Mean score margin per game against each fixed opponent over a 10-game series.
- Number of games needed to reach a +5 average margin.
- Comparison of players given past records against players without them.

## Exploitable opponent styles
1. **Honest Courtier.** It sits only on purses worth 4 or more that it has glanced, and sits immediately.
   - *In records:* every glance-then-sit precedes a rich reveal; every glance-then-ignore precedes a poor one.
   - *Exploit:* never spend your own glances on its seats. Move a reserve stack onto any seat it sits on right after a glance.
   - *Gain:* about +6 points per game, roughly +0.2 in win rate.
2. **Baiter.** After glancing a Pinkerton it sits exactly 2 chips and never fleeces.
   - *In records:* 2-chip stacks that sit untouched for 3 or more turns are always Pinkertons.
   - *Exploit:* ignore those stacks and steer Whistles elsewhere. Its stranded chips weaken its contests.
   - *Gain:* about +4 points.
3. **Delayer.** When it knows a 6–8, it waits for one more chip before fleecing (3 chips).
   - *In records:* three-chip fleeces are always rich.
   - *Exploit:* any seat where it reaches 2 chips and does not fleece is rich; cut in at once.
   - *Gain:* about +5 points.
4. **Panicker.** When trailing by 5 or more, it blind-fleeces the leftmost seat it can.
   - *In records:* blind fleeces cluster after deficits.
   - *Exploit:* once ahead, keep chips on the good seats so that its only fleeceable seats are your known Pinkertons.
   - *Gain:* about +4 points, and roughly 0.15 in win rate.
5. **Hoarder.** It never glances before turn 30, then glances in bursts.
   - *Exploit:* bait freely early in the game.

**Why balanced play resists a fixed counter.** A balanced player mixes baiting with honest pressing, so any fixed counter can be punished:
- A fixed "always shadow" counter is punished by Pinkerton baits.
- "Never follow" concedes the rich purses.
- "Always glance contested seats" loses tempo to the Whistle and to Moves.

## Seat balance
- The Starter gets the first tempo; the other player gets a fifth glance token and wins exact ties.
- The Starter alternates every game.
- Tuning knobs are the glance counts and the starting Gangway position. Target: Starter win rate of 45–55% in strong self-play.

## Why simple play loses
- **Random play** fleeces Pinkertons, scatters chips and loses purses to the Whistle.
- **"First legal move"** sits chips on seat 1 and rarely fleeces anything rich.
- **Greedy one-move lookahead** fleeces as soon as it legally can, so it takes Pinkertons blind and bites every bait. It also never sets up Whistle manipulation or reserve Moves, which pay off only several turns later.

Expected score for each against strong search: below 30%.

## Closest existing games and how this differs
- **Battle Line / Schotten Totten.** Contested markers resolved by commitment. Here the prizes are face-down with values hidden from both players, they are resolved by a chip majority the claimer chooses to trigger, and whole chip stacks can be redeployed in one turn.
- **Stratego.** The Pinkerton resembles a bomb, but nobody owns pieces and there is no movement on a board.
- **Lamplight Ledger and Silt & Stargazers (earlier designs for this benchmark).** These also use private peeks, but have no chip-majority contest and no Whistle disembarking whichever seat is least contested.
- **Floodbell.** Uses snares, but those belong to an asymmetric raider and guard.
- **Barker's Quarry and Saros Seals.** There are no swaps and no claims or challenges here.
- **Poker.** There is no betting: chips are positional presence, not stakes.

## Determinization sampler
The sampler is exact:
1. The face-down cards (on seats and in the deck) are drawn from the public multiset minus all revealed purses.
2. Fix the purses the player has personally seen (tip seat and glances).
3. Shuffle the remaining unknown multiset uniformly into the other face-down seats and the deck order.

The opponent's glance results are just these same purses, so they need no separate sampling. Optionally, tells can be modelled by weighting samples by a learned opponent likelihood.

Refills are chance nodes whose outcome is the card type, with at most 10 outcomes weighted by the remaining counts.

## Size estimate
- **Decisions per game:** 55–70 turns, plus the second half of each Move, for about 65–95 decisions in total. The hard maximum is 140.
- **Branching:** usually 8–19 options at the top level, with at most 23 (up to 6 Sit, up to 6 Glance, up to 5 Move-from, up to 2 Fleece). A Move destination is chosen from at most 6 options.
- **Action ids:** 31 in total (Sit 6, Glance 6, Fleece 6, Move-from 6, Move-to 7).
- **Playout:** tiny state (6 seats, chip counts, a deck under 20 cards, knowledge bitmasks); about 0.5 ms per random playout.
- **Record:** about 1,200–1,800 tokens including the final reveal.

## Risks
- **Pinkerton strength.** If Pinkertons are too punishing, play becomes glance-only and passive; tune their value between −3 and −5 and their count.
- **Shuffling stacks.** Move-heavy shuffling could stall the game; the Whistle, the 70-turn cap and the no-return rule should prevent it.
- **Choice density.** Open positions might fall below 20% if the Whistle victim is too obvious; the Gangway rotation varies which seat is targeted.
- **Weak scripted tells.** Some tells may be weak at 10 games; opponent styles should be parameterized so their correlation is strong.

## Mechanics tags
opponent tells; hidden-value contested markers; private scouting; chip majority; stack redeployment; scheduled removal clock; card counting; baiting
