# Bonded Relay

## Pitch (2 sentences)
Crates of hidden goods crawl down a long caravan road on a fixed relay clock. Along the way they are glimpsed by random customs checks and tampered with by secret one-tile exchanges, long before they reach the bonded Yard where both players race to seal the treasure and leave the rot. To win, a player must reconstruct what each crate holds now from who packed it, what customs saw, and who swapped what with which crate, and when.

## Components
- A road of `S` stations (capacity 3 each), then the **Yard** (capacity 4), then the **Gate**.
- Numbered crates, each with two slots (a, b), up to 2 notches, and room for one seal.
- Two private bags of value tiles: `k` copies each of −3, −1, +1, +2, +4.
- Two couriers, a clock hand (points at one station), seals, warrant tokens, and a score track.

## Rules
**Setup.** Each player draws 4 tiles into a hidden hand. Both couriers start at station 1. Each player gets `2+2·load` warrants. The clock hand points at station S. Player 2 starts with +1.5 komi.

**Turns.** There are `T` turns, alternating, and P1 moves first. A turn has four steps:

1. **Refill.** Draw from your bag until your hand holds 4 tiles (or the bag is empty). Only you see the values; the opponent sees "P2 draws 2".
2. **Act.** Choose exactly one action. "Here" means your courier's station.
   - **Walk:** move your courier 1–3 stations forward or back. The Yard counts as station S+1.
   - **Dispatch:** put 2 of your hand tiles into a new crate at station 1. The higher value goes in slot a. Illegal if station 1 already holds 3 crates.
   - **Haul:** move one crate from here (a road station) to the next station, if it has room. Station S leads to the Yard.
   - **Inspect:** road only, costs a warrant. Privately see both slots of one crate here.
   - **Exchange:** pick two crates here, each with fewer than 2 notches. Secretly choose one slot of each; those two tiles swap, and both crates gain a notch. The crates are public; the slots are private.
   - **Seal:** Yard only. Put your seal on an unsealed crate.
   - **Flush:** Yard only. Open every Yard crate.
3. **Customs.** Chance picks a uniformly random slot of a random crate on the inner road (stations 1..⌈S/2⌉) and announces its **value**. Then it picks a random slot on the outer road (⌈S/2⌉+1..S) and announces only its **sign**. A check is skipped if its region is empty. The Yard is never checked.
4. **Clock.** All crates at the pointed station move to the next station, lowest crate number first, as many as fit. The hand then steps back one station (from 1 it wraps to S). If crates moving from station S would overflow the Yard, the Yard is flushed first.

**Opening.** Both slots of each opened crate are announced. A sealed crate scores its sum for the sealer, which may be negative. An unsealed crate scores nothing. Opened tiles leave the game face-down.

**End.** Exchange and Seal are illegal in turns T−1 and T. After turn T the Yard is flushed. The higher total wins; the half-point komi rules out draws.

**Observations.** Every action is public: actor, verb, crates and stations. The following are private: your own draws, your hand, your exchange slot choices, and your inspection results.

## Load parameter
Load changes four parameters: S = 7 / 13 / 19 / 27, T = 120 / 440 / 880 / 1760, k = 5 / 15 / 25 / 35, and warrants = 2 / 4 / 6 / 8.

S is always odd, so Yard intakes alternate between the players. A crate moves exactly one station per S-turn clock cycle, so its unaided lifetime is about S² turns:
- load 0: ~49 turns
- load 1: ~170 turns
- load 2: ~360 turns
- load 3: ~730 turns

Each step up the load therefore roughly doubles the delay between first glimpse and seal. It also raises the number of crates in transit (about 2.5·S) and the number of exchange chains alive at once.

**Tokens per turn in one player's log:**

| Event | Tokens per line | Frequency per turn | Tokens per turn |
|---|---|---|---|
| Action line | ~26 | 1 | 26 |
| Exact check | ~20 | 1 | 20 |
| Sign check | ~18 | 1 | 18 |
| Openings | ~34 | ~0.16 crates | 5 |
| Own draws | ~28 | ~0.1 | 3 |
| Own inspect / exchange results | — | — | 3 |
| **Total** | | | **≈ 75** |

**Decisions per turn:** 1 + 0.1 (the exchange's slot sub-decision) ≈ 1.1, giving about 68 tokens per decision.

| Load | Turns | Decisions | History tokens at last decision |
|---|---|---|---|
| 0 | 120 | ~132 | ~9k |
| 1 | 440 | ~485 | 440 × 75 ≈ 33k |
| 2 | 880 | ~970 | ~66k |
| 3 | 1760 | ~1940 | ~132k |

## Hidden information and chance
Each player privately knows:
- their hand (2 kept tiles between dispatches),
- the exact contents of every crate they dispatched,
- their own exchange slot choices,
- their inspection snapshots.

Chance decides only what is seen: draws (one value per chance node, ≤5 outcomes) and customs targets (station, then crate and slot, ≤14 and ≤6 outcomes). Each crate's value is set by players, through which tiles they dispatch and which tiles they swap, not by chance. Strong play therefore converts knowledge into points regardless of draws.

## Why it is strategically deep
There are several viable plans:
- **Baiting dispatcher.** Pair −3 with +4: the slot-a check reads +4 and looks rich, but the crate sums to +1. Or dispatch −3/−1 crates timed to reach the Yard on the opponent's intake.
- **Road engineer.** Spend outer-road turns on exchanges to build crates whose public record is stale. Only you know that the +4 checked in crate 31 now sits in crate 28.
- **Yard warden.** Camp at the Yard to win seal races, sabotage sealed crates by swapping rot into them, and flush at the moment your seals are safe and the opponent's best targets are still unsealed (unsealed crates are destroyed).

These plans pull against each other:
- **One courier.** It cannot tamper on the road and guard the Yard at the same time; walking costs tempo.
- **Scarce warrants.** Inspection is reliable but limited and public, so it tells the opponent which crate you care about.
- **Shared dispatch slots.** Station 1 takes 3 crates per cycle, so filling it starves the opponent.
- **Hauling shifts intake parity.** A haul moves a crate into an earlier group, changing who gets first pick at the Yard. Hauling a crate into the Yard hands the opponent first pick.
- **Flushing is double-edged.** It scores your seals, but it also scores the opponent's seals and destroys crates you might have won.

Reading the opponent is central:
- An exchange by a player who once inspected one of the two crates means they knew what they moved.
- A courier walking toward a group, or hauling a specific crate past the last exact checkpoint, reveals belief.
- An opponent who declines to seal a crate whose public record is excellent signals hidden knowledge, and remembering why they might know something is the edge.

## What a player must remember
The position does **not** show:
- any check result,
- any opening result (opened tiles leave face-down),
- who dispatched each crate, or when,
- your own crates' contents,
- exchange partners and times (only notch counts are visible),
- your own exchange slot choices,
- your own inspection results,
- which crates the opponent inspected,
- past courier paths,
- remaining bag composition (only bag sizes are visible).

| Fact | Appears | Used | Cost of forgetting |
|---|---|---|---|
| Own dispatch contents | turn of dispatch | at seal / sabotage, ~170+ turns later (~12k tokens, load 1) | you cannot tell your treasure from your bait |
| Exact inner-road checks | first ~S²/2 turns of a crate's life | at Yard, ≥85 turns later (6–13k tokens) | lose the main public signal of value |
| Exchange events (crates, actor, time) and own slot choices | mid-road | combined with checks before and after; resolved at Yard | stale checks get attributed to the wrong crate, so you seal rot |
| Openings at the Gate | throughout | back-propagate to reveal the opponent's hidden slot choice in older exchanges, re-labelling tiles in crates still on the road | ambiguity stays unresolved (~50% errors on affected crates) |
| Sign checks and their timing relative to exchanges | outer road | Yard; a sign seen after an exchange vs before means different things | misattribution |
| Opponent inspections (target, time) | any time | when they later exchange, haul or decline a seal | lose soft evidence of what they know |
| Bag counting | whole game | late, to estimate unknown tiles and the opponent's kept hand | worse estimates of unchecked slots |

The slot-a ≥ slot-b dispatch rule turns a single old check into a bound on its partner tile, but only while the pair has not been split by exchanges. That split can only be known from history.

## Why it is hard to summarise
**Best short note.** One line per live crate: a posterior over each slot, links for unresolved exchange ambiguities ("31a/28b hold {+4,−3} in some order"), and a flag for who knows the crate. Add bag counts and the opponent's estimated hand.
- At load 1, with about 35 live crates at ~25 tokens each, this is roughly 900 tokens. **It fits.** At load 1 a disciplined belief note recovers most of the hard information; the gap comes from what follows.
- At load 2, about 50 crates, and at load 3, about 70 crates plus longer chains, push the note past 1,500 tokens. It must drop crates, and the note writer cannot know which crate will end up in a contested intake.

**What even a good note loses:**
1. **Joint chains.** A crate can be exchanged twice with partners that were themselves exchanged. The posterior becomes a joint distribution over several hidden 4-way choices. A later opening resolves the whole chain only if the exchange log itself was kept; marginals plus pairwise links give wrong conditionals.
2. **Re-interpretation.** A check that looked irrelevant when it appeared, because its crate was then unexchanged, becomes decisive when an opening shows a swap happened. Order and timing are needed, not just values.
3. **Soft context.** Why the opponent hauled or exchanged a given crate depends on what else was at that station, their warrant use, courier path and intake parity at that moment. A note rarely stores this.

**Memory-aid table.** If the position printed a per-crate event list (dispatcher, checks with times, exchanges with partners and times, own slots, inspections), it would capture nearly all of the hard constraints. In that case the remaining edge of full history is the soft context and cross-crate timing. That table is honest about what it captures. At load 3 it is itself about 5k+ tokens, so it is not a short note.

## Seat balance
| Source of edge | Neutralisation |
|---|---|
| P1 acts first (first dispatch, first walk) | 1.5 komi to P2, a starting value tuned in load-0 self-play to 45–55% (a crate sum swings ±8, so komi is about a fifth of a crate) |
| First pick at the Yard | Intakes happen once per S turns and S is odd, so the player who moves first after an intake alternates |
| Last mover could sabotage without reply | Exchange and Seal are banned in turns T−1 and T, and the final flush is automatic |

## Why simple play loses
- **Greedy (maximise points now).** It seals anything whose latest check looks positive and flushes at once. Its seals are open to stale-check bait and Yard sabotage. It never spends tempo on exchanges or warrants, which pay off only later, and it wastes dispatch slots.
- **Random.** It walks aimlessly and seals negative crates. It rarely stands at the Yard at intake.
- **First legal move.** With Walk as the lowest action id, it walks forever and scores about 0 while the opponent scores positive.
- **Search vs greedy.** Deep search exploits greedy through parity timing (hauls), bait dispatch and sabotage-then-flush lines. These need 3–10 plies to pay off, so 1000 simulations beat 10.

## Closest existing games and how this differs
- **Shell game / Mascarade.** These also track hidden objects through swaps. In Mascarade, though, the swap itself may be secret and identities are tied to players. Here every exchange is public and real; only the slot is hidden. Objects also travel on a deterministic conveyor, and the reveal is through random partial customs checks.
- **Age of Steam / pickup-and-delivery games.** Here the cargo is hidden, it is not owned by anyone, and it is claimed only at the destination by sealing.
- **Zooloretto-style shared lots.** These involve claiming from a group; here claiming is a seal race whose value depends on reconstructed history.

The core loop, in which a clocked conveyor plus stale random glimpses plus tampering plus a claim-at-arrival race all depend on reconstruction, does not match any of these.

## Determinization sampler
From player i's view, the hidden variables are:
- the values of the opponent's tokens (dispatched slots and hand),
- the opponent's exchange slot choices (4 options each),
- future draws.

**Procedure:**
1. Build a token graph. Own tokens are known; opponent tokens are variables over {−3,−1,+1,+2,+4}.
2. Process the opponent's exchanges chronologically. For each choice, propagate the locations of the 4 affected tokens and apply every now-resolved observation (exact or sign check, opening, own inspection, dispatch a≥b). Weight each feasible option by the product of count-weighted domain masses, sample one, and backtrack on contradiction. The notch limit (≤2 per crate) keeps components small, so backtracking is rare.
3. Sample opponent token values, most-constrained token first, with probability proportional to the remaining opponent bag counts within each token's domain and pair constraints.
4. The opponent's hand is 4 tokens; the remaining bag is resampled as chance.

**Cost:** O(exchanges + tokens), about 1 ms at load 1. It is exact up to the approximate weighting of choices in step 2.

**Forgetting:** a forgotten check or opening simply drops a constraint, and its chance outcome is redrawn. A forgotten opponent move is redrawn by the generic sampler, and the graph is rebuilt from the replayed history. All chance is explicit (draw value; check station, crate and slot), so every chance outcome can be replayed.

## Size estimate
| Load | Decisions per game |
|---|---|
| 0 | ~132 |
| 1 | ~485 |
| 2 | ~970 |
| 3 | ~1940 |

**Branching:** typically 8–23 options, never below 2 (Walk is always legal).

**Distinct action ids:** 34 in total.
- Walk 6
- Dispatch 6
- Haul 3
- Inspect 3
- Exchange pair 6
- Exchange slot 4
- Seal 4
- Flush 1
- Pass 1

**Events:** about 3.5 per decision.

**Playout cost:** a random playout at load 1 is ~485 decisions plus ~1,300 chance nodes, about 20–30 ms in Python.

## Risks
1. **Too much public information.** Exact checks may make inner-road contents nearly public. If exchanges are rare in strong play, a compact belief note suffices at load 1. Remedies: lower the inner-check rate, or make it sign-only past station S/3.
2. **Yard dynamics degenerate.** Players may seal and flush immediately, or never seal against a sabotage threat. Either collapses the endgame into seal races decided by intake parity. Remedies: tune Yard capacity and the notch limit.
3. **Weak summary resistance at load 1.** It may rest mostly on size and joint chains. Load 1 could pass the 8k-window test but only narrowly beat a 1,500-token note; the strongest separation is expected at loads 2–3.

## Mechanics tags
hidden logistics, conveyor clock, secret partial swaps, random partial reveals, claim race, bluff dispatch, sabotage, card counting, temporal reasoning, zero-sum, komi
