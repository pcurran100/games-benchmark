# Fogbar Pilots

## Pitch
Pilot cutters run out through harbour fog to meet incoming ships. Each ship lies at a depth that is the sum of two hidden tiles, one held by each player, and the deepest cutter that has not overshot the ship earns the pilot fee. Every tide is three small push-your-luck contests run at once, and a rival's nerve shows plainly in the record.

## Components
- Board with three lanes (North, Middle, South). Each lane has bands 1–7, counted seaward from the harbour.
- Per player: two cutters (A and B) and a fuel track starting at 40.
- Lane tiles valued 0–3, drawn uniformly (in effect a d4 roll).
- A Mail Packet marker.
- Score track.

## Rules
**Setup.** All cutters start in harbour. The game lasts 8 tides. Player 1 takes the first action in odd tides and Player 2 in even tides.

**Tide start (chance).**
1. A d3 decides which lane carries the Mail Packet. This is public.
2. Each player privately draws one tile (0–3) for each lane.
3. The ship's depth in lane L is **D_L = 1 + P1's tile + P2's tile**, so it ranges from 1 to 7.
4. You see only your own three tiles.

**Turns.** Starting with the tide's first player, players alternate taking one action each. A player who has Held is skipped. You may not take an action whose fuel cost you cannot pay.
- **Launch X to L** (1 fuel): cutter X, currently in harbour and not fouled, enters lane L at band 1.
- **Advance X** (1 fuel): X moves one band seaward. Band 7 is the maximum.
- **Cross X** (1 fuel): X moves to an adjacent lane (North–Middle or Middle–South) at the same band.
- **Sound X** (2 fuel; at most once per player per tide): you privately learn whether D of X's lane is *less than*, *equal to*, or *greater than* X's band. Your opponent sees that you sounded and where, but not the result.
- **Hold**: you take no further actions this tide. You must Hold if you have no other legal action.

The tide ends when both players have Held.

**Resolution.**
1. Reveal all tiles.
2. Any cutter whose band is greater than its lane's D has **overshot**. It scores nothing and is **fouled**, meaning it may not Launch next tide.
3. In each lane, among cutters at a band no greater than D, the deepest scores points equal to its band. The score is doubled in the Packet lane.
4. If opposing cutters tie on band, the one that reached that band *in that lane* first wins.
5. A player's second cutter in the same lane adds nothing.
6. All cutters return to harbour.

**End.** After tide 8 the higher score wins. If scores are tied, the player with more fuel left wins. If that is also tied, the game is a draw.

**Observations.** Every action is one public event line, for example "P2 advances B to North 4" or "P1 sounds with A in South 3". The single private exception is your own sounding result, for example "Your sounding: ship is deeper than band 3". Each resolution is one line, for example "Tide 3 North: D=5 (P1 2, P2 2); P2-B scores 4; P1-A overshot, fouled".

**Bound.** Every non-Hold action costs fuel. Each player therefore makes at most 40 + 8 = 48 decisions, for a game maximum of 96.

## Hidden information and chance
- **Hidden.** Each player knows their own three tiles per tide and their own sounding results.
- **Uncovered gradually** in three ways:
  - Opponents' movements leak their tiles. Deep, fast runs suggest high tiles.
  - Soundings leak through what the sounder does next.
  - Every tide ends with a full reveal, so the game record pairs each private tile with the behaviour it produced.
- **What chance decides.** Chance sets each tile and the Packet lane, which means it decides *what each player knows*. Both players contest the same depths. Across 8 tides × 3 lanes (24 depths), luck averages out.
- **What decides the winner.** Results come from inference, fuel allocation, and nerve.
- **How much the hidden tiles matter.** Seeing the opponent's tiles tells you every D exactly. That removes all overshoot risk and every bluff, which is a large edge.

## Why it is strategically deep
- **Exposure to your own information.** Your tile t guarantees D ≥ 1+t. The opponent's tile shifts D by up to 3, and your only window onto it is their behaviour.
- **Three interacting currencies:**
  - Fuel: about 5 per tide on average, which is scarce.
  - Fouling: an overshoot costs you half your fleet for the next tide.
  - Tempo: Holding first lets the opponent beat your band at leisure. Delaying, however, costs fuel, because there is no free pass. This creates a war of attrition over who commits last.
- **Ordering trade-off.** The tie-break rewards arriving first. Moving second rewards information.
- **Fuel as a signal.** Soundings are expensive, and the bluff value of moving after a sounding is often worth more than the information itself.
- **Long-horizon effects.** Fouls and fuel carry across tides. Reading the opponent depends on the accumulated record.

## Competing plans and room for creativity
**Viable plans:**
1. **Fee farmer.** Put cutters in two lanes the opponent avoids. Stop at 1+t or 2+t. This is low variance, fuel-efficient, and steady.
2. **Packet hunter.** Spend little in ordinary tides and pour fuel and soundings into the doubled lane. Stacking two cutters (shallow insurance plus a deep runner) is useful here.
3. **Harrier / foul-baiter.** Shadow the opponent's cutter one band deeper whenever your tile is high. The aim is to provoke a reply that overshoots, fouling them and giving you a cheap next tide.
4. **Late burner.** Concede early tides cheaply, then outspend a fuel-poor opponent in tides 6–8.

**Typical open positions:**
- *Packet lane, tile 2, opponent's cutter at Packet 3, you in harbour with fuel to spare.*
  - Launching into the Packet lane and racing to 4 is roughly as good as launching into an empty lane with tile 3 and farming a safe 4.
  - Sounding is clearly bad, since you have no cutter in the lane yet.
- *Opponent has just sounded at band 3 and paused.*
  - Crossing to dodge their likely "deeper" read is about as good as advancing to 4 to test them.
  - Holding immediately is clearly bad.
- *Tide 8.* Fouling no longer matters, so the usual caution flips. Deep pushes with both cutters in separate lanes compete with a stacked Packet assault.

**Where strong players deviate:**
- They advance past their safe depth when the opponent's Hold already reveals a ceiling.
- They let an opponent's packet run go uncontested to set up a crippling foul.
- They cross out of a lane they have just "claimed" in order to sell a bluff.

## What a strategy book would say
1. **Stop at 1+t+1 when contested and 1+t when alone.**
   - *Wrong when* the opponent's revealed habits or soundings imply a low tile. Then even 1+t is the only sensible stop.
   - *Wrong when* the opponent has Held shallow. Then you only need to reach one band beyond them.
2. **Never risk both cutters past safe depth. A double foul loses the next tide.**
   - *Wrong in tide 8*, where fouling is free.
   - *Wrong when* the opponent is nearly out of fuel, so next tide is cheap anyway.
3. **Sound only in contested lanes.**
   - *Wrong when* an uncontested Packet lane with t=3 makes a sounding at 5 worth up to 12 points.
4. **Follow rather than lead. The second mover sees more.**
   - *Wrong* with a high tile in the Packet lane: arriving first wins ties and denies the band.
5. **Budget about 5 fuel per tide.**
   - *Wrong* right after the opponent is fouled. Spend heavily in lanes their one remaining cutter cannot cover.
6. **Treat a fast deep run as a high tile.**
   - *Wrong* against confirmed bluffers.
   - *Wrong when* your own tile already caps their plausible depth.
7. **Hold last.**
   - *Wrong when* staying out burns fuel you need for the Packet in later tides.

## Exploitable opponent styles
1. **Timid stopper.** Always Holds at or below 1+t.
   - *In the record:* final bands never exceed its revealed tile + 1, and it has zero overshoots.
   - *Exploit:* contest its lanes and stop exactly one band deeper whenever your own tile makes that plausibly safe. Treat its deep cutters as near-certain information.
   - *Gain:* about +25–35% points per tide, and most contested ships.
2. **Habitual bluffer.** Runs fast and deep in the Packet lane even with tiles 0–1.
   - *In the record:* early runs to band 5 or deeper followed by reveals of low tiles; overshoot rate around 40%.
   - *Exploit:* never chase it. Sit at your safe depth beneath it, collect the ship when it overshoots, and punish the fouled tide that follows.
   - *Gain:* roughly one Packet ship plus one extra ship every three tides.
3. **Lane-loyal.** Never surrenders a lane it entered, and always re-advances to beat you.
   - *In the record:* it replies "Advance" every time you pass it in its lane, regardless of tile.
   - *Exploit:* when your tile shows D is shallow, step one band past it. It follows into an overshoot. Otherwise take the other lanes unopposed.
   - *Gain:* repeated fouls, worth around 15–20 points per game.
4. **Honest sounder.** Always advances after "deeper" and Holds after "equal" or "shallower".
   - *In the record:* the action after each sounding matches the revealed D every time.
   - *Exploit:* read its sounding result off its next move. In effect, you see its information for 2 of its fuel.
5. **Panics when behind.** Trailing after tide 5, it pushes both cutters deep.
   - *In the record:* final bands jump by about 2 when it trails.
   - *Exploit:* hold safe and let it overshoot.
   - *Gain:* converts close games into wins.
6. **Front-loaded spender.** Uses about 7 fuel per tide early and is dry by tide 6.
   - *Exploit:* concede cheaply early and dominate the late tides.

**Why balanced play resists a fixed counter-strategy:**
- A calibrated player mixes its stop depth according to the posterior over D.
- It bluffs at a rate that keeps the opponent's following indifferent.
- It randomises behaviour after soundings.
- Any fixed counter (always chase, never chase, always shadow by one band) concedes either ships or fouls to it.

## Seat balance
- The first action alternates each tide, so each player starts four tides.
- Starting gives the arrival tie-break. Moving second gives information and the last Hold.
- **Tuning knobs**, applied only if self-play falls outside 45–55%:
  - give the tide-8 second mover 1 extra fuel, or
  - switch the tie-break to "later arrival".
- The final tie-breaks (fuel left, then draw) rarely decide a game.

## Why simple play loses
- **Random play** overshoots constantly, fouls its cutters, and wastes fuel on crosses.
- **First-legal-move play** launches A into North every tide, which makes it trivially shadowed.
- **Greedy one-step play** maximises immediate expected fee. It ignores fuel and fouling, so it burns out by tide 5. It never bluffs, never infers anything from the opponent's moves, and Holds at the wrong time in the attrition.
- Strong search exploits all three. Each should score well under 35%.

## Closest existing games and how this differs
- **Liar's Dice.** Shares the structure of a hidden sum where each player sees their own part. Fogbar Pilots has no bids, claims, or challenges. Information leaks through spatial commitment, and overshooting is punished by the board itself.
- **The Price Is Right / blackjack.** Shares "closest without going over". Here the target is jointly hidden, contested sequentially across three lanes, and constrained by fuel economy and fouls that carry across tides.
- **Can't Stop / Incan Gold.** Share push-your-luck. Here risk comes from a rival's private information rather than from dice, and there is direct interaction through tie-breaks, crossing, and Hold timing.

## Determinization sampler
- **What is hidden.** Past tides are fully revealed. Only the current tide's opponent tiles are hidden: three values, each 0–3, independent by lane.
- **Constraints.** For each lane, filter out tile values that contradict my sounding result. The result fixes D relative to the band, and D = 1 + mine + theirs. Sample uniformly from the values that remain.
- **Opponent's soundings.** Their results are then computed deterministically from the sampled tiles.
- **Exactness.** The sampler is exact over states, with at most 4³ = 64 cases. It can optionally be weighted by an opponent-action likelihood model.

## Size estimate
- **Decisions per game:** typically about 80 player decisions, hard maximum 96.
- **Chance nodes:** 7 per tide.
- **Branching:** 2–9 options per decision, typically 4–6.
- **Action ids:** 15 player actions (Launch ×6, Advance ×2, Cross ×4, Sound ×2, Hold) plus 7 chance outcomes, about 22 in total.
- **Playout cost:** about 150 steps of trivial state updates, roughly 0.5 ms in Python.

## Risks
- **Sounding too strong.** Mitigations: raise the cost to 3, or restrict the result to "deeper or not".
- **Low branching** may limit the share of open positions. Crossing and two-cutter allocation are the main defences.
- **Attrition stalemates over Hold.** Fuel cost bounds them, but there is a risk that "Hold last" becomes dominant.
- **Tie-break frequency.** Ties on band are common in contested lanes, so the arrival rule must be tested.
- **D distribution.** It is triangular with mode 4. Extreme depths could swing the Packet lane.

## Mechanics tags
push-your-luck; split hidden information (joint sum); sequential commitment; bluffing by movement; private probing; resource budgeting; cross-round penalties; multi-lane contests; opponent modeling
