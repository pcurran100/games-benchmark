# Mummers' Charter

## Pitch (2 sentences)
Two travelling troupes tour seven towns whose audience tastes are hidden. Each troupe performs genre cards for immediate gate money and for end-of-season town patronage, armed with three guild charters (two public, one secret) drafted from a pool of twelve, and the combination dictates the plan.

## Components
- **Map:** a Crown (prize 5) adjacent to six ring towns T1–T6 (prizes 2, 4, 3, 2, 4, 3). Each ring town is also adjacent to its two ring neighbours.
- **8 taste tiles:** 2 each of Comedy, Tragedy, Music and Spectacle.
- **Repertoires:** two identical 16-card repertoires, covering 4 genres × values 1–4.
- **Wagons, coins.**
- **12 guild charters** (the pool):
  1. **Outriders:** your move may go up to 2 steps.
  2. **Barkers:** your gates ignore weariness.
  3. **Patrons:** you win patronage ties.
  4. **Understudies:** draw 5 at season start; your hand limit is 7.
  5. **Scouts:** after each of your moves, privately view your town's tile.
  6. **Hecklers:** new act, *Heckle*. The rival's most recent card on your town's bill goes to their discard.
  7. **Repertory:** once per season, when performing, name the genre your card counts as.
  8. **Crown Licence:** your acclaim at the Crown counts double.
  9. **Ensemble:** +1 gate when your card's genre equals your previous performance's genre.
  10. **Wagon Fair:** at season end, +1 coin for each town where you had acclaim but lost.
  11. **Tumblers:** your value-1 cards give 4 acclaim. Their gate is unchanged.
  12. **Pageant:** once per season, after performing, you may perform a second card at the same town.

## Rules
**Setup.**
1. Shuffle the taste tiles. Place one face-down on each town and set the eighth aside face-down.
2. Each player privately views the tiles of two random towns.
3. Both wagons start at the Crown. Player B moves second in season 1.

**Draft.**
1. Reveal 5 random charters. Deal each player 2 other charters secretly.
2. Players take one revealed charter each in the order B, A, A, B. The fifth is discarded.
3. Each player then secretly keeps one dealt charter and discards the other face-down.
4. Each player now holds two public charters and one secret charter.

**Seasons.** There are three seasons.
- At the start of each season, each player shuffles all 16 of their cards and draws 4.
- Players then alternate turns, 6 turns each.
- A takes the first turn in seasons 1 and 3; B takes the first turn in season 2.

**Turn.**
1. **Move:** stay, or move to an adjacent town.
2. **Act:** choose one.
   - **Perform:** put a hand card face-up on your town's bill, collect its gate, then draw 1.
     - If the card's genre matches the town's taste, the gate is the card's value minus the number of matching cards already on that bill this season (*weariness*), minimum 1.
     - Otherwise the gate is 0.
     - The gate is announced. A match therefore flips that town's tile face-up. A miss shows only that the taste is not that genre.
   - **Rest:** draw 1. You may not Rest while holding 6 cards.

**Season end.**
1. At each town, each player's *acclaim* is the sum of the values of their matching cards on its bill.
2. The higher acclaim wins the town's prize in coins. On a tie, nobody wins it.
3. Clear all bills; the cards return to their owners for reshuffling.
4. After seasons 1 and 2 only, *Fashion*:
   - Shuffle every face-up tile together with the aside tile.
   - Deal one face-down to each town those face-up tiles came from. The leftover tile goes aside.
   - Each player privately views one random town.

**Charters.**
- Charter effects override these rules.
- A secret charter is revealed when it is used, or when it first changes a public result (a gate, a hand count, an acclaim total, or a tie). Otherwise it is revealed at game end.
- Heckled cards go to their owner's discard, face-up.

**Observations.** You see:
- your hand, your secret charter, and your private views;
- both wagons, all bills, all face-up tiles, all gates, coins, and hand and deck counts;
- every public charter and every revealed charter.

**End.** After season 3 scoring, the player with the most coins wins. A tie goes to the player who won more prizes; if still tied, to B. The game is finite: 3 seasons × 12 turns, plus the 6-decision draft.

## Hidden information and chance
Each player has three kinds of hidden information:
- **Their hand.** It is drawn from a publicly known 16-card repertoire.
- **Their secret charter.** It is one of five candidates from the rival's viewpoint.
- **Their private views of town tastes.** These are 2 at setup and 1 after each Fashion.

Tastes are uncovered as a by-product of performing. Every gate publicly confirms or excludes a genre at that town. Fashion re-hides the towns that were played out, so each season starts with fresh but partly inferable uncertainty: the reshuffled set is known except for the aside tile.

Chance decides card draws, charter offers and which towns you view. These are knowledge, not outcomes. Scoring is deterministic, and a stronger router and timer wins with any hand.

## Why it is strategically deep
Every performance trades off three currencies.
- **Gate money** rewards arriving first, before weariness sets in.
- **Patronage** rewards concentrating high cards late at high-prize towns.
- **Information:** a blind probe pays when it hits. A miss hands the rival a free elimination, and a beeline to a town you secretly viewed betrays your knowledge.

The single-step movement graph makes tempo concrete. A troupe sieging T2 cannot also reach T5 this season without passing through the Crown. Turn order inside a season decides who gets the last word at a contested town.

Charters bend each of these axes:
- Tumblers turns 1s into siege cards.
- Barkers makes 4s into gate cards everywhere.
- Hecklers turns the last word into a deletion.
- Outriders breaks the graph.

With 12 charters and a 2+1 split per player, there are hundreds of distinct matchups. The secret third charter means each player plans against a distribution of five rival builds.

## Competing plans and room for creativity
- **Skimmer.** Spread wide and arrive first, taking fresh gates on many towns. Concede patronage except where it comes cheap. Strongest with Barkers, Outriders and Scouts.
- **Siege.** Hold the Crown and one 4-prize town, Rest to build a large hand, and land high matching cards in the last turns. Strongest with Crown Licence, Patrons, Understudies and Pageant.
- **Shadow.** Follow the rival and contest every town they invest in, aiming to tie or narrowly beat them. Profits from their weariness. Strongest with Hecklers, Patrons and Wagon Fair.
- **Low-card engine.** Tumblers plus Ensemble lets 1s win patronage while the 4s farm gates elsewhere, so each card serves two plans.

**Typical open positions:**
- Mid-season, holding a viewed Music town two steps away and an unknown town adjacent:
  - Probing the near town with a 1 costs one point of gate.
  - Travelling costs a turn but hides your view.
  - Both are close in value.
- Last mover at a contested 4-prize town:
  - Spend the Tragedy 4 to win the prize.
  - Or leave the rival to over-commit and take two uncontested 3-prize towns.
  - These are often equal.
- After Fashion, it is close whether to revisit towns you know were reshuffled from a known tile set, or towns you privately viewed.

**Deviations from principle:**
- Rest while behind on cards when you will be last to act at the Crown.
- Play a deliberate miss to throw a rival off your viewed town.
- Abandon the Crown entirely when the rival has revealed Crown Licence.

## What a strategy book would say
1. **Gate early, siege late.**
   - *Wrong* when you hold Crown Licence or Patrons. An early heavy Crown stake deters the rival, who wastes cards trying to overtake.
2. **Don't perform blind; go where you viewed.**
   - *Wrong* when a 1-value probe at an adjacent unknown town costs nothing.
   - *Also wrong* when beelining would reveal your view to a Shadow rival.
3. **Contest the biggest prize.**
   - *Wrong* when the rival's revealed Patrons means you must strictly exceed them. Two 3-prize towns are then cheaper.
4. **Resting wastes tempo.**
   - *Wrong* for the season's last mover with Pageant or Understudies. A seven-card hand wins the final double performance.
5. **Save 4s for patronage; spend 1s on gates.**
   - *Wrong* with Tumblers, where 1s are the siege cards.
   - *Wrong* with Barkers, where fresh 4s at every town are pure gate.
6. **Assume the unknown charter is the worst one for you.**
   - *Wrong* when the history excludes it. A rival who never left the Crown in two steps doesn't have Outriders, and a 1-coin weary gate excludes Barkers. Over-caution forfeits towns.
7. **Draft mobility first.**
   - *Wrong* when Crown Licence and Patrons are both revealed. Taking either denies the rival's strongest siege pair.
8. **After Fashion, assume known towns are scrambled.**
   - *Wrong* if the reshuffled set was mostly one genre. The odds then favour that genre, and a probe is nearly a sure gate.

## Learnable structure
**What first-time players get wrong:**
- They grab fresh gates and lose every 4-prize town to a late 4.
- They ignore move order: they don't notice who acts last in the season.
- They probe blind with 4s.
- They hold Tumblers 1s for gates.

**What 3–10 games teach:**
- Season-end timing, and staging adjacent to the Crown.
- Charter-pair archetypes.
- Reading the excluded charters.

These lessons transfer because the map, prizes, repertoire and pool are fixed; only offers and tastes vary.

**Exploitable fixed opponents** show their habits in the records within 2–3 games:
- A bot that always defends the Crown can be beaten by taking two 4-prize towns.
- A bot that never Rests can be out-handed in the endgame.

**Record size:** about 85 event lines, roughly 1.8k tokens. The lessons are visible in the records: final-turn swings at towns, and gates of 1 on weary bills.

## Reference player and the value of information
The game needs **IS-MCTS with a behaviour-aware sampler**.

**Why a uniform sampler falls short:** a uniform sampler ignores that the rival's beelines reveal their private views and their secret charter. A light weighting fixes this: a town the rival walked straight to is more likely to match its first card's genre, and the kept charter is weighted toward their apparent plan.

**How the value of information shows up for search:**
- No information is bought. Views come from chance and the Scouts charter.
- All other information arrives through gates that already pay coins.
- Its value appears mechanically in the same search: a hit both pays and sets up a later patronage win that search can see.

A plain IS-MCTS should still be strong, which makes it a sensible baseline.

## Tracks served
- **Creativity: 5.** Combination-specific plans and several viable plans per position. The book's principles all have charter-driven exceptions.
- **Learning: 4.** A clear timing and drafting skill curve, fixed map and pool, and opponent habits visible in short records.
- **Memory: 2.** Facts persist across seasons (excluded charters, pre-Fashion tile sets), but games are short. There is no natural long form; at most a multi-game match on a fixed hidden pool.

## Seat balance
- A acts first in two seasons; B acts last in seasons 1 and 3, which is the snipe advantage.
- B picks the first public charter, and B wins full ties.
- Tuning knobs, if self-play shows imbalance outside 40–60%:
  - give A a 1-coin starting purse;
  - or give A the first pick and B the second and third picks.

## Why simple play loses
Greedy one-move play has three blind spots:
- **It chases gates.** Gate money is immediate, but prizes (23 per season) arrive only at season end, behind multi-turn staging. Greedy gets out-acclaimed at the Crown and the 4-prize towns.
- **It ignores turn order and Rest**, so it never builds a final-turn hand.
- **It probes when a probe helps the rival**, and it walks straight to its viewed towns.

Random and first-legal play wander and play mismatches. All three should score well under 35% against search.

## Closest existing games and how this differs
- **Small World:** combinatorial race and power pairing. The match-ups here are partly secret and drawn from fixed offers, and there is no conquest or decline. Powers alter gate, acclaim and information rules on a fixed-taste map.
- **El Grande / area majority:** majorities here count only cards matching hidden tastes, which are revealed by play, and are offset by first-arrival gates with weariness.
- **Cosmic Encounter:** powers override rules, but there is no negotiation or encounter loop.
- **Benchmark games:** Stewards' Reel (hidden runner aptitude at courses), Gaffer's Frontier and Wrecklight Watch (majorities), Ink and Interdict (drafting). None combines drafted asymmetric powers with hidden-taste touring and timing.

## Determinization sampler
**Rival's charter.**
1. Candidates are the 12 charters minus the 5 revealed and my 2 dealt.
2. Exclude any charter whose trigger occurred without revealing it. Examples: a 2-step move would reveal Outriders; a 1-coin weary gate excludes Barkers; a hand count of 5 would reveal Understudies.
3. Sample uniformly, or weighted by plan fit in the behaviour-aware version.

**Rival's hand.** Their unseen cards are the 16 minus bill cards and face-up discards. Sample a hand of the known size uniformly from these; the rest form the deck.

**Tastes.** Use forward-filtered sampling over Fashion epochs.
1. Enumerate the multiset assignments of the 8 tiles to 7 towns plus the aside slot. There are at most 2,520.
2. Keep those consistent with this epoch's matches and misses and my views.
3. Weight each epoch-1 assignment by the count of consistent next-epoch completions. Only the reshuffled subset varies, at ≤8!/symmetry, and the counts are cached per decision.
4. Sample chained epochs.

This is exact without behavioural weighting, and needs no whole-game rejection.

## Size estimate
- **Decisions:** about 6 draft decisions, 72 turn decisions and about 4 follow-ups, roughly 82 in total.
- **Branching:** moves 2–7; acts 2–9.
- **Action ids:** about 42:
  - 12 charters, 7 towns, 16 cards;
  - Rest, Heckle, Pass;
  - 4 genres for Repertory.
- **Playout:** about 2–3 ms in Python.
- **Record:** about 1.8k tokens.

## Risks
- **Last-mover sniping could dominate.** Weariness and Hecklers balance it, but this needs measurement.
- **Some charters could outclass others** (Patrons, Outriders). The fix is to tune numbers or ban dominant pairs.
- **Tastes may be known too early in each season**, which would reduce hidden-information value. The fix is to give each player 1 view instead of 2.
- **The share of open positions** needs measurement in the endgame turns.

## Mechanics tags
Drafted asymmetric powers, partly secret drafting, route movement, hidden tastes revealed by play, area majority with timing, hand management, inference.
