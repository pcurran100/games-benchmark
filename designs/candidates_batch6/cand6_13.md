# Tally Gates

## Pitch (2 sentences)
Two trading houses move strings of sealed crates through eight assaying customs gates to four markets, alongside heavy open guild traffic. At random times a census draws a fresh predicate over the whole raw passage log. Players claim the count, and the winner serves a writ that seizes a live crate which really contributed to it.

## Components
- **Board:** two wharves (North for P1, South for P2) and four markets (Mill, Quay, Fair, Abbey), joined by eight gates. Each gate has an assay good. Gates can be chartered by a keeper.
- **Goods:** salt, wool, tin, wine. Each market has four price tracks, each with a base and a current price.
- **Crates:** numbered as they are created. Each has a public size (1–3) and a good. A player's own goods are known only to them; guild goods are open.
- **Score track:** P2 starts with a komi of +0.5.

## Rules
**Map.** Each gate is listed as ends (assay good):
- Ash North–Mill (tin)
- Birch North–Quay (wine)
- Cedar South–Fair (tin)
- Dun South–Abbey (wine)
- Elm Mill–Quay (salt)
- Fen Fair–Abbey (salt)
- Gorse Mill–Fair (wool)
- Holm Quay–Abbey (wool)

Mill and Quay are **near** North; Fair and Abbey are near South.

**Setup.** Chance draws two permutations of base prices 3,4,5,6 over the goods. Mill and Fair use the first, Quay and Abbey the second. Every price starts at its base. Scores start at 0, and P2 gets +0.5.

**Strings.** Your crates at one depot form a string in arrival order. The first crate is the **lead**.

**Round.** There are R rounds (see Load). P1 acts first in odd rounds and P2 in even rounds. The round runs in this order:
1. Each player takes one turn.
2. Four guild caravans move.
3. Every price below its base rises by 1.
4. Census check.

**Turn: choose one action.**
- **Convoy.** Choose one of your strings and a gate leaving its depot. Its first four crates (or fewer) cross in order and join the end of your string on the far side. If your opponent keeps that gate, pay them 1 per crate. The gate assays every crossing crate and announces yes/no: "holds the assay good".
- **Sell.** At a market, sell your lead crate, or your first four crates (or fewer), in order. Each crate is revealed and scores size × the current price of its good there, plus 1 if the market is near your opponent's wharf. That price then falls by 1 (minimum 1).
- **Load.** Allowed only if you have at most cap−4 crates on the board. Chance deals four crates (size, good) to the end of your wharf string. You privately see the goods.
- **Charter.** Pay 5 points to become keeper of an unkept gate among Elm, Fen, Gorse and Holm that touches a depot holding one of your strings. A keeper never changes.
- **Pass.**

**Guild caravans.** For each caravan, chance draws a gate, a direction, and 1–4 open crates (good, size). The crates cross that gate, lead first, and then leave the board. Each crate arriving at a market lowers its good's price there by 1 (minimum 1).

**Passage.** A passage is one crate crossing one gate in one convoy or caravan. It has a round, gate, direction, mover, convoy position and companions. The crate's later fate also attaches to it.

**Census.** From round 4 on, at each round's end chance calls a census with probability 1/5. A census is forced if 6 rounds have passed without one. Chance then draws, in order:
- a gate;
- a past window (end age uniform over elapsed rounds; length 4, 8, 12 or 20);
- a mover (P1, P2, guild or anyone);
- a good (one of the four, or any);
- a twist: none; lead crates only; size-3 crates only; crate later crossed gate X; crate later sold at market Y (or the guild crate arrived there); crate travelled with a crate of good h.

The count C is the number of passages through that gate in that window that satisfy every term. Goods are judged by their true good.

The census then resolves in three steps:
1. The census leader claims a number from 0 to 24 ("24" means 24 or more). P2 leads the first census, and leadership then alternates. The other player then claims a different number.
2. C is announced. The closer claim wins and scores +1, or +3 if it is exact. If both claims are equally close, there is no winner.
3. The winner may serve one writ: name any crate on the board, or pass.
   - If the named crate has a passage counted in C and belongs to the opponent, it is **seized**. It is revealed, becomes the winner's crate, and moves to the end of the winner's string at that depot.
   - If the named crate has a counted passage and is the winner's own, it scores its size.
   - If the named crate has no counted passage, the winner pays 3 to the opponent.

**End.** After round R, every crate still on the board scores 1 for its owner. The higher score wins; the komi means there are no draws.

**Observations.** Every event is one public log line, for example "R88 P2 convoy Holm Quay>Abbey: #141 s3 no, #144 s1 yes (wool); duty 2 to P1". The one exception is your private line naming the goods you were dealt.

**What the table shows:** round, prices, bases, keepers, scores, every on-board crate (id, owner, size, string order), your own goods, and the current census terms and claims.

**What the table does not show:** past passages, assays, sales, caravans or censuses, or anything about crates that have left the board.

## Load parameter
| load | rounds R | cap | decisions | history tokens |
|---|---|---|---|---|
| 0 | 50 | 8 | ~128 | ~8.5k |
| 1 | 190 | 12 | ~490 | ~32k |
| 2 | 380 | 12 | ~975 | ~64k |
| 3 | 760 | 12 | ~1,950 | ~128k |

**Decisions per round:**
- 2 turns, plus 0.2 censuses × ~2.8 decisions (two claims and a writ about 80% of the time).
- Total ≈ 2.56 decisions per round.

**Tokens per round (load ≥1), estimated by line type:**
- Player turns: about 70% are convoys (~40 tokens, with per-crate id, size and assay), 15% sells (~32) and 15% loads (~24). That is ≈ 73 tokens per round.
- Census lines from player actions (claims, verdict, writ, ~45 per census): ≈ 9 per round.
- Guild caravans: 4 × ~16 tokens ("R88 guild Elm Mill>Quay: tin2 salt1 wine3") = 64.
- Census predicate lines: ~25 per census ≈ 5 per round.
- Private deal lines: ≈ 6 per round.

That is ≈ 157 tokens per round. Over 190 rounds this gives ≈ 30k by line estimate, or ≈ 32k after the digit-heavy ids are counted by a real tokenizer. This is ≈ 65 tokens per decision.

**Chance-generated share:** caravans, predicates and deals ≈ 75 of 157 tokens, about 48%.

**What load scales:**
- Load raises the number of rounds on the same map and price tables.
- Census windows reach uniformly over all elapsed rounds, so the relevant past grows linearly.
- At load 3, the 2,000-decision cap holds (~1,950).

## Hidden information and chance
**Hidden:**
- the goods of the opponent's crates that have not yet been revealed (at most 12 on the board);
- all future chance: deals, caravans, census calls and predicate terms.

**Revelation is a by-product of play:**
- each crossing gives a yes/no assay;
- sales and seizures reveal a crate fully;
- census counts are exact linear constraints over the unknown crates that matched.

**What chance decides:**
- mostly what players know (which predicates are drawn, what the traffic looked like);
- the deals affect value, but each player sees ~110 crates at load 1, so deal luck averages out.

## Why it is strategically deep
**Three economic plans:**
- *Shuttle:* load, cross one wharf gate, sell at a near market. Low exposure, but you sell into your own home prices, which the guild and the opponent's exports depress.
- *Export:* cross Gorse or Holm for the +1 per crate premium. This means more passages (exposure to writs), possible duty, and selling into the opponent's home prices.
- *Toll baron:* charter Gorse or Holm early (5 points) to tax the opponent's exports and steer their routes.

**Tensions:**
- **Selling now or waiting.** Prices recover 1 per round, but the guild and the opponent keep dumping.
- **Long strings or short ones.** A long string moves more crates per tempo but offers more writ targets.
- **Leaking goods.** Routing a tin crate out through Ash reveals it, while Birch is wine-assayed and would only say "no".
- **Which crate to seize.** A seized crate deep on the opponent's side can be exported at once.

**Reading the opponent:**
- assay history tells you which good their string at Mill holds, and therefore which price they will crash next;
- which of their live crates you can provably seize at the next census.

## What a player must remember
**Facts that matter later:**
1. **Guild caravans** (gate, direction, goods, sizes, order). These are logged every round and used by any later census whose window covers them. That is typically 5k–28k tokens later at load 1 (window ends are uniform over history).
2. **Player passages:** crate, gate, round, position in the convoy, companions, and later fate. These are needed for counts and for writs. A crate that crossed at round 40 and is still on the board at round 160 can be targeted ≈ 20k tokens later.
3. **Opponent assays and reveals.** "#47 tin? no" at round 30 and "wool? no" at round 70 leave #47 as salt or wine. This decides both whether #47 counts in a "good = wine" census and whether their Mill sale will crash your wine price.
4. **Sale and seizure reveals of dead crates.** These fix the goods behind their old passages, which still count in tallies.

**Decisions informed by memory:**
- (a) **Claim numbers** — the full traffic log.
- (b) **Writ targets** — routes of live crates combined with posteriors on their goods.
- (c) **Where and when to sell or route** — inferred opponent cargo, and your own exposure, which depends on your old routes and is not on the table.

**Cost of forgetting:**
- tally errors of ±2 or more lose most contests;
- a wrong writ costs 3 points;
- a missed seizure costs ~8 points.

**Re-observation is limited:**
- no past passage can ever be re-observed;
- an opponent crate is assayed only when its owner chooses to move it, about 2–4 times in its life.

## Questions drawn at use time
The census space is gate (8) × window end (~190 positions) × length (4) × mover (4) × good (5) × twist (1 + 1 + 1 + 8 + 4 + 4 = 19) ≈ 9 million predicates at load 1, and it grows with R.

**Why answers cannot be prepared in advance:**
- The twists "later sold at Y" and "later crossed X" give old passages a meaning that depends on events after them.
- The "travelled with good h" twist couples crates within a convoy.
- Answering an arbitrary draw exactly needs the passage list with timing, crate identity, order, companions and fates.
- A per-entry verdict table would be 9M × ~1,500 passages.
- No small table of counts exists, because window edges, mover, good and twist all vary independently.

## Non-derivable record and the 1,000-token note
**Load 1, entropy-honest count.** Identities of player crates inside a convoy are derivable from the actions plus the string order, so they are not counted separately.

| item | count | bits each | total |
|---|---|---|---|
| guild caravans (gate+direction 4, crate count 1.6, ~2.5 × (good 2 + size 1.5)) | 760 | ~14.4 | 10.9 kbit |
| player action choices | 380 | ~3.5 | 1.3 kbit |
| opponent sizes and revealed goods, assays not implied by a later reveal, own sold goods | | | 0.8 kbit |
| census verdicts still constraining live crates, and writ outcomes | | | 0.3 kbit |
| minus current-position-derivable last locations | | | −0.2 kbit |

**Total ≈ 13 kbit at load 1, ≈ 26 kbit at load 2, ≈ 52 kbit at load 3.** This is honestly a little under the 15-kbit target.

Most of the record is chance traffic. A passage outside every future window is irrelevant; that applies to ~35% of passages, so the value-weighted record is ≈ 9 kbit.

**This is not a current-state table.** Nothing collapses into running totals, because the twists, window edges and companion structure are drawn later.

**The best ~1,000-token note (≈ 6 kbit dense):**

| part | content | size |
|---|---|---|
| (i) | candidate goods for ≤12 live opponent crates | 0.03 kbit |
| (ii) | full routes of ~24 live crates | 1 kbit |
| (iii) | guild crate counts per gate × good × 4-round bucket (1,536 sparse cells) | ~2 kbit |
| (iv) | the same histogram for dead player crates | ~1.5 kbit |
| (v) | a coarse sale-market tag per dead crate | ~1 kbit |

**What the note drops:**
- exact window edges, which gives ±1–2 boundary error;
- lead / size-3 / companion structure;
- guild destinations, and per-crate later-crossed links.

Twists other than "none" make up ≈ 90% of draws, so the note's count error is typically σ ≈ 2–3. Against a full-memory player who counts exactly, the note-holder loses ~65% of contested tallies and the writs that come with them.

Expected result: full memory vs note ≈ 0.62–0.66, and vs the last 8k tokens (~48 rounds, so ~75% of windows lost) ≈ 0.70.

## Memory value under a uniform opponent model
Everything memory provides is a hard constraint or a public fact:
- guild goods are open;
- passages are logged;
- assays are exact;
- sales and seizures reveal goods;
- verdicts are exact counts.

No value depends on interpreting the opponent's choices as evidence.

## Reference player and the value of information
**Guided IS-MCTS fits this game.**
- Information is never bought. Assays come free with moves that have their own value, and reveals come free with sales and seizures.
- The value of knowing appears inside one game as points the search sees: claim wins, correct writs, and avoiding a price crash.
- In each determinization, C is computed exactly for the sampled goods. Averaging over samples picks claims and writs that are good in expectation.

**Known biases:**
- Search assumes the opponent knows the sampled truth, so it over-respects follower cut-offs in the claim step.
- Concealment, mainly route choice to avoid revealing assays, is invisible to search. I estimate it at ~10% of skill.

No special reference player is needed. Optionally, an opponent-belief-aware claim step would sharpen tally play.

## Creativity: competing plans and the strategy book
**Typical open position.** P1 holds a string of tin(3), wool(1) at Mill. Mill tin is 5 of base 6, and the Gorse gate is chartered by P2. Three moves are about equal:
- sell the lead tin now for 15;
- convoy to Fair for the premium: tin at Fair is 6, +1 premium, −2 duty;
- wait a round for recovery, accepting that P2's string at Fair, assayed "tin? yes" 70 rounds ago, may sell first.

**Other recurring ties:**
- Charter Holm, or Load.
- As census follower: claim the leader's number +1 on the heavier side, or claim an exact count you are sure of.
- Writ: seize the larger but uncertain crate, or the certain smaller one.

**Book principles, each with a case where it is wrong:**
1. **"Export when the premium beats the duty."** Wrong when the destination's guild traffic or a known same-good opponent string will crash that price first.
2. **"Keep at most two crates outside your wharf."** Wrong against an opponent who rarely wins censuses, because exposure then costs little.
3. **"Charter a crossing gate by the first 15% of the game."** Wrong against a pure shuttle opponent, who never crosses.
4. **"As follower, cut adjacent to the leader on the side with more mass."** Wrong when your posterior is a single point; claim exact for +3.
5. **"Seize the biggest certain contributor."** Wrong when a smaller crate deep on the opponent's side can be exported next turn for more.

## Learning: skill curve and records
**First-time errors:**
- ignoring guild lines, so claims are near random (~−15 points per game at load 0);
- reckless writs (−3 each);
- selling into prices the guild has just crashed;
- overlong strings that feed seizures.

**Lessons from 3–10 games that transfer across deals:**
- price recovery timing;
- export arithmetic;
- the leader/follower claim rule;
- a counting discipline (track the gate, good and lead of every caravan);
- reading opponent assays.

These are map-level and rule-level lessons, independent of the drawn price tables.

**Record of a load-0 game:**
- the full log is ~8.5k tokens;
- the carried record omits guild caravan lines and private lines, leaving ~4.5k tokens;
- it shows every claim against C, writ outcome, sale price and route.

**Scripted opponent habits:**
1. **"Sells the whole string the turn after arriving."** In the record this shows as sells always following convoys into a market. Exploit: sell the same good before them or elsewhere, about +1–2 per crate.
2. **"As follower, always claims the leader's number +1."** In the record this shows as claim pairs (n, n+1). Exploit: as leader, claim one below your estimate's upper bound, which turns most contests into wins, about +4 points per census.

## Tracks served
- **Memory — 4.** Census questions are arbitrary late predicates over raw traffic. The bits are ~13k at load 1 (slightly under the target).
- **Creativity — 3.** Three economic plans and multi-way ties exist. The census subgame is more calculation than choice.
- **Learning — 4.** There are clear transferable lessons, compact records, and exploitable habits.

## Seat balance
- The map, the price tables (mirrored pairs) and the gate assays are symmetric.
- The first mover alternates each round, and census leadership alternates.
- The komi of 0.5 is a tie-break only. Expected first-seat win rate is 48–53%; adjust the komi to an integer if self-play shows bias.

## Why simple play loses
**Greedy with a correct posterior:**
- It plays census steps near-optimally.
- But it sells immediately into depressed prices and never charters (−5 now).
- It overloads strings, ignores recovery and premiums, and walks into tolls.

Since the economy is ≥60% of the score margin, I estimate greedy at ≈ 30%.

**Random and first-legal players:** wrong writs and wasted turns put them below 10%.

## Closest existing games and how this differs
**Published games:**
- *Sheriff of Nottingham:* customs smuggling with immediate inspection. Here there are no declarations or bribes; audits are delayed, randomly drawn counting predicates over the whole log.
- *Wits & Wagers:* closest-estimate claims. Here the answer is derived from the history, and winning grants a seizure on the board.
- Pick-up-and-deliver games such as *Steam*: no shared random audits, and no assay leaks.

**Benchmark games:**
- **Writ & Tithe:** contracts and audits of old crates. Here there are no contracts; censuses are drawn predicates with a claim contest.
- **Crossways Almanac:** pledges on omens over traffic, steered in advance. Here the predicates are drawn after the fact and cannot be steered.
- **Bonded Relay:** a clocked road with tampering. Here crates move freely through an assaying network.
- **Lampblack Bond:** forced reveals. Here reveals are a by-product of moves.

## Determinization sampler
**One player's view:**
- Unknown goods exist only for live opponent crates not yet revealed (≤12).
- For each crate, the domain is the prior restricted by its assays.
- Each census verdict becomes a residual constraint: C minus known contributions must equal the sum over the unknown matched crates.
- Group crates into connected components. Components are tiny (≤4 crates, ≤3 constraints), so enumerate them exactly and sample.
- Future chance is drawn from its explicit nodes.
- Cost ≈ 50–150 µs per sample.

**Forgetful views** (present only, last 8k tokens, or note):
- Replay the retained lines.
- For forgotten rounds, draw guild caravans from the chance prior, or allocate them within the note's histogram buckets.
- Sample routes for each known crate id by a random walk from its owner's wharf to its current depot, or to a market if it is gone, with crossing rounds drawn uniformly over the gap.
- Draw goods from the prior constrained by whatever was retained.
- This is approximate: it ignores string order and score consistency.
- Cost ≈ 1–2 ms per sample at load 1.

## Size estimate
- **Decisions:** ~128 / 490 / 975 / 1,950 by load.
- **Branching:** turns 8–20 (if more than 25 options are legal, the turn splits into "string, then action"); claims 25; writs ≤25.
- **Action ids:** 81 = convoy (gate × direction) 16 + sell 8 + load 1 + charter 4 + pass 1 + claims 25 + writ slots 25 + writ pass 1.
- **Log lines:** ~1.6 per decision.
- **Random playout:** ≈ 5 ms at load 0 and ≈ 25 ms at load 1, using a per-gate passage index with binary search for counts.

## Risks
1. **The memory target is only partly met.** The bits fall short of 15k, and most of them are chance traffic. If tallies are decided at ±3, a coarse histogram note may do better than estimated. Mitigation: reward exact claims more heavily.
2. **The census can feel like a recall quiz.** If its weight is too high, judgement matters less; if too low, the memory signal weakens. Tune the writ reward and the −3 penalty.
3. **The economy may collapse to one plan.** Shuttle could dominate if the premium, duty or recovery rates are mis-tuned, which would cut open positions below 20%.

## Mechanics tags
pick-up-and-deliver; network movement; hidden cargo; by-product assays; price impact and recovery; area tolls (charters); census predicates drawn at use time; closest-claim contest; seizure writs; open chance traffic; linear count constraints.
