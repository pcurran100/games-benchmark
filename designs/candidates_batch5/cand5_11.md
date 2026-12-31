# Gatherline

## Pitch
Two glassblowers pass one molten chain. Each turn a player must reveal a piece from hand that shares a counted attribute with the last link, scoring by how tightly it bonds. Meanwhile random Recalls drag long-cooled links out of the kiln register, and whoever can still match them scores while discrediting that link's maker.

## Components
- **Kiln (unlimited).** Every new piece is drawn with five independent uniform attributes:
  - Colour (Amber, Cobalt, Jade, Ruby, Smoke, Opal)
  - Form (Bead, Cane, Dish, Ewer, Flask, Goblet)
  - Heat (1–6)
  - Mark (Ash, Birch, Elm, Fir, Oak, Yew)
  - Finish (Clear, Frosted, Gilded, Lustre, Matte, Seeded)
  
  That gives 7,776 kinds, and duplicates are possible.
- **10 Apprentice cards.** Each one ignores a different pair of attributes.
- **Five hand slots per player.**
- **Kiln register.** The numbered chain of links. Only the newest link (the *tip*) stays visible.
- **Recall slips.** Each shows a link number only.
- **Score track.**

## Rules
**Setup.** Each player is dealt 5 private pieces into slots 1–5. One piece is revealed as link 0, the tip; it has an empty bond and no revealer. Rounds R: load 0 = 10, load 1 = 40, load 2 = 80, load 3 = 160. P1 starts odd rounds and P2 starts even rounds. P2 wins ties.

**Round start.**
1. Chance draws the Apprentice. Its three non-ignored attributes are *counted* this round.
2. From round 5 on, chance opens two Recalls:
   - the **Deep recall**, drawn uniformly from links of rounds 1…⌊r/2⌋;
   - the **Near recall**, drawn uniformly from links of rounds 1…r−4.
   
   Links with an empty bond are excluded, and the two must differ.
3. Players then take 12 alternating turns.

**Turn.** The active player must reveal exactly one hand piece. It becomes the new tip, numbered as the next link, and the player is its *revealer*.
- **Follow.** A piece *follows* if it shares at least one counted attribute with the tip. If you hold any follower, you must reveal a follower.
  - Its *bond* is the set of counted attributes it shares with the covered tip.
  - The link scores its revealer 1, 3 or 6 points for a bond of size 1, 2 or 3.
  - Then refill the empty slot. Either **Take**: the covered piece enters that slot, publicly identified. Or **Draw**: you get a blind piece and the covered piece is destroyed.
- **Crack.** If you hold no follower, the log states that you cannot follow the tip, naming it.
  - You lose 3 points.
  - You reveal any piece. It has an empty bond and scores 0.
  - The covered piece is destroyed, and you Draw.

**Recalls.** After each reveal, check every open Recall of link k. It is *answered* if the new piece shares at least 2 of the 5 attributes with link k's piece, and at least one of those is in link k's bond.
- The answerer gains 4.
- If the answerer is not link k's revealer, that revealer loses twice link k's score.
- Answered Recalls close.
- At the end of the round in which a Recall opened, an unanswered Recall closes and link k's revealer gains 2.

**End.** The game ends after round R. The higher score wins. The bound is exactly 12R turns.

**Observations.** Everyone sees:
- every reveal (slot, piece, link number, bond, score);
- every Take, and every Draw (blind);
- every crack, with the tip and the counted attributes;
- Apprentices, Recall openings, answers and expiries.

You also privately see your own draws.

**Position shown.** The round and turn, scores, the current Apprentice, the tip (piece and link number), open Recall link numbers, your five slots, and the opponent's five face-down slots.

**Not shown:**
- earlier links, their bonds, scores and revealers;
- past Apprentices;
- past cracks;
- which opponent slots hold Taken pieces;
- when each slot was last refilled.

## Load parameter
Load changes only R. A larger R means a longer register that stays live for Recalls, more Recalls, and longer delays. Load 0 = 10 rounds = 120 decisions.

**Per-decision log at load 1 (tokens):**

| Line | Tokens |
|---|---|
| Reveal: "R13 T5 P2: slot 3 reveals Ruby Ewer 4 Oak Frosted as link 149 on link 148; bond Form+Heat, scores 3." | ≈36 |
| Refill: "P2 takes link 148 into slot 3." / "P2 draws into slot 3." | ≈10 |
| Own blind draw: "You draw Jade Cane 6 Yew Matte into slot 3." (half the turns) | ≈7 average |
| Round lines: Apprentice 20, two openings 24, ≈1.4 answers × 28, ≈0.6 expiries × 16, ≈0.8 cracks × 35 ≈ 122 per round | ≈10 |

Total ≈ 63–66 tokens per decision. Every line is a fresh fact; the covered piece is cited by number, not repeated.

| Load | Rounds | Decisions | History at last decision |
|---|---|---|---|
| 0 | 10 | 120 | ≈8k |
| 1 | 40 | 480 | ≈32k |
| 2 | 80 | 960 | ≈64k |
| 3 | 160 | 1,920 | ≈127k |

The live register doubles with each step (480 → 960 → 1,920 links), so what matters grows with load, not just the length.

## Hidden information and chance
**Hidden:**
- Each hand (5 pieces).
- The blind draws.
- Future Apprentices and Recall targets.

Chance decides what you hold and which old links come back. The scoring depends on how you play them.

**Hard information about the opponent's hand:**
- **Cracks.** Every slot holds no value of any counted attribute of the tip, as of that turn.
- **Takes.** A known piece sits in slot s until slot s is next revealed.

## Why it is strategically deep
Each reveal does four things at once:
- **It scores now.** A double bond is worth 3 and a triple 6.
- **It sets the opponent's constraint.** The opponent must follow your piece. A tip whose values overlap an open Recall's bond attributes hands them a likely answer worth a 4+2s swing. A tip the opponent's known or constrained pieces cannot follow forces a crack.
- **It creates liability.** A link from early rounds is likely to be Recalled later, and if the opponent answers it you lose twice its score. An early triple is worth +6 now but carries roughly −4 in expectation, while late-round links are nearly safe.
- **It may answer Recalls.**

**Take vs Draw.** Taking secures a known useful piece, such as a future Recall answer, but tells the opponent, who can then avoid leaving tips it follows.

**Viable plans:**
- careful low-bond play early, greedy late;
- Recall hunting (hold answerers, wait for a followable tip);
- crack-forcing (exploit dated constraints and Takes);
- defensive tip shaping around your own high-score old links, so you collect +2 when they expire.

**Reading the opponent** happens through hard facts: their cracks, their Takes, and slot tenure.

## What a player must remember
1. **Every link's piece, bond and revealer (the register).**
   - Appears: when revealed.
   - Used: when Recalled. Near recalls come at least 4 rounds later (≥3k tokens); Deep recalls usually 10–35 rounds later (7k–25k tokens).
   - Cost of forgetting: you cannot pick your answering follower, block the opponent's answer, or weigh discredit stakes (2× the old score). That is roughly 4–6 points per Recall.
2. **The Apprentice of every round.**
   - Used: it fixes which attributes formed an old link's bond (Recall eligibility and score) and what an old crack excluded.
3. **The linked pair k−1, k.**
   - Used: the bond, and hence the answer condition and stakes, depend on the covered piece and that round's rule.
4. **Opponent Takes and slot tenure.**
   - Live: 5–40 turns.
   - Used: forcing cracks, denying their Recall answers.
5. **Crack exclusions on slots not yet refilled.**
   - Live: often 10–30 turns.
6. **Your own links' scores.**
   - Used: deciding when to defend versus attack.

**Re-observation.** A link's contents are shown once and never again. An answer line names only the two link numbers. A Taken piece can be re-revealed only under a new link number. Opponent slot contents are seen only when that slot is revealed, and then they leave the hand.

## Late-reference mechanism
Each round, chance names two arbitrary old links (Deep and Near). Their relevance is unknowable when logged:
- Any link can be drawn until the end.
- Its meaning depends on its neighbour and the round's Apprentice, which must also be kept.

The note writer therefore cannot pre-select. A Deep recall from round 22 onward lies entirely outside an 8,000-token window (≈10 rounds).

## Sufficient statistic and the 1,000-token note
**Minimal sufficient summary** is the register (5 attribute symbols plus a bond/crack mark, about 6 tokens per link), plus Apprentices, plus hand constraints:
- load 1: 480×6 + 120 + 60 ≈ **3,100 tokens**;
- load 2: ≈6,000 tokens;
- load 3: ≈12,000 tokens.

It is append-only, but every entry stays live to the end and is read in context (neighbour plus round rule). So it cannot be pruned into a current-state table.

**Best 1,000-token note at load 1** would keep:
- the Apprentices (≈120 tokens);
- Takes and cracks (≈60 tokens);
- about 200 links stored in 4 tokens each (bond value plus two other attributes), favouring score-3/6 links and early rounds, which Deep recalls prefer.

That covers about 45% of the pool at the end and about 70% mid-game, and its partial entries miss some answers. Estimated cost: 1.5–2 points per round in the second half, about 35 points against a typical ±25 margin. Estimated win rate for full memory: 70–80%.

**Honest caveat.** A printed memory aid, the "kiln register" table, would capture almost everything. Its weakness is size, not structure: it is 3× the note budget at load 1 and grows linearly, and uniform Recalls mean no subset suffices.

## Memory value under a uniform opponent model
The main memory value is **public**. Recall targets are public old links, and answering, blocking and judging stakes need only the register, not any inference from the opponent's choices. The secondary value comes from hard constraints only: crack exclusions and Takes. No soft evidence is required.

## Forced reveal: what the choice does
**Mechanical effects of each reveal:**
- it scores;
- it becomes the opponent's constraint;
- it enters the register as future liability or future +2;
- it may answer Recalls and discredit;
- it decides whether the covered piece can be Taken.

**Why a harmless reveal is often unavailable.** You must follow, and usually only 1–3 pieces do. The low-bond follower may be the one that sets up the opponent's Recall answer, or the safe tip may cost a double. Cracks are forced and expose the whole hand.

**What the opponent learns:**
- Through hard constraints: crack exclusions, Taken identities, and slot refills.
- Only through "why that one?" inference: whether you held a better follower. This is not visible to search, and its effect is minor.

## Reference player
IS-MCTS sees most of the skill: bond points, Recall answers, tip shaping against open Recalls and known pieces, and liability, because rollouts include future Recall chance nodes.

Pure concealment, mainly the information cost of Take and avoiding telegraphed Recall holdings, is roughly 10% of the skill. Signalling is roughly 0%.

A check version, Gatherline-Mini, could be solved with MCCFR: 3 attributes × 3 values, hand 2, 8 turns, one Recall, about 10⁶ information sets.

Memory filters run with search unchanged.

## Seat balance
- The start player alternates by round and R is even, which cancels the first shot at new Recalls.
- Turn counts are equal.
- The chain carries across rounds, so there is no per-round last-mover edge.
- The game-final mover's tip carries no cost. This is offset by P2 winning ties; any residual komi of ≤1 point is to be tuned in self-play.

## Why simple play loses
- **Random and first-legal players** waste doubles, never target Recalls, and Take blindly.
- **Greedy (one-move maximiser)** takes early triples that carry large discredit liability, ignores the tip it leaves (handing out answers and doubles), and Takes or Draws arbitrarily. Expected result: 20–35% against search.

## Closest existing games and how this differs
**Crazy Eights / Uno** (match the top card):
- Here there is no shedding race and the hand size is constant.
- Matching on 2–3 of 5 attributes scores, and the counted set rotates.
- Failing to follow is a dated public proof with a penalty, not a draw.
- Covered pieces can be Taken publicly.
- Old links are re-scored by Recalls.

**Dominoes / Qwirkle** (match by shared attributes): these have no hidden-hand proofs and no re-scoring of history.

**Eleusis**: there the rule is hidden; here it is public and the history is what is scored.

**Benchmark games:**
- Spurious Hands shares a late reference to archived lots, but its core is provenance judgement.
- Turncoat Annals is relational dating.
- Tidepress is runs.
- Heartnote is accords.

None uses a must-follow chain with crack proofs and discredit Recalls.

## Determinization sampler
**Full view.**
- For each opponent slot:
  - If it holds a Taken piece not yet revealed, fix it.
  - Otherwise, for each attribute, allowed values = the 6 values minus each tip value excluded by cracks during that slot's tenure whose Apprentice counted that attribute. Sample uniformly from the allowed values.
- This is exact because draws are i.i.d. and all constraints are per-attribute exclusions.
- Future chance is sampled live.
- Cost ≈ 25 draws, about 20 µs.

**Subset view** (present only, last 8k tokens, or the summary as a set of event lines):
- Forgotten links are sampled per attribute as a 6-state chain along the register. Remembered bonds impose equality on bond attributes and inequality on counted non-bond attributes. Use forward-filter / backward-sample, but only on segments touching open Recalls, the tip, and cracks.
- A forgotten Apprentice is enumerated over its 10 values with the segment likelihood.
- Unremembered slots are sampled uniformly.
- Cost: under 1 ms.

## Size estimate
| | |
|---|---|
| Decisions | load 0: 120; load 1: 480; load 2: 960; load 3: 1,920 |
| Branching | 2–10 (followers × Take/Draw; crack = 5), average ≈4 |
| Action ids | 10 (slot × {Take, Draw}) |
| Chance nodes | per attribute ≤6 outcomes; Apprentice 10; Recall drawn hierarchically, ≤30 outcomes per node |
| Events per decision | ≈2.3 lines |
| Random playout, load 1 | ≈20 ms in Python |

## Risks
1. **The note can partially encode links**, storing 3–4 attributes. The gap may shrink below 0.60. The fix would be to raise the Recall answer threshold to 3 shared attributes.
2. **Recall edge as recall quiz.** If Recalls dominate scoring, judgement matters less. Tune the answer value (4) against bond points.
3. **Greedy may be close to 35%** if tip effects are weak. Raise the discredit multiplier or the crack penalty.

## Mechanics tags
constrained reveal chain; must-follow; dated public proofs; rotating public rule; random old-event recall; discredit re-scoring; take-or-draw information cost; append-only live register
