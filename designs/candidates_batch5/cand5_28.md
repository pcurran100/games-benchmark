# Strikework

## Pitch (2 sentences)
Two apprentice clockmakers hang spring-hammers face-down around their master's sixteen-hour striking dial. When the Hand trips a hammer, the hammer kicks the Hand forward by its hidden spring length, and each later hammer in the cascade rings louder, so the points go to whoever owns the deep links of chains that both players built without seeing each other's springs.

## Components
- A dial of 16 hours (0–15, clockwise) and one Hand token.
- Per player (Amber, Blue), 12 hammer tiles with coloured backs. There are 11 Gears with jumps 1,1,2,2,3,3,4,4,5,5,6, and one Gilt with jump 3 that scores double.
- 3 Loupe tokens per player and a score track.

## Rules
**Setup.** The Hand starts on hour 0.
- Chance: each player's 11 Gears are shuffled and 2 are set aside face-down. The owner may look at them; the opponent may not.
- Each hand is the other 9 Gears plus the Gilt (10 tiles), kept private.
- Each player takes 3 Loupes. Blue starts with 2 points.

**Turns.** Players alternate turns, Amber first, for 32 turns in total (16 each). Each turn is one Action followed by one Tick.

**Actions (choose one):**
- **Set:** choose a tile from your hand, then an empty hour. The hour may not be the Hand's hour or either of the two hours just ahead of it (the *reach*). Place the tile face-down; its colour is visible.
- **Recall:** return one of your face-down dial tiles to your hand.
- **Loupe:** spend a Loupe to look privately at one opponent face-down tile.
- **Hold:** do nothing.

**Tick.** Advance the Hand 1 or 2 hours clockwise. If it stops on a tile, a Strike Chain begins.

**Strike Chain.** Set k = 1, then:
1. Flip the tile under the Hand face-up.
2. Its owner scores k points (2k if it is a Gilt).
3. Move the tile to its owner's spent row.
4. Advance the Hand by the tile's jump.
5. If the Hand now stops on a tile, add 1 to k and repeat. Otherwise the chain ends and the Hand rests on that empty hour.

Tiles the Hand passes over are not struck. Every strike removes a tile, so a chain lasts at most as many links as there are tiles on the dial.

**End.** The game ends after turn 32.
- Each tile still in your hand costs −1 (the Gilt costs −3).
- Tiles still on the dial score nothing.
- All tiles, including set-aside ones, are then revealed.
- Higher score wins. Ties go to the player whose Gilt scored more, then to Amber.

**Observations.** Everyone sees:
- the dial: colours, positions and the Hand;
- spent tiles and scores;
- every action type and the hour it targeted;
- every tick and every chain link: hour, owner, value and points.

You alone see your hand, your set-aside tiles, the values of your face-down tiles, and your own Loupe results. You never learn which value the opponent Set or Recalled.

## Hidden information and chance
Each player's springs are private. The opponent knows the 12-tile set minus two unknown set-asides, and learns values gradually:
- from strikes, which reveal tiles permanently;
- from Loupes, which pin one tile until it is Recalled;
- from inference, because self-linking trains have telltale spacing.

Recall re-hides a peeked tile. The only chance node is the set-aside draw at setup, and it mostly affects what the opponent can deduce (for example, "is the second 5 even in play?"). There are no dice or draws during play, so the stronger player wins nearly every time they out-plan the opponent.

## Why it is strategically deep
- **Escalation.** A link at depth k is worth k, so a 4-link chain pays 1+2+3+4. Owning the deep links matters far more than owning many tiles.
- **Hidden steering.** Every chain's route depends on hidden jumps. You can compute the path through your own tiles, but each opponent tile is a fork of up to six branches.
- **Tick control.** Each Tick decides which of two hours is struck or skipped. A skipped tile falls behind the Hand and is safe for a whole revolution. Tick parity therefore controls which structures fire and when, and in the last revolution it controls whether they fire at all.
- **Hand pace.** The Hand moves about 3 hours per round plus chain jumps, roughly 3–4 revolutions per game. Structures must be built against a moving deadline, and every chain speeds up the clock.
- **Information economy.** Loupes, Recalls and the readable geometry of trains create a real information economy.

## Competing plans and room for creativity
**Plan 1: Train-building.** Lay compact self-linking trains (1s, 2s and the Gilt) just beyond the reach, with an exit that leaps into empty space. You then hope an upstream tile from either player feeds the train, so your links score at depth 2+.

**Plan 2: Capping.** Set few trains of your own. Spend Loupes on the opponent's lead-in tiles and place your tiles on their trains' likely exit hours. That steals the deepest, highest-paying links and redirects the Hand with your own known jump.

**Plan 3: Sweeping.** Use Ticks to skip the opponent's structures and keep them behind the Hand. Strike only chains you can compute, and in the final revolution deny their tiles entirely; dial tiles score zero at the end.

**Plan 4: Bait-feeding.** Place lone opponent-trigger bait: your tiles whose jump (known only to you) lands in your train. Then leave them in the opponent's reach so that striking them hurts.

**Typical open positions:**
- Tick 1 and Tick 2 lead to similar value. One strikes your 2-link train now for 3 points; the other skips it and gambles that the opponent's upstream tile will feed it for 5 next revolution.
- On the Action, extending your own train and capping the opponent's suspected exit score about equally.
- A Loupe on their lead-in and Holding to keep your options open can be equally good.

**Deviations a strong player makes:**
- Striking their own train early when the opponent's Loupe has pinned its exit.
- Setting a big 6 *inside* a train to bridge to a second cluster far around the dial.
- Deliberately leaving a tile in hand (−1) because every legal placement would bridge the opponent's chain into deeper links.

## What a strategy book would say
1. **Don't start chains on your own tile; be entered.** *Wrong when* the opponent has Loupes on your train or a cap waiting. Fire it yourself before it is stolen.
2. **Build trains from small jumps; use big jumps as exits into empty hours.** *Wrong when* a 5 or 6 can link two of your clusters. The big jump then makes the longest chain on the board, and its exit is hard to guess.
3. **Every tile you Set is a bridge.** Check where your jump could land among enemy tiles, because your link at depth k hands them depth k+1. *Wrong when* the end is near and a −1 hand penalty is the only alternative to a harmless placement.
4. **Set the Gilt early and deep in a train.** *Wrong against* a sweeper. A deep Gilt behind a skipped train may never fire; keep it to cap an exit late.
5. **Skip, don't strike, tiles you cannot compute.** *Wrong when* the opponent's lone tile sits 1–6 hours upstream of your train. Striking it gives them 1 and you a real chance at depth 2+.
6. **Spend Loupes on lead-in tiles 3–6 hours ahead of the Hand.** *Wrong when* the opponent has just Recalled. They are reshaping, and the Loupe is better saved for the replacement.
7. **In the last revolution, flush your trains and deny theirs.** *Wrong when* Blue holds the final Tick. Amber must fire one revolution earlier.

## Learnable structure and skill curve
**First games.** A newcomer typically:
- Sets a tile every turn, emptying the hand by turn 12 and scattering isolated tiles. These score 1 each, and their jumps bridge into enemy tiles.
- Strikes every tile in reach.
- Saves the Gilt and the 6s.
- Never caps.

Against strong search this loses by 12–20 points. Their chains rarely exceed depth 2, while the opponent's chains run through the newcomer's bridges at depth 3–5.

**Lessons from 3–10 games, in roughly this order:**
- Hold more and Set fewer tiles.
- Build linked trains.
- Use Ticks to skip.
- Set the Gilt early.
- Read train spacing and cap exits.
- Time the final revolution by seat.

**Why the lessons transfer.** They concern geometry, depth and tempo, not deal facts. The tile sets, dial and pacing are identical every game; only the set-asides and the opponent's placements change.

**What a record shows.** A record lists every action, Tick and chain link (hour, owner, value, depth, points), followed by the full end reveal. From it a reader can see which of their tiles fed which enemy links, how many points came from depth ≥3, where the Gilt fired, and the final hand penalty. A losing record makes the bridge lesson almost literal, for example: *"my 4 at hour 6 → Blue 2 at hour 10 (k=2) → Blue 1 at hour 12 (k=3)…"*.

**Record size.** About 32 turn lines at roughly 30 tokens each, plus chain lines and the reveal, comes to about 1,600–2,200 tokens per game.

**Why the rules don't give the lessons away.** The rules reward any strike and present Setting as the main action. The costs of feeding and the value of skipping emerge only from many interactions.

**How improvement is measured:**
- mean score margin per game against a fixed MCTS-200 opponent;
- games needed to reach a 50% win rate;
- share of points from depth ≥3 links;
- number of enemy links fed by your tiles.

## Exploitable opponent styles
- **Trigger-happy.** The bot always strikes when a tile is in reach. In records, every in-reach tile gets struck. Exploit: plant bait at hour+3 or +4 so that after your Tick it sits in their reach and jumps into your train; they fire your train for you at depth 2+. Expected gain is about +0.15 in score.
- **Gilt-hoarder.** The bot Sets its Gilt only in its last three turns, which shows as a late-revealed Gilt or a −3 in every record. Exploit: tick so that its final placements stay behind the Hand. This denies 4–8 points, and sometimes the Gilt stays in hand.

## Seat balance
Amber acts first; Blue holds the final Tick and starts with 2 points. The komi should be tuned in self-play to give 40–60%. A series should alternate colours.

## Why simple play loses
- **Random play** scatters tiles, bridges at random and never caps.
- **Greedy one-move lookahead** strikes everything in reach and Sets every turn. It is systematically exploited by bait trains and capping, and it feeds deep links.
- **First-legal-move play** Sets low hours and Ticks 1, which is trivially swept.

All three should score well under 35% because the points are concentrated in deep links, which require multi-turn plans.

## Closest existing games and how this differs
- **Lamplight Ledger** (this benchmark) also has a rotating pointer over face-down tiles and peeks. There, the beam selects tiles that are swapped into a secret ledger. Here, tile values *are* the pointer's movement, scoring escalates with chain depth, and ownership is visible while values are hidden.
- **Catchnet** and **Turning Point** have shared moving markers. In those, the marker is steered by public choices, and hidden items score where it stops. Here, the hidden items themselves steer the marker mid-cascade.
- **Tsuro** has path-following through placed tiles, but its tiles are open and it is about elimination.
- **Mancala** relays a count of seeds onward. Strikework has no sowing or counts, only single tiles with hidden jumps.

Strikework involves no betting, bidding, calling or deduction race.

## Determinization sampler
Per opponent, the known state is:
- the 12-tile set;
- spent values;
- pinned values (Loupe results on tiles not since Recalled);
- the number of hand tiles that are known (pinned tiles that were Recalled).

To sample, replay the opponent's Set events in order. Each Set takes a uniformly chosen hand slot, weighted by consistency with any later reveal of that tile. Then deal the remaining unknown multiset uniformly to the unknown slots: unpinned dial tiles, unknown hand slots and the 2 set-asides, with the Gilt excluded from the set-asides.

This is linear-time with no rejection. It is exact under the standard assumption that the opponent's choices are uninformative.

## Size estimate
- **Decisions per game:** 32 turns × about 2.7 decisions (Action, hour, Tick) ≈ 85.
- **Branching:** Action ≤10, hour ≤13, Tick 2.
- **Action ids:** 28 in total: 7 Set values, Recall, Loupe, Hold, 16 hours and 2 Ticks.
- **Playout cost:** about 1–2 ms in Python.
- **Record size:** about 2,000 tokens per game.

## Risks
- Tick choices may often be trivial when both hours are empty. Testing may justify Tick 1–3 on a larger dial.
- The escalation value k may need a cap (around 6) if rare long chains decide too many games.
- The komi needs tuning.
- Recall can enable stalling, which the fixed turn bound limits.
- The capping plan may dominate if Loupes are too strong; the count can be reduced to 2.

## Mechanics tags
hidden-value redirection, escalating chain scoring, visible ownership / hidden values, tempo track with skip control, peeking, recall, counter-intuitive skill curve, endgame denial
