# Harbour Cant

## Pitch (2 sentences)
Two rival traders work a foreign port whose pidgin words name goods they cannot see. Each player learns the shifting lexicon from public market traffic, private gossip and the opponent's own trading, while hiding which goods they actually shipped, because the hidden cargo majorities settle the game.

## Components
- **Six goods:** Salt, Tea, Silk, Iron, Wax, Pepper. Supply is unlimited, and every draw is uniform over the six.
- **Vocabulary:** W pidgin words (KAPO, MILU, RENU…). Each word has one hidden meaning, which is a good.
- **Stalls:** at most 3 open. Each shows two words and a value from 1 to 3.
- **Quay:** 3 face-up goods.
- **Holds:** each player's numbered face-down crates (#1, #2, …).
- **Score track.**

## Rules
**Setup.** Chance gives each word a meaning, independently and uniformly, with one chance node per word. Each player draws 4 goods privately. Three goods are placed face-up on the quay.

**Tides.** Play T tides (T is even). P1 starts odd tides and P2 starts even tides. Each tide has six steps.

1. **Stall.** A stall opens with two distinct words and a value from 1 to 3 (chance). If four stalls are now open, the oldest closes unfilled. A stall *accepts* a good iff that good is the current meaning of either of its words.
2. **Visits.** This happens V times. Chance picks an open stall and a good (18 outcomes). Everyone sees whether the keeper accepts. Visits never close stalls.
3. **Gossip.** For each player, chance picks an open stall and a good. Only that player learns accept or refuse. The opponent sees only which stall.
4. **Turns.** The starting player acts, then the other player. Each takes one action:
   - **Deliver** a hand good to an open stall.
     - If accepted, the good becomes your next face-down crate, you score the stall's value, and the stall closes.
     - If refused, the good is shown and discarded, you lose 1 point, and the stall stays open.
     - The opponent sees the stall and the result, never an accepted good.
   - **Sound out** with a hand good. As a second decision, name any word. You privately learn whether that word currently means that good, and you keep the card. The opponent sees only the word.
   - **Restock**, only with ≤3 cards in hand. Take one quay good (public), then draw one good blind (private). The quay slot refills from supply (public).
   - Hand limit is 5.
5. **Drift**, every D-th tide. It alternates between two kinds, starting with Swap.
   - **Swap:** chance names two words, and they exchange meanings. The effect is fully known.
   - **Rebirth:** chance names one word, and its meaning is redrawn uniformly in secret. It may stay the same.
6. **Customs**, every I-th tide. For each player who has face-down crates, chance turns one of them face-up permanently, chosen uniformly. Everyone sees the crate number and its good.

**End.** After tide T, all crates are revealed. For each good, the player with *strictly* more crates of it scores B.
- Total = stall values − refusals + bonuses.
- P2 adds 0.5 komi. The higher total wins, so there are no draws.
- The game lasts at most T tides with 2 turns each.

**Observations.** Every event is one log line. Hidden parts are replaced for the player who may not see them. Examples:
- "T37: Stall S19 opens: KAPO|MILU, worth 2."
- "T37: A local brings Tea to S18 (RENU|TIKA): refused."
- "T37: You hear S17 (ZAFI|KAPO) would accept Wax." / "T37: P2 hears gossip at S17."
- "T37: P1 delivers to S19 (KAPO|MILU): accepted as crate #23, +2."
- "T37: P2 sounds out LOMO." / "T37: You sound out LOMO with Silk: no."
- "T40: Drift: KAPO and RENU swap meanings." / "T44: Drift: TIKA is reborn."
- "T54: Customs opens P1 crate #23: Tea."

**Position shown.** The position shows:
- tide, scores, and the next drift type and tide;
- open stalls (words, value, age);
- the quay and the vocabulary;
- your own hand and your own crates (number → good);
- the opponent's hand size and crate count;
- face-up crates (number → good).

## Load parameter
The core rules never change. Load scales four things:
- **Vocabulary**, which means more tracked meanings.
- **Tides**, which means more opponent crates to interpret.
- **Drift and customs intervals**, which means longer delays.
- **Majority bonus B**, which means memory-dependent stakes.

| load | W | T | V | D | I | B |
|---|---|---|---|---|---|---|
| 0 | 12 | 48 | 3 | 4 | 12 | 3 |
| 1 | 16 | 216 | 3 | 4 | 18 | 10 |
| 2 | 20 | 384 | 4 | 5 | 24 | 18 |
| 3 | 24 | 768 | 4 | 6 | 32 | 36 |

**Tokens per tide, from one player's own log (load 1):**

| Source | Tokens |
|---|---|
| Stall opening (14) plus occasional expiry (about 0.4 × 14) | ~20 |
| Visits: 3 × 15 | 45 |
| Gossip: own 14 + opponent's 9 | 23 |
| Two turns: deliver 2 lines / restock 3 lines / sound-out 1 line, about 28 each | 56 |
| Drift: 13 / 4 | ~3 |
| Customs: 26 / 18 | ~1.5 |
| **Total** | **≈148** |

**Decisions per tide:** 2 turns × (1 + 0.3 second sound-out decision) ≈ 2.3. That gives about **64 tokens per decision**.

| load | tokens/tide | tides | history at last decision | decisions |
|---|---|---|---|---|
| 0 | 148 | 48 | ≈ 7k | ≈ 110 |
| 1 | 148 | 216 | ≈ 32k | ≈ 500 |
| 2 | 163 (V=4) | 384 | ≈ 63k | ≈ 880 |
| 3 | 161 | 768 | ≈ 124k | ≈ 1,770 |

Crates per player grow from about 100 to about 190 to about 380, so the information that matters grows with length.

## Hidden information and chance
Each player privately holds:
- their hand (blind draws);
- their gossip results and sound-out results;
- the identity of every accepted crate.

Hidden from both players:
- the lexicon, and every rebirth outcome.

Chance mostly decides *who learns what*: which stall gets a visit or gossip, and which crate customs opens. Draw luck is softened by the quay. Points come from decisions: where to deliver, which of two acceptable goods to ship, and when to spend a turn on information. All chance happens at explicit nodes with at most 18 outcomes. Customs picks a crate index through two nodes (tens digit, then units).

## Why it is strategically deep
**Viable plans:**
- **Specialist.** Concentrate crates in 2–3 goods to take majorities worth B each. The costs: quay takes are public, and stalls for your goods are rarer.
- **Lexicographer.** Spend sound-outs right after a rebirth to own the reborn word's stalls before the opponent can read them.
- **Spoiler.** Close stalls the opponent can probably fill (inferred from their gossip stall, quay takes and sound-outs), and contest their majority goods late.
- **Fog-maker.** Deliver to stalls whose two words mean two goods you hold both of. The opponent's record of that crate is then a true coin-flip.

**Tensions:**
- Restocking costs a whole turn.
- Every accepted delivery tells the opponent "one of these two words meant a good I held".
- Sound-outs advertise where your attention is.
- A cheap 1-point stall may be worth taking only to deny it.
- Shipping Tea instead of Silk into the same stall scores the same now but moves a B-sized majority.

**Reading the opponent.** A delivery made right after a quay take, a sound-out, or gossip at that stall carries strong but contextual evidence about their crates and their beliefs.

## What a player must remember
Token distances below are for load 1.

1. **Opponent delivery contexts** (tide, stall words, epoch).
   - Appears when each crate is shipped.
   - Used at every customs reveal and in the final 30–40 tides of majority racing: 50–200 tides later, about 7k–30k tokens.
   - Forgetting cost: the opponent's per-good counts fall to a near-uniform prior, which misjudges races worth 10 points each.
2. **Lexicon evidence** (visits, gossip, own sound-outs, refusals, own deliveries).
   - A word is reborn on average every 2·W·D = 128 tides, about 19k tokens. Current meanings therefore rest on evidence up to about 19k tokens old.
   - Old-epoch evidence also decides what the opponent's old crates were.
   - Forgetting cost: refusals (−1 and a wasted tempo) and stalls ceded.
3. **Drift order.** A swap relabels all earlier evidence, so whether an event came before or after a swap flips its meaning.
4. **Customs reveals.** The position shows "crate #23: Tea" but not that #23 went to KAPO|MILU at T37. Only that record turns the reveal into lexicon and crate evidence. That evidence propagates to every other crate shipped in the same epoch.
5. **Opponent hand flow** (quay takes and refused goods shown), which reveals which candidate good a later crate was.
6. **Opponent sound-outs and gossip stalls** followed by their actions. These reveal their beliefs.
7. **Own delivery contexts.** Your own crates' goods are shown, but where you shipped them is not. That is evidence about past epochs.

**The position does NOT show:**
- past visits, gossip or sound-out results;
- past or closed stalls;
- which stall or tide any crate came from;
- refused goods;
- quay takes;
- drift history;
- any meaning information.

A player keeping only the last 8k tokens (about 54 tides) loses roughly 75% of opponent crate contexts and most evidence on long-lived words.

## Why it is hard to summarise
**Best ≤1,500-token note:**
- current lexicon marginals (about 120 tokens);
- the opponent hand estimate;
- the most important unresolved clauses ("m(KAPO)=Tea ∨ m(MILU)=Tea in epoch e");
- per-opponent-crate candidate pairs with weights (about 6 tokens per crate);
- expected opponent counts per good.

**What it loses:**
1. **Joint and conditional structure.** Evidence is mostly 2-word disjunctions inside epochs that later die (rebirth). Marginals discard which crates and clauses share a variable. When a customs reveal or a late visit pins one old variable, the full history propagates the change through every clause and crate of that epoch. The note cannot.
2. **Scale.** At load 1 the crate list (about 600 tokens) roughly fits. At load 2–3 (190–380 opponent crates) it cannot fit alongside the evidence. The note must collapse to per-good expectations, which can no longer be revised by later reveals.
3. **Soft, situational evidence.** "Shipped to S19 one turn after taking Tea from the quay, while S18 was also open" is only readable once epoch meanings are learned, often much later.
4. **Unknown relevance.** Whether a visit on RENU|TIKA matters depends on future customs picks and future opponent choices.

**Memory-aid table.** If the position printed every crate context plus every lexicon constraint in canonical form, it would capture nearly everything. However, that table is roughly 50–60% of the log's own size, so it is not a short summary. A table of current meanings plus a crate list without evidence recovers the load-1 gap substantially but not the load-2/3 gap. Honestly, at load 1 a disciplined note should close perhaps half the gap.

## Seat balance
- **First shot at the new stall** alternates, because the start player alternates every tide and T is even.
- **Last-mover edge on the final tide** (P1 acts last there) is mitigated because P2 acted first on tide 1, and P1's final view of P2's last crate is only a candidate pair.
- **Komi 0.5** is only a tie-breaker, since the structure is symmetric. If tests show a bias, move it to ±1.5.

## Why simple play loses
- **Greedy** (maximise points now):
  - ships whichever acceptable card first, which scatters majorities;
  - never sounds out, so it suffers refusals after rebirths;
  - restocks only when forced, which gives up tempo;
  - gives the opponent clean reads.
  - Majorities (6 × B) outweigh the small per-delivery margin it gains.
- **Random:** about 2/3 of blind deliveries are refused (−1 each), and it wastes restocks.
- **First-legal** (deliver good 0 to stall 0): mostly refused, and it never builds majorities.
- **Deep search** times restocks, invests in information, denies stalls, and steers majorities using its inference of opponent crates.

## Closest existing games and how this differs
- **Decrypto** (inferring a hidden code-to-meaning map from clue history). Here there are no clue-givers or teams. Meanings come from third-party market acceptances and drift (swap/rebirth). Scoring is cargo delivery and hidden majorities, not interception.
- **Cryptid** (yes/no queries toward one static hidden target). Here the target is a large, drifting lexicon, queries cost tempo against a delivery race, and the payoff is reading the opponent's past.
- **Medici/Samurai-style set majorities.** Here holdings are hidden and recorded only as disjunctions over a lexicon that has since changed.

It is not a forced-reveal game. Reveals come from refusals (a consequence) and customs (chance).

## Determinization sampler
**Hidden variables in one player's view:**
- word-epoch meanings: W initial meanings plus T/(2D) rebirths, each with domain 6 (swaps are bookkeeping);
- opponent blind draws, gossip goods and sound-out cards;
- which candidate good each opponent crate is;
- future chance.

**Constraint store, built incrementally:**
- **Unary:** refusals, sound-out results, opponent refused goods.
- **Binary clauses:** accepted visits or gossip or own deliveries, "m(a)=g ∨ m(b)=g".
- **Crate clauses:** opponent crate c ∈ {m(a), m(b)}, with c fixed if customs opened it.

**Sampling steps:**
1. **Lexicon.** Run blocked Gibbs over meaning variables, using per-variable bitmask domains and joint 36-state moves on each binary scope. Warm-start from the previous sample; the first sample comes from backtracking with forward checking, and the true lexicon guarantees consistency. Four sweeps cost about (16+27) × 6 × degree ~10 × 4 ≈ 10k ops, about 2–4 ms at load 1. This is near-exact.
2. **Opponent timeline.** Replay forward with known cards plus "blank" blind slots.
   - Each accepted crate picks a candidate good, weighted by availability (a known copy counts 1, a blank counts 1/6), and binds a blank if needed.
   - Refusals bind blanks.
   - Leftover blanks are drawn uniformly.
   - Opponent gossip and sound-out outcomes are drawn as goods, and their results follow from the sampled lexicon.
3. **Future chance** is drawn uniformly.

**Forgetful mode.** Forgotten observations simply remove their constraints. Their chance outcomes (visit goods, draws) are redrawn uniformly, and results are recomputed from the sampled lexicon. Forgotten opponent moves are redrawn from a uniform legal policy constrained to the remembered crate count. All chance is explicit and replayable.

## Size estimate
- **Decisions per game:** about 110 / 500 / 880 / 1,770 for loads 0 / 1 / 2 / 3.
- **Branching factor:** deliver ≤ 5 goods × 3 stalls = 15, sound-out ≤ 5, restock ≤ 3, giving ≤ 23 options and typically 8–14. The second sound-out decision has ≤ W ≤ 24 options.
- **Action ids:** 18 deliver + 6 sound-out goods + 24 words + 3 restock = **51**.
- **Events:** about 6.5 log lines per decision.
- **Playout cost:** about 13 chance nodes plus 2.3 decisions per tide, which is about 3,300 nodes at load 1. With integer state and bitmask meanings that is ≈ 15–25 ms in Python.

## Risks
1. **The lexicon settles too fast.** If evidence (V, gossip) outpaces rebirths, current meanings become near-certain and recent, and memory value shrinks to crate contexts alone. Tune V and D so that 2–4 words stay uncertain at any time.
2. **Endgame luck or irrelevance.** If B is too large, the final crate reveal feels like a lottery. If B is too small, memory stops mattering. Sweep B so that majorities decide 30–50% of games.
3. **Weak summary resistance at load 1.** A crate-candidate note may close much of the load-1 gap. The design's strongest claims are at loads 2–3. Separately, blocked-Gibbs mixing on dense clause graphs must be checked against exact enumeration at load 0.

## Mechanics tags
lexicon learning; drifting hidden mappings; disjunctive deduction; hidden set majorities; contextual opponent modelling; delivery race; tempo-cost information gathering; chance-driven partial reveals (customs)
