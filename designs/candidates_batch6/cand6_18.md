# Codicil Drift

## Pitch (2 sentences)
Two rival executors ferry a dead family's heirlooms around a ring of eight manors. Drift carries the heirlooms toward each rival's doorstep, and each executor seals hidden codicils ("if my rival brings Plate into Hythe, I seize it") that fire later. At recurring probate sessions a chance-drawn writ over the heirlooms' full public provenance lets each executor claim items from the other's estate, if they remember who moved what, where, when and before which witness.

## Components
- A ring of 8 manors, listed clockwise: **Ash** (P1's home), Bramble, Cress, **Dunmore**, **Eastholm** (P2's home), Fallow, Gorse, **Hythe**. The other six manors are fields.
- One Steward pawn per player.
- Heirloom tokens. Each has an id, a kind (Plate, Horse, Book, Jewel) and a worth (1–3). It also carries a sealed House (one of 8), which is read once on arrival.
- Codicil slots per player: S = 3/4/5/6 at load 0/1/2/3. Each slot holds a condition card and a seal round.
- Coin, mark counters, 24 named Witnesses and the Writ tables.

## Rules
**Setup.** Each Steward starts at its owner's home. Each player has 3 coin, an empty Estate and S empty codicil slots. The game lasts R rounds (20/88/176/336 by load).

**Round.**
1. *Arrival.* Four heirlooms are dealt. For each one, chance draws kind, worth, House and field separately and uniformly.
2. *Turns.* Players alternate, two turns each. P1 moves first in odd rounds and P2 in even rounds.
3. *Drift.* Every pile in Bramble, Cress, Fallow or Gorse moves one step clockwise, unless a Steward stands on that manor. All drifts happen simultaneously. Dunmore and Hythe never drift.
4. *Probate* is held after every 5th round (load 0) or every 6th round (loads 1–3), and after the last round.

**A turn is one action.**
- **Move.** Step your Steward to an adjacent manor. You may escort all heirlooms at your present manor, all of them except one named kind, or none.
  - Heirlooms may never be escorted into the opponent's home.
  - Heirlooms escorted into your own home are banked into your Estate.
- **Sell.** Sell all heirlooms of one kind at your Steward's field. You gain coin equal to their total worth, and they leave play.
- **Seal.** Pay 2 coin and fill an empty slot with a condition: a manor plus either a kind (a *Seize* codicil) or "any kind" (a *Toll* codicil). The log shows only that you sealed.

**Codicils.**
- A check happens whenever the opponent escorts heirlooms into a manor or sells at one.
- Your codicils are checked lowest slot first. The first codicil fires if its manor matches and its kind appears in that deed ("any kind" always appears). At most one of your codicils fires per deed.
- *Seize:* every heirloom of that kind in the deed goes into your Estate instead.
- *Toll:* you gain one mark per heirloom in the deed.
- A fired codicil is read out (slot, seal round, condition), and its slot empties.
- Codicils never fire on their owner's deeds or on drift. A non-firing is never announced.

**Witnesses.** Chance draws one of 24 witnesses for each escort, drift and seizure, and the log records it.

**Probate.**
- A **writ** is drawn, with these parts:
  - a deed: *moved into* or *moved out of* (by P1, by P2, by drift, or by anyone), or *seized at*;
  - a manor;
  - a window of rounds: an end round drawn uniformly up to now, and a length L from {2,4,8,20} at load 0 or {4,8,16,all} at loads 1–3;
  - one filter: none, a witness, or a House (each 1/3), with the value drawn uniformly.
- **Matching.** An heirloom matches if it fits the House filter and its history holds a deed of that type at that manor, inside the window, before the named witness if there is one.
- **Claims.** Players alternate, starting with the player who did not start this round. Each may file up to two claims, each naming one heirloom in the opponent's Estate, or stop.
  - *Upheld:* the heirloom moves to the claimant's Estate, and the ruling cites the matching deed.
  - *Dismissed:* the opponent gains one mark.
- **Majorities.** Finally, for each kind, whoever holds more heirlooms of that kind in their Estate gains one mark.

**Observation.** Every event is a public log line except codicil conditions (seen only by their owner) and non-firings.

**Position shown.** Piles by manor (id, kind, worth); Stewards; both Estates (id, kind, worth); marks; coin; your own codicils with their seal rounds; which opponent slots are filled; the round number.

**End.** After the final probate, score = Estate worth + marks + ⌊coin/2⌋. Ties go to P2.

## Load parameter
| | load 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Rounds R | 20 | 88 | 176 | 336 |
| Codicil slots | 3 | 4 | 5 | 6 |
| Probates | 4 | 15 | 30 | 56 |
| Decisions | ~118 | ~520 | ~1,040 | ~1,980 |
| History tokens | ~6k | ~31k | ~62k | ~125k |

**Decisions per round ≈ 5.9.** That is 4 turns, plus 0.2 seals × 2 sub-decisions, plus claims (about 9 decisions per probate ÷ 6 rounds ≈ 1.5).

**Tokens per round at load 1 ≈ 350:**
- arrivals: 4 × 15 = 60;
- escorts: 3.3 lines × 42 tokens, e.g. "R33: P2 escorts Cress→Dunmore #117 Plate2, #121 Horse1, #126 Plate3, #130 Book1; witness Orrin." = 139;
- walks, sells and seals: 15;
- drifts: 3 lines × 35 = 105;
- firings: 6;
- probate (writ ~35, rulings ~90, majorities ~20, spread over 6 rounds): 25.

That gives ≈ 59 tokens per decision, and there is no filler line. Higher loads have longer ids, so slightly more tokens per round.

**Chance-generated tokens:**
- arrivals: 60;
- witness names: ~13;
- writs: ~6.

That is ≈ 79 of 350 tokens, or **~23%**.

## Hidden information and chance
- **Hidden to the opponent:** your live codicil conditions. The sealing time is public but it is not shown in the position.
- **Revealed gradually, as a by-product of play:**
  - A *firing* reveals one codicil completely.
  - A *non-firing* excludes conditions. Each opponent escort or sale at manor M carrying kinds K₁..Kₙ excludes (M,Kᵢ) and (M,any) from every slot sealed before it. It excludes them only from the slots below one that fired on that deed.
  - One deed therefore constrains several slots at once. A later re-seal of a slot re-opens it.
- **Chance decides what is recorded:** where and what arrives, Houses and witnesses. It also decides which old facts become relevant, through the writs.
- **Chance does not decide who wins.** Writs are symmetric, and both players can claim.

## Why it is strategically deep
**Drift.** Drift feeds each player's near fields to the *rival's* hub: Bramble and Cress flow to Dunmore (next to Eastholm), and Fallow and Gorse flow to Hythe (next to Ash). So every turn trades off between competing goals:
- guarding a pile (a Steward halts drift);
- grabbing arrivals before they slide away;
- raiding the rival's hub;
- banking one's own hub.

**Codicils.** Codicils turn banking into a risk. A Seize codicil at your home catches your whole pile of one kind, and the kinds you are racing for in the majorities are the obvious targets. Escorting "all but Jewel" dodges the likely trap but delays points. Banking a mixed cheap pile probes every home codicil at once.

**Exposure.** Every move adds deeds to an item's history, and each deed makes it more exposed to writs. Seizures add a "seized" deed. This creates several tensions:
- Long, drifted, contested items are liabilities in your Estate, and selling them launders them into coin.
- Short-history banking is safe but slow.
- Majorities are re-scored at every probate, so a claim that flips a kind is worth far more than its worth.

**Reading the opponent.** This is constraint inference over which slots could still hold which condition given their seal rounds.

## What a player must remember
| Fact | Appears | Used | Distance |
|---|---|---|---|
| Each heirloom's deeds (round, type, actor, manor, witness) | on every move | claims on any writ | median ~40 rounds ≈ 14k tokens at load 1 |
| House of each heirloom | arrival only | House-filter writs | up to 88 rounds |
| Seal round of each opponent slot, and every one of your own deeds since | sealing | deciding whether to bank kind K at M | up to 80 rounds |
| Which kinds you carried where without a firing | each escort or sale | the same | same |

**Kinds of decision memory informs:**
- (a) **Claims:** which item to claim, whether to stop, and whether a majority swing is certain.
- (b) **Movement and banking:** escort all or leave a kind behind, and which home or hub deed is safe.
- (c) **Sell versus bank:** your own items' exposure, judged from their histories.

**Re-observation.** Histories and Houses are never re-shown. Rulings re-cite only the single deed they match. Opponent seal rounds are never re-shown.

**Cost of forgetting.** A present-only player cannot claim except blindly. Each blind claim costs a mark, and the player cannot match the rival's upheld claims. Nor can it tell stale slots from fresh ones. A last-8k player (about 23 rounds) misses ~60% of writs at load 1.

**The position does NOT show:** histories, Houses, witnesses, past writs and rulings, fired codicils, opponent seal rounds, or which items were seized or claimed.

## Questions drawn at use time
A writ combines four things:
- a deed-type from 9 options;
- a manor from 8;
- a window, i.e. an end round (≤88) and one of 4 lengths;
- a filter with 33 values (none, a witness, or a House).

That gives 9·8·88·4·33 ≈ **840k writs at load 1** (3.2M at load 3). Each answer is a subset of about 250 estate items. A table of answers is impossible. The only sufficient statistic is each item's raw deed list.

**Relevance depends on later play.** Whether an old deed matters depends on where that heirloom sits when the writ is drawn (seizures, claims, banking and selling all happen later). A deed from round 12 becomes claimable only if that item lands in the opponent's Estate by round 60.

**Codicil questions are combinatorial too.** The question "is (Hythe, Book) still possible in slot 3?" depends on a seal round and on every Book escort into Hythe after it.

## Non-derivable record and the 1,000-token note
**Item-fact count at load 1.** About 290 non-sold heirlooms could end up in an Estate.
- Each has about 4 movement deeds. Each deed needs its round (~6.5 bits, because window edges are exact), its type and actor (~2.5), its manor given the previous step (~1.6) and its witness (4.6), for ~15 bits per deed.
- Each item also has a House (3 bits).
- So 290 × 63 ≈ 18 kbit. Subtract what is derivable: the current location (~2 bits per item) and the predictable actor (~1 bit per deed).
- That leaves **≈ 15 kbit at load 1, ≈ 31 kbit at load 2, ≈ 60 kbit at load 3.** The codicil sub-record is only ~0.3 kbit.

**Honest caveat.** Items in one pile share a round and a witness, so the independent entropy of all decisions plus chance is lower: **~7 kbit at load 1** (≈1.6k from actions, 3.2k from arrivals, 2.5k from witnesses).
- A bit-packed replay code of the whole game could therefore fit at the top of the 5–8 kbit range.
- Answering a writ from that code needs a full rules replay of ~500 moves.
- No item-indexed note comes close. At loads 2–3 even the replay code overflows.

**The best item-indexed note** (~12–20 tokens per item history) covers 50–80 of the 290 items. It would keep:
- the opponent-Estate items that are high-worth or majority-relevant;
- exact rounds;
- the codicil masks.

It must drop one of three things:
- the witnesses, which loses every witness-filter writ (1/3 of writs);
- the Houses, which loses another 1/3;
- or most items.

**Measured guess:** upheld claims fall from ~1.0 to ~0.35 per player per probate, with some extra dismissals. That is ≈ 20–30 points per game at load 1, against a typical strong-player margin of 10–15.

## Memory value under a uniform opponent model
Every memory use rests on hard constraints:
- the public deed log, which is the provenance behind each writ's verdict;
- rulings;
- firing lines;
- non-firings against public seal times, which are exact exclusions.

A uniform prior over the 40 conditions per slot, filtered by these constraints, is exactly the posterior the reference player needs. No soft evidence is required.

## Reference player and the value of information
- **Search sees the information.** Information arrives only as a by-product of deeds that have their own value (banking, raiding). Inside a sampled world, search sees the consequence of the information: a Seize codicil that takes a 6-item pile, or a claim that flips a majority. "Bank a mixed cheap pile now to clear the home slots" shows up as safer later banking within the same rollout.
- **Nothing is bought.** There are no paid enquiries.
- **Concealment is a small share of skill (~10%).** It lies in timing seals, because sealing right after the rival's hub swells signals a home trap. Search cannot see this.
- **Claims are exact.** With full history, IS-MCTS evaluates claims exactly.
- **A standard guided IS-MCTS should suffice.** Rollouts should use a claim heuristic.

## Creativity: competing plans and the strategy book
**Plans:**
1. **Hub banker:** guard and bank your own hub in big piles, accepting codicil risk.
2. **Raider:** harvest near fields before drift delivers them to the rival, and strip the rival's hub.
3. **Trapper/merchant:** sell exposed items for coin, and fund Seize codicils on the rival's home and hub.
4. **Clean estate:** keep histories short, let the rival's contested items feed your claims, and play for the majority marks.

**An open position.** Your Steward is at Hythe with 6 items (3 Jewels), and the rival sealed slot 4 last round. These options are all near-equal:
- bank everything;
- leave the Jewels behind;
- walk to Fallow to stop drift on a rich pile;
- sell two dirty Books and seal at Dunmore.

**Book principles, each with a case where it is wrong:**
1. *Bank your hub once it holds 4+.* Wrong just after a fresh rival seal when the pile is mostly your majority kind.
2. *Seal Seize at the rival's home on their majority kind.* Wrong if their recent banking already probed that slot pattern, or if they habitually leave that kind behind.
3. *Claim only certainties.* Wrong when a majority flip is worth 2+ future marks and p > 0.4.
4. *Keep your Steward guarding.* Wrong when the rival's hub holds twice your pile.
5. *Sell items carrying "seized" deeds.* Wrong with one probate left, when worth beats exposure.

## Learning: skill curve and records
**First-timer mistakes and what they cost:**
- ignoring drift, which gifts 30% of arrivals to the rival;
- banking single-kind piles into fresh traps (a 6–10 point swing);
- never sealing;
- claiming blindly.

**Lessons that transfer across deals** (the ring geometry and rules are fixed):
- the drift geography;
- probe-then-bank;
- exposure hygiene;
- timing claims against majorities.

**What a record shows.** A load-0 record is ≈ 4.5k tokens in compact notation. It shows firings, the compositions of banked piles, sells and claim outcomes.

**Two fixed habits a scripted opponent could have:**
- (a) **Hub-at-4.** It always banks its hub with all kinds when the hub holds ≥4. Records show regular bank sizes. Exploit: seal Seize at its home on its hub's commonest kind. Gain ≈ +12% score.
- (b) **Home-sealer.** Every refilled slot targets your home on your majority kind. Firing lines repeat "Ash, Jewel". Exploit: bait a worth-1 Jewel, then bank freely. Gain ≈ +8%.

## Tracks served
- **Memory 4/5:** provenance writs over a combinatorial space, with large item-fact records. The entropy caveat applies at load 1.
- **Creativity 4/5:** four plans stay viable, and traps make "obvious" banking contestable.
- **Learning 4/5:** fixed geography lessons, visible in records, with exploitable habits.

## Seat balance
- The start player alternates by round.
- Claims alternate, starting with the round's non-starter.
- Ties go to P2, as compensation for P1 opening the game. Ties are expected in ~3% of games, and the tie rule is adjustable if self-play shows a bias.
- Expected balance is 47–53%.

## Why simple play loses
**Greedy with a correct posterior:**
- It never seals, because sealing gives no immediate points.
- It banks whenever it can. Against a uniform 1/40 posterior per slot it underprices targeted traps.
- It ignores drift and exposure, so it gets seized and out-claimed.

**Random and first-legal players** leak everything to drift.

Each is expected to score ≤ 30%.

## Closest existing games and how this differs
**Published games:**
- *Hearthstone Secrets / MTG traps:* hidden triggers, but one-shot, hand-based, and with no non-firing timeline inference or provenance.
- Pick-up-and-deliver conveyor games (e.g. *Automobile* flows, *Hansa*): no hidden conditional clauses, and no court over histories.

**Games already designed for this benchmark:**
- *Catchnet:* its hidden pouches drop where the opponent stops a train. Here, triggers are (manor, kind) clauses on the rival's own deliveries, persisting across seal epochs, with a public conveyor.
- *Writ & Tithe / Spurious Hands:* audits of hidden contents or forgeries. Here all histories are public; the hidden part is the codicils, and the questions are chance-drawn predicates.
- *Tell Season:* a Seal claims the layers stacked above it. It has no conditional firing.

## Determinization sampler
**Full-history view.**
- For each opponent slot, keep a 40-bit candidate mask. Reset it at the slot's seal round. On each of your deeds, clear the matching bits for slots sealed earlier, excluding slots above a firing slot.
- Masks are independent, so exact factorised sampling is uniform per slot over its mask.
- The cost is about 5 µs per sample.
- Future chance is drawn fresh.

**Subset view** (present-only, last 8k tokens, or a note):
- Apply only the remembered deeds.
- If a slot's seal round is unknown, treat only deeds known to be later as exclusions.
- For forgotten item histories, sample the pre-window path forward from a drift-biased random walk ending at the first remembered location. Draw Houses and witnesses uniformly.
- This is factorised per item and costs ≤1 ms.

## Size estimate
- **Decisions per game:** 118 / 520 / 1,040 / 1,980.
- **Branching:** a move turn has ≤17 options; seal sub-decisions have 8 and 5; claims go kind, then block, then item, each ≤25.
- **Action ids:** about 60 (Move 12, Sell 4, Seal 1, manor 8, kind 5, stop 1, claim-kind 4, item or block index 25).
- **Chance nodes:** kind 4, worth 3, House 8, field 6, witness 24; writ parts 9, 8, ≤30, 4, 3, ≤24.
- **Events:** ~1.3 lines per decision.
- **Playout:** about 8 ms at load 0 and about 35 ms at load 1.

## Risks
1. **Recall quiz.** Claims could dominate the score. If so, cut claims to one per probate or raise the dismissal penalty.
2. **Traps too rare.** Uniform 40-way slots may make traps negligible to search. Watch the seize frequency; if it is low, shrink the condition space (e.g. homes and hubs only for Seize).
3. **Note at load 1.** The load-1 note test may be closer than the item count suggests, because of the entropy bound. Loads 2–3 are safe.

## Mechanics tags
hidden standing triggers · non-firing inference · pick-up-and-deliver · conveyor drift · provenance court · combinatorial writs · area majority · exposure management
