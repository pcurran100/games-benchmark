# Firn Line

## Pitch (2 sentences)
Two survey teams run rope lines across a glacier riddled with hidden snow-bridged crevasses, racing to connect survey beacons back to their camps while each team knows only a few patches of safe ice. Overnight snow then buries every rope and crevasse, and the second expedition crosses the same glacier along new routes, so only what you remember from the first one keeps you out of the holes.

## Components
- A 5x5 grid of stations (r,c), r,c in 0..4, with 40 edges (20 horizontal + 20 vertical).
- **Mirror:** station (r,c) mirrors to (4-r,4-c). Each edge and its mirror edge form a **pair** (20 pairs, no edge is its own mirror). The 4 **corner pairs** (the 8 edges touching a corner station) are always Firm and known to everyone. The other 16 pairs are hidden.
- Hidden grade per non-corner pair: 5 Hollow, 11 Firm (both edges of a pair share the grade, so the glacier is symmetric and fair).
- Per player per round: 14 rope, 2 or 3 probes. Camp markers, beacon markers (values), flags.

## Rules
**Setup.** Randomly choose 5 of the 16 non-corner pairs to be Hollow. Each player privately learns the grades of 3 random non-corner pairs (dealt independently, so they may overlap).

**Two rounds.**
- Round 1: P1 camp (0,0), P2 camp (4,4). Beacons: (2,2)=5; (0,4),(4,0)=4; (1,3),(3,1)=3; (1,2),(3,2)=2. P1 moves first.
- Round 2: the board is cleared (ropes, collapses and flags removed; grades unchanged). P1 camp (0,4), P2 camp (4,0). Beacons: (2,2)=6; (0,0),(4,4)=4; (1,1),(3,3)=3; (2,1),(2,3)=2. P2 moves first. Before it starts, each player privately learns the grades of 2 more random non-corner pairs that were not revealed in round 1 and that player does not already know (fewer if fewer exist).
- Each round each player gets 14 rope and 2 probes. The player who moves second that round gets 3 probes.

**Turn.** Players alternate. Choose one:
- **Rope** (spend 1 rope): pick an intact, unclaimed edge. One endpoint must be your camp, a beacon, or an endpoint of one of your ropes. It must not touch the opponent's camp. Its grade is revealed to both players. *Firm:* you claim it. *Hollow:* the edge and its mirror both collapse and are unusable for the rest of the round.
- **Probe** (spend 1 probe): name a non-corner pair whose two edges are both intact and unclaimed. You privately learn its grade. The opponent sees which pair you named.
- **Pass.** A pass is forced if you have no other legal action.

**Flags.** After you claim an edge, every unflagged beacon now connected to your camp through your own ropes gets your flag. Flags last until the round ends.

**Round end.** A round ends as soon as all 7 beacons are flagged, or after two consecutive passes.

**Scoring and end.** Your round score is the total value of your flagged beacons. After round 2 the higher combined score wins. On a tie, the player with more unused rope over both rounds wins. If that is also tied, the game is a draw.

**Information.** Public: every action, including probe targets; revealed grades; ropes; collapses; flags; resource counts. Private: your own survey and probe results. In round 2 the board shows only round-2 events.

**Bound.** Each non-pass action spends a resource (at most 33 per round), and two consecutive passes end the round. So a round lasts at most 67 turns and the game at most 134.

## Hidden information and chance
- **Hidden from both:** the grades of non-corner pairs that nobody has surveyed, probed or revealed yet.
- **Hidden from the opponent:** which pairs you were dealt in each survey (3 at the start, 2 before round 2), their grades, and the results of your probes. The opponent sees only which pairs you probed.
- **What chance decides:** which 5 pairs are Hollow, and which pairs each player learns for free. Because the grades come in mirror pairs and the beacon layouts are symmetric, both teams always face equally treacherous terrain. Chance only decides *who knows what*. The free survey is small (3+2 of 16 pairs), and each player also gets 4-6 probes, so the information edge from luck is modest and can be partly bought back.
- **How grades come out:** gradually, one rope attempt at a time, during play. Every claimed edge proves its mirror Firm. Every collapse proves a pair Hollow. Nothing is resolved in a final reveal. The score comes from a long series of racing and blocking decisions.

## Why it is strategically deep
- **Speed vs. safety.** A Rope on an unknown edge fails about 1 time in 3. A failure costs a turn and a rope in a tempo race for beacons. Probing is safe but also costs a turn. Choosing between gambling, probing and detouring along known-Firm ice is a constant judgment call, and it depends on how close the race is.
- **Networks, not nodes.** Beacons score only once they are linked to camp, and flags go to whoever links first. Ropes may start at any beacon, so strong play builds remote segments near beacons. It then links them with one edge that flags several beacons at once. Remote segments also give two alternative linking edges (double threats), and the opponent tries to cut the gaps by claiming them first. Edges are exclusive but stations are shared, so blocking means owning chokepoint edges. Collapses create natural walls, and knowing in advance where the walls are tells you where blocking is unnecessary and where it is essential.
- **Collapse is shared.** A failed attempt also destroys the mirror edge, which may sit on the opponent's side. Each player's private knowledge therefore matters to both. A pair you know is Hollow near the opponent's route is a trap: leave it, and spend nothing on blocking there.
- **Copying is an option, not a strategy.** Each claimed edge proves its mirror safe, so following the opponent's footsteps is always safe. But mirrored play concedes the self-symmetric center beacon (5 and 6 points) and wastes your own knowledge, so it is one plan among several.
- **Inference and signalling.** Probe targets are public. If a player probes a pair and then routes around it, that pair is probably Hollow. If they rope straight across unknown-looking ice at a distance, they probably surveyed it. Players can bluff: probe a Firm pair and avoid it for a while to scare the opponent off a corridor, then take it later.
- **No dominant plan.** Players can contest the center, sweep the two near beacons, take the far corners, or save rope for the tiebreak. Which is best depends on hidden terrain and on what the opponent appears to know. Greedy shortest-path play walks into Hollows, gets forked by remote segments and never blocks, so it is clearly exploitable.
- **Seat balance.** The start player alternates between rounds. The second mover gets an extra probe each round. Round totals are 23 and 24 (47 in all), so a game in which every beacon is flagged cannot tie.

## What a player must remember
- **Round-1 reveals once round 2 starts.** This is the biggest item. Every pair proven Firm (each claimed edge) or Hollow (each collapse) in round 1 is wiped from the board. The round-2 position shows a clean grid. A player who remembers can route along proven-Firm corridors and step around the 2-4 Hollow pairs usually exposed in round 1. A player who forgets re-attempts known Hollows: each costs a turn and a rope, and usually a 3-6 point beacon race. We estimate this alone drops a player from about 50% to about 25-30% wins against an equal opponent.
- **Your own private knowledge.** Your 3 round-1 survey pairs, your 2 round-2 survey pairs and your probe results are shown once and never appear on the board. Late in round 1 and throughout round 2 they decide which unknown-looking edges are safe.
- **The opponent's probe targets and what they did next.** The board never shows probes. A probed pair the opponent then avoided is probably Hollow, and you can share that knowledge without paying a probe. A probed pair they later roped is Firm, and the board shows that anyway.
- **The opponent's early, confident remote ropes.** Unknown edges they roped without probing suggest which pairs they were dealt in a survey. That tells you which of your own known pairs they also know, and so which of your traps they will not fall into.
- **Counting Hollows.** Exactly 5 pairs are Hollow. Tallying the Hollows found across both rounds (plus your own private knowledge) gives the true risk of each remaining unknown edge. Late in round 2 this is often "the last Hollow must be one of these two pairs", which no current position shows.
- **Unused rope from round 1** (the tiebreak) and whether that round's beacons split evenly, which decides how much risk round 2 calls for.

## Closest existing game and how this differs
The closest game is **Ticket to Ride**, mixed with a little of **Bridg-it/Twixt**. Players claim exclusive edges on a graph to link nodes, and blocking chokepoints matters. Firn Line differs in several ways:
- There are no cards, colors or hand-set collection. Any edge can be claimed by spending one generic rope.
- The hidden information is *the graph itself* (which edges exist). It is mirror-symmetric and is learned by surveys, private probes and public failed attempts. There are no secret destination goals.
- Claiming an edge publicly proves another edge safe. A failure destroys an edge on both sides of the board.
- The same hidden graph is replayed in a second round on a rotated layout with the board wiped, so knowledge from earlier in the game carries over into a new geometry.

Unlike Bridg-it/Twixt, the goal is not a side-to-side crossing but first-to-link scoring of valued beacons, with remote anchoring at beacons. It is not Minesweeper or Battleship: nobody hides anything, there is no shooting at an opponent's layout, and the dangerous squares are shared terrain that both players race across.

## Determinization sampler
Hidden variables:
- H: the 5 Hollow pairs among the 16.
- S1: the opponent's 3 round-1 survey pairs.
- S2: the opponent's round-2 survey pairs.

Opponent probe *results* follow from H, so they need no separate sampling.

1. **Sample H.** Enumerate all C(16,5) = 4368 subsets. Keep those consistent with every public reveal (pairs proven Firm by a claim or Hollow by a collapse, in both rounds) and with your own survey and probe results. Sample uniformly from the survivors. Optionally weight each by a soft likelihood of the opponent's behaviour, e.g. lower weight if the opponent roped an edge that would be Hollow in this H.
2. **Sample S1.** Take a uniform 3-subset of the 16 non-corner pairs (independent of your own survey).
3. **Sample S2.** Take a uniform draw of up to 2 pairs from the non-corner pairs that were not publicly revealed in round 1 and are not in S1 or the opponent's round-1 probe targets.

S1 and S2 have no hard constraints beyond this, because probing an already-known pair is legal (just wasteful). Rejection is never needed for S1/S2. It is needed for H only when enumerating, which is exact and cheap.

## Size estimate
- **Decisions:** about 28-38 per round (11-14 ropes plus 2-3 probes per player, a few passes), so **about 60-75 per game**. The hard cap is 134.
- **Branching:** Rope options are 8-25 (edges anchored at camp, beacons or own ropes). Probe options are up to 16 early and fewer later. Pass is 1. Typical total is 12-30, often 15-20 after excluding plainly redundant probes.
- **Distinct action ids:** 57 (40 Rope-edge ids, 16 Probe-pair ids, 1 Pass).
- **State:** grades (16 bits), edge status (40 x 4 states), flags, resource counters, and each player's known-pair set. This is small and fine for MCTS.

## Mechanics tags
network-territory, edge-claiming, hidden-terrain, private-survey, probing, deduction, inference-from-behaviour, tempo-race, blocking, double-threats, mirror-symmetry, multi-round-memory
