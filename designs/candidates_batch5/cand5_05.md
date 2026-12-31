# Quill & Docket

## Pitch (2 sentences)
Each turn a factor must show one hand card to the notary. The card moves the clerk's quill around six parcels, nudges one parcel's price and becomes a numbered registry entry recording that parcel and its price at that moment. Every sitting the registrar calls a random old entry and rules on it against today's price, and the players can overturn that ruling only by producing cards that they themselves filed on the same parcel after that entry.

## Components
- **Six parcels A–F** in a ring. Each has a public price from 1 to 9 and a fixed ward table:

| Parcel | Rising ward | Falling ward | Steady ward |
|---|---|---|---|
| A | Ash | Brine | Clay |
| B | Ash | Clay | Brine |
| C | Brine | Ash | Clay |
| D | Brine | Clay | Ash |
| E | Clay | Ash | Brine |
| F | Clay | Brine | Ash |

- **Quill:** one pawn on the ring.
- **Deck:** 36 unique cards, made of the three wards × ranks 1–12.
- **Registry:** a closed book of numbered entries, plus a box for sealed cards.
- **Score track**, stake areas on each parcel, and a face-down discard pile.

## Rules
**Setup.** Chance sets each parcel's price to a value from 3 to 7. The quill starts on A. Shuffle the deck and deal 6 private cards to each player. A game lasts T terms of 6 sittings each; T depends on load. P1 leads the odd sittings and P2 leads the even ones.

**Sitting.** The leader takes a turn, then the follower takes a turn, then there is one Hearing, then the Gazette.

**Turn (one decision).** Choose a hand card c and one of three modes:
- **File:** show c and keep it in hand. You may not File a card you have already Filed this term.
- **File & Stake:** show c, then place it face-up as a stake on the landing parcel, then draw.
- **Seal:** place c face-down in the registry box, then draw. Each player may Seal at most 2 cards per term.

In every mode the quill moves rank(c) steps clockwise. The parcel where it stops is the landing parcel X. X's price changes by +1 if c's ward is X's rising ward, by −1 if it is the falling ward, and by 0 if it is the steady ward (prices stay within 1–9).

A new numbered entry records:
- the filer;
- c, or "sealed";
- X;
- X's price before the move, called p;
- the push d, which is +1, −1 or 0.

A Seal still shows X and the price move, so the card's ward and its rank mod 6 become public.

**Docket.** When an entry is called, let *now* be X's current price.
- The filer holds the docket if the entry is borne out: d=+1 and now>p; d=−1 and now<p; or d=0 and |now−p|≤1.
- Otherwise the opponent holds it.
- The docket's value is R = 1 + |now − p|.

**Hearing.** Chance calls one entry, uniformly among all entries filed at least 6 sittings ago. Entries can be called again. If the entry is still sealed, its card is shown and discarded. Then:
1. **Contest.** The filer's opponent may produce one hand card, or decline. The card is valid if the opponent Filed or Filed & Staked that exact card on X in an entry later than the called one, and its rank exceeds the called card's rank.
2. **Rebut.** After a valid contest only, the filer may produce one hand card, or decline. The card is valid if the filer filed it on X in an entry later than the called one, and its rank exceeds the contest card's rank.

Each valid production flips the docket. The produced card becomes a stake on X and the producer draws a card.

An invalid production is **perjury**: the producer loses 2 points, the card is shown and discarded, the producer draws, and the docket is unchanged.

Whoever holds the docket at the end scores R.

**Gazette.** Chance moves one parcel's price by +1 or −1. There are 12 equally likely outcomes.

**Term end (after every 6th sitting).**
1. **Settlement.** On each parcel, the player whose stakes have the larger total rank scores that parcel's price. Ties score nothing. All stakes then go to the discard pile.
2. **Assize.** For each parcel that has eligible entries, chance calls one of those entries. It is ruled as above, with no contest or rebut.

An empty deck is replenished by shuffling the discard pile.

**Observation.** Both players see every event line, except:
- the identity of the other player's drawn cards;
- the identity of unshown sealed cards.

**Position shown.** Prices, the ward table, the quill, current stakes, scores, the sitting and term, the deck size, your own hand with its legal modes, and your seals used this term.

**End.** After the final term end, the higher score wins. P2 receives +0.5 points of komi, so the game cannot be drawn.

## Load parameter
Load 1/2/3 changes only the number of terms, so there are more entries and longer delays on the same rules.

**Tokens per sitting, from one player's view (word-style lines):**

| Line | Tokens |
|---|---|
| 2 turn lines × ~40 ("Sitting 29, entry 57: Player 2 files Clay nine and keeps it; quill C to F; F falls from six to five.") | 80 |
| ~1 draw line | 8 |
| Hearing call | 10 |
| Unseal (about a quarter of hearings) | 4 |
| Contest | 14 |
| Rebut (about 0.3 of hearings) | 4 |
| Ruling | 14 |
| Gazette | 14 |
| Term end, amortised (6 settlement lines plus ≤6 assize call-and-ruling pairs, about 270 tokens every 6 sittings) | 45 |
| **Total** | **≈207** |

**Decisions per sitting:** 2 turns + 1 contest + ~0.3 rebut = 3.3, which gives about **63 tokens per decision**.

| Load | Terms | Sittings | Decisions | Entries | History tokens |
|---|---|---|---|---|---|
| 0 | 7 | 42 | ~139 | 84 | ~8.7k |
| 1 | 25 | 150 | ~495 | 300 | ~31k |
| 2 | 50 | 300 | ~990 | 600 | ~62k |
| 3 | 100 | 600 | ~1,980 | 1,200 | ~124k |

Every entry stays callable for the rest of the game. So the information that matters doubles with load, not just the length.

## Hidden information and chance
**Hidden:**
- Each hand of 6 cards.
- The identity of sealed cards. Only the ward and the pair {r, r+6} are public until the seal is called.
- The deck order.
- Which of the opponent's earlier-filed cards are still in their hand.

**Chance:**
- Initial prices.
- Draws, each done in two stages: ward (3 outcomes), then rank (≤12).
- Hearing and assize calls. These are uniform, done in stages by hundreds, tens and units with weighted probabilities, so each stage has ≤30 outcomes.
- The Gazette (12 outcomes).

Chance mostly decides which old entry gets examined and what each player holds. Who wins is decided by:
- steering prices against the whole registry;
- holding the right later filings at the right time;
- winning settlements.

## Why it is strategically deep
**Viable plans:**
- **Landholder:** win settlements by staking where the quill lets you, and push the prices of parcels you lead.
- **Forecaster:** file pushes on parcels you can keep moving, so that your old entries mature into large R.
- **Advocate:** keep high cards you filed on parcels crowded with lower opponent entries. These are contest weapons that outlive any one term.
- **Quill denial:** your landing sets the opponent's reachable parcels, which are the quill position plus their ranks.

**Tensions:**
- Every price move re-judges every old entry on that parcel, for both players.
- A high card kept in hand is a contest weapon for many possible future calls. Staking it wins a parcel now, and producing it spends it.
- Large R needs prices to move far, but far moves on one parcel flip older entries pushed the other way.
- Sealing hides a card's rank but discards a potential weapon, and still leaks the ward and rank mod 6.
- The per-term ban on re-Filing forces you to cycle through your hand. By the end of a term you often must stake or seal where the quill points.

**Reading the opponent through hard facts:**
- Their filed-and-unspent cards bound their contest and rebut power on each parcel.
- Their live seals have candidate pairs.
- Their reachable landings follow from cards known to be in their hand.

## What a player must remember
**1. Every entry's parcel, price-then, push and card.**
- Appears once, when filed.
- Used when it is called: uniformly among entries at least 6 sittings old. At the end of load 1, about 78% of calls refer to entries older than 8k tokens (37 sittings). The median call is about 70 sittings, or about 14k tokens, old.
- Cost of forgetting: you don't know who holds the docket or whether a contest is needed. The full-memory player gains about R+1 per mishandled hearing.

**2. Your own later filings on each parcel, in order relative to each entry.**
- This decides contest and rebut validity.
- If you forget, you decline winnable contests or perjure (−2).
- It is also needed to decide which cards to keep in hand, which is a decision taken every turn.

**3. The opponent's filings on each parcel and whether those cards are unspent.**
- Appears whenever they file, which can be hundreds of turns before it matters.
- Used to predict rebuts, so you contest only when it sticks, and to judge whether your own entries are safe.

**4. Seal landings, meaning the ward and the {r, r+6} pair, and later unseals.**
- These re-interpret the opponent's hand history.
- For example, a later contest card proves that card was never sealed, which resolves which candidate the seal was.

**5. The price history implied by entries plus Gazette moves.**
- Needed to know which old entries on a parcel would flip if you push it now.
- Each price move affects the docket expectations of every older entry on that parcel at once.

**The position does NOT show:**
- any registry entry: its card, parcel, price-then, push or filer pattern;
- which entries were called and how they were ruled;
- past stakes, past prices and Gazette history;
- the opponent's filed cards;
- seal landings;
- the discard pile's contents;
- your own past filings.

**Re-observation is capped:**
- An entry's contents are printed once.
- When an entry is called, which happens about 2 times per game at load 1, the ruling line leaks only who held the docket and R. An unseal shows the card.
- A hand card is re-seen only if it is re-filed in a later term, staked or produced.

## Late-reference mechanism
Each sitting, chance calls an arbitrary old entry: "Hearing 88 calls entry 41." Each term end, the Assize calls one per parcel. The call line names only the number.

The ruling compares that entry's raw fields with the present:
- price-then versus the price now;
- push direction;
- rank;
- which later filings on the same parcel exist, and which of those cards are still in hand.

When an entry is logged, nobody can know:
- whether it will ever be called, or when;
- what the price will then be;
- which later entries will outrank it.

Calls are with replacement and uniform over the whole eligible registry. So no entry ever becomes dead, and a note writer cannot know which rows to keep.

## Sufficient statistic and the 1,000-token note
**The minimal decision-sufficient summary is the registry itself plus a little more:**
- each entry's card (or seal pair), parcel, price-then and push;
- the Gazette moves needed to reconstruct prices;
- the commit and spend events that bound the opponent's hand;
- your own seal identities.

**Readable size:**
- About 9–11 tokens per entry (e.g. "41 P2 Clay9 F p6 down").
- At load 1: 300 entries ≈ 3,000 tokens, plus ~300 tokens of spend and seal facts, for ≈3,300 tokens.
- About 6,600 tokens at load 2 and about 13,000 at load 3.

**Densest possible form:** a replay code of card+mode per entry plus Gazette outcomes, from which parcels and prices are recomputed. That is about 4 tokens per entry plus 2 per sitting ≈ 1,500 tokens at load 1, and it forces a 300-step mental replay at every decision.

**Why no aggregation works:** the ruling is nonlinear (who holds the docket depends on a sign) and order-dependent (contest validity needs "later than k, higher rank, still held"). This is an append-only ledger that grows linearly. It is not a fixed-size state table, but it can be maintained incrementally by appending rows.

**The best 1,000-token note at load 1** keeps about 90 readable entries, chosen as:
- entries with large current |now−p|, where R is high;
- entries on parcels where either player holds an outranking card;
- your own held cards with their filing parcels and positions in the sequence.

It must drop about 70% of entries, mostly low-R and recent-but-unremarkable ones, and those drift into relevance as prices move. When a dropped entry is called (about 60–70% of calls), the note player is blind in the hearing. Its price steering also ignores most of the registry.

**Estimated cost:**
- about 25 hearings at load 1 mishandled, worth about 4–8 points each, out of about 1,600 total points;
- plus worse steering.

That should give the full-history player about 65% of games.

**A printed "memory aids" table** listing the whole registry would capture about 95% of the memory value. Honestly: the registry table is the summary. Its size is the defence: about 3,000 tokens at load 1, and it cannot be aggregated.

## Memory value under a uniform opponent model
All the memory value comes from hard facts:
- the printed entry fields;
- the fact that a contest needs an actual later filing of the exact card;
- the face-up spends (stakes and productions) that end a card's eligibility;
- seal landings, which fix the ward and a rank pair;
- unseals and productions, which prove what was held when.

None of it depends on asking why the opponent chose a card. A sampler that treats the opponent's choices as uniform still needs the entry list to:
- compute who holds the docket and R;
- know its own valid productions;
- know which cards the opponent provably could produce.

## Forced reveal: what the choice does
**Mechanically, every turn shows a card (fully, or partially via a Seal), and that card:**
- moves the quill, which fixes your landing and shapes the opponent's options;
- changes one price, which re-judges all old entries on that parcel and changes settlement value;
- creates an entry that can be overturned by later higher filings;
- if kept, becomes a weapon against earlier lower entries on X;
- if staked, contests the parcel's majority.

**The safe reveal is often unavailable:**
- Each card's landing and direction are dictated by the quill position.
- Re-Filing the same card is banned within a term, and seals are capped at 2.
- So by late term you may have to show a high card, push a price against your own old entries, or stake on a parcel you cannot win.
- Low ranks are not harmless either: they make weak entries that are easy to contest.

**What a reveal tells the opponent:**
- **Through hard constraints:** that card is in your hand until it is seen leaving, and it can be produced on X against earlier entries; for a seal, the ward and rank pair.
- **Only through inference:** "why that card?" questions, such as whether you are hiding a stronger card of the same ward for staking.

## Reference player
IS-MCTS can value most of the reveal choice directly by searching sampled futures. It sees:
- price and quill effects;
- settlement swings;
- the future value of entries under random calls;
- contest and rebut power, through hard constraints.

Estimated share of skill that is pure concealment or signalling: about 15%. Examples are keeping a high card unshown to steal a parcel late, or hiding weapons so the opponent keeps relying on contestable entries. Search under-values this but does not collapse, because there is no hiding strategy that makes the registry irrelevant.

**Optional exact check:** *Mini-Docket*, with 3 parcels, 12 cards (2 wards × 6 ranks), hands of 3 and 6 sittings. It has about 2·10⁶ information sets, which is feasible for external-sampling MCCFR and would measure the concealment share.

The memory filters (present-only, last 8k tokens, 1,000-token note) run with the same search by changing only the sampler's input.

## Seat balance
**Sources of seat advantage:**
- The follower sees the leader's landing before moving and makes the last price move before the hearing.
- The leader shapes the follower's landing set.

**How they are neutralised:**
- The lead alternates every sitting, and there is an even number of sittings, so each player leads 3 per term.
- Hearings name a filer and are uniform over entries, so neither seat is favoured.
- The komi of 0.5 is only a draw-breaker. If self-play shows a residual edge, set komi to the measured mean margin; this is expected to be ≤2 points out of about 1,600.

## Why simple play loses
- **Greedy (one-move lookahead):**
  - Points mostly arrive at term end or through hearings, so most turns look neutral to it. It files without regard to quill denial, entry exposure or old-entry flips.
  - It stakes high cards immediately, discarding its contest weapons.
- **Random:**
  - Random productions are almost always perjury, costing −2 each.
  - Random filings push prices against its own entries.
- **First-legal-move:**
  - Always Files slot 0, so it is predictable, never stakes until forced and loses settlements.

Deep search coordinates prices with the registry and times its stakes.

## Closest existing games and how this differs
**Published games:**
- *Imperial* / rondel games: these share movement around a ring. Here the distance is the rank of the card you are forced to show, and the stop is a scored price move.
- *Stockpile* and similar price-manipulation games: these share card-driven price moves. Here every move is a public forecast that is later audited against random old snapshots, with precedent contests.
- *Clue*: the "show a card" mechanic is not used. Reveals are self-chosen, every turn, and to the public.

**Benchmark designs:**
- **Spurious Hands** (registry verdicts on archived lots): there the verdicts judge provenance against a hidden forgery ledger. Here verdicts compare a truthful forecast's price-then to now, and are overturned by later filings held in hand.
- **Monsoon Forwards:** there the contracts are public and their fulfilment hidden. Here there are no contracts; each entry is an automatic by-product of a forced reveal.
- **Lamproom Inquest:** there free testimony can be false. Here reveals are truthful and the dispute is about order and rank.
- **Leat Assize** and **Writ & Tithe:** their audits use noise slips or goods flows. This game has neither.
- **Belated Salon:** it judges whole epochs, not single entries with challenger chains.
- **Saros Seals:** it is about claims on face-down dawning cards, not your own hand.

## Determinization sampler
**Viewer V, opponent O.**

1. **Locate the cards.** Every card is in one of these places:
   - V's hand;
   - a current stake;
   - V's seals;
   - the discard pile (all discards are shown cards);
   - O's hand, O's live seals or the deck.

   The last group is the unknown set U.
2. **List O's live seals.** For each, the candidates are ≤4 cards: the ward from the price move (2 wards if the price was clamped) × {r, r+6}. Remove any candidate that was known to be elsewhere at seal time, or was shown while the seal was live.
3. **Build the must-hold set M.** M is the cards O showed by File and has not since spent. A card in M can be a seal only if the seal is later than its last showing.
4. **Enumerate exactly.** The seal–candidate graph splits into tiny components, which are enumerated exactly. A DP over components tracks k = the number of M-cards that were sealed, with k ≤ 6. Weight each completion by C(|U_free|, 6 − |M| + k).
5. **Sample.** Draw an assignment, fill O's hand uniformly from the free cards, and shuffle the rest into the deck.

The likelihood factor from O's legal-move count is ignored; it is nearly constant across worlds.

**Cost:** about 50 live seals × ≤4 candidates, so a few hundred operations, about 0.2 ms in Python.

**Subset views (present-only, last 8k tokens, or a note):**
- Apply only the observed lines plus the position.
- Forgotten entries are sampled from a prior: the filer from the entry number's parity, the card uniform over 36, the parcel uniform, p uniform on 1–9, and d from the ward table.
- Entries recorded in a note are fixed.

All chance is explicit and replayable.

## Size estimate
- **Decisions:** 139 / 495 / 990 / 1,980 at loads 0–3.
- **Branching:**
  - turns: ≤18 options (6 slots × 3 modes, minus banned ones);
  - hearings: 7 options (6 slots + decline).
- **Action ids:** 25, addressing cards by sorted hand slot (18 turn ids + 6 produce ids + decline).
- **Events per decision:** about 3 lines.
- **Chance nodes:** about 6 per sitting.
- **Playout cost:** a load-1 random playout is about 500 decisions + 900 chance steps. Contest checks use per-parcel entry indices. At about 15 µs per step that is about 20–30 ms.
- **Finiteness:** the game is bounded by the fixed sitting count.

## Risks
1. **Note compression via dense replay.** A card-sequence code of about 1,500 tokens is only 1.5× the note budget at load 1. If the tester credits perfect mental replay, the load-1 gap may fall near the 0.60 threshold. The fix would be a larger Gazette, for example 2 moves per sitting, which adds bits that cannot be derived.
2. **Hearings as recall quiz.** If contest decisions are mostly obvious once remembered, memory value comes cheaply while strategic depth rests on filing, staking and quill play. This needs a check that 1000 versus 10 simulations separates clearly with full memory.
3. **Luck from calls and the Gazette.** High-R old entries called at random could swing games. If skill tests fail, cap R at 6 or make each call choose the older of two drawn entries.

## Mechanics tags
forced-reveal · registry/late-reference audit · price-forecast entries · rondel movement by card rank · precedent contest chains · sealed partial reveals · area majority · hand management · hard-constraint hand deduction
