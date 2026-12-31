# Crossways Almanac

## Pitch
Two augurs send pilgrims through a four-road crossing while an oracle speaks omens: cryptic comparisons that count traffic in one arbitrary old frost plus the next few frosts, and name long-gone pilgrims by number. Each augur pledges sides on omens and steers the traffic, so winning depends on remembering which pilgrims passed when, carrying what.

## Components
- A crossing with four roads: North, East, South and West.
- Pilgrims. Each has a **guise** (grey, ochre, blue, white or red), an **entry road** and a hidden **gift** (salt, wine, iron or wool). Chance draws every attribute uniformly and independently.
- Wanderers. These are pilgrims passing by chance. Nobody knows their gifts.
- Omen stones. Each shows an omen's number, value, due frost and the two pledges. The omen's words are spoken once and are not written on the stone.
- Score track.

## Rules
**Setup.** Each player is dealt 4 pilgrims, which only the owner sees. Scores start at 0, and Player 2 holds komi 0.5. The game lasts F frosts (see Load). Player 1 leads odd frosts and Player 2 leads even frosts.

**Frost t:**

1. **Oracle.** Chance speaks two omens, numbered in sequence:
   > "Omen n, value v, due frost B: counting frost a and frosts t–B, pilgrims [P] shall outnumber pilgrims [Q]."
   - B = min(t+d, F), with d uniform in 0–3.
   - The anchor frost a is uniform over 1..t−1. Frost 1 has no anchor.
   - P and Q share one shape. Each has a road part ("entering by R" or "leaving by R") and optionally "in guise G" or "bearing gift K".
   - Each value R, G or K is either literal or a reference: "the road #j entered by / left by", "the guise of #j" or "the gift of #j". Here j is uniform over all earlier passages.
   - v = 1 + number of references + (1 if the shape has a gift).
   - The lead pledges KEEP or BREAK on the first omen, and the other player pledges on the second. A pledger's opponent holds the opposite side.

2. **Passages.** There are six turns, alternating, with the lead first. On a turn the player either:
   - **Sends:** chooses a hand pilgrim and an exit road other than its entry road. The pilgrim passes, showing its guise, entry and exit but not its gift. The player then draws a replacement privately.
   - **Consults** (at most once per frost): chooses an open omen with an unrevealed gift reference. That gift is unveiled publicly.

   After every turn, two wanderers pass. The first enters by the road just used as an exit (a random road after a consult). The second enters by a random road. Each wanderer gets a random guise, a random exit other than its entry, and a hidden gift. Every passage, sent or wandering, takes the next number #1, #2, …

3. **Verdicts.** Each omen due this frost is tallied over its frames (anchor frost plus t..B).
   - A player's pilgrim counts 2 and a wanderer counts 1.
   - If P is strictly greater than Q, the omen is KEPT. Otherwise it is BROKEN, so ties break it.
   - The holder of the winning side scores v.
   - The referee announces both tallies and every referenced gift. For each gift clause, it also lists the numbers of the in-frame pilgrims that match the road part and bear that gift.

4. **Toll.** Chance names one pilgrim that passed at least 3 frosts ago and whose gift is not yet public, and unveils its gift.

**End.** After frost F, the higher score plus komi wins. Draws are impossible.

**Observations.** Every event above is logged as one line. Your own draws are logged only to you.

**Position shown.** The frost number, the lead, the scores, your hand, the open omen stones and the next passage number. Nothing else is shown.

## Load parameter

The rules are identical at every load. Only F changes.

**Per-frost log, one player's view:**

| Line type | Count × tokens | Total |
|---|---|---|
| Omen lines | 2 × ~50 | 100 |
| Pledges | 2 × 12 | 24 |
| Sends | 6 × 20 | 120 |
| Wanderers | 12 × 16 | 192 |
| Own draws | 3 × 14 | 42 |
| Verdicts (gift lists ~55, plain ~25) | 2 × ~40 | 80 |
| Toll | 1 × 12 | 12 |
| **Total** | | **≈570 tokens** |

That is about 8 decisions per frost (6 turns + 2 pledges), or **≈71 tokens per decision**. All lines are word-based; the only digits are short passage numbers.

| load | F | decisions | passages | history at last decision |
|---|---|---|---|---|
| 0 | 16 | 128 | 288 | ≈9k |
| 1 | 56 | 448 | 1,008 | ≈32k |
| 2 | 112 | 896 | 2,016 | ≈64k |
| 3 | 224 | 1,792 | 4,032 | ≈128k |

What grows with load is the remembered content, not just the length:
- the pool of anchor frosts and referenced pilgrims doubles each time;
- own unrevealed gifts double;
- the gift constraints from verdict lists double;
- the median reference delay doubles (≈t/2 frosts).

## Hidden information and chance
**Each player's private information:**
- Their hand: 4 pilgrims, each with guise, entry and gift.
- The gifts of their own sent pilgrims, until a verdict list, a toll or a consult reveals them.

**Hidden from both players:** the gifts of wanderers.

**Uncovered gradually by:**
- Verdict lists. Each pilgrim in scope learns either "is K" or "is not K".
- Referenced-gift unveilings.
- Tolls (one per frost).
- Consults.

**Chance decides:**
- deals and wanderers;
- omen text: shape, values, anchors and references;
- tolls.

Chance mostly shapes what can be known and what is at stake. Players' pilgrims count double, so the two players control about half of each tally's weight. The retro (anchor) part of a tally is fixed history, so it is known exactly by those who remember it. Per-omen noise averages out over about 110 omens at load 1.

## Why it is strategically deep
**Pledging is forecasting under steering.** When you pledge, you must estimate:
- the fixed anchor-frost tally;
- what the references resolve to;
- your own and the opponent's capacity to push the open frames.

The opponent's pledged side is public, so you know which way they will push. You do not know their hand.

**Every send touches many omens.** About 10 omens are open at once. A single pilgrim counts for or against several of them through its entry, its exit, its guise and its gift. Routing is a multi-objective trade-off: an East exit might win omen 41 and lose omen 43.

**The first wanderer follows your exit.** It enters by the road you just used as an exit. That gives you indirect control over "entering by" clauses, or a way to accidentally feed the opponent's.

**Hand management matters.** You can hold a wine-bearer with a red guise for a high-value omen due in three frosts. Or you can spend it now. Draws are random, so a spent pilgrim is not replaceable.

**Consult trades tempo for information.** You lose a send, but the unveiling also informs the opponent. It is worth it only when you don't know the referenced gift and the omen is close.

**Some omens are dead on arrival.** If a reference makes P and Q identical, BREAK is certain. If a remembered anchor frost already decided the comparison, the omen is a sure thing that deserves no further sends. Spotting these frees sends for contested omens.

**Viable plans:**
- concentrate on a few high-value omens;
- spread sends to hedge;
- harvest omens that reference your own pilgrims' gifts, where you have an information edge;
- deny the opponent such omens by consulting.

## What a player must remember

| Fact | Appears | Used | Cost of forgetting |
|---|---|---|---|
| Passage rows: number, frost, sender or wanderer, guise, entry, exit | once, at passage | when a later omen anchors on that frost (uniform over the past) or references #j; median delay ≈t/2 frosts (≈8–16k tokens at load 1) | anchor frames carry ≈25–35% of a tally's weight; a missed road reference is right only 1 time in 4 and can flip which clause is counted |
| Own gifts of sent pilgrims | own draw line | gift references to #j, and gift clauses in anchor frames | lose the owner's edge on gift-clause omens |
| Verdict gift lists (K, or not-K for in-scope pilgrims not listed) | verdict lines | later gift references and anchors on those pilgrims; meaningful only together with the passage rows that define scope | opponent and wanderer gifts become unknown again |
| Toll, consult and reference unveilings | once | the same as above | the same as above |
| Open omen texts | spoken once | for up to 4 frosts (≈2.3k tokens) | present-only players cannot know what open stones say |

**The position does NOT show:**
- any past passage or its attributes;
- omen words, anchors or references;
- partial tallies;
- own sent gifts;
- any unveiled gift or verdict list.

**Re-observation is capped.** A passage's public attributes are never shown again. A gift is announced again only if its pilgrim falls inside a later gift-clause frame, which happens fewer than about 0.3 times per pilgrim per game on average.

## Late-reference mechanism
Every omen carries an anchor frost drawn uniformly from the entire past, and 0–2 ordinal references "#j" drawn uniformly over all earlier passages. The clause shape is drawn only when the omen is spoken.

When a passage is logged, nobody can know:
- whether its frost will become an anchor;
- whether it will be referenced;
- which of its attributes (entry, exit, guise or gift) will matter.

So every raw detail of every passage is potentially decisive, possibly 40 frosts later.

Tolls also name arbitrary old pilgrims. An unveiling reinterprets earlier verdict lists, for example by turning "#88 not salt" into "#88 is wool". It also changes the count in any later omen anchored on #88's frost.

## Sufficient statistic and the 1,000-token note
**Minimal decision-sufficient summary at load 1:**
- The full passage register: 1,008 rows of about 8.6 bits each.
- Own gifts: about 336 × 2 bits.
- Per-pilgrim gift domains from about 75 verdict lists, plus unveilings: about 4 kbit.
- Open omens: about 350 tokens.

That totals about 14 kbit. Written in plain, reliably decodable notation it is about 6–7k tokens; it scales to about 13k at load 2 and 26k at load 3.

**It is not a current-state table.** Future omens query arbitrary predicates over arbitrary past frosts: about 8 road parts × 9 extras × 1,008 pilgrims. Precomputing counters for all of them is larger than the register itself. The register is essentially the log in tabular form, so it can be appended to, but it cannot be shrunk.

**Being honest about compression:**
- A "memory aids" table of the register, own gifts and gift domains does capture almost everything. It is about 5× smaller than the raw log, and still about 6× too large for the note.
- An adversarial binary packing at more than 10 bits per token could approach about 1.5k tokens. Readable summaries cannot.

**Best 1,000-token note at load 1:**
- Open omens, resolved, with their anchor tallies already computed: about 350 tokens.
- Recent frosts' rows, or own gifts compactly: about 650 tokens.

It must drop the register for about 85–90% of frosts. That makes it blind on about 75% of anchors and references for omens drawn after frost 15.

**Expected cost:** pledge accuracy falls from about 75% to about 58%, and sends are misallocated on dead or decided omens. The estimated full-memory win rate is about 0.68–0.72 against the note player, about 0.70 against the last-8k player, and above 0.85 against the present-only player.

## Memory value under a uniform opponent model
All memory value rests on hard facts:
- public passage attributes;
- chance-drawn anchors and references;
- verdict tallies and lists;
- unveilings.

None of these is inferred from the motives behind the opponent's choices. Even if opponent choices are treated as uninformative, you still need the exit of #212 to know which clause an omen counts. You still need frost 9's traffic to know the retro tally, and your own #57's gift to know what K means.

Concealment cannot neutralise this. Passages are public no matter how anyone plays.

## Seat balance
- The lead alternates each frost, and each player pledges one omen per frost.
- F is even, so Player 2 leads the final frost and Player 1 sends last in it. Two random wanderers follow that send, which dampens the edge.
- Komi 0.5 to Player 2 covers the residual last-mover edge and rules out draws. It should be tuned from self-play to the 40–60% band.

## Why simple play loses
**Greedy one-move lookahead.** Points arrive only at verdicts. Greedy play pushes the omen due now and burns pilgrims that are needed for higher-value omens later. It also ignores the first-wanderer effect, never consults, and pledges without regard to steering capacity.

**Random play.** It spreads sends across omens that cancel each other, and pledges sides that are dead on arrival.

**First-legal-move play.** It always pledges KEEP and always sends slot 1 to the first road. It is exploited by every BREAK-favoured omen.

**Deep search.** It values sure, dead and contested omens differently and focuses its sends.

## Closest existing games and how this differs
**Published games.**
- Proposition or prediction games such as *Wits & Wagers* have wagers. Here there are no stakes: sides are assigned by a single pledge, and both players then physically steer the outcome.
- *The Oracle of Delphi* has oracle dice that choose tasks, with no checkable prophecies.
- Traffic or majority games such as *Thurn and Taxis* and *El Grande* have no hidden attributes and no retro-anchored predicates.

**Games already designed for this benchmark.**
- *Saros Seals:* claims there concern single face-down cards dawning in order, with back/challenge. Here the claims are chance-generated relational predicates over a shared traffic stream, with no challenge step.
- *Monsoon Forwards* and *Writ & Tithe:* public contracts with private fulfilment. Here nothing is fulfilled privately: both players and chance feed one public tally, and the sides are zero-sum.
- *Belated Salon:* critics privately chosen by players judge an epoch. Here chance anchors frosts and both sides know the predicate.
- *Spurious Hands:* registry verdicts on archived lots. That shares the spirit of the late reference, but its core is provenance judgement, not steering.
- *Lamproom Inquest:* testimony made by players. Here only the oracle speaks.
- *Homing Season, Long Bore Post, Wreck Almanac:* there is no recycling, no queue and no permutation deduction here.
- This is not a forced-reveal game. The only voluntary reveal is consult, which reveals any gift, not specifically one's own.

## Determinization sampler
**Full view.**
- Every past passage's public attributes are known.
- Each unknown gift (opponent's sent pilgrims and wanderers) gets a domain: {all 4} minus the not-K exclusions, or a singleton if listed or unveiled.
- Gifts are i.i.d. a priori and all constraints are per-pilgrim, so the posterior factorises exactly. For each unknown gift, sample uniformly from its domain.
- The opponent's hand is 4 fresh i.i.d. pilgrims, since uniform-policy plays carry no information.
- Future chance comes from a fresh RNG.

Cost: about 1,000 domain draws plus the hand, ≈1 ms.

**Subset view** (present only, last 8k tokens, or a note).
- Rebuild the passage register from the remembered lines.
- Forgotten passages get i.i.d. guise, entry and exit. If a remembered verdict list names a passage, its road part (and guise, if the clause has one) is forced to match the clause.
- For open stones whose words are forgotten, resample the omen text from the oracle's chance nodes, conditioned on the visible number, value and due frost. Value fixes the number of references and whether there is a gift, which is still factorised.
- Gift domains come only from remembered lines.
- This is still a single forward pass at ≈2 ms.

## Size estimate
- **Decisions:** 128 / 448 / 896 / 1,792 at loads 0 / 1 / 2 / 3.
- **Branching:** a turn has 4 cards × 3 exits = 12 options, plus up to 4 consults. A pledge has 2.
- **Action ids:** 16 (slot × exit) + 12 (consult by stone slot) + 2 (pledges) = 30.
- **Events per decision:** about 4.5 log lines.
- **Chance nodes:** each has at most 30 outcomes. Passage attributes are 5/4/3/4. A reference "#j" is drawn as frost-tens, frost-units, then index ≤18; a toll is drawn the same way.
- **Random playout at load 1:** about 1,008 passages and 112 omens, with incremental tallies per open stone (~10 checks per passage). Estimated ≈20–30 ms with sampled-outcome fast paths.

## Risks
1. **Noise:** wanderers might make per-omen outcomes too random, so 1,000 vs 10 simulations separates weakly. The levers are raising the sworn weight to 3 or dropping the second wanderer, re-budgeting tokens with longer verdict lines.
2. **Memory gap too small:** the gap could concentrate in pledges (2 per frost) if routing is dominated by visible open stones. The levers are raising v for referenced omens or adding a second anchor at loads 2–3.
3. **Dense notes and weak search:** an exotic dense note could compress the register. Also, MCTS may struggle to evaluate about 10 interacting predicates without a tally-based rollout heuristic.

## Mechanics tags
prophecy/omen resolution, retro-anchored predicates, ordinal late reference, side pledging, shared-stream steering, hidden attributes with factorised constraints, chance tolls, hand management, tempo-for-information consult
