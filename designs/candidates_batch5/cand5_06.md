# Pilot's Oath

## Pitch (2 sentences)
Two harbour pilots must, every turn, swear one true statement about their changing hold, and each oath moves a shared tariff. They then ship sealed crates whose visible duty chit records that tariff. Late in the game the harbour master recalls an arbitrary old round and lets one pilot charge the other about their hold back then or seize an old crate, so a full record of past oaths, tariffs and audits turns into points.

## Components
- 6 goods: Salt, Tea, Wool, Iron, Rum, Cloth.
- A bottomless bag: each draw is an independent, uniform random good.
- A price track per good, 0–6.
- A quay of 3 face-up crates.
- Per player: a private hold of 6 crates and a warehouse row of slots. Each slot holds a sealed crate plus a face-up duty chit.
- A recall score track.

## Rules
**Setup.** All prices start at 3. Each player privately draws 6 crates. Draw 3 crates face-up to the quay. The game lasts R = 24 / 90 / 180 / 360 rounds (load 0/1/2/3).

**Round r.** The starter is Player 1 if r is odd, Player 2 if r is even. The starter takes a turn, then the other player. Then comes a recall (only if r ≥ 7), then the ebb.

**Turn.**
1. *Docket (chance).* Three distinct goods are named (20 outcomes).
2. *Testify (mandatory).* Make one TRUE statement about your current hold, concerning one docket good G:
   - "I hold no G": G price −1.
   - "I hold exactly one G": no change.
   - "I hold at least two G": G price +1.
   - "I hold at least three G": G price +2.
   Prices stay within 0–6.
3. *Ship and refill (one action).* Name a good G in your hold and a source (quay crate 1–3, or the bag).
   - The G crate goes face-down into your warehouse slot r, with a face-up chit showing G's current price (its bond).
   - Then take the named quay crate (public; the quay is refilled from the bag) or draw from the bag (only you see the result).
4. *Audits (chance, only if r ≥ 7).* For each player in turn, a random round t ≤ r−6 and a random good G are drawn. The engine announces whether that player's hold, at their testimony in round t, contained any G.

**Recall (r ≥ 7).** The examiner is the starter; the other player is the owner. Rounds with r mod 4 ∈ {1,2} hold a Charge; other rounds hold a Seizure.
- **Charge.** Chance draws a round t ≤ r−6.
  - The examiner either waives or names any menu statement about the owner's hold at the owner's round-t testimony.
  - Bounties: "no" 2, "exactly one" 2, "at least two" 3, "at least three" 6.
  - The owner then either *settles* (the examiner scores bounty−1; nothing is revealed) or *stands* (the statement is checked publicly: if true, the examiner scores the bounty; if false, the owner scores 3).
- **Seizure.** Chance draws one of the owner's face-down crates in slots ≤ r−6 (skip if there are none).
  - The examiner either waives or names a good.
  - The owner either *settles* (the examiner scores max(0, chit−1); the crate stays sealed) or *stands* (the crate is turned face-up).
  - On a stand: if the good was named correctly, the crate moves with its chit to the examiner's warehouse; otherwise the owner scores 3.

**Ebb.** Every good priced 5 or 6 drops by 1.

**End.** After round R, each player scores recall points plus the chits of every crate in their warehouse. Higher total wins; ties go to Player 2 (komi 0.5).

**Observations.**
- Public event lines: dockets, testimonies with price changes, each shipment's slot and chit, quay takes and refills, audits, recalls.
- Private: your own blind draws and the goods you ship.

**Position shown:** round, prices, quay, current docket, your hold, both warehouses (slot, chit, face-down or revealed good), recall points.

**Position NOT shown:**
- any past price, testimony, docket, quay content, audit, or recall event;
- your own past holds or draws;
- the good inside any face-down crate, including your own.

## Load parameter
Load only changes R. Each extra round adds two hands and two crates per player, and every one of them stays eligible for recalls and audits for the rest of the game. So what matters grows with load, not just the length.

**Decisions.** Each round has 2 testimonies and 2 ship actions, plus a recall. A recall is 1 examiner decision plus about 0.75 owner decisions (the owner does not decide after a waive), so about 1.75.

**Log lines per round, seen from one seat:**
- per turn: docket, testimony, ship/refill, quay refill (~0.4), 2 audits, about 5.4 lines; ×2 = 10.8;
- recall: 3 lines;
- ebb: ~0.6 lines.
That is about 14.4 lines per round. Full-sentence lines average ~24 tokens, giving ≈345 tokens per round.

| load | R | decisions | history tokens at last decision |
|---|---|---|---|
| 0 | 24 | 96 + 18×1.75 ≈ 128 | ≈ 7k |
| 1 | 90 | 360 + 84×1.75 ≈ 507 | 90×345 − 0.7k (rounds 1–6 have no audits or recalls) + 0.3k setup ≈ 31k |
| 2 | 180 | ≈ 1,025 | ≈ 62k |
| 3 | 360 | ≈ 2,060 | ≈ 124k |

This works out to about 62 tokens per decision. Lines are words ("Round 41, Player 2 testifies: 'I hold at least two Rum.' Rum price 3 → 4."), not digit strings.

## Hidden information and chance
- **Hidden:** each player's hold at every past and present testimony, their blind draws, and the good in every sealed crate. Owners also see only the chit on their own crates.
- **Chance decides:**
  - dockets (which truths may be told);
  - draws and quay refills;
  - recall and audit targets (which old events become relevant).
- **Chance does not decide who wins.** Bond scores come from timing choices, and recall points come from inference.

## Why it is strategically deep
- **Bond chaser.** Swear "at least three Tea" (+2), ship Tea at 5, before the ebb. Big chits, but the crate is exposed: the chit matches the Tea price, and the hold is pinned.
- **Shadow shipper.** Ship only goods whose price ties another good's price, so the chit is ambiguous. You can even swear a price up or down just to create a tie. This means accepting lower bonds.
- **Saboteur.** "No Iron" (Iron −1) right before the opponent's turn cheapens their likely shipment. It can also break the price tie that was hiding their crates.
- **Quay hoarder.** Take public crates to set up +2 oaths. Every take is a hard fact the opponent can later charge on.
- **Inquisitor.** Harvest recalls by reconstructing the opponent's old holds.

**Tensions:**
- The oath that pumps a price also pins your hold.
- Shipping at a peak exposes the crate.
- Prices are shared, so your +1 may bond the opponent's next crate.
- The docket often offers only damaging truths.

**Reading the opponent** comes mainly from hard constraints. To predict their next shipment you track their current hold (oaths, quay takes), and you price your oath accordingly.

## What a player must remember
| Fact | Logged | Used | Cost of forgetting |
|---|---|---|---|
| Opponent's testimony at round t | once, at t | at a charge on t, or on t±4 (smoothing); median ~30 rounds ≈ 10k tokens later | loses the near-certain charge (+1 to +5) |
| Price vector when each crate shipped (derivable only from all past oaths and ebbs) | at t | at a seizure on slot t | the chit alone no longer narrows the crate's good: guesses go from ~60% to ~20% right, and a wrong stand gives the owner 3 |
| Opponent's quay takes | at t | crates known to be in the hold until shipped; constrains holds t..t+k | weaker charges and seizures |
| Audit answers | random, about old rounds | combined with oaths near that round, at later recalls | posterior errors |
| Stood recall results | at recall | re-interpret neighbouring hands and crates | same |
| Own holds and shipped goods per round | private, at t | your settle/stand decision when you are charged or a crate is targeted | settling false charges or standing on true ones: −2 to −8 each |
| Own oaths and what audits revealed about you | at t | judging which of your crates are exposed when choosing ambiguous shipments | over-exposed shipping |

**Re-observation is rare:**
- Each hold is the subject of one testimony.
- Audits give each old hold about two binary facts over a whole load-1 game.
- Each crate is opened at most once; about 25% are ever opened.
- The last 8k tokens contain about 23 rounds and about 46 audits per player, scattered over all old rounds. They hold no old oaths and no old price vectors.

## Late-reference mechanism
- Every recall and every audit draws an arbitrary old round or slot uniformly from the whole cooled past.
- When a round is logged, nobody can know whether it will be charged, seized, or audited, or which neighbour's evidence will be needed to smooth it.
- At round 80 of 90, a recall target is older than the 8k-token window with probability ~80%. Over a whole load-1 game, ~55–60% of recalls fall outside it.

## Sufficient statistic and the 1,000-token note
**Exact sufficient statistic.** It is the full per-player chain: oath, quay take or blind refill, chit with its price context, audits on that round, recall results, and your own hold and ship. The posterior of hold t is a forward-backward (smoothing) product. A later audit or stand at t±3 changes it.

**Why a table of current beliefs fails.** Keeping current beliefs about each old round goes stale. Those beliefs can be updated correctly only by recomputing them from the raw facts.

**Compact lossless note, per round (tokens):**
- opponent oath 3, opponent refill 2, opponent audits 4;
- own hold 4, own ship 1, own oath 3;
- recall 6, anchor 2.
That is ≈ 25–30 tokens per round: **≈2,600–2,900 at load 1**, ~5,500 at load 2, ~11,000 at load 3. Price history is derived from both players' oaths, so dropping own oaths breaks it.

**Best 1,000-token note at load 1:**
- per opponent round, the oath and the chit candidate set (~6 tokens);
- own holds compressed (~3 tokens);
- drops audits, quay takes, own oaths and smoothing context.

**Estimated cost:**
- charge choices off the oath round get much worse;
- seizures lose about 15 percentage points of accuracy;
- some own settle errors survive.

Net: about 40% of the full-memory recall edge is lost. That is worth roughly 30–40 points in a game where bond totals are ~270 per player, an estimated 60–65% win rate. Honestly, this is borderline at load 1 and clear at loads 2–3.

**Printed memory aid.** A per-round table of prices, oaths and chits would recover the seizure part. It would still miss audits, smoothing and own holds.

## Memory value under a uniform opponent model
Every useful inference is a hard constraint:
- truth of the oath at t;
- hold transitions (hand_{t+1} = hand_t − ship + refill);
- ship ∈ hold;
- chit = price of the shipped good at t;
- public quay takes;
- audit answers;
- stood recalls.

The sampler treats ship and oath choices as uniform among the legal options, and it still extracts all of this. None of the memory value relies on "why did they choose that".

## Forced reveal: what the choice does
**Mechanical effect.** Each oath moves a shared price by −1, 0, +1 or +2. That price:
- sets the bond of your own crate shipped this turn;
- changes the opponent's next bond;
- creates or breaks the chit ties that hide crates;
- gets cut by the ebb.

**No always-safe option.** The docket limits you to 3 goods, and for each good your hold makes exactly one of no / one / ≥2 true (plus ≥3 sometimes). Often every available truth either moves a price against you or pins goods you are about to ship. The zero-effect "exactly one" pins an exact count.

**Hard information given away.** Each oath fixes a count band in hold t. It also constrains holds t±k and the crates shipped from them, and it hands the opponent a sure charge on round t.

**Soft information only.** "Why that good?" Under a uniform model this is invisible.

## Reference player
IS-MCTS sees most of the skill:
- price effects and bonds are immediate;
- chit ambiguity is a hard constraint in its own sampler;
- recall exposure appears in rollouts, because rollouts play future recalls on the sampled old holds.

Pure concealment and signalling ("they hid Tea, so they plan Tea") is an estimated ~15–20% of reveal skill.

**Small solvable version:** 3 goods, holds of 3, prices 0–3, 4 rounds, one charge and one seizure at the end. Roughly 10^6 information sets, feasible for MCCFR. It can measure the signalling share exactly.

All memory filters work with search, because the sampler accepts any subset of observations (below).

## Seat balance
- Sources of edge:
  - The second mover in a round sees the first oath before shipping.
  - The final round's last mover sets the last price.
- Neutralised by:
  - alternating starters every round;
  - R is even;
  - examiner roles alternate, and each player examines an equal number of charges and seizures;
  - komi 0.5 to Player 2 breaks ties. Raise it to an integer 1–2 if self-play shows a residual edge beyond 55%.

## Why simple play loses
- **Greedy** always pumps and ships the top-priced good. It leaves crates with unique chits (seizures at about 80% accuracy) and holds with strong oaths (sure charges). It never charges, because blind charges and seizures have negative expected value:
  - charge "no G" against a perfect owner: 4p−3 at the prior p≈0.33;
  - seizure: 2b/6 − 15/6 < 0 for every chit b ≤ 6.
- **Random** play wastes bonds, stands on true charges, and settles on false ones.
- **First-legal** play is deterministic and exploitable. All three should land well under 35% against strong search.

## Closest existing games and how this differs
**Published games:**
- **Sherlock 13** (truthful "how many X do you have" answers): there, others ask and holdings are static. Here the testifier chooses the truth, the truth moves a market, and holdings churn every turn.
- **Cryptid** (truthful cube/disc placements): its clues are static and there is no economy.
- **Sheriff of Nottingham** (declared cargo): it allows bluffing and inspection; Pilot's Oath has no lies.

**Benchmark games:**
- **Lamproom Inquest and Saros Seals:** free claims that can be false, plus challenges. Pilot's Oath has no challenges; oaths are forced and always true.
- **Writ & Tithe and Spurious Hands:** old-crate audits from goods flows or a ledger. Here the core loop is the forced menu oath as a price lever. Old crates are inferred from a chain of hold oaths and price ties. Recalls also charge past *holds*, not only lots.
- **Tidewatch Manifest:** priced challenges on manifests. No equivalent here.
- **Fogbar Pilots:** shares only the theme.
- **Waggle Toll:** the victim picks a leak of a scout. Here the actor picks its own truth.

## Determinization sampler
Each player's hold is a hidden Markov chain over multisets of 6 goods from 6 types: 462 states.

**Transition per turn:**
- ship G with probability 1/|distinct goods held|, masked to goods whose price at t equals the chit;
- then refill: known (quay take) or uniform over 6 (blind draw).

**Emissions (all local):**
- oath truth;
- audit answers;
- stood charge results;
- revealed crate goods.

**Procedure.** Keep forward messages: a sparse 462×≤36 transition, ~17k multiply-adds per turn. When an observation about an old round t arrives, recompute from t onward (≈1.5 ms at load 1 with numpy).

**Cost per sample:**
- the opponent's current hold only: ~20 µs, from the last forward message;
- the full past (needed in rollouts that reach recalls): lazy backward sampling, ~1 ms per sample.

Future chance events are i.i.d.

**Subset views.** Drop the emissions, quay takes and chit masks whose observations, or whose price context, are not retained. Your own hold history is sampled backward the same way, anchored at your current hold. This is exact with respect to the retained set (a relaxation of the full posterior).

## Size estimate
- **Decisions per game:** ≈128 / 507 / 1,025 / 2,060 at load 0/1/2/3.
- **Branching factor:**
  - testify: 3–6;
  - ship/refill: ≤24;
  - charge: 25;
  - seizure: 7;
  - settle/stand: 2.
- **Action ids:** 24 + 24 + 25 + 6 + 2 = 81.
- **Chance nodes:** ≤20 outcomes. Targets are drawn in two stages (block of 16, then index).
- **Events:** ~2.8 lines per decision.
- **Playout cost:** a random load-1 playout is ~1,500 nodes with O(1) count checks, about 15 ms in Python.

## Risks
1. **Note-compressibility at load 1.** The compact lossless record is only ~2.8× the note budget. Raise the audit rate, or set R=100, if the summary test lands below 0.60.
2. **Chit ties may dominate.** Seizures could become either trivial (unique prices) or hopeless. Tune the price range or the seizure penalty.
3. **Variance and cost.** Draw-driven bond variance could swamp the recall edge, and full-past sampling inside rollouts may be slow. Mitigations: scale bounties; sample old holds lazily.

## Mechanics tags
forced true testimony · menu statements · shared price track · sealed shipments with visible duty chits · price-coincidence concealment · hidden-Markov hold chains · random old-round recalls · settle-or-stand adjudication · chance audits · alternating examiner
