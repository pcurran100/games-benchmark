# Tell Season

## Pitch (2 sentences)
Two archaeologists take turns burying finds face-down onto the shared stacks of an ancient tell. A hidden Seal claims every layer later buried above it, and an excavation calendar digs the sites top-down, so whoever sealed a segment, often long ago, collects it.

## Components
- **Sites:** S stacks in a row (S = 6/8/10/12 at load 0/1/2/3).
- **Season Set:** 48 finds. The back shows the era. The face is a value, a Forgery (−3) or a Seal. When a find is drawn it gets a public serial ID (era letter + running count, e.g. G17).

| Era | Seal | Forgery | +1 | +2 | +3 | +4 | +5 |
|---|---|---|---|---|---|---|---|
| Stone | 6 | – | 4 | 2 | – | – | – |
| Bronze | 4 | 2 | 2 | 2 | 2 | – | – |
| Iron | 3 | 3 | – | 2 | 2 | 2 | – |
| Glass | 2 | 4 | – | – | 2 | 2 | 2 |

- **Calendar:** one card per site.
- **Score track.**

## Rules
**Setup.** Put one Season Set in the bag. Shuffle the calendar and reveal its top 3 cards in order as the **Forecast** (due at the end of rounds 1, 2, 3). Each player draws 2 finds, P1 first. Scores start at 0.

**Drawing.** A drawn find's era and ID are public. Only the drawer sees its face. When the bag is empty, refill it with a fresh Season Set; this starts a new season.

**Rounds.** There are R rounds. P1 starts odd rounds and P2 starts even rounds. On a turn, the player:
1. draws 2 finds (hand = 4);
2. chooses a site (S options);
3. chooses an ordered pair from the hand (12 options). The first find is buried on top of the site's stack and the second on top of it. The other 2 stay in hand.

Burials are announced by ID, era, site and layer number. Faces stay hidden.

**Excavation (end of every round).** Dig the site on the front Forecast card:
- Remove layers from the top, revealing each, until a Seal has been removed or the site is empty.
- If a Seal was removed, the player who buried it scores the sum of the finds removed above it.
- If no Seal was reached, the removed finds score for nobody.
- Discard the card and reveal the next calendar card at the back of the Forecast. If the calendar is empty, shuffle all S cards, so every site is dug exactly once per cycle.

**Consequence (segments).** The finds lying between two Seals belong to whoever buried the lower Seal. Burying a Seal claims everything later buried directly above it, until someone buries another Seal on top. A segment covered by a newer Seal is closed: nothing can be added to it until the segments above it are excavated and it is on top again.

**End.** After round R comes the **closing excavation**. Every site is dug repeatedly until empty. Each sealed segment scores **half** its sum (rounded toward zero) for its Seal's owner. Unsealed bottoms score nothing. Hands are discarded unrevealed. The higher score wins. P2 receives a komi of 0.5, so ties go to P2.

**Observations (one line each).** Examples:
- "R41: P2 draws Glass G117." The owner's line adds the face.
- "R41: P2 buries G117 on site 6 at layer 14."
- "R41: calendar adds site 3 (due R44)."
- "R41: site 6 dig reveals B88 = +3." … "R41: Seal I52 removed; P1 scores +5."
- "Season 7 begins."

**Position shown:**
- for each site, its depth and the ID of its top layer;
- your hand with faces;
- the opponent's hand IDs and eras;
- the Forecast;
- scores, the round number and the number of finds left in the bag.

**Not shown:**
- IDs, depositors and burial rounds of buried layers (except each top layer);
- which buried layers are Seals, including your own;
- the faces of your own buried finds;
- past excavation results;
- the bag composition and season membership of IDs;
- which calendar cards were used this cycle;
- how long each opponent hand find has been held.

## Load parameter
The rules are identical at every load. Load changes the number of sites S and the number of rounds R (F = 3 throughout).

Per round there are 4 decisions (2 per player) and these log lines:
- 4 draw lines (~16 tokens each)
- 4 burial lines (~18)
- 1 calendar line (~14)
- 1 excavation of about 5 reveal lines (~14) plus 1 claim line (~16)
- occasional season and cycle lines

That totals ≈ 15 lines ≈ **245 tokens per round ≈ 61 tokens per decision**.

| Load | S | R | Seasons | Decisions (4R) | History at last decision |
|---|---|---|---|---|---|
| 0 | 6 | 32 | ~3 | 128 | 32 × 245 ≈ 8k |
| 1 | 8 | 124 | ~10 | 496 | 124 × 245 ≈ 30k |
| 2 | 10 | 248 | ~21 | 992 | ≈ 61k |
| 3 | 12 | 496 | ~41 | 1,984 | ≈ 122k |

What must be remembered grows with load:
- **More stacks.** Live layers at the end are ≈ 0.8R: about 100 at load 1 and about 400 at load 3.
- **Longer gaps between digs.** Each site is dug only once every S rounds.
- **More seasons to count.**
- **Older reopened segments.** A segment sealed early is reopened later in absolute terms. Its age at reopening is roughly 40 rounds at load 1 and 150 or more at load 3.

## Hidden information and chance
Hidden information:
- **Each player privately knows** the faces of their hand and of everything they buried.
- **Revealed gradually** at excavations: all faces in the dug segment, and which player's Seal claimed it.

Chance:
- **Draws.** One chance node per find, with outcomes = remaining (era, face) types (at most 18). Draws decide what each player can do and knows.
- **Calendar.** One node per round, at most S outcomes. A cycle structure guarantees equal digs per site, and the 3-round Forecast makes digs plannable.

Draw luck is damped:
- Forgeries are weapons, not dead cards.
- Seals are the most valuable tool and are concentrated in low-value Stone.
- Points go to the claimant, not the drawer, so a good draw buried in the wrong place feeds the opponent.

## Why it is strategically deep
- **Hidden ownership.** I know my own Seals. The open (top) segment of a site is mine unless one of the opponent's layers above my topmost Seal is a Seal. Every action depends on this belief:
  - bury positives where I own the open segment;
  - bury Forgeries where the opponent owns it;
  - bury a Seal to hijack a segment.
  Misjudging feeds the opponent or poisons myself.
- **Due-site fights.** Within the 3-round Forecast, the owner of the top segment wants to fatten it. The opponent can:
  - cap it with a Seal, pushing the rich segment down and possibly into the halved closing excavation;
  - dump Forgeries on it.
  The owner can answer a cap by dumping Forgeries onto the capper's fresh segment. But nobody knows whether two burials were a cap or a dump. The pair order (Seal, X) versus (X, Seal) matters too.
- **Bluffing with eras.** Stone is 50% Seals but low value. Burying Stone non-Seals on a site imitates a hijack and baits Forgery dumps into the opponent's own segment. Glass rarely bluffs well.
- **Tempo and hand.** You must bury 2 per turn. Holding a Seal for the right Forecast costs hand slots and forces weaker burials elsewhere.
- **Viable plans:**
  - deep planting: building segments early that will be dug late in full;
  - Forecast raiding: holding Seals and Forgeries for due sites;
  - counter-intelligence: reading the opponent's beliefs from their revealed dumps and steering them wrong.

## What a player must remember
1. **Which of my buried finds are Seals, and where.**
   - Appears: at burial.
   - Used: whenever that site is forecast, and again when an excavation reopens the segment beneath. This is often 20–150 rounds later (5k–35k tokens at load 1, up to 100k+ at load 3).
   - Cost of forgetting: you feed positives to the opponent or dump Forgeries on yourself, typically 5–15 points per reopening.
2. **The depositor and era of every buried layer.** The position shows only depth and the top ID. Ownership of a reopened segment hinges on the opponent layers above your Seal.
3. **My own non-Seal faces in each segment.** These give the segment's current value, which decides whether to feed it, cap it or abandon it.
4. **Opponent hold histories.** When each opponent ID was drawn, how long it was held, and what the board and Forecast looked like when it was buried. Example: "S12 held 7 turns, buried on site 5 one turn after I poured Glass there, two rounds before site 5 was due." That strongly suggests a hijack Seal.
5. **Excavation reveals linked back to past decisions.** Example: G05 is revealed as +4. It was co-held with B31, and P2 buried G05 on site 3 in R31 while keeping B31. So in R31 P2 believed site 3 was theirs. That re-weights which of their R22–R30 burials on site 3 is the Seal, and it says something about B31.
6. **Opponent dumps into my segments.** These reveal what they inferred about my Seals, so I can tell which of my claims are exposed.
7. **Counting.** Revealed faces per season and era, and which IDs belong to the current season. This sets Seal and Forgery odds for the opponent's unrevealed finds.
8. **Calendar cycle state.** Which sites remain undug this cycle, which determines what can be due beyond the Forecast.

A player who remembers only the last 8,000 tokens (≈ 33 rounds at load 1) still sees the current stacks' depths, but has lost who sealed every segment older than that. Those are exactly the segments that reopen.

## Why it is hard to summarise
**The best note (≤ 1,500 tokens)** would hold:
- for each site, a bottom-to-top diagram of segments, with my Seals, my faces, opponent layers and a Seal probability for each opponent layer above my top Seal;
- a counting table for the current season;
- the hold-since round for each opponent hand find;
- the cycle state.

**What the note loses:**
- **Hard facts at high load.** At load 1 a terse diagram (about 100 live layers, 3–5 tokens each) plus tables fits in roughly 1,000 tokens. This is the weak spot. At loads 2–3 (250–400 live layers), the note must drop or merge deep layers, which are exactly the capsules that reopen late.
- **Evidence the note cannot store.** Opponent Seal probabilities are soft and contextual: hand composition, hold duration, Forecast position, what I had just buried. Later reveals (item 5) and exposed beliefs (item 6) re-interpret earlier choices. A note that stored only probabilities cannot re-update them. A note that stored the evidence ("R22: P2 chose B40+S12 over G09, site 3 due R24…") runs about 25 tokens per opponent burial, so 6k+ tokens at load 1.
- **Joint structure.** Who owns a segment depends on several opponent layers together. Marginal probabilities lose these correlations, and counting couples every unrevealed face in a season.

**A printed memory aid** listing every buried layer's ID, depositor, burial round and my own faces would recover most of the hard-fact value. Honestly, against such a table the full history keeps only the behavioural-inference edge (items 4–6). We expect that edge to be real but smaller.

## Seat balance
- **Alternating start.** The start player alternates every round, so the in-round second-mover edge before each excavation alternates too.
- **Even R.** P1 moves first in the game and P2 starts the last round, so P1 moves last before the closing excavation.
- **No first-mover lockout.** First claims on empty sites matter little because the 3-round Forecast lets both players react.
- **Komi.** It is 0.5 to P2, acting only as a tie-break. It should be replaced by an integer from strong self-play if P1's win rate falls outside 45–55%. We expect a small edge because both seats get equal turns, equal digs and the same bag.

## Why simple play loses
- **Greedy (maximise points now).** Points arrive only at digs, so greedy pours positives onto due sites. It cannot judge hidden Seals, so it is hijacked repeatedly. It spends Seals on immediate tiny segments and never builds deep segments or bluffs.
- **Random.** It buries roughly half its positives into opponent segments and dumps Forgeries on itself.
- **First legal move.** Always site 1 with a fixed pair order. This is trivially read: the opponent seals site 1 once and harvests everything after.
- **Search with inference** wins by exploiting the gap between apparent and true ownership.

## Closest existing games and how this differs
- **Mamma Mia!** Players add cards to a shared pile that is later resolved, and remembering the pile matters. In Tell Season, layers are face-down, resolution is last-in-first-out by a calendar, and ownership is created by hidden Seals rather than by recipes.
- **Focus / DVONN.** In those games the top piece controls a stack. Here control belongs to the topmost hidden Seal, not to the top piece, and it is invisible.
- **Archaeology: The Card Game.** It shares only the theme of digging. There are no shared stacks and no deposits.

The core loop is unlike every listed forbidden game: there is no betting, bidding, bluff-calling or trick-taking. Reveals come only from scheduled digs, never from a player choosing to reveal their own items.

## Determinization sampler
For player i, the unknowns are:
- faces of the opponent's unrevealed finds (in hand and buried);
- the composition of the current bag;
- future draws;
- the order of the calendar's remaining cards.

Procedure:
1. **Assign hidden faces by (season, era) cell.** For each cell, the pool is the cell's Season-Set faces minus faces revealed by excavation and minus i's own drawn faces. Shuffle the pool and assign it to the opponent's unrevealed finds of that cell. The leftovers of the current season form the bag.
   - This is exact under the draw process. Faces are exchangeable given the observed eras.
   - No observation constrains an unrevealed face further, because excavations stop at revealed Seals.
2. **Sample the calendar.** Shuffle the unused cards of the current cycle.
3. **Optional near-exact refinement.** Importance-weight the samples by a cheap opponent-burial likelihood, e.g. long-held Stone buried on a contested site makes a Seal more likely.

Cost: O(number of unknowns), at most about 400 at load 3, well under 1 ms. No rejection sampling is needed.

**Compatibility with the forgetful sampler:**
- **Forgotten draws:** re-drawn per cell with the same permutation step.
- **Forgotten opponent burials:** re-sampled by allocating the forgotten finds to sites consistently with current depths and top IDs (multivariate hypergeometric), then replayed.
- All chance is explicit: draw nodes plus calendar nodes.

## Size estimate
- **Decisions:** 128 / 496 / 992 / 1,984 at load 0 / 1 / 2 / 3.
- **Branching:** S (6–12) for the site choice and 12 for the ordered pair; average about 10.
- **Action ids:** 12 site ids + 12 pair ids = 24.
- **Chance:** 5 nodes per round (4 draws with ≤ 18 outcomes, 1 calendar node with ≤ S outcomes).
- **Log:** about 15 lines per round.
- **Playout:** a load-1 game is about 1,120 steps. Excavations touch about 5 layers each. Estimated 15–30 ms in lean Python.
- **Bound:** the game always ends after exactly R rounds plus the closing excavation.

## Risks
1. **Load 1 is note-compressible.** A careful stack diagram may hold most of the value, so the memory gap at load 1 may come mainly from soft evidence. If tests show this, raise S or cut Seal frequency to lengthen segments and add live layers.
2. **Forecast tactics dominate.** If fights over due sites decide most points, deep segments matter less. The halving rule and reopenings are the levers: increase the closing penalty or the segment sizes.
3. **Draw variance.** Glass +5 streaks or Seal droughts could swamp skill at load 0. Tune the Season Set (flatter values, more Stone Seals) and check that 1000 simulations beats 10 simulations clearly.

## Mechanics tags
time capsules; shared LIFO stacks; hidden claim markers; scheduled excavation calendar; era-coded partial information; card counting by season; behavioural inference; bluffing via burial patterns; segment control; tempo/hand management
