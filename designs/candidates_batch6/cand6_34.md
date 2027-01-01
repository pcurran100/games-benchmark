# Summit Charters

## Pitch (2 sentences)
Two canal companies cut reaches across a shared ridge of wharves. Each company also holds a secret hand of shipping charters drawn from identical decks; every cargo follows a shortest route and pays tolls to whoever owns the reaches it uses, so the questions are which corridor to build, which reaches to own, and when to cash a hidden charter before the rival builds into its path.

## Components
- A 5×4 grid of 20 wharves, with printed elevations. 31 reaches join orthogonal neighbours.
- 8 towns.
- Per player: 16 markers and an identical 12-card Charter deck.
- A score track.

## Rules
**Map.** Columns 1–5, rows a–d. Elevations:

| | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| a | 0 | 0 | 1 | 2 | 2 |
| b | 0 | 1 | 1 | 2 | 1 |
| c | 1 | 1 | 2 | 1 | 1 |
| d | 1 | 2 | 2 | 1 | 0 |

- A reach whose two ends differ in elevation is **Locked** (17 reaches). Every other reach is **Level** (14 reaches).
- Towns: A=a1, B=a3, C=a5, D=c2, E=c4, F=d1, G=d3, H=d5.

**Charters (each deck; value in brackets):** A–C(4), F–H(4), A–H(7), C–F(7), B–G(3), D–E(2), A–G(5), C–G(5), B–F(5), B–H(5), D–H(4), E–F(4).

**Setup.**
- Each player shuffles their own deck and secretly draws 3 cards.
- North moves first. South starts with 2 points.
- Seats alternate between games of a match.

**Turns.** Players alternate for 20 turns each (40 turns in total). On your turn, take exactly one action:

1. **Dig.** Take an empty reach that touches a town, or touches a wharf at the end of one of your own reaches.
   - A Level reach costs 1 marker. A Locked reach costs 2 markers.
   - You own that reach.
2. **Ship.** Reveal a hand charter whose two towns are connected by reaches (any owners).
   - The cargo travels a route with the fewest reaches.
   - If several such routes exist, you choose the route one reach at a time. Each reach you pick must keep the route shortest.
   - **Tolls:** every Level reach on the route pays its owner 1 point. Every Locked reach pays its owner 2 points.
   - **Run bonus:** each maximal run of 2 or more consecutive reaches with the same owner pays that owner +1.
   - You score the charter's value. Then discard the charter face-up.
   - Look at the top two cards of your deck. Keep one, and put the other on the bottom face-down. If only one card remains, take it.
3. **Re-survey.** Put one hand charter face-down on the bottom of your deck, then draw the top card.
   - Legal only if your deck is not empty.

**Pass** is legal only when no other action is.

**Observations.** All digs, ships, routes, tolls, discards and re-surveys are public. A public re-survey line does not name the card. You alone see the cards you draw, keep or bury.

**End.** The game ends after turn 40.
- The higher score wins.
- If scores are tied, the player with more total charter value shipped wins.
- If that is also tied, the game is a draw.

## Hidden information and chance
**What each player hides.** Each player's hidden items are their 3-card hand and the order of their own deck. Both decks hold the same 12 charters, so each player always knows the rival's *unshipped pool*. The hand is some 3 of those cards. Information arrives only as a by-product of actions that have their own mechanical value:
- digs point toward charters;
- ships reveal charters exactly;
- re-surveys reveal dissatisfaction with the hand.

**What chance decides.** Chance sits only in shuffles and draws. It decides which shipments a player can make, and when. It does not decide who owns the reaches those shipments pay. Over a game each player sees most of the same 12 charters. The keep-1-of-2 rule and re-surveys further dampen draw luck.

## Why it is strategically deep
**Tolls depend on forced routes.** A reach pays only when every shortest route between two towns must use it. When routes tie, the shipper picks the route that avoids the rival's reaches. Owning a reach is therefore worth nothing until the geometry forces traffic onto it.

**Building can help the rival.**
- Every connection you finish is usable by both players.
- Completing a link can hand the rival a 7-point bonus.
- A shortcut can turn the rival's forced corridor into a tie that bypasses your reaches.

**Tempo.**
- Dig and Ship are separate turns, so there is always a rival move between finishing a route and cashing it.
- Holding a charter lets you build more of its route yourself first.
- Holding also risks the rival claiming the missing reach, or creating a shorter route through their own reaches.

**Material.** Markers are scarce: 32 markers against 48 needed to fill the board. Locked reaches pay double per traffic slot but cost double markers. Run bonuses reward contiguous trunks; choke points reward scattering.

## Competing plans and room for creativity
**Plans.**
1. **Trunk line.** Build a contiguous east–west or north–south spine through the centre (c2–c4, b3). The long charters (A–H, C–F, B–F, B–H) of *both* players are forced along it, collecting run bonuses.
2. **Town gates.** Seize forced access reaches at busy towns:
   - F and H each appear in 4 charters per deck, up to 8 shipments each.
   - Corners have only two reaches, so taking both makes every shipment to that town pay you.
3. **Charter hauler.** Build exactly the routes of your hand and ship quickly for the face values. Re-survey to keep the hand geographically coherent.
4. **Late surge.** Bank markers and hold charters. In the last 4–6 turns, dig the shortcuts that re-route traffic onto your reaches, then cash out when the rival has too few turns left to answer.

**Typical open positions.**
- **Turn 7.** Two moves are about equally good: a Locked gate at F (d1–c1) that pays on future traffic, or a Level reach extending your trunk toward E that earns a run bonus and ambiguity. Digging the gate reveals interest in F charters; digging the trunk reaches costs nothing in information.
- **Holding A–G with its route 80% yours.**
  - Ship now and bank about 11 points.
  - Or dig the last free reach first, worth about +3 more. That is right only if the rival's visible digs show no charter that wants that reach.
- **Mid-game choke point.** Re-surveying a hand charter whose corridor the rival has seized competes with taking a contested Locked reach. A dead charter costs nothing unless dumped, but the reach may be gone next turn.

**Where strong players deviate.**
- Finish a connection for the rival on purpose when the forced route is mostly yours. Their bonus is then smaller than your tolls.
- Leave one corner reach to the rival so that your opposite reach becomes the tie-break loser. The shipper then cannot avoid your *other* reach.

## What a strategy book would say
1. **"Take Locked town gates at F and H early."** This is wrong when the town's other reaches give an equally short detour. Shippers then route around your gate, and a Level trunk reach was better.
2. **"Never complete a link unless you hold its charter."** This is wrong when the rival's forced route runs through a run of your reaches. Your tolls plus the run bonus can then exceed their face value plus their tolls.
3. **"Ship long charters late, short charters early."** This is wrong when the rival's digs show they are one reach from a shortcut that turns your forced route into a tie. Ship immediately.
4. **"A Locked reach is worth the second marker."** This is wrong in the last third of the game if markers are short. It is also wrong on segments where ties exist, because double toll on traffic that avoids you is still zero.
5. **"Dig ambiguously, choosing reaches that serve several of your charters."** This is wrong when racing a known rival charter for its single forced reach. Speed then beats concealment.
6. **"Re-survey only dead charters."** This is wrong in the endgame. Burying a live but slow charter for a chance at an already-connected one gains tempo.
7. **"Read the rival's hand from their last three digs."** This is wrong against players who build trunks. Their digs reflect traffic, not hand. Weight digs near towns more than central digs.

## Learnable structure
**First-time mistakes.**
- Building reaches that tie-routes avoid.
- Completing links that pay the rival more than themselves.
- Hoarding charters until the rival claims the last reach.
- Ignoring that both decks are identical, so the rival's unshipped pool is public.

**What 3–10 games teach.**
- Forced-route geometry, including corner towns.
- Traffic counts per town, such as F and H being the busiest.
- The 2-turn window between finishing a route and shipping it.
- Hand inference from dig patterns.

These lessons are about the fixed map and the fixed decks, not about one deal, so they transfer to every later game.

**Records.** A record is about 70 one-line events, roughly 1.5k tokens. Shipments list routes and tolls, so a reader can see which reaches earned, which were avoided, and when each charter was cashed.

**Exploitable habits.**
- A scripted opponent that digs shortest paths toward its hand, or ships the moment a link connects, is readable from records.
- Pre-claiming its single forced reaches should give a clear gain, which I estimate at +0.15 or more.

## Reference player and the value of information
**Recommended player: IS-MCTS with a behaviour-aware sampler.**
- A uniform sampler over the rival's 3-of-unshipped hand is exact for a policy that ignores card labels, but it wastes the dig signal.
- The behaviour-aware version weights each candidate hand (at most 220 subsets) by exp(β·affinity). Affinity counts the rival's digs that lie on some shortest grid path for each charter.

**How information pays off for search.** No information is purchased. Its value appears in mechanics that search can see:
- a correctly sampled rival hand makes claiming that hand's forced reach show up as future tolls in rollouts;
- shipping before a sampled rival shortcut shows up as a better route.

Search still undervalues concealment through ambiguous digs. That is a known gap a strong human-style player can exploit, which is good for the creativity track.

## Tracks served
- **Creativity, 4/5.** Several plans (trunk, gates, haul, surge) stay viable, timing is flexible, and the book's principles have geometric exceptions.
- **Learning, 4/5.** The map, decks and traffic are fixed, so lessons transfer. Readable habits make opponent exploitation possible.
- **Memory, 1/5.** No natural long form. The relevant history is short and fully public apart from hands.

## Seat balance
- North gets first pick of the gates.
- South has the final turn, which is a last unanswerable ship, plus 2 starting points.
- The compensation should be tuned within 1–3 points to reach 40–60%. Seats alternate across matches.

## Why simple play loses
- **Greedy one-move play:**
  - Digs earn nothing immediately, so greedy play ships the moment anything connects.
  - It forfeits building-before-shipping, completes links for the rival, and ignores forced-route geometry.
  - I expect it to score well under 35%.
- **Random and first-legal play** scatter markers onto tie routes that never get paid.

## Closest existing games and how this differs
**Ticket to Ride (route claiming, hidden destination tickets).**
- Here there are no card sets.
- Charters score by *shipping* over anyone's reaches, so a completed route is shared.
- Income is tolls on forced shortest routes, paid to whoever owns each reach.
- Shipping is a timed commitment that can enrich the rival.
- Decks are identical, so the rival's hand is a known pool minus 3 hidden cards.

**Age of Steam / Railways of the World (deliveries paying link owners).**
- There are no goods cubes, auctions or shares.
- Demand is hidden in hands rather than shown on the board.
- Routes are forced to be shortest.
- Run bonuses replace link scoring.

**Brass (canal era).** Here there are no industries or economy, only network geometry and tempo.

**Benchmark list.**
- Firn Line and Glacier March claim edges over *hidden terrain*; here terrain is public and demand is hidden.
- Mirror Locks, Crevasse & Splay and Monsoon Forwards (public contracts, hidden fulfilment) have different core loops.

## Determinization sampler
For the observer, sample three things:
1. **Rival's hand:** choose 3 of the rival's unshipped, undiscarded charters. Under a label-blind model this is uniform and exact; otherwise use affinity weights.
2. **Rival's deck:** the rest of their unshipped pool, in random order. Keep the publicly known *count* of cards they have buried at the bottom.
3. **Own deck:** shuffle the unknown top part and keep your own known buried cards in their sequence at the bottom.

This needs no rejection sampling and runs in O(12).

## Size estimate
- **Decisions per game:** about 40 turns, plus about 12 keep choices, plus about 8–15 nontrivial route steps, giving roughly 60–70. Route steps with equivalent options are auto-skipped.
- **Branching:** 2–25. The opening has 22 town reaches plus up to 3 re-surveys. If more than 25 options exist, Dig splits into wharf then direction.
- **Distinct action ids (72):**

| Action | Ids |
|---|---|
| Dig (one per reach) | 31 |
| Ship (one per charter) | 12 |
| Keep (one per charter) | 12 |
| Re-survey (one per charter) | 12 |
| Route direction | 4 |
| Pass | 1 |

- **Playout cost:** about 1–2 ms, using BFS on 20 nodes.
- **Record size:** about 1.5k tokens.

## Risks
- **Opening rush:** the race for corner gates could become a solved opening. If so, randomize town placement among a few fixed maps.
- **Route-step decisions** may not always matter. Auto-skip steps whose options give identical toll splits.
- **Toll and bonus scale** needs tuning so that shipping a rival-owned route is sometimes wrong, but not always.
- **Hand-inference strength** depends on β in the affinity sampler.
- **Branching may exceed 25** mid-game; this is handled by the two-step dig.
- **Draw luck** with high-value connected charters late; this is mitigated by keep-1-of-2.

## Mechanics tags
Network building; shortest-path routing; tolls; hidden hand from identical decks; tempo of commitment; route choice; choke points; inference from public actions.
