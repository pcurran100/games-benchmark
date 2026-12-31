# Bellman's Backlog

## Pitch
Two rival printers feed a town crier's queue. Each notice is chosen now and cried four turns later into a ward, where it either tops the standing notice or feeds the crowd. It is judged against whatever stood in that ward when it was queued. At random intervals the docket summons an arbitrary old cry by number only, and only a player who remembers what that cry was, what it was written against, and what has since been revealed about both cards' secret truths can decide correctly whether to indict, vouch or waive.

## Components
- Six wards: Mill, Cobble, Quay, Tanner, Chapel, Market. Each ward has a crowd counter and a slot for one standing notice.
- Two 36-card notice decks, one per player in its own colour. Each deck holds one card per ward × voice, with voices 1–6.
- Two secret Truth sheets. For each ward, a sheet is a permutation that gives voices 1–6 distinct truths 1–6.
- The Crier's queue, with 5 slots.
- A score track and a docket counter.

## Rules
**Setup.** Chance deals each player's Truth sheet, one entry at a time. Every ward starts with crowd 2 and no standing notice. Play E editions (set by load). Player 1 starts odd editions; Player 2 starts even editions.

**Edition.** Each player shuffles their full deck and draws 6. Players then alternate 36 turns each, for 72 turns.

**Turn** (active player):
1. **Queue.** Place one card from hand face-down at the back of the queue. Its *dateline notice* is the notice standing in that card's ward at this moment, if any. If you hold only one card, this step happens automatically.
2. **Draw** 1 card if your pile is not empty.
3. **Cry.** If the queue now holds 5 cards, turn up the front card and announce: cry number, owner, ward, voice, dateline notice (owner, voice) and the notice it faces (the notice standing now).
   - **Tops** if the ward is empty or the cried voice ≥ the standing voice. The owner scores the ward's crowd and the crowd becomes 0. The faced notice is filed face-down in its owner's discard, and the cried notice now stands. *Stake* = the crowd taken.
   - **Fails** otherwise. The crowd rises by the cried voice and the cried notice is filed. *Stake* = its voice.
4. **Docket.** After every 8th turn of the game, if any cry qualifies, chance summons one earlier cry. It is drawn uniformly among cries that had a dateline notice and were never summoned. The log gives only its cry number. The *plaintiff* is Player 1 on odd dockets and Player 2 on even dockets, and chooses as follows:
   - If the plaintiff did not make that cry: **Indict** or **Waive**.
   - If the plaintiff made that cry: **Vouch** or **Waive**.
   
   **Waive:** nothing happens. **Indict/Vouch:** the truths of the cried card and of its dateline card are revealed publicly. If the cried truth is less than the dateline truth, the cry is a **libel**: the stake moves from the cry's owner to the opponent. Otherwise it is **honest**: the cry's owner gains 3.

**Edition end.** After turn 72 (and its docket), the four queued cards are cried in order, with no queueing, drawing or docket. Each standing notice then scores 3 for its owner and is filed. Crowds carry over to the next edition.

**End.** After edition E, the higher score wins. The starter of edition E receives +0.5, so there are no draws.

**Observations.** A queue placement shows only its owner. Your draws are private to you. Everything in steps 3–4 is public. Every event is logged as one line, for example: "Cry 137 by Player 2: Cobble 5, written against Player 1 Cobble 3, faces Player 1 Cobble 4."

**Position shows:** standing notices (owner, ward, voice), crowds, the queue backs (owners only), scores, edition, turn, cry counter, next docket turn, all hand, pile and discard sizes, your hand and your Truth sheet.

**Position does NOT show:** past cries, datelines, faced notices, stakes, discard contents, truths revealed at dockets, or which cries have been summoned.

## Load parameter
E = 2 / 6 / 12 / 24 editions at load 0 / 1 / 2 / 3. Each edition has 72 queue turns, of which 2 are forced. It also has 9 dockets and 76 cries.

Log per turn:
- queue line: ≈10 tokens
- cry line: ≈25 tokens
- result line: ≈18 tokens
- private draw: ≈6 tokens
- docket share: three lines × ≈45 tokens ÷ 8 ≈ 6 tokens

That is ≈65 tokens per turn, plus about 600 tokens of flush and bonus lines per edition.

| load | decisions | history tokens at last decision |
|---|---|---|
| 0 | 140 + 18 = 158 | 2×(72×65+600) ≈ 10k |
| 1 | 420 + 54 = 474 | 6×5.3k ≈ 32k |
| 2 | 840 + 108 = 948 | ≈ 64k |
| 3 | 1,680 + 216 = 1,896 | ≈ 128k |

At load 1 this gives ≈67 tokens per decision. The summonable register, the reference distance and the number of truth constraints all scale with E, so the information that matters doubles with each load step, not just the length.

## Hidden information and chance
Each player's hidden information is their hand, their face-down queued cards, their pile order and their Truth sheet (72 permutation entries).

Chance controls three things: the Truth sheets, the deck orders (dealt card by card as ward, then voice, ≤6 outcomes each), and docket summons (hundreds, tens and units nodes, each ≤18 outcomes, weighted by eligibility).

Truths never affect any outcome until they are revealed at a ruling. Chance decides which old cry is examined. The decision on that cry is made by a player.

## Why it is strategically deep
- **Delayed commitment.** Your card is cried four turns later. In between, two hidden opponent cards and one of your own are cried. A notice queued to top a voice-3 notice may meet a 5, or tie a 4 and take a crowd you did not expect.
- **Voice versus truth.** High voices top. A low-truth card written against a high-truth dateline is a libel waiting to be summoned. You know your dateline exactly when you queue, but whether you top is decided later.
- **Crowd farming.** You can feed a ward with failing low cards so that your own queued high card takes the crowd. This is vulnerable to the opponent's hidden queued cards.
- **Hand tempo.** Spending your 6s early versus holding standing notices for the edition bonus.
- **Docket economy.** Indicting reveals the truth of your own dateline card if it was yours. That truth then helps the opponent on every later cry that used it.

Several plans are viable: aggressive topping, truth-safe writing against weak or own datelines, and bonus hoarding. Reading the opponent relies on hard facts: their unseen cards this edition, their unrevealed truth permutations, and the datelines they wrote against.

## What a player must remember
1. **Cry records** (cry number, owner, card, dateline owner and voice, faced card, stake).
   - Logged once, when cried.
   - Used when summoned, which is uniform over the whole game: typically 150–250 turns (10–17k tokens) later, and up to 30k tokens.
   - Forgetting one turns that docket into a blind choice, costing ≈1–1.5 points.
2. **Truths revealed at rulings** (≈60 displays per game at load 1).
   - Used at every later docket that touches the same card, either as a cried card or as a dateline card.
   - Each reveal also narrows that owner's whole ward permutation.
3. **The opponent's cries this edition** (card counting).
   - Used throughout the edition, up to 72 turns (≈5k tokens).
   - Needed to judge whether a standing 5 can still be topped.
4. **The dateline links themselves.** When a card's truth is revealed, every older record that used that card as its dateline is re-interpreted.

**Re-observation is rare.** A cry record is never shown again. A card's truth is displayed about 0.4 times per game on average. A card is cried once per edition, and its truth is never shown when it is cried.

## Late-reference mechanism
Docket summons draw an arbitrary old cry uniformly over the whole register and name it by number alone.

When a cry is logged, nobody can know whether it will be summoned. Nobody can know who will be plaintiff (alternation is fixed, but the summons is random). Nobody can know what later rulings will reveal about the cried card's truth or its dateline card's truth.

The value of any record therefore depends on future chance and future reveals, so a note writer must keep the raw record rather than a precomputed verdict.

## Sufficient statistic and the 1,000-token note
**Minimal sufficient statistic.** All unsummoned records that have a dateline, in compact form ("137 Co5 vs P1 Co3 f4 s4", ≈11 tokens each), plus the revealed truth pairs and this edition's opponent cries.

Plaintiff alternation means both players' cries matter to each player, so this cannot be halved. At the end of load 1, about 456 cries × 85% − 54 summoned ≈ 330 records remain. Dropping records that are provably irrelevant (both truths already known) leaves about 280.

- **Load 1:** ≈3,100 + 360 + 100 ≈ **3,500 tokens** at the end, and ≈1,800 at mid-game.
- **Load 2:** ≈7k tokens.
- **Load 3:** ≈14k tokens.

**It is not a current-state table.** Rows never merge into running totals, and their decision value changes when unrelated later reveals hit their cried or dateline card.

**Best 1,000-token note.** It keeps:
- all revealed truths (≈360 tokens),
- recent opponent cries (≈100 tokens),
- ≈45 records ranked by stake × uncertainty.

It drops about 85% of the records. Most dockets then become prior-based decisions. The estimated cost is 25–40 points per game, against an equal-player margin standard deviation of about 30. I expect a win rate of about 0.65–0.72 for full memory.

**A printed "memory aid"** would be exactly this register. It does capture almost everything: the history compresses about 10× into it. The defence is that the register itself is three to four times the note budget, not that it is unstructured.

## Memory value under a uniform opponent model
All memory value comes from hard public facts: cry lines, ruling reveals, and permutation constraints (distinct truths per ward).

Docket decisions are expected-value calculations over these facts:
- Indict if p·2s > 3(1−p).
- Vouch only if the cry was honest. Your own truth comes from your sheet, but you must remember which card you cried and what it was written against.

None of this relies on interpreting the opponent's choices.

## Forced reveal: what the choice does
Every turn you must commit a card that will be revealed and will act:
- It tops and takes the crowd, or it fails and feeds the crowd, possibly into an opponent's hidden top.
- It displaces a notice.
- It stands for the edition bonus.
- It fixes a permanent, summonable record whose libel risk depends on its truth relative to its dateline.

A harmless choice is often unavailable. With a random hand of 6, low cards feed crowds the opponent may take, and high low-truth cards written against strong datelines create libel exposure. Sometimes every option is costly.

- **Hard information revealed:** the card's identity. This removes it from the opponent's possible hand for the rest of the edition, and later its record.
- **Soft information only** (the "why that one?" kind): playing a 6 against a high dateline hints at high truth; a Waive by an owner hints at libel.

## Reference player
IS-MCTS sees almost everything that matters here: crowd captures, delayed collisions with sampled opponent queue cards, libel exposure computed from its own sheet, and docket expected value under exactly sampled permutations.

Pure concealment and signalling is about 15% of the skill: inferring truth from bold writing, from owner Waives, and from avoiding information leaks when indicting.

If needed, a mini variant could be solved with MCCFR: 2 wards, voices 1–3, 6-card decks, hand 2, delay 2, 2 dockets. This has roughly 2×10⁵ information sets.

Memory filters work with search because the sampler accepts any subset of the observations (see below).

## Seat balance
- Edition starters alternate, and E is even.
- Plaintiffs alternate, so each player is plaintiff at 27 dockets at load 1.
- The non-starter makes the final cry of each edition, a last-word edge on the bonus. This cancels across editions except for the last one, which is covered by the 0.5 komi to the starter of edition E. Tune the komi up to 1.5 if self-play shows a residual edge.
- Crowds and decks are symmetric.

## Why simple play loses
- **Greedy one-ply:** the current choice never scores this turn, because the cry resolves a card queued four turns earlier. Greedy queueing is therefore effectively random about tops, collisions and libel risk.
- **Random:** wastes 6s, feeds the opponent's crowds, and indicts or vouches blindly.
- **First-legal:** always queues the lowest card. It feeds crowds predictably and never holds bonus notices.

All three should lose more than 65% against search.

## Closest existing games and how this differs
- **Colt Express / RoboRally** (actions played now, resolved later). Here there is a continuous fixed-lag FIFO with one resolution every turn, cards with a hidden second attribute, and a permanent register judged at random dockets.
- **Climbing games** (≥ topping). Topping here is per ward with a persistent crowd pot, and the reveal is delayed.

Against benchmark games:
- **Monsoon Ropewalk** (shared draining hidden queue): the queue here is only 4 deep and carries no memory load. Memory lives in the register.
- **Tidepress:** no runs or window scoring.
- **Long Bore Post:** nobody collects other players' items, and the delays are short.
- **Lamproom Inquest:** there is no testimony or claim. Truth is a fixed secret attribute compared with another card.
- **Spurious Hands / Leat Assize:** these share only the recommended late-reference idea.
- **Belated Salon / Tell Season:** there is no layering. A notice is displaced and filed.

## Determinization sampler
For one player's view:
1. **Opponent's Truth sheet.** For each ward, fix the revealed voice→truth pairs. Assign the remaining truths to the remaining voices by a uniform permutation.
2. **Opponent's cards.** The unseen set X is their 36 cards minus the standing cards and the cards they cried this edition. Assign X uniformly to their face-down queued slots, then to their hand (size known), then to their pile order.

   This is exact under a uniform opponent policy. Cry-timing constraints only restrict the positions of cards that have been seen. Queued cards are FIFO-latest, so their eligible counts are constant, and the unseen cards are exchangeable.
3. **Records and summoned flags** come straight from memory.

From a subset of the history:
- Records that were not retained are sampled independently from a self-play prior: card uniform over the owner's deck, plus marginals for dateline, faced card and stake.
- Truths that were not retained are treated as unrevealed.
- If this edition's cries are unknown, the opponent's discard is sampled uniformly at its visible size.

Cost: about 150 random draws plus a copy-on-write of a ≤1,900-row array. That is ≈0.1–0.2 ms per sample in Python.

## Size estimate
- **Decisions:** 158 / 474 / 948 / 1,896 at load 0–3.
- **Branching:** queue ≤6 (average ≈5), docket 2.
- **Action ids:** 36 queue + Indict, Vouch, Waive = 39.
- **Events:** about 4 lines per decision.
- **Playout:** a random load-1 playout runs about 456 cries plus about 1,000 chance nodes, ≈10–15 ms.

## Risks
1. **Docket weight versus board play.** If crowd swings dominate, the memory edge may fall below 0.60. Tune the docket interval (8 → 6) and the honest bonus (3).
2. **Value pruning.** Many records have small stakes or low datelines. A clever summariser might cover enough expected value to approach full play at load 1.
3. **Low branching and docket luck.** The random stake of the summoned cry may blunt the measured strength gap between 1000 and 10 simulations.

## Mechanics tags
delayed reveal queue; forced reveal; king-of-the-hill wards; secret per-card attribute; permutation deduction; random late docket over a historical register; plaintiff alternation; hand management; card counting
