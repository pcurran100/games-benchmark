# Kilnwharf

## Pitch (2 sentences)
Two works-masters in a river town feed raw cubes through three linked chains: a quick Mill, a steady Kiln, and a slow Foundry that burns Kiln coke. They race finished goods onto barges with descending slot values, while each side's stock and the recipe it ran stay hidden behind a screen.

## Components
- **Bag of 60 cubes:** 14 Grain, 15 Clay, 15 Ore, 16 Peat.
- **Wharf:** 5 face-up cubes.
- **Goods tokens:** Flour, Brick, Coke, Pig, Iron.
- **Three barges, each with slots of decreasing value:**
  - Flour barge [3,2,1]
  - Brick barge [5,4,3]
  - Iron barge [9,7,6,5,4]. There is only one Iron barge per game.
- **Three upgrade charters,** one copy each: Mill+, Kiln+, Foundry+.
- **Two screens, a score track, a round track 1–12.**

## Rules
**Setup.** Each player secretly draws 4 cubes from the bag. Fill the Wharf with 5 cubes. North is the first player and South the second.

**Rounds.** Play 12 rounds. North starts odd rounds and South starts even rounds. Each player takes one turn per round.

**Turn.** Take up to 3 actions, one at a time. You may Pass to end the turn early. Actions:
1. **Haul:** take one Wharf cube of a named type. Refill that slot from the bag.
2. **Draw** (once per turn): secretly draw 2 cubes from the bag. Keep 1 and return the other.
3. **Work:** use one of your three Works that you have not used this turn, choosing one recipe. Fuel means Peat or Coke.
   - Mill: Grain → Flour.
   - Kiln: Clay + Fuel → Brick, or Peat → Coke.
   - Foundry: Ore + Fuel → Pig; or Pig + Fuel → Iron; or Ore + Coke → Iron.
   - The opponent learns only which Work you used.
4. **Load:** move a Flour, Brick or Iron from your stock into the highest-value empty slot of the matching barge. Score that value immediately. A full barge accepts nothing.
5. **Build:** pay 2 Bricks to take an unclaimed charter. It applies for the rest of the game.
   - Mill+: the Mill recipe yields 2 Flour.
   - Kiln+: Brick needs no Fuel, and Coke yields 2.
   - Foundry+: adds the recipe Ore + Fuel → Iron.
6. **Feed** (once per turn): discard 1 Flour to gain one extra action this turn.

All stock is hidden. If the bag is empty, refills and Draws do not happen.

**Departures (end of round).**
- After rounds 1, 3, 5, 7, 9 and 11, the Flour barge empties.
- After rounds 3, 6, 9 and 12, the Brick barge empties.
- The Iron barge never empties.

**Observations.**
- **Public:** Wharf contents, barge slots, charters, scores.
- **Event lines:** each announces the acting player and the action type. Haul types, refills, Loads, Builds and Feeds are named. A Draw shows no cube types. A Work names only the Work, never the recipe.
- **Private:** your own stock and the result of your own Draws.

**End.** After round 12, the higher score wins. Ties go to the player with more goods tokens in stock, then to South.

**Bound:** 12 rounds × 2 turns × at most 4 actions plus one keep choice gives at most 120 decisions.

## Hidden information and chance
**Hidden:** each player's stock, which is the cubes and every intermediate good. Each Work's recipe is also hidden.

When the opponent announces "worked the Foundry", it may mean:
- Pig, an intermediate needing a second step,
- Iron by coke,
- Iron by the Foundry+ shortcut,
- (with uncertainty about the inputs) a Pig-route finish.

When they announce "worked the Kiln", it could be bricks or coke.

**Gradual reveal.** Hidden stock comes out through:
- Loads, which reveal goods,
- Builds, which reveal 2 Bricks,
- Feeds, which reveal Flour,
- Hauls, which show what the player wanted.

**Chance.** The only chance nodes are Wharf refills (4 outcomes) and blind Draws (at most 10 type pairs). Chance mostly controls who knows what:
- Draw types are invisible to the opponent.
- The Wharf is shared, so a lucky cube is available to whoever acts first.
- Draw-2-keep-1 and four interchangeable sources of supply damp the luck in material.

## Why it is strategically deep
- **Three chains with different speed, cost and endpoint:**

  | Chain | Cost | Value | Timing |
  |---|---|---|---|
  | Flour | ~2 resource units | ~2 VP | barge clears 6 times |
  | Brick | ~3 units | ~4 VP | barge clears 4 times; Bricks are also the currency for engines |
  | Iron | ~4 units | up to 9 VP | one barge only; a race that is never refreshed |

- **The chains are coupled.**
  - Fuel is shared by the Kiln and the Foundry.
  - Coke makes the Kiln a feeder for Iron, competing with its own Brick output.
  - Flour converts into tempo through Feed.
  - Bricks convert into permanent engines.
- **Unique charters make engines contested.** If the opponent takes Kiln+, your brick plan is worth less and you must pivot.
- **Timing pulls both ways.** Descending slots reward loading early. But an unloaded Brick can still become a charter, and an unloaded Flour can still become an action. Holding keeps options open but risks being out-raced before departure.
- **Inference drives the race decisions.** Can the opponent take the 5-point Brick slot before round 6? Are they three steps from flooding the Iron barge? A player who reads the event lines well knows when to race and when to concede a barge.

## Competing plans and room for creativity
**Viable plans:**
1. **Miller's tempo:** make 2 bricks early, take Mill+, then feed Flour for 4-action turns. Skim the 3-point Flour slot on all six departures and use the spare actions to haul-deny.
2. **Brickmaster:** take Kiln+ early. Fuel-free bricks contest each Brick barge's 5 and 4 slots, and spare bricks become a second charter.
3. **Founder:** quietly bank Ore, Coke and Pig while your Works look like ordinary Kiln activity. Then load 2–3 Iron in one or two turns for 9+7+6.
4. **Fuel squeeze:** a hybrid of plan 2 or 3 that hauls every Wharf Peat. This starves the opponent's Kiln and Foundry and pays off when they are visibly fuel-short.

**Typical open positions:**
- **Round 5, two Bricks in stock.** Three moves are about equally good:
  - Build Kiln+ (engine).
  - Hold for the round-6 Brick barge (9 VP if the opponent is short of bricks).
  - Hold for Foundry+ (pivot to iron).

  Taking a Wharf Ore that the opponent needs is clearly worse.
- **An Iron in hand, round 8.**
  - Load now for 9.
  - Or spend the action on Coke and load two Iron next turn, which is fine if the opponent has shown no Foundry work.
- **Last action of a turn.** Haul Peat (denial), Draw (hidden), or Feed now and Mill again can be near-equal. Which is best depends on what the opponent is inferred to hold.

**Where a strong player deviates:**
- Skip the "obvious" first charter when the opponent's Brick count is inferred to be zero. They cannot contest it soon.
- Concede the Iron barge entirely once the opponent's Foundry history shows a deep pipeline, and redirect Ore-use fuel to bricks.

## What a strategy book would say
1. **Load into the top slot as soon as you have the good.**
   *Wrong when* the opponent cannot reach that barge before it departs. Holding keeps a Brick available for a charter, or a Flour for Feed, at no cost.
2. **Take Peat from the Wharf whenever it appears; fuel is the bottleneck.**
   *Wrong when* you hold Kiln+ and Foundry+ is gone, so your fuel needs are low. It is also wrong when the remaining bag is Peat-rich, making Draw nearly as good while hiding information.
3. **Claim your first charter by round 4.**
   *Wrong when* the round-3 Brick barge is empty and the opponent is brick-poor. Nine points now can outweigh an engine with only 8 rounds left, especially Mill+.
4. **Commit to two chains, not three.**
   *Wrong when* the opponent's charters close two of your lanes. A thin Flour stream across many departures then becomes the residual value.
5. **The Coke route to Iron beats the Pig route because it uses one Peat instead of two.**
   *Wrong when* your Kiln is busy making bricks every turn. Pig lets the Foundry work in parallel.
6. **Never Feed a Flour that could take a 3-point slot.**
   *Wrong in* rounds 11–12, when one extra action finishes an Iron for 6+ points. It is also wrong when the Flour barge is already full.
7. **Race the Iron barge's 9 early.**
   *Wrong when* the opponent's Foundry announcements are absent or rare. Loading late keeps your Iron's existence hidden and costs nothing.
8. **Hate-draft whatever the opponent hauled last turn.**
   *Wrong when* their Work history shows they already hold enough of it. Denial then wastes an action.

## Seat balance
- The start player alternates every round.
- **Flour departures** follow odd rounds, so North acts first before each one.
- **Brick departures** split: rounds 3 and 9 favour North, rounds 6 and 12 favour South.
- **The single Iron barge** and the final round are started by South, which offsets North's opening tempo.
- **Ties go to South.**
- **Tuning knobs** if self-play falls outside 40–60%, in order: give North a 5th starting cube, then shift one Brick departure.

## Why simple play loses
- **Greedy one-move lookahead** loads every good at once and never builds. It loses to engine play, which yields 2 Flour or fuel-free bricks for the rest of the game. It also lets the opponent take the Iron 9/7 uncontested.
- **Random play** wastes actions on illegal-looking or useless Works, ends with unfinished Pig, and loads into 1-point slots.
- **First-legal play** hauls the same cube type forever.

The engine horizon (charters pay off over 6+ rounds) and the single end-game Iron barge create long-range value that shallow search misses. That should spread the ladder from random to strong search well over 400 Elo.

## Closest existing games and how this differs
- **Puerto Rico (captain phase):**
  - Puerto Rico uses typed cargo ships that sail when full, filled with open stock.
  - Kilnwharf has per-slot descending values scored at loading, and fixed staggered departures (one barge never clears).
  - Stock is fully hidden and conversions are ambiguous.
  - There are no roles and no plantations.
- **Le Havre and other conversion Euros:**
  - Those have open resource chains and building ownership.
  - Here conversion recipes are secret, three chains share fuel, and only three unique engines exist.
- **Slag Ledger:**
  - It has no falling prices, no shared slag, and no loans.
  - Values are fixed slots, and interaction comes from slot races, Wharf denial and charter races.
- **Other benchmark games:**
  - Unlike Monsoon Forwards, there are no contracts.
  - Unlike Night Dial or Meridian Ledger, there is no card market or secret filing.
  - The hidden element is a production pipeline inferred from ambiguous Work events.

## Determinization sampler
Exact belief tracking, kept incrementally by each player.

**Belief state.** A weighted dictionary over the opponent's stock vector:
- Grain, Clay, Ore, Peat, Flour, Brick, Coke, Pig, Iron,
- plus the types of the opponent's blind-kept cubes, which determine the bag composition.

The opponent's initial 4 cubes come from hypergeometric draws over the unseen bag.

**Updates per event:**
- **Draw:** branch over the kept type, weighted by the probability of drawing the 2 cubes from the implied bag. Assume a uniform keep choice, or a heuristic prior.
- **Work X:** branch over the recipes legal in that state.
- **Load, Build, Feed:** subtract the revealed goods and delete states that cannot afford them.
- **Haul:** add the named type.

Identical states merge, so typically there are a few hundred and they are capped at ~2,000 by pruning the lowest weights. A determinization samples one state, then fills the bag from its implied composition. There is no whole-game rejection.

## Size estimate
- **Decisions:** about 85–100 per game (24 turns × ~3.5).
- **Branching factor:** 2–15, typically 8–12.
- **Distinct action ids:** 23.
  - Haul ×4 types
  - Draw
  - Keep ×4 types
  - 6 recipes
  - Load ×3
  - Build ×3
  - Feed
  - Pass
- **Playout cost:** a random playout is about 100 steps on small integer arrays, roughly 1–2 ms in Python.
- **Record length:** about 110 event lines ("R7 South: worked the Foundry"), roughly 1,500 tokens.

## Risks
- **Chain imbalance:** one chain could dominate. Slot values and charter effects need a tuning sweep, starting with the Iron barge [9,7,6,5,4] and Kiln+.
- **Weak hidden information:** stock may become too deducible. Mitigation: more Draw incentive, such as letting a Draw keep both cubes for 2 actions.
- **Luck in cubes:** early lucky Peat draws may matter. Check win-rate variance at equal strength.
- **Charter snowball:** whoever builds first could run away with the game. Possible fix: the second charter a player builds costs 3 Bricks.
- **Puerto Rico resemblance:** the shipping theme looks similar, so documentation should stress the different structure.
- **Exploitability is plausible.** Habits such as "always loads at once", "never Draws" or "always hauls Peat" are visible in records.

## Mechanics tags
conversion chains, engine building, hidden stock, ambiguous public actions, descending slot race, scheduled departures, unique upgrades, shared fuel, hate-drafting, draw-2-keep-1, inference from action logs
