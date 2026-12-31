# Wrecklight Watch

## Pitch (2 sentences)
Rival lighthouse keepers set face-down lamps on a 4×4 archipelago. Beacons shine on their own headland, Relays throw light along the lanes, and Wreckers dim the rival's light; coasts are scored at scheduled Watches, and a strong network can douse weak enemy lamps for salvage.

## Components
- Board: 16 headlands a1–d4 in a 4×4 grid. Orthogonally adjacent headlands are linked by lanes. The grid is split into four coasts of 2×2 headlands each.
- Per player (Red, Blue): 12 lamp tiles with identical backs in the player's colour. Each player has 2 Beacons, 4 Lanterns, 4 Relays and 2 Wreckers, plus a private bag.
- One coast-order deck of 4 cards, a score track and a Watch counter.

## Rules
**Setup.** Coasts are NW {a1,b1,a2,b2}, NE {c1,d1,c2,d2}, SW {a3,b3,a4,b4} and SE {c3,d3,c4,d4}. Each player shuffles their 12 lamps into their bag and draws 3 into hand. A chance node orders the coasts π1–π4. The public Watch sequence is π1 π2 π3 π4 π3 π4 π1 π2.

**Lamps.**
- Beacon: 3 light on its own headland.
- Lantern: 2 light on its own headland.
- Relay: 0 light on its own headland, +1 light on each adjacent headland.
- Wrecker: 0 light; −1 to the opponent's light on its own headland and on each adjacent headland.

A player's **light** at headland h is the value of their lamp on h, plus the number of their Relays adjacent to h, minus the number of opponent Wreckers on or adjacent to h. Light is never below 0. Face-down lamps count fully.

**Turn order.** The game has 8 blocks of 6 turns. Odd blocks go R B R B R B; even blocks go B R B R B R. A Watch follows each block.

**On your turn, do exactly one:**
1. **Kindle.** Choose a hand lamp, then an empty headland. Place the lamp there face-down. Then draw 1 lamp from your bag, if it is not empty.
2. **Survey.** Choose a face-down opponent lamp adjacent to one of your lamps. You privately see its type. The opponent learns which headland you surveyed.
3. **Douse.** Choose an opponent lamp adjacent to one of your lamps and turn it face-up.
   - If your light there is strictly greater than the owner's light there, the lamp is removed from the game face-up and you score 1 Salvage point.
   - Otherwise it stays face-up.
   - The outcome is public.
4. **Relight.** Choose a hand lamp, then one of your lamps on the board of a different type. Swap them: the hand lamp goes onto that headland face-down, and the old lamp returns to your hand. You do not draw.

Pass is legal only when no other action is.

**Watch on coast C.** All lamps in C turn face-up. They stay face-up until relit.
- For each headland in C, the player with strictly more light scores 1.
- The player with strictly more total light over C's four headlands scores 1 more.
- The event line lists both players' light on each of the four headlands.

**Observations.** Each player sees:
- face-up lamp types, and the owner of each face-down lamp;
- their own hand and bag;
- the size of the opponent's hand and bag;
- every event line, including which headland was kindled or relit and the type of lamp a Relight returned to hand if that lamp was face-up;
- the results of their own Surveys.

**End.** The game ends after Watch 8. The higher score (Watch points plus Salvage) wins. If scores are tied, the player with more lamps on the board wins. If that is also tied, the game is a draw.

**Bound.** Exactly 48 turns, each with 1–2 decisions.

## Hidden information and chance
Each player has three hidden things:
- their hand (up to 3 lamps);
- their bag order;
- the types of their face-down lamps.

Both full sets are public, so a player always knows the *multiset* of the opponent's unseen lamps. The question is where each type is.

Chance occurs only in two places: the coast order at setup (24 outcomes) and each draw (at most 12 outcomes). So chance decides which lamps you hold when, and which coast scores first. It does not resolve any conflict. Douse outcomes and Watch results are deterministic given the board.

Information comes out gradually through five channels:
- **Watches** reveal one coast's lamps and the per-headland light totals. Those totals expose the sums of Relays and Wreckers sitting just outside the coast.
- **Surveys** give private, exact knowledge. The opponent knows that you know.
- **Douses** reveal the target publicly. Success or failure also bounds the douser's hidden Relays nearby.
- **Relights** re-hide a lamp, wiping out what was known about that headland.
- **Card counting** works because all 12 types per player are fixed.

## Why it is strategically deep
- **Local versus distant effects.** A Relay on b2 touches three coasts and lights four headlands. Its own headland, however, has 0 light, so it is easy to douse. A Beacon wins one site outright and influences nothing else.
- **Four interacting tempos:**
  - which coast scores next;
  - which coast scores again four Watches later, since every coast scores twice;
  - when your Beacons arrive from the bag;
  - when the opponent's network becomes strong enough to douse.
- **Hidden-strength deterrence.** Douse almost never beats a real Beacon. A Lantern or Relay that is believed to be a Beacon is therefore safe until it is surveyed. Surveys cost a turn and signal intent, which invites a Relight in reply.
- **Inference from public arithmetic.** Watch lines give exact light sums on border headlands. With the fixed tile counts, these support deep deductions: "c2 showed Blue light 2 with a revealed Lantern and no Wreckers nearby, so Blue has no Relay on b2 or c3."
- **No single resource dominates:**
  - Beacons are scarce.
  - Relays are fragile.
  - Wreckers are invisible until revealed and swing several headlands at once, but they are easy to douse.
  - Relight trades tempo for re-hiding and recycling.
- **Long horizon.** Points come from eight scorings plus salvage. No single final reveal decides the game, so search strength compounds across the whole game.

## Competing plans and room for creativity
**Plan A: Fortress.** Kindle Lanterns and Beacons inside the coming coast and win site points directly. This is robust, but it reveals your tiles at the Watch and offers no projection elsewhere.

**Plan B: Hub web.** Put Relays on the hubs b2, c2, b3 and c3. They project into every coast, and with two or three Relays converging you can douse the rival's Lanterns and Relays for Salvage. This is strong in the long run, but the web's own headlands are 0-light targets.

**Plan C: Wrecker screen.** Set hidden Wreckers next to the rival's Relay hubs and next to sites they need. One Wrecker can flip two or three headlands at a Watch, and the opponent cannot see why their totals fell short until the event line exposes it.

**Plan D: Second-cycle hoard.** Accept losing early Watches. Keep Beacons in hand, Survey and Douse, then Relight revealed coasts into fresh face-down strength before their second scoring (Watches 5–8).

**Typical open positions:**
- **Block 2 of 8, π2 = NE scores next.** Red holds Beacon, Relay, Lantern. Three moves are roughly equal:
  - Beacon on d1 secures one NE site.
  - Relay on c2 adds +1 to c1, d2 (NE) and b2 (NW) and c3 (SE), helping two later coasts.
  - Survey of Blue's face-down lamp on c1, which Blue kindled into NE last turn.

  Kindling a Wrecker deep in a corner is clearly bad.
- **After a Watch reveals your Relay on b3.** Two lines are about equal. You can Relight it into a Lantern, re-hiding the square and pulling the Relay back for a hub elsewhere. Or you can leave it and Douse with it before Blue reacts.
- **Snake turn.** You move last in one block and first in the next, so you get two consecutive turns. You can spend both inside the coast about to score, or one there and one setting up the next coast. The right split depends on what Blue can still answer.

**Where strong players deviate:**
- They Douse an unsurveyed lamp because counting shows both Blue Beacons are face-up elsewhere.
- They deliberately lose a Watch 1–0 while gaining two hub Relays.
- They leave a known enemy Wrecker standing because dousing it would empty a headland Blue can refill with a Beacon.

## What a strategy book would say
1. **"Relays belong on the four hubs."**
   - Wrong when Blue has an unrevealed Wrecker count of 2 and a hub's neighbours are unexplained.
   - Wrong when your Relay's own headland must hold a site in the next Watch. A Lantern there scores; a Relay concedes the site.
2. **"Build for the coast after next, not the next one; your opponent can answer late builds."**
   - Wrong when the snake gives you the last turn before the Watch.
   - Wrong when the next coast is π4, which scores again immediately at Watch 5. A fortress there pays twice before anyone can Relight.
3. **"Never Douse an unsurveyed lamp."**
   - Wrong when counting excludes Beacons.
   - Wrong when even a failed Douse is worth it. Turning the lamp face-up publicly matters, for example to deny Blue a credible Beacon bluff in a coast scoring next block.
4. **"Hold at least one Beacon for the second cycle."**
   - Wrong when Watch 2 or 3 is a 5-point swing. A coast you win early also needs less defence later.
   - Wrong when holding the Beacon jams a 3-lamp hand and keeps Relays and Wreckers off the board.
5. **"Relight is a tempo loss; avoid it."**
   - Wrong right after a Watch reveals a weak lamp the opponent can now douse. The Relight saves the lamp, keeps the site and returns a known tile to hand.
   - Wrong when it recycles your only Relay from a dead coast to a live hub.
6. **"Answer every Survey with a Relight of the surveyed lamp."**
   - Wrong when the surveyed lamp is a Beacon. Let them know: knowing it is a Beacon only deters them.
   - Wrong when a Relight would bring back a lamp you cannot use well.
7. **"Win the coast-total bonus before chasing extra sites."**
   - Wrong when a Wrecker on the border can take two sites from Blue's spread for one tile, even while losing the total by 1.
8. **"Salvage is a sideshow; Watches decide games."**
   - Wrong against hub-heavy opponents. Each Douse of a Relay scores 1 *and* removes several light from future Watches.

## Seat balance
- Snake order alternates who acts first in each block and who acts last before each Watch.
- Each coast is scored twice, once early and once late.
- Red's natural first-placement edge is offset by Blue having the last turn before Watch 1, and by Blue winning ties on equal lamp count. Wait: the lamp-count tie-break favours whoever kept more lamps, not Blue. Tied totals with equal lamp counts are a draw.

Expected Red win rate is 48–55%. **Tuning knobs**, if self-play exceeds 40–60%:
- give Blue 1 starting Salvage point; or
- let Blue choose which of π1/π2 scores first.

Draws require equal score and equal lamp count, which should be under 3% of games.

## Why simple play loses
- **Greedy one-move lookahead** maximises the next Watch margin. It dumps Beacons and Lanterns into the coming coast, and those get revealed. It never builds hubs, never surveys, and leaves its Relays undefended against Douse chains. Its Beacons are gone by the second cycle, when hub webs score across two coasts at once.
- **Random play** wastes turns on Surveys of known lamps and on Douses of Beacons, and scatters Wreckers.
- **First-legal-move play** kindles in fixed order regardless of coast timing.

Each should score under 30% against search, because a strong player wins Watch points across all 8 scorings and adds Salvage on top.

## Closest existing games and how this differs
- **Samurai (Knizia).** Hand tiles are placed to influence adjacent cities. In Samurai the tiles are face-up, the influence targets are separate city nodes, and there is no capture, no re-hiding and no repeated scoring. Wrecklight has face-down typed lamps, light propagated between the scoring sites themselves, network-strength Douses, private Surveys, Relight re-hiding and a public schedule where each coast scores twice.
- **El Grande.** Area majority with hidden commitments and scoring rounds. In El Grande the hidden part is a castillo allocation, and there is no adjacency propagation or capture.
- **Stratego.** The Douse resembles an attack on a hidden piece, but Wrecklight has no movement and no rank-versus-rank combat. Success depends on aggregate network light minus Wrecker suppression, computed over neighbours.
- **Benchmark list:**
  - *Gaffer's Frontier* lays tiles face-up or hidden for colour majorities. It has no propagation, capture or scheduled re-scoring.
  - *Crevasse & Splay* hides levees under a flood cascade; there are no typed influence emitters or Douses.
  - *Hearsay Hustings* propagates ordered tales, not additive light.
  - *Turning Point* uses blind bids with a pendulum.

  None uses typed, face-down emitters whose public-rule spread both scores coasts and powers captures.

## Determinization sampler
Hidden variables from player P's view:
- the type of each face-down opponent lamp on the board;
- the opponent's hand types;
- the opponent's bag order.

These must satisfy the following:

1. **Multiset.** All unseen tiles together equal the 12-tile set minus the opponent's face-up and removed lamps.
2. **Exact facts.** P's Surveys of lamps not relit since the Survey are fixed.
3. **Watch equations.** Each still-valid Watch line gives the opponent's light on each headland of that coast. P knows all lamps inside the coast (they were revealed). Each equation therefore constrains only the opponent's Relays adjacent to it and P-visible Wreckers on its 2–4 neighbours outside the coast. An equation stays valid only while none of those neighbours has been relit or newly kindled since the Watch.
4. **Douse inequalities.** Same locality and same validity rule.

**Procedure:**
- Build a small constraint problem: at most 12 board variables with domain at most 4, and at most ~16 local constraints of 2–4 variables each.
- Assign variables in random order with forward checking and multiset-count pruning. Choose each type with probability proportional to its remaining count.
- If a dead end occurs (rare), restart that variable chain. This is never a whole-game rejection.
- Deal the leftover multiset uniformly into the opponent's hand (known size), and the rest into the bag in random order.

Constraints invalidated by Relight are dropped. This makes the sampler near-exact: it slightly underuses old information. It runs in well under 1 ms.

## Size estimate
- **Decisions per game:** 48 turns. Kindle and Relight take 2 decisions; Survey, Douse and Pass take 1. About 75–90 player decisions, plus about 20 draw chance nodes and 1 setup chance node.
- **Branching:**
  - First decision: Kindle-type (up to 3) + Relight-type (up to 3) + Survey targets (up to ~8) + Douse targets (up to ~8). Typically 8–18, and at most 22.
  - Second decision: up to 16 headlands for Kindle, up to 12 lamps for Relight.
- **Action ids (60 total):**

  | Ids | Count | Meaning |
  |---|---|---|
  | Kindle-type | 4 | choose lamp type to kindle |
  | Relight-type | 4 | choose hand lamp to relight with |
  | Survey@h | 16 | survey headland h |
  | Douse@h | 16 | douse headland h |
  | Pass | 1 | pass |
  | Target headland | 16 | second decision (Kindle or Relight) |
  | Draw outcomes | 4 | chance, by type |
  | Coast order | — | chance, setup only |

- **Playout:** 16-cell arrays with incremental light tables. About 90 steps, roughly 2–4 ms in pure Python.
- **Record:** about 110 event lines, for example "B12 Red Douse c3: Relay revealed, Red 2 vs Blue 1, removed, Red +1 Salvage". Roughly 2,000–2,500 tokens per game.

## Risks
- **Hub centralisation.** The four centre headlands may dominate. Mitigations: corners get +1 Lantern value, or hubs cannot hold Beacons.
- **Douse balance.** If Salvage is too strong, Plan B dominates; if too weak, Relays are free. Tune the Salvage value (0.5–2) or require a two-Relay minimum.
- **Beacon scarcity.** Bag luck with Beacons could swing early Watches. The fixed multiset and the second-cycle re-scoring should damp this; verify the strength ladder.
- **Relight churn.** Repeated swaps of the same headland are tempo-bounded and the game has a fixed 48 turns, so no infinite loop is possible. They could still produce passive positions; consider limiting Relight to once per block.
- **Sampler drift.** Dropping relit constraints underuses information. If hidden information shows too little value, track tile identities through Relight more precisely.

## Mechanics tags
Graph influence propagation; hidden typed commitments; area majority with scheduled repeated scoring; private scouting; capture by aggregate network strength; re-hiding; card counting; snake turn order.
