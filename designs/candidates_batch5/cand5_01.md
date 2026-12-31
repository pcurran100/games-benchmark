# Wickmark Muster

## Pitch (2 sentences)
Two signal quartermasters must show one lamp card from hand each round. The shown card fixes what they may seal face-down at two signal posts, and the sealed lamps stay in hand and wear out. Every third round the quartermaster calls up an arbitrary old round, and its sealed records are summed against a target built from that round's long-gone dispatch, so a player has to remember their own past seals, the old targets and everything that pins down the rival's ledger.

## Components
- **48 lamp cards**: four colours (Red, Amber, Green, Blue) × ranks 1–12, all distinct. A card can carry pencil notches on its face (0 or 1; a second notch burns it).
- **Two posts**, Lamp and Flag. Each round chance sets, for each post, a target (1–12), a bonus colour and a value (1–3).
- **Relay lamp token**, showing the colour of the most recent show.
- **Sealed ledger**: one envelope per round holding both players' Lamp and Flag records. The referee or engine keeps it.
- Deck, a face-up squared burnt pile, and score track.

## Rules
**Setup.** Shuffle the 48 cards. Deal 7 face-down to each player; the rest form the deck. Scores start at 0, and Player 2 gets +0.5 (komi). Play R rounds (see Load). Player 1 starts odd rounds and Player 2 starts even rounds. In every step the starter acts first.

**Round r.**
1. **Dispatch (chance).** Each post gets a public target 1–12, a bonus colour and a value 1–3.
2. **Show (mandatory).** Each player shows one card from hand (its face and notch are visible) and keeps it.
   - If its colour equals the relay lamp's colour, the shower scores 1.
   - The relay lamp then takes the shown colour.
3. **Seal.** Each player in turn:
   - (a) seals at the **Lamp** a card of their shown card's colour (the shown card itself is allowed);
   - (b) seals at the **Flag** a different card with rank ≤ the shown card's rank, or leaves the Flag dark.
   - Sealed cards stay in hand. The quartermaster writes each sealed identity into round r's envelope. The opponent sees only "sealed" or "dark". A legal option list of size 1 is played automatically.
4. **Resolve each post.**
   - Distance = |rank − target|, minus 2 (minimum 0) if the card has the post's bonus colour.
   - The smaller distance scores the post's value. Dark always loses. Equal distances score nothing.
   - Announced: the winner (or tie) and the margin band, which is 1, 2–3 or 4+.
5. **Wear.** Each card sealed this round gains a notch.
   - A card reaching two notches **burns**: it is revealed, its post is named, and it goes to the burnt pile.
   - Its owner draws a replacement blind from the deck (privately).
   - If the deck is empty, shuffle the burnt pile into a new deck.
6. **Whispers (chance).** Twice per player, chance picks one of the opponent's unopened, non-dark records and a test (odd rank? rank ≥ 7? Red-or-Amber?). The player privately learns the true answer.
7. **Muster (rounds divisible by 3).**
   - Chance picks an earlier unopened round q uniformly. Only q is announced.
   - The target is M = Lamp target of q + Flag target of q + 6. M is not announced.
   - Each player in turn seals one card from hand as a muster seal. It notches and can burn, as in step 5.
   - Then the four records of round q are opened and both muster seals are shown.
   - Total = muster seal + own Lamp record of q + own Flag record of q (dark counts 0).
   - Distance = |total − M|, minus 2 for each of your opened records that is the card you showed in round q (a **true lamp**).
   - The smaller distance scores 5. Equal distances score nothing. Round q is now opened.

**Observations.** Every event is one line sent to the players entitled to it:
- dispatches, shows (with notch), seals or dark, resolutions with band, burns, and "Player X draws blind";
- the drawer also sees the drawn card;
- whispers go to the receiver only;
- muster call, openings and result.

**Position shown.**
- Round, step, scores, current dispatch, relay lamp colour.
- Own hand with notches.
- Opponent hand size, deck size, burnt-pile size.
- Which rounds remain unopened (envelopes on the table).
- This round's shows and seal markers so far.

**End.** After round R the higher score wins. Komi makes draws impossible.

## Load parameter
Only R changes: **R = 24 / 84 / 168 / 330** for load 0 / 1 / 2 / 3. Musters open one round in three, so the unopened backlog that must be remembered grows to about 2R/3: 16 / 56 / 112 / 220 rounds. Muster delays also grow with R.

**Decisions per round:**

| Decision | Count per round |
|---|---|
| Shows | 2 |
| Lamp seals (about 35% are forced singletons and auto-played) | 1.3 |
| Flag seals | 2 |
| Muster seals (2 every third round) | 0.67 |
| **Total** | **≈ 6.0** |

**Log tokens per round** (one player's view, word-style lines):

| Event | Lines × tokens | Tokens |
|---|---|---|
| Dispatch | 2 × 18 | 36 |
| Shows | 2 × 18 | 36 |
| Seals | 4 × 14 | 56 |
| Resolutions | 2 × 22 | 44 |
| Burns | 2.2 × 18 | 40 |
| Draws | 2.2 × 13 | 29 |
| Whispers | 2 × 24 | 48 |
| Muster (168 tokens, every third round) | — | 56 |
| **Total** | | **≈ 345** |

That is about 57 tokens per decision.

| Load | Rounds | Decisions | History at last decision |
|---|---|---|---|
| 0 | 24 | ≈ 144 | ≈ 8–9k tokens |
| 1 | 84 | ≈ 504 | 84 × 345 ≈ 29k; real tokenizers add ~10% on names and digits, so ≈ 32k |
| 2 | 168 | ≈ 1,008 | ≈ 64k |
| 3 | 330 | ≈ 1,980 | ≈ 125–128k (3-digit rounds add a token per line) |

## Hidden information and chance
**Hidden from a player:**
- the opponent's hand and notches;
- every unopened opponent record;
- the opponent's blind draws and their whispers;
- the deck order.

**Chance decides:**
- dispatches;
- the deal and draws;
- whisper targets and tests;
- which round a muster calls.

Chance mostly governs what is known: which old records get whispered about or opened, and which cards arrive. Points come from contests in which hand management, wear and inference decide. Every chance node has at most 12 outcomes. Muster and whisper picks over long lists are split into a block node and an offset node.

## Why it is strategically deep
- **Show dilemma every round.** One card sets your Lamp colour exactly and your Flag ceiling. A high show gives Flag freedom but reveals your strong card. Showing the bonus colour helps the Lamp but may expose your only card of that colour, which tells the opponent your exact seal. A relay point tempts you into a colour you are weak in.
- **Wear economy.** Sealing a card twice burns it and reveals it.
  - Sniping a 1-point Flag with a good card spends half its life.
  - Leaving the Flag dark saves wear but concedes.
  - Deliberate burning cycles a bad hand into fresh blind draws.
- **Records as investments.** Every regular seal is also a future muster term. A plausible target M is 8–30. Sealing ranks that leave totals hittable by your typical hand pays off later, and so does sealing the card you showed (true lamp). But a true lamp tells the opponent your record exactly.
- **Muster bidding.** You must seal something. If the opponent's possible total already sits at M, sacrifice a card you want burnt. If not, commit the exact card that hits M.
- **Several viable plans:**
  - relay chaining;
  - dispatch control with a deep hand in one colour;
  - a muster-investor plan;
  - a low-information plan that re-shows already-known cards and accepts weaker Flags.

## What a player must remember
| Fact | Appears | Used | Cost if forgotten |
|---|---|---|---|
| Own Lamp and Flag record of each unopened round | At sealing | A muster calling that round, typically 15–60 rounds later (5–20k tokens); about 60% of late musters call rounds older than 8k tokens | The total is unknown by ±6, so you cannot aim the muster seal. Expected loss: about half the musters you would win, ≈ 30–40 points at load 1 (28 musters × 5) |
| Both dispatch targets of each unopened round | Dispatch line, never re-shown | Computing M | M is off by up to ±11, which is fatal for aiming |
| Both shows of each unopened round | Show lines | True-lamp bonus for you and the opponent | Misjudging the opponent's distance by 2–4 |
| Raw constraints on each opponent record: show colour or ceiling, band against your card, target and bonus, whispers | At seal, resolution and whisper | Estimating the opponent's muster total | Wrong muster commitments, wasted wear |
| Re-interpreting events: burns (the burnt card is exactly one earlier record of its tenure), notched shows (exactly one earlier record of this tenure), openings | Throughout | Narrowing old records | As above |
| Opponent's shows and notch states for current hand cards | Within the last ~6 rounds | Regular post contests | Wrong post seals |
| Burnt pile and reshuffle points | Burn lines | Deck composition and draw windows | Small |

**The position does not show:** past shows or targets, any past record (including your own), margins, burns, draws, whispers, opened contents, or the previous relay chain.

**Re-observation rates:**
- A record is never re-shown before it is opened or burnt.
- A record is whispered to a given player about once per 40–60 rounds.
- Old targets are never re-shown; the muster result line reveals M only after decisions are made.
- A hand card is re-shown only if its owner chooses to, typically once or twice per ~6-round tenure.

## Late-reference mechanism
Every third round chance picks a uniformly random unopened earlier round. Its four records, its two old targets and its two old shows then decide 5 points, and the current muster seal must be aimed at a target nobody restates.

When a round is logged, nobody knows whether it will ever be called. A round survives to the end with probability about (s/R)^½, so any detail of any round may matter much later. Whispers are a second, private late reference: they target random unopened records, and their answers matter only if that record is later called.

## Sufficient statistic and the 1,000-token note
**Decision-sufficient summary at load 1, end of game (56 unopened rounds):**

| Component | Tokens |
|---|---|
| Per unopened round: 2 targets, 2 bonus colours, 2 shows (≈ 12 each) | ≈ 670 |
| Own records (112 × 3) | ≈ 340 |
| Opponent records as raw constraints (112 × ~7) | ≈ 780 |
| Opponent tenure timeline for re-interpretation: draw times, burns with card/post/round, notched shows | ≈ 700 |
| Burnt-pile and reshuffle facts, own exposure | ≈ 150 |
| **Total** | **≈ 2,600–2,900** |

At load 2 it is ≈ 5.5k and at load 3 ≈ 11k.

**Honest caveat.** A perfect summariser could fold whispers and re-interpretations into per-record candidate sets. That compresses the opponent part by perhaps 30%, to ≈ 2,200 tokens. So the bar is met only marginally at load 1. It is clearly met at loads 2–3.

**Why it is not a current-state table.**
- The muster inputs are raw per-round facts: targets, shows and records keyed by round, which never become derivable "state".
- Burns and notched shows re-interpret records only through the timing of blind-draw tenures, which per-record domains do not hold.

**Best 1,000-token note at load 1:**
- Keep own records with a true-lamp bit (≈ 340).
- Keep the target sum M per unopened round (≈ 170).
- Keep a 2-token expected rank per opponent record (≈ 220).
- Keep the current opponent hand posterior (≈ 150).
- Drop the opponent's old shows (their true lamps), most raw constraints and the tenure timeline.

**Cost of that note.** The note still aims its own muster seal well. It misjudges the opponent's total by about 2–4, so it commits or sacrifices wrongly in roughly 25% of musters (≈ 10–15 points per game). It also loses the burn-driven refinement. I expect it to score about 0.58–0.65 against full memory: probably passing, but close to the bar.

A printed "memory aid" table of own records plus old targets would recover most of the own-side value. That table is ~500 tokens.

## Memory value under a uniform opponent model
All of the value rests on hard facts:
- your own past seals (certain);
- public chance (old targets);
- truthful shows with notches;
- margins against your known card;
- burns and openings, with exact notch counting;
- whispers.

Nothing uses "why did they choose that". A forgetful player with perfect play still cannot compute its own muster total.

## Forced reveal: what the choice does
**Mechanical effects:**
- relay point;
- Lamp colour lock;
- Flag ceiling;
- future true-lamp eligibility;
- notch disclosure.

**Hard constraints given to the opponent:**
- "this card is in hand now";
- its notch count, so exactly 0 or 1 of your records in this tenure are it;
- your Lamp seal has colour c;
- your Flag seal has rank ≤ k.

**A safe show is not always available:**
- If the Lamp bonus colour is one where you hold a single card, showing that colour reveals your exact Lamp seal.
- A high Flag target requires a high show.
- Re-showing an already-known card is information-free only if it has the colour and rank you need this round. Its notch may also expose an old record.
- In muster rounds, showing the card you plan to muster with tells the opponent your total.

**What a show tells only through "why that one?":** that you avoided other colours. Search ignores this.

## Reference player
IS-MCTS sees almost all of the show's consequences: points, legal-seal restrictions, true lamps, wear, and the opponent's resulting knowledge within each determinization.

What it misses is the long-run value of hiding hand cards and old records from the opponent's later inference. I estimate that at about 20–25% of reveal skill.

**Small exact version for CFR ("Wickmark-mini"):**
- 2 colours × 5 ranks;
- hands of 3;
- Lamp post only;
- 3 rounds plus one muster;
- fixed targets.

That is roughly 2×10⁵ information sets, solvable with MCCFR, to measure concealment value. The memory filters run unchanged with search, because the sampler accepts any observation subset.

## Seat balance
- **Second shower advantage.** The second shower sees the first's colour lock and can take the relay. Starts alternate every round, and R is even.
- **Muster order.** Muster starters alternate, and the muster count is even (8, 28, 56 or 110).
- **Simultaneous effect.** Seals are hidden, so sealing order leaks only dark/sealed.
- **Komi.** 0.5 for Player 2 is purely a tie-breaker, because the structure is symmetric.

## Why simple play loses
- **Greedy** chases every dispatch with its nearest card. It burns good cards early (revealing them), shows its best card for Flag freedom, and ignores muster investment and the true-lamp trade-off.
- **Random** shows wreck its colour and ceiling options and leave Flags dark or poor. Its muster seals are arbitrary.
- **First-legal** play is predictable: low shows give it ceilings near 1.

All three should score ≤ 35% because about 40% of points come from musters and relay chains that need planning across rounds.

## Closest existing games and how this differs
- **Goofspiel / Hol's der Geier.** These use simultaneous card bids for a prize from identical public hands, and cards are spent. Here hands are hidden, the mandatory show constrains the seal, cards persist and wear, posts are won by distance to a target, and old sealed records are re-scored later.
- **Cluedo.** Its show answers an opponent's query. Here every player self-selects a show that has mechanical effects.
- **Lord of the Rings: The Confrontation.** It has hidden card combat, but no reveal-from-hand and no ledger.

**Benchmark games:**
- **Spurious Hands and Belated Salon** also use a past-epoch or registry late reference. Their cores are provenance trading and wall hanging, not a forced show that constrains sealed plays.
- **Lamproom Inquest** is not a repeat: it has no testimony or proof. Reveals are true and mechanical.
- **Turning Point** uses flock bids with a pendulum; here posts are distance contests and the cards stay in hand.
- **Fogbar Pilots** sums hidden tiles of both players. Musters sum one's own old seals against a target recovered from memory.
- **Homing Season and Long Bore Post:** there are no returning or queued cards here.

## Determinization sampler
These steps run for one player i:
1. **Opponent tenures.** Tenure starts are the initial deal plus each public opponent draw time.
   - Every burnt card, and every currently shown card, is a known card-tenure. It needs a start slot after the card became drawable (game start, or the reshuffle after its previous burn) and before its first observation.
   - Match tenures to slots in deadline order, choosing uniformly among feasible slots.
   - A convex-bipartite greedy feasibility check (Glover) runs in O(n log n).
2. **Unknown live cards.** Assign unmatched live slots identities from the unseen pool, respecting draw windows.
3. **Records.** Process the opponent's unopened records chronologically. Each is assigned to a tenure alive at its time that satisfies:
   - the colour lock or ceiling;
   - the band against i's card, target and bonus;
   - the whispers;
   - notch capacity (each burnt tenure has exactly one hidden partner seal; each live tenure has 0 or 1, matching any shown notch).

   Use forward checking. When a domain falls to 2 or fewer, run a Hopcroft–Karp feasibility check (about 110 × 100). Backtrack one level if it fails, which is rare.
4. **Deck.** A random permutation of the rest.

This is consistent but only approximately uniform; importance weights are optional. Cost is ≈ 2–5 ms per sample at load 1 in Python. Domains update incrementally between moves, and each sample can be reused for about 10 simulations.

**Subset views.** Use only the retained lines:
- Before the window, the opponent's hand is 7 unknown slots and earlier records are unconstrained except by in-window burns, notches and openings.
- Own unrecalled records are sampled uniformly, consistent with current notches.
- Forgotten old targets are sampled uniformly from 1–12.

## Size estimate
- **Decisions:** ≈ 144 / 504 / 1,008 / 1,980.
- **Branching:** show ≤ 7; Lamp 2–4; Flag 2–7 (including dark); muster ≤ 7.
- **Action ids:** show 48 + seal 48 + dark 1 = 97.
- **Events:** about 2.6 log lines per decision.
- **Random playout at load 1:** ≈ 84 × (6 decisions + ~16 chance nodes) ≈ 1,850 steps, ≈ 15–25 ms in Python.

## Risks
1. **Note compressibility at load 1.** Over time burns, bands and whispers resolve many records to identities. The summary then approaches a per-round table of about 2k tokens, and the 1,000-token note may lose by less than the 0.60 bar. The fallback is a third whisper or wider bands to keep records ambiguous.
2. **Muster ties and luck.** If both players can usually hit M exactly, musters wash out and memory value shrinks. The tuning levers are: purse 5, ties scoring nothing, the true-lamp −2, and hand size 7.
3. **Sampler drift and cost.** The record matching is approximately uniform. A tight constraint network could raise backtracking and break the time budget at load 3, so cap the size of the window used for tenure matching.

## Mechanics tags
forced self-reveal; shown cards stay in hand; constrained sealed play; distance-to-target contests; card wear and burnout; sealed ledger; random late audit of old rounds; private chance whispers; relay colour chaining; hard-constraint deduction.
