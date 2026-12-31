# Lamproom Inquest

## Pitch (2 sentences)
Two lighthouse keepers write a shared logbook one page a night. Each places a hidden card face-down, testifies aloud what the page holds (true or false), and the card later sinks into a sealed register, while a coroner announces scattered true facts about sealed pages that can prove a testimony false long after it was given. Points come from testimony that survives cross-examination, so a keeper must lie only where the opponent can never connect the evidence, and must catch the opponent's old lies before the challenge budget runs out.

## Components
- 32 unique log cards: towers A–H × hours 1–4.
- A logbook rail. Pages are numbered by night, and only the 12 newest are on the table.
- A coroner's register for sealed pages, and penalty chips.
- Chance procedures for the deck, tide and witnesses (all explicit chance nodes).

## Rules
**Setup.** Shuffle the 32 cards. Deal 3 face-down to each keeper as a private hand and 4 face-up to the Lamp Row. The rest form the deck. Keeper 1 (K1) is active on odd nights and K2 on even nights. The game lasts N nights (see Load). Night n has a **duty tower** with index (n−1+⌊(n−1)/8⌋) mod 8, where A=0. Each keeper therefore meets every tower on duty.

**A night (active keeper K).**
1. *Log and take* (one decision, up to 15 options): choose one hand card to place face-down as page n, and a source: one of the 4 row cards or the deck.
2. *Testify* (one decision): name the card on page n. Any card may be named except cards face-up on the table and cards still in K's hand. Truth is not checked now.
3. *Take:* either the row card goes to K's hand and the row refills from the deck, or K draws blind (only K sees the card).
4. *Tide:* one random row card returns to the deck, and a random deck card replaces it.
5. *Seal:* if n > 12, page n−12 is sealed. Its card is shuffled into the deck unseen. Its testimony stays in force.
6. *Witnesses:* 8 chance facts are announced, each true, with weights 3:3:1:1:
   - *Page fact:* one attribute (tower or hour) of a random sealed page.
   - *Pair fact:* for two random sealed pages, whether their towers match, or which hour is higher (or equal).
   - *Source fact:* how a random sealed page's card entered its keeper's hand: "from the row on night m", "blind on night m", or "opening hand".
   - *Hand fact:* one attribute of a random card in a random keeper's hand.

   Before any page is sealed, all witnesses are hand facts.
7. *Sitting:* after every 8th night, each keeper may challenge once or pass. K1 goes first in odd-numbered sittings and K2 in even-numbered ones.

Pages may never be looked at, even by their owner.

**Challenge.** Name any page ever logged by the opponent.
- If its testimony is already struck or sworn, the challenge is frivolous and the challenger loses 3.
- Otherwise the page's true card is announced, and an unsealed page turns face-up until it is sealed.
- If the card differs from the testimony, the testimony is struck and the opponent loses 3.
- If it matches, the testimony is sworn and the challenger loses 3.

**End.** After night N comes the Final Sitting. Keepers alternate, K2 first, until each has made or passed 3 challenges. Then score:
- Each standing (not struck) testimony scores its named hour, doubled if the named tower was that night's duty tower.
- Subtract penalties.
- K1 adds 0.5 komi.

The higher score wins, so draws are impossible.

**Observations.** Every event is one public line, with two exceptions: a blind draw's identity is seen only by the drawer, and the placed card is seen only by its placer ("You placed A1 on page 37"). Example lines: "Night 37: K1 testifies page 37 = C4." / "Night 37 witness: sealed pages 14 and 52 have different towers."

**Position shown.** Night number, the duty roster for the next 8 nights, your hand, the Lamp Row, unsealed pages (number, owner, face-down or face-up card), deck size, penalty chips, and Final Sitting challenges left.

**Not shown:** any testimony, struck/sworn status, contents of sealed or face-down pages (including your own), past row contents, past takes and draws, witness facts, and scores.

## Load parameter
The rules are the same at every load. Load changes only N (nights) and the number of Final Sitting challenges. More nights means more testimony, more sealed pages, more accumulated witness facts, more recycling of the same 32 cards, and longer gaps between a testimony and the facts that expose it (witness targets are uniform over sealed pages, so the average age grows with N).

| load | N | final challenges | decisions | history tokens |
|---|---|---|---|---|
| 0 | 40 | 2 | ~100 | ~7.8k |
| 1 | 160 | 3 | ~394 | ~31k |
| 2 | 320 | 3 | ~778 | ~63k |
| 3 | 640 | 3 | ~1,546 | ~125k |

**Decisions per night.** Each night has 2 decisions (log+take, testify). Each sitting has about 3.2 decisions: per keeper, a pass is 1 decision and a challenge is 2 (block, then page). At one sitting per 8 nights that adds 0.4 per night, for about 2.4 per night. Load 1: 160×2.4 ≈ 384, plus about 10 in the Final Sitting, gives ≈ 394.

**Tokens per night (one keeper's log).**

| line | tokens |
|---|---|
| Testimony | 15 |
| Own placement (half the nights) | 5 |
| Take, refill or blind draw | 15 |
| Tide | 13 |
| Seal | 6 |
| Witnesses (8 × 17) | 136 |
| Sitting share | 6 |
| **Total** | **≈196** |

This is about 10 lines per night and about 80 tokens per decision.

**Totals:**
- Load 1: 160 × 196 ≈ 31k.
- Load 2: ≈ 63k.
- Load 3: ≈ 125k.
- Load 0: ≈ 7.8k.

## Hidden information and chance
**Hidden information:**
- Each keeper's hand.
- Their blind draws.
- The true contents of every face-down or sealed page. Owners forget their own pages too: physically they cannot peek.
- The deck order.

**Chance** decides:
- Deals, blind draws and refills (at most 22 outcomes).
- Tide (4, then at most 22).
- Witness type and targets. Page indices are drawn digit by digit with count-proportional weights, so every node has at most 10 outcomes. The announced *content* is then fixed by the true state.

Chance mostly decides *what is known*: which pages get exposed, and when. Card luck (holding a duty-tower 4 on the right night) averages over 80+ testimonies and is softened by the public row.

## Why it is strategically deep
**Plans:**
- *Honest drafter:* take row cards for your upcoming duty towers so you can log 8-point truths, and prosecute hard.
- *Opaque liar:* draw blind, stay unreadable, and lie where the opponent's knowledge has gaps.
- *Trapper:* blind-draw and hold cards that match the opponent's coming duty towers. They don't know you hold them, so any testimony of those cards is a certain catch.
- *Late flood:* stay honest early and lie heavily in the last ~25 nights, which witnesses rarely reach.

**Tensions:**
- *Row takes:* they are safe truthful value and they deter lies about that card, but they are public and tell the opponent which testimonies you can make truthfully.
- *Blind draws:* they hide your hand and give you secret refutation power, but their value is random.
- *Forced logging:* you must log a card every night, so junk forces a choice between a low truth and a risky lie.
- *The challenge budget:* one challenge per 8 nights forces prioritising the costliest provable lie. It also creates a counter-strategy: flood more lies than the opponent can prosecute.
- *Hunch challenges:* challenging recent, unsealed pages without proof costs 3 if wrong.

**Reading the opponent.** Lies are judged in context:
- Was the named card visible, or recently taken by someone?
- Did the claim conveniently hit a duty tower right after a blind draw?
- Does it agree with hand facts announced since?

## What a player must remember
1. **Opponent testimonies.** Each appears once, at night t. It is used at any sitting and at the Final Sitting, up to N−t nights later. At load 1 an early lie is prosecuted about 140 nights (~27k tokens) later. Forgetting forfeits catches worth up to an 11-point swing each (8 claimed points plus 3 penalty), and risks frivolous challenges (−3).
2. **Witness facts.** Most of them become decisive only when combined with each other:
   - Page facts about the same page, possibly 50 or more nights apart.
   - Pair facts that link an unknown page to one pinned much later.
   - Source facts ("from the row on night 47") that point back to a take line.
3. **Take, refill and tide lines.** These give the row and hand timelines: card X sat in the row from night 40 to 52, so any testimony of X in that window is false. A source fact turns a page into a known card only if you remember the take on that night.
4. **Your own placements and blind draws.** You need them for two reasons:
   - Refuting opponent testimony of cards that were in your custody (your hand, then your page, until it was sealed and recycled).
   - Knowing which of your own lies are already exposed. This tells you how much more lying the opponent's remaining challenges can absorb.
5. **Seal times and recycling.** A card can be truly logged again after its page is sealed. Whether a testimony is impossible depends on the *timing* of custody intervals, not just on which card it names.
6. **Hand facts at a given night.** These constrain which cards could have been logged soon after.
7. **Challenge outcomes.** A struck or sworn page must not be re-challenged.

The position shows none of these (see Rules: Not shown).

## Why it is hard to summarise
**Best ≤1,500-token note.** A careful note-taker would keep:
- The opponent's open testimonies as compact entries ("p14 C4 ?"), about 5 tokens each.
- A list of pinned pages.
- Own lies and their exposure state.
- Current custody intervals for the 32 cards.
- Recent takes.

At load 1 the testimony list costs about 400 tokens. At load 3 it alone costs about 1,600 tokens, which already breaks the budget.

**What the note loses:**
- *Pair facts.* There are about 480 pair facts at load 1. Most arrive linking two still-unknown pages and are useful only later. The note must drop most of them.
- *Take-by-night and row-by-night history.* A future source fact can point to any past night, so you cannot know in advance which takes to keep.
- *Hand facts at past nights.*
- *Context for hunch reading:* what was visible, what was just drawn, and which duty tower applied when a claim was made.

The relevance of each fact is decided later by which page the coroner happens to pick.

**Memory-aid table.** If we printed all testimonies plus per-page deduced contents in the position, it would capture most of the *prosecution* value. It would not capture unresolved joint constraints, timing windows or claim context.

**Honest assessment:**
- At load 1 a disciplined note probably keeps 70–80% of the decisive value.
- At loads 2–3 the gap is large: the testimony list overflows the budget, and the constraint graph grows quadratically.

## Seat balance
Sources of seat advantage, and how each is handled:
- **Alternating nights:** both keepers make equal numbers of testimonies.
- **Duty roster:** its lap shift gives both keepers every tower equally often.
- **Sitting order:** the first challenger alternates every sitting. The second challenger gains a little from seeing the first's reveal.
- **Final page and Final Sitting:** K2 logs the very last page, which can never be witnessed. K2 also opens the Final Sitting, which may be an edge or a handicap. K1 receives 0.5 komi as a provisional tie-break, to be tuned from strong self-play toward 50%.

## Why simple play loses
- **Greedy (maximise points now):** it testifies a duty-tower 4 (8 points) almost every night and so lies most of the time. A remembering opponent proves and prosecutes the exposed lies at an 11-point swing each.
- **Random:** it lies at random for low average value and wastes challenges on frivolous or failed accusations.
- **First legal move:** it always names the same low card. Its testimony is almost always false, worthless and trivially caught.

Strong play wins by doing three things together: planning duty cards, modelling what the opponent can prove, and budgeting challenges. Deeper search should beat shallow search on exactly these points.

## Closest existing games and how this differs
- **Cheat / I Doubt It.** Face-down plays with claims and calls. In this game:
  - Claims are free, not a forced rank sequence.
  - Any past claim can be challenged at scheduled sittings, not just the last play.
  - Evidence comes from recycled cards, timeline facts and coroner witnesses.
  - Scoring comes from surviving testimony, not a shedding race.
- **Sheriff of Nottingham.** Declaration plus immediate inspection. Here inspection is delayed, budgeted and evidence-driven.
- **Saros Seals and Tidewatch Manifest (this benchmark).** Those games use claims about publicly dawning cards or manifests, with immediate or priced challenges. Lamproom Inquest instead has:
  - Hidden pages that the players themselves place.
  - Permanent challengeability.
  - Truth that depends on custody intervals across recycling.
- **Not forced reveal.** Players never choose which of their own hidden items to reveal. Reveals come only from chance witnesses and challenges.
- **Not escalation.** There is no bid escalation, as in Liar's Dice.

## Determinization sampler
For keeper i's view (and equally for any of i's own pages that i has forgotten), the unknowns are:
- The opponent's blind-draw identities.
- Which hand card the opponent logged each night.
- The deck contents.

Procedure:
1. **Replay forward** through the remembered public events: row timeline, takes, seals and reveals.
2. **Model the opponent's hand** as known row-taken cards plus *blind placeholders* tagged with their draw night.
3. **Assign lazily.** At each opponent page, choose a hand card or placeholder. When a placeholder is logged, fix its identity from cards that were in the deck at its draw night. The candidate must also satisfy:
   - Unary constraints on that page: page and source facts, pair facts with already-known pages, and challenge reveals.
   - Pair facts with already-assigned pages.
   - Card uniqueness over time.
4. **Check hand facts** at their nights against placeholder domains.
5. **Order choices randomly**, weighted by domain size. Use forward checking and bounded backtracking (a cap of about 200 steps, then restart from the last checkpoint).

**Cost and accuracy.** The result is near-exact; the bias comes only from sequential weighting. Cost is a few milliseconds at load 1. There is no whole-game rejection sampling.

**Compatibility with forgetful redraws.** All chance is explicit and replayable. The forgetful sampler simply omits forgotten observations as constraints and redraws the corresponding chance outcomes and opponent moves.

## Size estimate
- **Decisions per game:** about 100 / 394 / 778 / 1,546 at loads 0–3.
- **Branching:**

  | decision | options |
  |---|---|
  | Log+take | ≤15 |
  | Testify | ≤25 (32 cards minus 3 in hand, 4 in the row and any face-up pages) |
  | Challenge, block | pass + ≤16 blocks of 20 pages |
  | Challenge, page within block | ≤20 |

- **Distinct action ids:** 15 + 32 + 1 + 16 + 20 = 84.
- **Log output:** about 5 lines (≈80 tokens) per decision.
- **Load-1 playout:** about 160 × (2.4 decisions + ~22 chance steps), roughly 4k steps of O(1) work, which should be about 10–20 ms in Python.

## Risks
1. **Wrong evidence density.** With too many witnesses, every lie except the final ones is provable, and the mid-game becomes honest drafting. With too few, hunch challenges dominate. W, the weights, the 12-page window and the sitting interval need tuning.
2. **Load-1 summarisability.** A compact testimony-plus-pinned-pages table may close much of the memory gap at load 1. The decisive separation may only appear at loads 2–3.
3. **Sampler dead-ends and search strength.** Disjunctive hand facts plus recycling could cause dead-ends in the sampler. Separately, MCTS may struggle to value long-horizon lies, which would weaken the skill gradient between deep and shallow search.

## Mechanics tags
testimony, cross-examination, delayed challenge, hidden placement, custody timelines, card recycling, relational evidence, challenge budget, set timing (duty roster), deduction under joint constraints
