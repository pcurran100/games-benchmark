# Usance Fair

## Pitch (2 sentences)
Two moneylenders buy, sell, tender and rescind promissory notes whose shortfalls are hidden. Each note's numbered endorsement ledger later decides who refunds whom, both when a random writ reopens an arbitrary old entry and when recourse at maturity runs back through its chain.

## Components
- **Notes.** Each note has a public back and a hidden face.
  - The back shows: an id (N1, N2, … in issue order), a stated sum S ∈ {3,4,5,6}, a due round D, and a drawer (a neutral House, or a player).
  - The face shows the shortfall s ∈ {0,1,2,3}. At maturity the note pays S−s.
- **Places.** Two hands (cap 8). The Market's Stall (6 face-up slots). The Market's Vault (a closed box).
- **Coins and bank.** Coins are public stacks. The bank is unlimited.
- **The Ledger.** This is the public log. Every change of owner is a numbered entry.

## Rules
**Setup.**
- P1 starts with 20 coins and P2 with 21 (komi).
- Chance issues 12 House notes. For each note it deals S uniformly, s uniformly, and D uniformly in [issue+T/16, T]. Each note after the first gets an assay (below).
- Each player receives 2 of these notes at price 0. Six go to the Stall and the rest to the Vault.

**Entries.** Every transfer is logged with an entry number, seller, buyer and price, e.g. "E137 R31: P2 → P1 N22 at 4." Issue entries name the drawer as seller and carry no price.

**Round r = 1…T.** P1 acts first in odd rounds and P2 acts first in even rounds.
1. **Issue** (only if r ≤ 11T/12). Two House notes enter the Stall. Each new note is assayed against one uniformly random note already in circulation. The assay is public and reads *light* (combined shortfall ≤2), *even* (=3) or *heavy* (≥4).
2. **Recall.** One uniformly random Vault note returns to the Stall. If the Stall overflows, its oldest arrivals roll into the Vault, and each roll is logged.
3. **Turns.** Each player in order first gets a private **glimpse**: they see s of one uniformly random circulating note that is not in their own hand. Then they take one action:
   - **Buy** a Stall note for S−1.
   - **Sell** a hand note to the Market for S−2. It enters the Stall.
   - **Tender** a hand note to the opponent. First choose the note, then a price in S−3…S. The opponent **Accepts** (pays and takes it) or **Refuses**.
   - **Draw.** Issue your own note (S=4, drawer = you) into your hand. It is assayed like a House note. You may have at most 2 of your own notes outstanding.
   - **Pass.**

   You cannot Buy or Accept with 8 notes in hand, or without enough coins. You see the face of every note while it is in your hand.
4. **Writ.** Chance opens one uniformly random *eligible* entry. An entry is eligible if it is priced, its note is in a player's hand, and its seller is not that holder. The log shows only "Writ: E137 (N22)." The holder chooses:
   - **Rescind.** The note goes back to that entry's seller (the Stall, if the seller was the Market). The seller pays the holder the entry's price. This is logged as a new entry.
   - **Affirm.** Nothing happens.
5. **Maturity.** Each note with D = r matures in turn.
   - The drawer pays the holder S−s. The bank pays for House notes. Nothing is paid if the drawer is the holder. The face becomes public.
   - **Recourse.** Walk back through the note's entries from newest to oldest. Each entry whose seller is neither the holder nor the drawer pays the holder 1 coin (the Market's coin comes from the bank). Stop once s coins have been paid.
   - Coins may go negative only at maturity.

**End.** The game ends after round T. More coins wins. Equal coins is a draw.

**Observations.** All lines are public except glimpses and the faces of notes in your own hand.

## Load parameter
T = 32 / 132 / 264 / 528 for load 0 / 1 / 2 / 3. The rules do not change, but due windows scale with T. So notes live proportionally longer, the Vault grows (peak circulation ≈ 0.75T notes: about 100 at load 1 and about 400 at load 3), and chains lengthen. The information that matters grows with load, not just the length of the log.

**Per round, as seen by one player (real-token estimates, word-like lines):**

| Line | Tokens |
|---|---|
| 2 issue + assay lines (~25 each) | 50 |
| Recall and roll-offs (~2.5 lines × 10) | 25 |
| Own glimpse | 12 |
| 2 action lines plus tender/accept lines (~20% of actions) | 46 |
| Writ opening plus result | 30 |
| About 1.9 maturities (face, payer, 0–3 recourse lines; ~40 each) | 76 |
| **Total** | **≈ 240** |

**Decisions per round:** 2 actions + 0.4 (tender price and accept) + ~0.95 writ ≈ 3.8. That gives about 63 tokens per decision.

| Load | T | Decisions | History at last decision |
|---|---|---|---|
| 0 | 32 | ~120 | ~7.5k tokens |
| 1 | 132 | ~500 | ~32k tokens |
| 2 | 264 | ~1,000 | ~63k tokens |
| 3 | 528 | ~2,000 | ~127k tokens |

## Hidden information and chance
**Hidden from both players:**
- Every note's shortfall, until it matures.
- The contents of the Vault.

**Private to each player:**
- Faces of notes they hold now or have held.
- Their glimpses.
- The faces of their own drawn notes.

**Chance decides** S, s, D, assay partners, recalls, glimpse targets and writ targets. These mostly govern who knows what. Value comes from what players choose to hold, at what price, and from which chains.

**The current position shows:**
- The round and both coin stacks.
- Your hand with faces.
- The opponent's hand and the Stall as backs only.
- The Vault count.
- Your count of outstanding drawn notes.

**The current position does NOT show:**
- Any ledger entry, chain, seller or price.
- Faces you saw earlier but no longer hold.
- Glimpses, assays, or past maturities.
- Which notes are in the Vault, or their backs.
- Who has ever held a given note.

## Why it is strategically deep
- **A note's value depends on three things:** its belief about s, its recourse ladder, and its writ rights. To the holder it is worth roughly S−s + min(s, number of non-holder sellers in the chain), plus the option value of rescinding entries priced above that. Well-endorsed paper is safe paper.
- **Four competing plans:**
  - *Market sniping*: buy recalled notes you know or inferred to be light.
  - *Paper pushing*: tender your heavy notes at high prices.
  - *Ladder building*: route notes so that opponent entries sit at the newest end of chains, where recourse charges them.
  - *Writ harvesting*: hold notes whose chains contain opponent sales above value.
- **Tensions.**
  - Overpricing a tender earns coins now, but plants a rescindable entry against you for the rest of the note's life.
  - Selling relieves hand pressure, but makes you the newest recourse payer.
  - Rescinding pays now, but returns a note that may be worth more to the seller.
  - Accepting a tender buys the note together with its whole ladder.
- **Reading the opponent is concrete.** You know exactly which notes they have held (and so which faces they know), which of their drawn notes are outstanding, and which entries expose them.

## What a player must remember
At load 1, 8,000 tokens is about 33 rounds.

| Fact | Appears | Used | What forgetting costs |
|---|---|---|---|
| Ledger entries (E#, seller, buyer, price) | When made | Writs open uniformly random eligible entries, typically 20–90 rounds old (5k–22k tokens back). Recourse valuation for every buy, accept, sell and rescind | About 1–1.5 coins per misjudged writ; there are ~130 writs a game |
| Faces seen while holding notes since passed on | At receipt | When the note is recalled, tendered back, or rescinded back, typically 30–80 rounds later | Buying heavy or refusing light notes, ±1–3 coins each |
| Glimpses | Once, privately | Anytime the note matters again | Same as above |
| Assays | At issue | Whenever either partner's s becomes known (maturity, glimpse or holding), often 40–100 rounds later. That reveal re-interprets the old assay and constrains the partner, which may sit in a hand or the Stall | Lost inferences on active notes |
| Own drawn notes' faces | At drawing | Tender and accept decisions involving them | Mispricing your own paper |
| Vault membership and backs | When notes roll in | Recognising recalled notes | Minor |

**Re-observation is capped:**
- A face is seen only while you hold the note (cap 8), or by a glimpse. That is about 0.5 glimpses per note per player over its life.
- An entry is printed once. Afterwards it is cited only by number.
- An assay is never repeated.
- Vault backs are hidden until the note is recalled.

## Late-reference mechanism
Three mechanisms refer back to old raw events:
- **Writs.** Each round, chance reopens a uniformly random priced entry, cited by number only, among the chains of the up to 16 hand notes. Chains include entries made while the note circulated long ago.
- **Recalls.** Each round, chance resurrects a uniformly random Vault note together with its entire dossier.
- **Maturity.** Each maturity publishes an s that re-interprets that note's assay edges, logged at issue.

The relevance of an entry cannot be known when it is logged. When "E137: P2→P1 N22 at 4" is written, nobody knows whether N22 will roll into the Vault and return, whether it will be in a player's hand at the moment chance cites E137, or which way its assay partner will resolve. So every entry, face and assay must be kept.

## Sufficient statistic and the 1,000-token note
**The minimal sufficient statistic is a per-note dossier** for every circulating note: back, location, ordered priced entries with E#, the s-knowledge source, and assay edges. Matured notes collapse to unary facts on their assay partners.

**At load 1 (late game):**

| Component | Tokens |
|---|---|
| About 180 live entries × 10 | 1,800 |
| About 100 assay edges × 7 | 700 |
| About 150 face facts × 4 | 600 |
| Vault ids and backs | ~300 |
| **Total** | **≈ 3,400** |

Load 2 needs about 7k tokens and load 3 about 14k.

**Honest assessment.** The dossier is append-only per note, so it *can* be maintained incrementally. A printed memory-aid table of the dossier type captures nearly everything. What prevents compression to 1,000 tokens:
1. **Size.** Writ citations are uniform over all live entries, so you cannot know which to keep.
2. **Beliefs are not storable as marginals.** Exact posteriors over s need the assay forest. Storing marginals gives wrong updates when a distant node is revealed.

**The best 1,000-token note** keeps full dossiers only for the active set: about 16 hand notes plus 6 Stall notes, at about 45 tokens each. Even that slightly overflows. It drops every Vault dossier. The costs:
- Each round's recalled note arrives unpriced.
- About a third of later hand notes arrive via recall, so their old entries become writ-eligible but unknown.
- Maturities of Vault notes cannot propagate through dropped assay edges.

Estimated loss is about 0.5–0.8 coins per round, roughly 60–100 coins of swing at load 1. Typical skill margins are 10–25 coins, so the note-taker should lose clearly.

## Memory value under a uniform opponent model
Every useful constraint is hard:
- Faces you saw.
- Your glimpses.
- Public assays (with chance-chosen partners).
- Public maturity faces.
- Ledger entries, which are deterministic records, not evidence about hidden items.

Tender prices and choices can be treated as pure noise and the value remains: rescind decisions, recall purchases and acceptance decisions are computed from remembered entries and remembered faces.

There is no concealment strategy that makes memory moot. Faces are revealed by chance (glimpses, assays, maturity) whether or not a player hides anything, and chains are public.

## Seat balance
- First action alternates by round, so each player moves first in T/2 rounds and moves last in the final round exactly half the time over seeds.
- Glimpses, writs, recalls and maturities are symmetric chance.
- The residual edge is P1's first pick of the initial Stall. This is offset by a komi of 1 coin, to be tuned at load 0 against a 40–60% target.
- Ties are rare because coin totals spread over a range of roughly 30. Ties are draws.

## Why simple play loses
- **Greedy (coins now):** sells everything at S−2, always rescinds, and refuses all buys. It forfeits the maturity value of roughly 1 coin per note per cycle and hands good notes back.
- **Random:** accepts overpriced tenders and rescinds blindly.
- **First-legal-move:** always buys Stall slot 1, regardless of its s or chain.

Search with beliefs buys only notes it knows or infers to be light, prices tenders against rescission risk, and builds ladders. Information that pays later (keeping a note for its writ rights, buying a long-chained note) costs hand slots and coins now.

## Closest existing games and how this differs
**Published games.**
- *Stockpile* (insider information on a market): there the information is about price moves. Here hidden values ride on individual circulating items with liability chains.
- *Panic on Wall Street* / *Bohnanza* (negotiated trades): here there is no negotiation, only take-or-refuse tenders at self-set prices.
- No published game I know uses endorsement ladders with recourse and old-price rescission.

**Benchmark designs.**
- *Spurious Hands* (provenance chains, registry verdicts on archived lots) is the nearest. There, chains certify authenticity against hidden forgery dates. Here, chains are an economic liability ladder paid coin-by-coin at maturity, and holders exercise options at historical prices.
- *Monsoon Forwards* and *Writ & Tithe* use public contracts with hidden fulfilment, and *Millrace Writs* uses cut-and-choose forwards on sums. Here notes are physical assets that change hands, and the hidden term is per-note, coupled through an assay forest.
- *Ferryman's Assay* has hidden seals on goods but no chains and no recourse.
- This is not a recycling queue (*Homing Season*, *Long Bore Post*): recalls are random, not scheduled.
- This is not a forced-reveal game: reveals come from chance and maturity.

## Determinization sampler
**One player's view.**
- **Shortfalls.** The prior is iid uniform on 0–3. Evidence is:
  - unary: faces held, glimpses, maturities, own drawn notes;
  - pairwise: assays.

  Each note is assayed once at issue against an older note, so the edges form a forest. Run an upward message pass (4×4 per edge), then sample downward. This is exact. With about 280 nodes it takes about 5k operations, roughly 2–3 ms in Python.
- **Opponent glimpse targets.** For each opponent turn, sample uniformly from the set eligible at that time, which is reconstructed from the ledger. Their content follows from the sampled s. Cost is about 0.3 ms.
- **Future chance** is sampled during playout.

**A subset view** (present only, last 8k tokens, or a summary):
- Use only the remembered unary and edge facts; the forest stays a forest.
- For notes whose history is missing:
  - The issue round follows from the id (two per round).
  - D is sampled uniformly in its window. If D has passed and the note is not visible, it has matured.
  - Missing chain segments are sampled from a uniform-policy proxy: geometric length, sellers consistent with the visible holder, prices by action type.

Everything is factorised per note and costs about 1–2 ms per sample.

**Chance nodes.** Large uniform draws (D, recalls, writs, glimpses) are split into two nodes (block, then offset), each with at most 30 outcomes.

## Size estimate
- **Decisions:** about 120 / 500 / 1,000 / 2,000 at loads 0–3.
- **Action ids:** 32 in total.

  | Action | Ids |
  |---|---|
  | Buy, by Stall slot | 6 |
  | Sell, by hand slot | 8 |
  | Tender, by hand slot | 8 |
  | Draw, Pass | 2 |
  | Tender price | 4 |
  | Accept/Refuse | 2 |
  | Rescind/Affirm | 2 |

- **Branching:** at most 24 for the main action; 2–4 otherwise.
- **Events:** about 9 per round.
- **Playout speed:** a random load-1 playout of about 132 rounds with roughly 40 list operations each takes about 10–20 ms in Python.

## Risks
1. **Writ decisions may read as a recall quiz.** If rescind/affirm is usually obvious once the price is recalled, the depth sits in a few valuations. Mitigation: values depend on s-beliefs and ladders, so rescinding is often close. Tune eligibility so that writs involving Market sellers are not free puts (for example, use price S−1 for Market buys but exclude entries of notes bought from the Stall within the last 5 rounds).
2. **The 1,000-token active-set note may capture too much** if recalled notes rarely matter. Tune: the recall rate (1–2 per round), Stall size, and the fraction of writs landing on recalled notes. Measure at load 1 before trusting the claim.
3. **Luck.** Writ targets and glimpses may swing outcomes more than skill. Check 1000-vs-10-simulation margins at load 0. If needed, reduce shortfalls to {0,1,2} or cap recourse to tighten values.

## Mechanics tags
circulating promissory notes; endorsement chains; recourse ladder; rescission writs on numbered old entries; random vault recall; assay forest (pairwise threshold constraints); private glimpses; hidden shortfalls; take-or-refuse tenders; hand limit; memory-load scaling
