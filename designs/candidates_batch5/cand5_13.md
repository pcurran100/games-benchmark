# Brinebill

## Pitch (2 sentences)
Two salt factors trade face-down slabs, sealed warehouse receipts and bills of exchange across one caravanserai table. Every good changes hands before anyone knows its worth; its value is settled later by a drifting brine almanac, random assays, and a court that cites old trades only by their number and item position.

## Components
- **Slabs**: about 850 at load 1. Each has a unique pseudo-word name (e.g. *Kelmar*), a public mine stamp, and a hidden grain from 0 to 2 printed underneath.
- **Mines**: Amber, Grey, Rose and White, with public grades 0, 1, 2 and 3.
- **Dryness track**: one hidden dryness value D_r from 0 to 8 for every arrival round.
- **Receipts**: sealed, numbered slips, each standing for a consigned bundle of slabs from one mine.
- **Bills**: numbered slips, each reading "drawn on trade k, side of Player X".
- **Refusal counters** for each player.

## Rules
**Setup.** D_0 is uniform on 0–8. Each later round, D_r = clamp(D_{r−1} + δ, 0, 8), where δ is uniform on −2..+2. Neither player ever sees D directly. A slab's **value** is its mine grade + the dryness of its arrival round + its grain. Rounds run 0..R, and R depends on load.

**Round r.**
1. **Arrivals (chance).** Draw eight mines m1..m8. Each player receives eight new slabs; the k-th slab of each player has mine m_k. Each player's eight grains are a uniformly random arrangement of {0,0,0,1,1,2,2,2}. The owner sees their own grains. The opponent sees names and mines only. Round 0 consists of arrivals only.
2. **Ledger news (chance), from round 4 onward.**
   a. *Assays.* Six uniformly random never-assayed slabs that arrived at least 4 rounds ago are assayed. Each value is announced by slab name.
   b. *Odd rounds: Bill.* A bill is drawn on a uniformly random accepted trade at least 3 rounds old, with a uniformly random side. It goes to the player who did not receive the previous bill.
   c. *Even rounds: Almanac.* The dryness of one uniformly random unrevealed round at least 4 rounds old is announced.
   d. *Court.* One random unsettled trade at least 4 rounds old is settled. The court announces each item's value by side and position only. A receipt's slabs are listed in consignment order. Bills are skipped.
3. **Offer.** The proposer is P1 in odd rounds and P2 in even rounds.
   - The proposer chooses one or two own items to give and one or two opponent items to take. Items are held slabs, receipts and bills.
   - Each item is chosen with two decisions: first a group (a mine, bills, or a block of 12 receipts), then an item. The second item of each side may be "done".
   - The responder either **accepts** or **refuses**.
   - On acceptance, the items swap and the trade receives the next trade number. The receiver privately sees the grain of each received slab and of every slab inside each received receipt (an "inspection").
   - On refusal, the responder's n-th refusal of the game transfers min(n, 6) points to the proposer.
4. **Consign.** First the proposer, then the responder, names a mine of which they hold at least one slab (a player with none passes). All their held slabs of that mine become one new sealed receipt. The receipt is numbered and marked with its mine and consigner, and its contents are announced once. Receipts are never reopened; only inspection on receipt reveals grains.

**End and scoring.** The game ends after round R. Each player scores:
- the values of their held slabs, plus the slabs inside the receipts they hold;
- each bill they hold: value of the named side minus value of the other side, clipped to −5..+5 (sides count slabs and receipt contents);
- refusal points received minus refusal points paid;
- 20 points per mine for which their held receipts contain strictly more slabs than the opponent's.

Higher score wins. P2 wins exact ties (komi 0.5).

**Position shown.** Round, proposer, own held slabs (name, mine, grain), opponent's held slabs (name, mine), all receipts (number, consigner, mine, holder), all bills (number, holder, trade, side), and refusal counts and points.

**Not shown.** Arrival rounds, any assay, court or almanac value, receipt contents or sizes, past trades, grains of slabs no longer held, and consigned counts per mine.

## Load parameter
Arrivals stay at 8 per player per round. Only R scales: more rounds on the same drifting dryness chain, so there are more slabs, receipts and trades, and delays get longer.

| load | R | slabs | receipts | accepted trades | decisions | history tokens |
|---|---|---|---|---|---|---|
| 0 | 12 | 208 | 24 | ~8 | ~115 | ~7k |
| 1 | 52 | 848 | 104 | ~36 | ~500 | ~32k |
| 2 | 104 | 1,680 | 208 | ~72 | ~1,000 | ~64k |
| 3 | 208 | 3,340 | 416 | ~145 | ~1,990 | ~128k |

**Decisions per round.** The offer takes 6–8 decisions (about 6.8 on average), the response 1, and consigning 2. That is about 9.6 per round, so 52 × 9.6 ≈ 500.

**Lines per round, one player's view:**

| event | lines | tokens per line | tokens |
|---|---|---|---|
| Arrivals ("R17 arrival: Kelmar (Rose) to you, grain 2.") | 16 | ~19 | 304 |
| Assays | 6 | ~14 | 84 |
| Bill or almanac | 1 | ~22 | 22 |
| Court (per-slab values by position) | 1 | ~40 | 40 |
| Offer | 1 | ~32 | 32 |
| Response | 1 | ~12 | 12 |
| Inspection (average) | – | – | ~20 |
| Consign lines | 2 | ~28 | 56 |
| **Total** | ~29 | – | **~570** |

Pseudo-word names cost 2–3 tokens each, about 10% more than a words-based estimate, so a round is about 625 real tokens. 52 × 625 + ~900 (round 0) ≈ **33k**. Load 2 ≈ 65k; load 3 ≈ 130k.

## Hidden information and chance
**Hidden:**
- the dryness chain D_r;
- every slab's grain (private to whoever has held or inspected it);
- the contents of receipts, except to people who remember the consign line.

**Each player's private information:** their own eight grains per round, plus every grain they ever saw through trades and inspections.

**Arrivals are value-symmetric.** Both players get the same mines, the same dryness and the same grain multiset each round, so arrival totals are identical. Chance decides what players learn (which slabs are assayed, which rounds the almanac reveals, which trades the court settles). The only scoring luck is bills, clipped to ±5, with standard deviation ≈15 over the 26 bills.

## Why it is strategically deep
- **Trade extraction.** The refusal ladder (costs 1, 2, …, 6) lets a proposer extract value, but only up to what the responder believes the loss is. The skill is building offers whose true gain is large while their apparent loss stays below the current refusal cost. You use your private grains (give the 0-grain slabs) and your sharper dryness estimates.
- **Consign or hold.** Holding keeps slabs tradable and grows mine groups for majorities. Consigning protects slabs from being requested and banks majority counts. However, receipts remain tradable, so they can still be requested. The second consigner reacts to the first, and majorities (worth 20 each) make some slabs worth more to one side than their face value.
- **Bills on old trades.** Bills turn old trades into live assets that can be traded. A trade you won earlier makes its bill valuable to whoever holds the right side.
- **Plans.** Viable plans include majority-hoarding of one mine, receipt-speculation on rounds you know are dry, and grain-exploiting slab dumping.

## What a player must remember
| Fact | Appears | Used | Cost if forgotten |
|---|---|---|---|
| Arrival round (and octet) of each slab | at arrival | Whenever the almanac, an assay or the court touches that round or slab, and whenever the slab is offered. Often 20–45 rounds (~12k–28k tokens) later. | Value error of about ±2.5 dryness per slab |
| Grains seen on own arrivals and inspections, including slabs since traded away | at arrival or receipt | When that slab or its receipt is assayed, settled or re-offered. The octet constraint means 7 known grains fix the 8th. | ±1 per slab; lost dryness pinning |
| Receipt contents (consign lines) | at consign | Every offer involving the receipt, majority counting, and court lines listing slab values in receipt order | Receipt value error of ±5–10; majority miscounts (20 points each) |
| Trade contents in order | at trade | Bills drawn on them and court settlements, uniformly over all old trades | Bill value unknown (±5); court line uninterpretable |
| Assay, almanac and court values | at announcement | Valuing every slab of that round, everywhere it now sits | Large errors |

**Re-observation is capped:**
- each slab is assayed at most once;
- each round's dryness is announced once;
- each trade is settled once;
- consign and arrival lines appear once;
- receipt contents are never shown again;
- a grain is seen only when its holder changes.

## Late-reference mechanism
There are four uniformly random references to old raw events:
- **Assays** name any slab at least 4 rounds old.
- **The almanac** names any unrevealed round. Because it runs every other round, about half of all rounds stay unrevealed, and reveals often land 30+ rounds late.
- **The court** cites a random old trade by number and position.
- **Bills** are drawn on random old trade sides.

When a slab arrives, no one knows whether its round, its octet-mates, its later receipt or its trades will be the one cited. "Trade 9, Player 1's item 2 holds 3, 5, 9" is meaningless without the raw trade-9 line and the consign line of that receipt.

## Sufficient statistic and the 1,000-token note
**Minimal decision-sufficient summary at load 1:**
- every not-yet-revealed slab (~500): name → (arrival round/octet, current location: hand, receipt number or bill side, grain if seen) ≈ 4 tokens each, **~2,000**;
- per-receipt content order for court lines ≈ **500**;
- 36 trades × ~12 tokens ≈ **430**;
- dryness posteriors ≈ **150**.

That totals **~3,100 tokens**. Load 2 needs ~6k and load 3 ~12k.

**It is not a simple running table.**
- An almanac line rewrites the estimates of up to 16 slabs scattered across many receipts, hands and bill sides.
- The drift chain re-smooths neighbouring rounds.
- Octet constraints couple slabs that now sit in different receipts.
- Court lines need content order.

A perfect summariser can still keep it as a large table, so honestly it is "a big, uniformly needed table", not a small one.

**Best 1,000-token note:**
- per-receipt value estimates (104 × 5 tokens);
- dryness table (100);
- arrival rounds of currently held slabs (150);
- trade sides as estimated values (210).

**What it drops:** the identity and round of slabs inside receipts and on old trade sides, the octet links, and the content order.

**Cost:** assays and court lines naming dropped slabs cannot be attributed (about 6–8 per round). Almanac reveals cannot be propagated into receipts, so receipt valuations stay at prior-level error (±5–10). A full-memory opponent sells exactly the receipts it knows are weak and requests the strong ones. Each offer gains 3–8 points more, and majorities get misjudged: an estimated **80–150-point swing** against a luck standard deviation of ≈15.

**Printed "memory aids" table:** it would list per slab (round, octet, mine, location, seen grain, revealed value), per receipt (ordered contents), and per trade (sides). That is essentially the summary above, about 3k tokens at load 1. It captures nearly everything, but it does not fit in 1,000 tokens.

## Memory value under a uniform opponent model
All memory value comes from hard facts:
- chance announcements (assay, almanac and court values);
- your own observed grains;
- the octet multiset rule;
- consign and trade lines that define what receipts and bills contain.

None of these depend on inferring anything from the opponent's choices.

## Seat balance
- Proposer duty alternates each round, and R is even.
- The proposer consigns first, which offsets their trade initiative.
- Bills alternate recipients independently of seat.
- Refusal ladders are per player and symmetric.
- P2's tie-win (komi 0.5) offsets P1 proposing first in round 1. It rarely matters because scores are large integers.

## Why simple play loses
- **Greedy one-step player:** accepts any offer that looks positive and is ignorant of dryness it hasn't propagated. It consigns its biggest group at once (losing trade flexibility), ignores majorities, and refuses at rising cost.
- **Random player:** accepts junk, and pays refusal costs on good offers. It is exploited up to the 6-point cap every opponent turn.
- **First-legal player:** always accepts (accept is listed first), so it is fleeced every offer.

Deep search plans majorities, timing and extraction.

## Closest existing games and how this differs
**Published games:**
- **Sheriff of Nottingham:** face-down bags with inspection. Brinebill has no declarations or inspections to call; values settle later by chance-driven almanac and court, and traded items are assets that persist.
- **Bohnanza / Pit:** open trading of known goods. Brinebill trades goods with hidden value and has a refusal ladder.
- **Chinatown:** free negotiation over set majorities. Brinebill's trades are structured offers with sealed receipts.

**Benchmark games:**
- **Ferryman's Assay:** market price impact plus assay seals. Brinebill has no market; trades are bilateral, and value comes from a drift chain and octet constraints.
- **Monsoon Forwards / Writ & Tithe:** public contracts with hidden fulfilment. Brinebill has no contracts; goods are swapped outright.
- **Millrace Writs:** cut-and-choose writs. Brinebill has no cut-and-choose.
- **Spurious Hands:** registry verdicts on archived lots. Brinebill has no provenance chains or forgery ledger; its references hit arrival rounds, receipts and trade positions.
- **Seedline:** a pedigree. Brinebill has no breeding.

There is no forced reveal: the only revelations are chance events and inspections on receipt.

## Determinization sampler
**Per round, compute a likelihood over dryness.** For each round r and each value w in 0–8:
- For each octet (each player's eight slabs that round), count the arrangements of {0,0,0,1,1,2,2,2} consistent with known grains and with revealed values (grain = v − grade − w must lie in 0–2).
- The count comes from a dynamic programme over remaining multiset counts: 48 states × 8 slabs × 9 values of w ≈ 3.5k operations.
- L_r(w) = A_P1(w) · A_P2(w). Cache it and recompute only when round r gets a new observation.

**Then sample:**
1. Forward-filter the drift chain (53 × 9 × 5).
2. Backward-sample D.
3. Backward-sample each octet's arrangement from its dynamic programme.
4. Sample future chance outcomes at chance nodes.

Cost: about 0.4 ms per sample after a ~2 ms filter per real decision.

**Subset views** (present only, last 8k tokens, or a note): use only the remembered observations.
- Slabs whose arrival line is missing become "floating". Each gets a round sampled uniformly among rounds with unremembered arrival slots, and their value observations are dropped.
- Unknown receipt contents or trade sides are sampled as random floating slabs, with sizes drawn from a 1–8 prior.

This is factorised and exact given the kept observations.

## Size estimate
- **Decisions:** ~115 / 500 / 1,000 / 1,990 at loads 0 / 1 / 2 / 3.
- **Branching:** 2–25 options per decision, average about 8.
- **Action ids:** about 45 (12 groups, 25 item indices, done, accept, refuse, 4 mines + pass).
- **Events:** about 3 log lines per decision.
- **Playout:** about 2,600 events at load 1, roughly 20 ms in Python.

## Risks
1. **Assays pin dryness too fast.** Many slabs could then be replaced by exact values, and the note could shrink. Tune the assay count, the dryness range, and the almanac rate.
2. **The refusal ladder could dominate.** Play might reduce to cap-extraction, leaving memory with only a small edge. Tune the cap, or allow offers to carry a refusal fee.
3. **Budget is tight.** Decision count sits at the ~500 limit, and bill luck adds noise; reduce the bill clip if strong-vs-weak margins are thin.

## Mechanics tags
negotiation, face-down trade, sealed receipts, bills of exchange, delayed settlement, hidden Markov drift, multiset constraints, late reference, set majority, refusal ladder
