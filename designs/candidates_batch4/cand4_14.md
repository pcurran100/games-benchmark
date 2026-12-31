# Turncoat Annals

## Pitch (2 sentences)
Two archivists rebuild a hidden chronicle from letters written by six scribes. Each scribe secretly "turns" at some point in the game and from then on copies a consistent forged chronicle, so a letter's worth depends on when it was written, and players draft letters privately and race to enter dated events across several editions on the same hidden world.

## Components
- **Event cards**: E events in folios of 8 (A1–A8, B1–B8, …). Each event has a hidden true year in 1..Y, with Y = E/2 and exactly two events per year.
- **Six scribes**: Odo, Wulf, Hild, Bede, Aeda, Cyn.
- **Edition board**: years 1..Y, each with 2 entry spaces. Entry markers in two colours.
- **Deed cards** (private), a sealed pile, and a score track.

## Rules
**Parameters** (see Load): E, editions, T turns per player per edition, N entries, D deeds.

**Setup.** All of this is chance, dealt item by item, and none of it is announced.
1. *True Annal*: each event receives a year, with two events per year.
2. *Forgery*: E/4 events are forged. Each forged event gets a forged year that differs from its true year (uniform). The *Forged Annal* is the True Annal with the forged events moved to their forged years.
3. Each scribe gets a turning phase, uniform in 1..P+1, where P = 2 × editions (a phase is half an edition) and P+1 means the scribe never turns. Before its turning phase a scribe writes from the True Annal; from that phase on it writes from the Forged Annal.
4. Each player privately receives D deeds. A deed gives the true year of a distinct random event.

**Letter**: a scribe plus two events. Its content is "X before Y", "X same year as Y" or "X after Y", read from that scribe's annal in the current phase.

**Editions.** Start players go P1, P2, P2, P1, then repeat (ABBA). Within an edition, players alternate for 2T turns.

**Turn.**
1. *Offer* (chance): seven letters are dealt. Each has an independent uniform scribe and pair of events. Scribe and pair are public.
2. The active player either:
   - **Takes** one letter: reads its content privately. The other six contents are announced. Or
   - **Enters**: all seven contents are announced. The player then picks an *open* event (folio, then event) and a year with fewer than two entries this edition (when Y > 24: era of 8 years, then year). A marker is placed face-up.
   
   An *open* event is unsealed and not yet entered this edition. Each player must make R = min(N, ⌊open events at edition start / 2⌋) entries per edition. A player must Enter when their remaining turns equal their missing entries, and may not Enter once they have made R entries.

**Verdict.** At the end of an edition, each entry is announced in placement order as Exact, Near (off by 1) or Wrong. The owner scores 3w for Exact and 1w for Near, where w is the quarter of the game containing the edition (1–4; load 0: w = 1). Exact events are sealed: they move face-down to the sealed pile and can never be entered again. All markers are removed.

**End.** The game ends after the last edition. The higher score wins. P2 receives komi 0.5, tuned empirically, so ties cannot happen.

**Log lines (examples):**
- `E2 T37 P1 offer: a Odo A3-C7, b Wulf B1-D2, …, g Cyn D3-A2.`
- `E2 T37 P1 takes b.`
- `E2 T37 Odo: A3 before C7.`
- Private: `E2 T37 you read Wulf: B1 same year as D2.`
- `E2 T38 P2 enters C5 at year 9.`
- `E2 verdict: P2 C5@9 Near (+2).`
- Private: `Deed: B6 is year 4.`

**Position shows**: edition, turn, phase, scores, the current offer, this edition's markers, sealed event ids, your deeds, and your remaining required entries.

**Position does NOT show**: any past letter (public or private), who took which letter, past entries and verdicts, the years of sealed events, turning phases, or the forged set.

## Load parameter

| load | E | Y | editions | T | turns | N | entry decisions | total decisions | tokens/turn | history at end |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 16 | 8 | 2 | 25 | 100 | 3 | 12×3 | 136 | 74 | ~7.5k |
| 1 | 32 | 16 | 4 | 50 | 400 | 4 | 32×3 | 496 | 76 | ~31k |
| 2 | 48 | 24 | 8 | 52 | 832 | 3 | 48×3 | 976 | 76 | ~64k |
| 3 | 64 | 32 | 12 | 70 | 1680 | 3 | 72×4 | 1968 | 76 | ~128k |

Deeds per player: D = 1/2/3/4 at loads 0–3.

**Token arithmetic** (chars/4):
- Offer line ≈ 28 tokens.
- Action line ≈ 5.
- Six public letters × 6.5 ≈ 38.
- Own private letter ≈ 10.
- So my turns ≈ 81 tokens and opponent turns ≈ 71, averaging 76.

Totals:
- Load 1: 400 × 76 + 32 verdicts × 9 ≈ 30.7k, which is ≈ 62 tokens per decision.
- Load 3: 1680 × 76 + 650 ≈ 128k.

Every line is a letter, a draft choice, an entry or a verdict.

**What load scales**:
- More events, so the hidden world doubles in entropy roughly per step.
- More editions on the same world.
- More turning phases (P = 2 × editions), so scribe histories are longer and turns land later.
- Longer delays between an early honest letter and the edition where it decides a verdict.

Load 0 has the same rules, is short, and has little memory pressure. It is used only for balance and skill screening.

## Hidden information and chance
- **Hidden from both players**: the True Annal, the forged set and forged years, and the turning phases.
- **Hidden from the opponent**: your deeds, and the content of every letter you took (one of seven each turn, about 200 per game at load 1).

Chance decides what is written, not who scores: points come only from entries both players choose. Offers alternate, so each player gets the private pick on half of the turns.

Reveals are only occasional and by choice: an entry exposes your belief, and its verdict later exposes the truth about that one event.

## Why it is strategically deep
- **Take vs. Enter (tempo).** Entering forfeits a private read and publishes all seven letters, which helps the opponent. In exchange it claims the event (no one else may enter it this edition) and one of its year's two slots.
- **Which letter to take.** You weigh its value to you against its value to the opponent, because taking it denies them its content. A letter from a probably-turned scribe about a suspected forged event can be worthless or decisive.
- **Signalling.** Takes are public. Taking three letters about C4 telegraphs a target, so players feint by drafting about events they do not care about.

**Entry timing and blocking.**
- Late entries carry more information, but the starter claims first and the non-starter moves last.
- A confident wrong entry at year 9 fills a slot and can force the opponent's correct entry into a Near.
- Sealing pushes later editions toward the hard events, which are usually the forged ones and their neighbours.

**Viable plans.**
- *Archivist*: hoard reads and enter at the deadline.
- *Claim-jumper*: enter early on publicly settled events.
- *Forgery hunter*: draft every letter touching suspected forged events, so the opponent cannot resolve them.
- *Blocker*: use slot denial.

**Reading the opponent.**
- An opponent entry that contradicts the public consensus implies a deed or private letters.
- Their Wrong verdicts reveal which scribe they trusted after it turned.
- Their draft pattern over the previous edition predicts which events they will claim next.

## What a player must remember

| Fact | Appears | Used | Cost of forgetting |
|---|---|---|---|
| Early letters (phases 1–3, about 85% honest) | First 150 turns | Final editions, 250–350 turns (~20–27k tokens) later | The forged events' true years. Late letters are about 80% forged-camp, so a window-only player enters the forged year. That costs about 3w per forged event they enter. |
| Same-scribe flips ("Odo: A3 before C7" at T12, reversed at T310) | Anywhere | Immediately and permanently | The flip brackets Odo's turning phase and marks A3 or C7 as forged. Without both lines, neither inference is possible. |
| Phase of each letter (order) | Each line | Whenever a turning bound moves | Each letter's truth depends on its phase relative to its scribe's turning phase. |
| Verdicts (Exact/Near/Wrong) | Edition ends | Every later edition | These are absolute anchors that test which annal each scribe's letters followed. Exact years are not shown. |
| Own private letters | Every own turn | Later editions | These are a quarter of your evidence and are not re-observable. |
| Opponent's takes and entries with context | Every turn | Next editions | Without them you cannot infer their deeds and private knowledge, or predict their claims. |

**Window-only player at load 1.** The last 8k tokens are about the final edition only, roughly 735 letters, mostly forged-camp. Each event pair is covered by about 0.3 usable honest letters. The full history gives about 5.6 letters per pair, with honest ones dominant. Expected cost: about 40% fewer Exact entries in the w = 4 edition, roughly 15–20 points.

**Present-only player**: knows only their deeds and the current offer, and loses heavily.

## Why it is hard to summarise
**Best ~1,500-token note**:
- An estimated true year or interval per event (~200 tokens).
- Suspected forged events with their two candidate years (~100).
- A turning-phase window per scribe (~50).
- Sealed and Near/Wrong verdicts (~100).
- An opponent model (~100).
- A buffer of about 120 "key" letters (~900).

**What it loses**:
1. *Poisoned transitivity.* The note's estimates merged letters that were later shown to be post-turn. If Odo's turning window moves from "phase 6+" to "phase 3+" after a new verdict, every Odo letter from phases 3–5 must be reclassified. The merged estimates cannot be un-merged; the raw letters are gone.
2. *Relevance unknown on arrival.* Which pairs matter (adjacent-year pairs, pairs touching forged events) becomes clear only once the order is mostly known. The note keeps about 120 of 2,800 letters, chosen before that is known.
3. *Forgery discovered late.* When an event is newly identified as forged, its roughly 175 letters must be re-read to repair its neighbours' ranks.
4. *Contextual evidence.* The opponent's take at T37 means something only together with the seven-letter offer it was chosen from.

**Memory-aid table.** A table listing remembered raw letters would be the history itself, about 2,800 rows. A table of conclusions ("A3 ≈ year 5") fails in the same ways as 1–3.

Honest caveat: if a player's inference were near-perfect early, a conclusions table would capture much of the value on unforged events. The gap concentrates on forged events and their neighbours, about 35–45% of events.

## Seat balance
- **First claim vs. last information.** The starter moves first in an edition; the non-starter moves last. The ABBA start order makes each seat's total started-edition weight equal at every load. For example, at load 1 P1 starts editions 1 and 4 (weight 5) and P2 starts 2 and 3 (weight 5).
- **Within an edition**, alternation gives each player T turns and T private picks.
- **Komi 0.5 to P2** only breaks ties. It is to be raised in half-points if self-play shows a residual edge outside 40–60%.
- **No round-end scoring happens mid-edition**, so there is no tempo exploit from being on move.

## Why simple play loses
- **Greedy one-move lookahead.** No action scores immediately; points arrive only at verdicts. A greedy player degenerates to arbitrary takes and enters at the deadline with weak inference.
- **Random player.** Wastes takes and makes random entries, expecting about 0.25 points × w per entry.
- **First-legal-move player.** Always takes letter a, never feints, and is forced into entries at the deadline on the first open event at the first free year. Exact entries become nearly impossible.

Deep search wins by doing three things those players cannot:
- valuing denial and information over tempo;
- tracking scribe turning windows through determinizations;
- timing claims against the opponent's revealed targets.

## Closest existing games and how this differs
- **Timeline** (card game): players place cards with known dates into a public line. Here dates are never shown; they are inferred from unreliable relational letters.
- **Wrong Almanac / Wreck Almanac** (benchmark): pairwise deduction of one permutation from truthful comparisons. Here sources turn traitor at hidden times and then follow a consistent second chronicle. Truth depends on the time of writing, and the deduction is embedded in drafting, denial and claim racing over repeated editions.
- **Cryptid / Turing Machine**: deduction from truthful clue systems. There is no drafting of private information and no source reliability that drifts over time.

There is no betting, no challenge or bluff-calling, and no forced reveal.

## Determinization sampler
**World variables**:
- True-year vector (two per year).
- The forged set (size E/4) and forged years.
- Six turning phases τ.
- The opponent's deed events.
- Any forgotten offer metadata.

**Constraints from my observations**:
- Each remembered letter (s, phase p, pair, content) must equal the relation in the True Annal if p < τ_s, and in the Forged Annal otherwise.
- My deeds fix years.
- Exact fixes a year, Near forces |t − y| = 1, and Wrong forces |t − y| ≥ 2.
- Opponent private-letter contents and opponent deeds are unconstrained: sample the deed events uniformly, then compute their contents from the world.

**Procedure**: persistent annealed Metropolis chains with energy equal to the number of violated constraints. The prior is uniform, so symmetric proposals need only the energy ratio. Moves:
- swap the true years of two events;
- redraw a forged year;
- exchange a forged and an unforged event;
- set τ_s to a new value;
- a *role swap* that exchanges a forged event's true and forged years while shifting the τ of affected scribes, to cross between modes.

Samples are taken only from zero-energy states.

**Efficiency**:
- Constraints are indexed by (pair, scribe) with sorted phase lists, and pair relations are cached.
- A move costs about 30–80 µs with numpy.
- A pool of 32 chains is warm-started each decision with about 300 moves each, costing ~0.5 s. MCTS draws worlds from the pool.

This is near-exact with no whole-game rejection.

**Forgetting**: a forgotten letter simply removes its constraint. Forgotten offers are redrawn uniformly (chance is explicit), and their contents are recomputed from the sampled world, so replay stays consistent.

## Size estimate
- **Decisions**: 136 / 496 / 976 / 1968 at loads 0–3.
- **Branching**:
  - turn decision: 8 (7 takes + Enter);
  - folio: ≤ 8;
  - event: ≤ 8;
  - year: ≤ 24, or era 4 then year 8.
  
  Average about 7.
- **Action ids**: 7 + 8 + 8 + 24 + 4 ≈ 51.
- **Chance per letter**: scribe (6), first event and second event (each ≤ 32, or folio then index at E > 32).
- **Events**: about 8 lines per turn.
- **Load-1 random playout**: about 400 turns × 7 letters × 3 draws ≈ 8.4k chance steps plus 500 actions, using integer tuples and O(1) relation lookup. Estimated ~25–35 ms.

## Risks
1. **Memory gap at load 1 too small or too large.** A window-only player might recover forged years with a "trust the late minority" heuristic. Alternatively, full-memory late editions might become pure claim races. Tuning knobs: forged fraction, the τ distribution, and letters per offer.
2. **Sampler mixing.** The true/forged ambiguity creates multimodal posteriors. If role-swap moves fail, determinizations will be biased toward the forged camp.
3. **Rule load on LLM players.** The phase-dependent truth rule is subtle. If players fail to use it at all, skill differences may wash out; load-0 screening must confirm that 1000-sim search beats 10-sim search.

## Mechanics tags
chronology reconstruction; unreliable sources with hidden turning times; consistent forgery; private information drafting with denial; claim racing; slot blocking; repeated editions on one hidden world; MCMC determinization
