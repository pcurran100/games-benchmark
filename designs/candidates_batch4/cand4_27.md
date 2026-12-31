# Catchnet

## Pitch (2 sentences)
A night mail train circles a ring of lineside stations. Each sorter hangs a face-down pouch that the trackside apparatus snatches when the *opponent* stops the train, so each player picks stops to collect mail while dodging, or deliberately feeding, a pouch whose contents they can only infer.

## Components
- 12 station tiles, 3 each of Red, Blue, Green and Gold. They form a ring numbered 1–12 clockwise.
- 48 letter cards, 12 of each colour.
- One train pawn and one speed dial showing 1, 2 or 3.
- Per player: a pouch (a face-down stack holding at most 4 letters) and a score track.

## Rules
**Setup.** Shuffle the station tiles and lay them in a ring, numbered 1–12 clockwise. Shuffle the letters and place one face-up on each station; this is the station's *pile*. Deal 4 letters to the first player and 5 to the second as private hands. Put the train on Station 12 and set speed to 2. Pouches start empty. The first player alternates between games.

**Turns.** Players alternate for 24 turns (12 each), then the Terminus. On your turn, do these steps in order:

1. **Run** (one decision). Choose a new speed within 1 of the current speed (range 1–3), and choose a collection source: *Pile* (legal only if the destination pile is non-empty) or *Draw*. The train moves that many stations clockwise and stops.
2. **Drop.** Every letter in your **opponent's** pouch that matches the stop's colour is delivered. The opponent scores by the number k of letters delivered: 1, 3, 6 or 10 points for k = 1–4. Delivered letters go face-up to the discard pile.
3. **Collect.** *Pile*: take every letter on the stop's pile into your hand. *Draw*: take the top 2 letters of the deck. If the deck empties, shuffle the discards to form a new deck.
4. **Post** (one decision; skip if your hand is empty). Place one letter from your hand face-up on the stop's pile.
5. **Hang** (one decision). Do exactly one of the following:
   - hang nothing;
   - hang 1 or 2 letters from your hand face-down into your pouch (pouch maximum 4);
   - **strip**: return all your pouch letters to your hand.
6. **Limit.** If your hand holds more than 6 letters, post the excess one at a time onto the stop's pile.

Letters stay in a pouch until they are delivered or stripped. A pouch that has just been hung is therefore first tested on the opponent's next Run.

**Terminus.** After turn 24, the first player makes one final speed choice. The train moves, and the second player's pouch drops. There is no collect, post or hang. This gives each player exactly 12 drops.

**End and scoring.** Each letter still in a player's hand or pouch costs that player 1 point. The higher score wins. Ties go to the player holding fewer letters, and then to the second player.

**Observations.**
- *Public:* station colours, piles, train position, speed, every delivery, every posted colour, the colours of any pile taken, hand and pouch sizes, the fact that a player drew, how many letters were hung, and strips.
- *Private:* your own hand, your own pouch, and the letters you drew.

Forced single-option decisions are skipped automatically.

## Hidden information and chance
Each player's hidden schedule is their pouch: which colours will drop on the opponent's next Run, and how many. Their hand forms the pipeline for future pouches.

Information leaks in several ways:
- Hang counts are public.
- Piles taken are public.
- Every drop shows exactly how many letters of the stop's colour were in the pouch, which also proves the pouch now holds none of that colour.
- Posts reveal colours a player chose to give up.

Chance occurs only in the setup ring order (public) and in blind draws (private, 2 letters per draw). Draws change what the opponent knows far more than what the drawer holds, because the colour supply is fixed at 12 per colour and piles circulate.

## Why it is strategically deep
Every Run sets three things at once:
1. **This stop**, which determines your pickup, the opponent's drop and where your post lands.
2. **The opponent's window.** Their next stop must lie 1–2 stations ahead (speed 1), 1–3 ahead (speed 2), or 2–3 ahead (speed 3). This window is exactly where your freshly hung pouch will be tested.
3. **Which stations they can reach next**, and from there which windows they can force on you.

Adjacent same-colour stations are *hotspots*. A two-station window covering a hotspot is a guaranteed hit for that colour. Reaching a hotspot-trap position needs the train at a specific distance, and the opponent controls half the moves.

The game therefore interlocks public geometry with hidden colour inference. Triangular scoring (1/3/6/10) makes bundles worth far more than scattered letters, while mixed pouches cannot be dodged. Every stop trades your pickup quality against dodging and against the trap you leave for the next turn.

## Competing plans and room for creativity
1. **Bundler / trapper.** Build 3–4 letters of one colour quietly, through blind draws rather than public piles. Then steer the train so your Run can end at speed 1 or 3 in front of a hotspot of that colour. This plan offers high reward, a slow build, and a telegraphed geometry.
2. **Net.** Keep a mixed pouch, ideally all four colours, for a guaranteed 1–3 points every drop. It ignores dodging entirely, which frees your hangs for tempo, but it caps your ceiling.
3. **Supply control.** Take piles of the opponent's colour to starve their bundle, post their unwanted colours onto stations they must pass, and bank your own colour on piles you are geometrically likely to reach next lap.
4. **Late surge.** Stay light and hidden through mid-game, hoarding a hand of one colour. Then load 4 in the last turns, when the opponent's dodging collides with their own endgame needs. This is especially strong for the second player, who aims at the Terminus window.

**Typical open positions:**
- *Pile versus draw.* You hold 2 Gold in hand. One reachable stop has a 3-letter pile including 2 Gold, but taking it publicly brands you a Gold collector. Drawing blind from a speed-1 stop keeps the bundle hidden and sets a Gold hotspot window. Both moves are good for different reasons. A third option, speed 3 onto a stop matching the opponent's likely colour, is clearly bad.
- *Dodge, defuse or accept.* The opponent's pouch holds 2 letters, strongly suspected to be Red. You can dodge Red, or stop on Red and *defuse* them for 3 points now. Defusing beats the 10 they threaten next turn if you dodge and hand them a hotspot.
- *Hang choices.* Hanging Gold+Gold versus Gold+Blue is often close when the window you set covers one Gold and one Blue station.

**Deviations from principle:**
- A strong player sometimes runs at speed 2 with a loaded pouch. A Red–Blue–Red window leaves the opponent only the Blue station to dodge, and that station might be the one in front of your next trap.

## What a strategy book would say
1. **"End your Run at speed 1 or 3 when your pouch is loaded."** This narrows the window to two stations.
   - *Wrong when* a speed-2 window contains your colour twice. The single escape station may then be costly for the opponent: an empty pile, or a position that sets up your hotspot.
2. **"Dodge the opponent's suspected bundle colour."**
   - *Wrong when* they hold 2–3 and are still building. Defusing now for 3 points beats risking 10.
   - *Also wrong when* the dodge puts the train at a hotspot-trap distance for them.
3. **"Take any pile of 2+ letters over a blind draw."**
   - *Wrong when* the pile matches your hidden bundle. Taking it publicly reveals the plan, so draw and let the pile grow.
   - *Also wrong when* it is bait the opponent posted on a station that feeds their window.
4. **"Post your least-wanted colour."**
   - *Wrong when* the stop is one you can reliably reach next lap and the opponent cannot. Posting your own colour there banks it.
   - *Also wrong when* a feint post of your true colour mis-steers their dodging.
5. **"Hang in pairs of one colour; mixed pouches waste the triangle."**
   - *Wrong when* the opponent reads you well, or you are ahead late. An unreadable four-colour net scores every drop.
6. **"Strip letters that survived two drops."**
   - *Wrong when* the stale letters already cover the colours of upcoming hotspots. Stripping also spends your hang and announces an empty pouch.
7. **"After turn 20, avoid drawing; held letters cost 1 point each."**
   - *Wrong when* one draw can complete a 4-bundle for a forced final window. The expected gain is +6 or more against a –2 penalty.

## Seat balance
- Both players get exactly 12 drops, thanks to the Terminus.
- The first player gets initiative and a free final dodge at the Terminus, where they have no pickup to distract them.
- The second player is compensated with a 5-letter starting hand and, as the tie-breaker, wins ties.
- The start player alternates within a match.
- **Tuning knobs** if self-play leaves the 40–60% band:
  - second player's starting hand size (4–6);
  - whether the Terminus speed is the first player's choice or is locked at the current speed.

## Why simple play loses
- **Random and first-legal** players hang mismatched letters, feed hotspots to the opponent, and bleed end penalties.
- **Greedy one-step play** sees no immediate score on its own turn, because its points arrive on the opponent's Run. It therefore maximizes pickup and dodges naively. It never sets windows, it reveals bundles through piles, and it walks into hotspot traps. A strong searcher converts those traps into 6–10 point drops.
- **Skill compounds**: inference of pouch colours, window geometry two moves deep, and supply counting all add up over 12 drops. This should give a wide Elo ladder, with no single final reveal.

## Closest existing games and how this differs
- **Colt Express** (train, hidden plans). It uses simultaneous programmed action sequences. Catchnet has no programming; its hidden "schedule" is a persistent pouch tested by the *opponent's* chosen stop.
- **Tokaido / Formula D gear rules** (choosing stops on a track; speed changes limited per turn). In those games your speed constrains only you. Here each Run fixes the opponent's reachable window, so movement is a shared, alternating timing instrument that drives scoring for the other player.
- **Sushi Go dumplings** (triangular scoring). There it is simply a set-collection payoff. Here the triangle interacts with dodging and forced windows.

Catchnet has no betting, bidding, bluff-calling or simultaneous choice. Every decision is sequential and public in effect, and private only in content.

## Determinization sampler
From player P's view:
- *Unseen pool:* 48 letters minus all public letters (piles, discards) minus P's own hand and pouch.
- *Opponent's known holdings:* a known-colour multiset K, built from piles they took, with each post or delivery decremented from K when possible (otherwise it counts as consuming an unknown letter).
- *Opponent's unknown letters:* U = holding size − |K|.

**Pouch slot restrictions.** Each opponent pouch slot carries its hang time. Its allowed colours are those not matching any stop since that hang, since a matching letter would have dropped. Strips reset the pouch.

**Sampling procedure:**
1. Order pouch slots from most to least restricted.
2. Fill each slot by choosing a colour from K ∪ pool, weighted by availability and restricted to its allowed colours.
3. Fill the remaining hand: first with what remains of K, then with U-minus-used letters drawn hypergeometrically from the pool.
4. Shuffle the remaining pool into the deck.

This is exact up to uniform priors and costs O(48). Inconsistencies, which arise only when restrictions exhaust a colour, trigger a local re-draw of that slot and never whole-game rejection.

## Size estimate
- **Decisions per game:** 24 turns × about 3 decisions (Run, Post, Hang), plus occasional limit posts and the Terminus, giving about 75.
- **Branching:** Run 2–6 options, Post 1–4, Hang up to 16 (nothing, strip, 4 singles, 10 pairs). Average about 7.
- **Action ids:** 6 Run + 4 Post/limit + 16 Hang = 26 player actions, plus 4 chance outcomes (one colour per draw or setup tile).
- **Playout:** about 75 integer-state steps, roughly 0.5–1 ms in Python.

## Risks
- **Dodging could degenerate into guessing.** Mitigations: two-station windows, hotspots, and competing pickup and post motives mean dodges are usually costly, not free coin-flips.
- **The Net plan may dominate.** Tune by capping pouch size at 4 and/or scoring a lone letter at 0 when the pouch holds 4 colours.
- **Ring layouts vary in hotspot count.** Constrain setup to exactly 2 adjacent same-colour pairs, generated by a sequential constrained chance node.
- **Letter starvation or glut.** Tune the draw size (2 versus 3) and the hand limit.

## Mechanics tags
Interlocking timing windows; shared speed dial; opponent-triggered delivery; hidden persistent pouch; triangular bundle scoring; public pile circulation; inference from drop counts; ring track; set collection; endgame penalty.
