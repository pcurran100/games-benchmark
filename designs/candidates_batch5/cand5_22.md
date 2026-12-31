# Grudgesong

## Pitch (2 sentences)
Two chieftains court six highland clans with gifts, feasts, raids and slurs, often done cloaked, while a Bard records every deed and every inter-clan quarrel as a numbered verse. Twice a round the Bard sings one random verse from the whole Book, and the clan reacts by public rules to what happened, in what order, and under what circumstances. Only a player who remembers that verse and the verses around it knows whether to hush the song or make it roar.

## Components
- 6 clans in fixed order (Barr, Dun, Fenn, Lenn, Morr, Ruan). Each clan has a renown value and a public Standing marker for each player.
- An infinite deed supply. Each draw is uniform over 12 identities: Gift, Feast, Raid or Slur, each with value 1–3.
- Per player: a hand of 2 deed cards, a Silver counter (0–4), and a secret byre of Cattle.
- The Book. Each deed or quarrel becomes Verse n (n = 1, 2, …). The Book is not on the table; it exists only in the log.
- A public score track for Gathering points.

## Rules
**Setup.** Chance assigns renown 1,1,2,2,3,3 to the clans, one clan at a time. All Standings start at 0. Each player gets 2 Silver and 0 Cattle, and is dealt 2 cards one at a time. The game lasts R rounds (see Load).

**Round r.** The start player S is Player 1 in odd rounds and Player 2 in even rounds.
1. **Omens.** Chance names a Funeral clan, then a different Wedding clan.
2. **Deeds.** Players act in the order S, other, S, other. Each deed plays one hand card to a clan, either **Open** or **Cloaked**. Chance then draws a witness from the other five clans and a replacement card.
   - Open: the log shows actor, card, clan and witness, and the deed resolves immediately with multiplier 1.
   - Cloaked: the log shows only actor, clan and witness. It has no effect until sung.
   - A Raid of value v adds v Cattle to the actor's byre at once, whether Open or Cloaked.
3. **Quarrels.** This happens twice. Chance draws an offender clan O, a different victim clan V, and a value 1–3. Verse: "Clan O wrongs Clan V (v)."
4. **Reckoning.** This happens twice.
   - Chance draws a verse number uniformly from the whole Book. Verses that were sung before can be drawn again. Only the number is announced.
   - The answerer (S for the first reckoning, the other player for the second) chooses one answer, which sets multiplier m:
     - Pass: m = 1, free.
     - Hush: m = 0, costs 1 Silver.
     - Echo: m = 2, costs 1 Silver.
     - Roar: m = 3, costs 2 Silver.
   - The verse is then sung. Its full record and resolution are logged, and every effect is multiplied by m.
5. **Rumour.** Chance picks a uniformly random Cloaked verse that has never been sung. It reveals either the verse's class (kind = Gift/Feast, harsh = Raid/Slur) or its value, each with probability 50%.
6. **Silver.** Each player gains +1 Silver, up to a maximum of 4.
7. **Gathering.** If r is a multiple of R/8, each clan awards its renown to the player with strictly higher Standing there.

**Resolving a deed verse.** Actor A, rival B, clan T, value v. "Earlier" and "later" refer to Book order. Standing changes are as follows:
- **Gift:** A gets +v at T.
- **Feast:** A gets +1 at T.
- **Raid:** A gets −v at T.
  - Forgiven: if the Book contains a later Gift by A at T with value ≥ v, the whole effect is 0.
- **Slur:** B gets −v at T.
  - Rebound: if B has an earlier Gift at T with value ≥ v, A gets −v instead.
- **Betrayal:** applies to a Raid that is not forgiven, or to any Slur, when A has an earlier Feast at T. A takes an extra −w, where w is the value of A's most recent such Feast.
- **Omens:** a Funeral at T in the deed's round doubles the base part of a harsh deed. A Wedding doubles the base part of a kind deed.
- **Witness:** the player whose Standing changed at T also gets ±1, with the same sign, at the witness clan.

**Resolving a quarrel verse.** The blamed player is whoever made the most recent Feast at O before this verse. That player gets −v at V, doubled if V held the round's Funeral. If nobody has feasted at O, nothing happens.

**Sung lines name the triggering verse:**
- the earliest qualifying verse for Forgiven and Rebound;
- the most recent qualifying verse for Betrayal and blame.

**End.** After round R's Gathering, both byres are revealed and Cattle are added to Gathering points. Player 2 adds 0.5. The higher total wins; ties are impossible. The game always ends after R rounds.

## Load parameter
Load changes only R. Gatherings stay at 8 per game, every R/8 rounds. There are always 6 decisions per round (4 deeds, 2 answers) and 6 new verses per round.

| load | R | decisions | verses in Book at end |
|---|---|---|---|
| 0 | 20 | 120 | 120 |
| 1 | 80 | 480 | 480 |
| 2 | 160 | 960 | 960 |
| 3 | 320 | 1,920 | 1,920 |

**Tokens per round** (lines are word-heavy, with clan and deed names):

| line | tokens |
|---|---|
| Omen line | 22 |
| Open deed line (record + effects) | ~42 |
| Cloaked deed line | ~24 |
| 4 deeds (average ~33 each) | 132 |
| Quarrel lines | 2 × 18 = 36 |
| Each reckoning (call 10 + answer 8 + sung line with record, triggers and effects ~70) | 88 |
| 2 reckonings | 176 |
| Rumour | 16 |
| **Total per round** | **≈382 (64 per decision)** |

Gatherings add 8 × 50 = 400 tokens per game.

**History tokens at the last decision:**

| load | arithmetic | tokens |
|---|---|---|
| 0 | 20 × 382 + 400 | ≈ 8k |
| 1 | 80 × 382 + 400 | ≈ 31k (≈32k with real tokenization) |
| 2 | 160 × 382 + 400 | ≈ 62k |
| 3 | 320 × 382 + 400 | ≈ 123k (≈128k with 4-digit verse numbers) |

**Information grows with load.** The Book that can be sung grows linearly. Uniform recall keeps the oldest verses live, and Forgiveness can reach back across the whole Book.

## Hidden information and chance
**Private items.**
- Each player's hand (2 cards).
- Each player's byre.
- The identities of each player's Cloaked verses, until sung or rumoured.

**Chance decides what is known.**
- Card draws, omens, witnesses and quarrels.
- Which verse is sung. This reveals a cloaked identity, or re-shows a forgotten one.
- Rumours.

**Who wins** is driven by what players do: deed choices, open/cloak choices, answers and Silver.

**Re-observation is rare.**
- A verse added in round t is sung about (1/3)·ln(R/t) times in expectation. At load 1 that is 1.5 for round-1 verses, 0.7 for round-10 verses and 0.2 for round-40 verses. Repeat singings are typically 20+ rounds (8k+ tokens) apart.
- Each Cloaked verse receives at most ~1 rumour on average.

## Why it is strategically deep
**Several viable plans.**
- **Courtier:** open Gifts and Feasts build Standing now and again whenever sung.
  - Feasts make you complicit in that clan's later quarrels.
  - Feasts turn any later Raid or Slur there into Betrayal.
- **Reaver:** cloaked Raids bank secret Cattle.
  - This needs later Gifts of sufficient value at the same clans, which forgive every future singing of those Raids.
- **Slanderer:** cloaked Slurs at clans the rival leads.
  - They are only safe where the rival has no earlier large Gift, and nowhere the slanderer has feasted.
- **Bard-master:** hoard Silver and spend it on old high-impact verses.
  - Example: a Funeral Betrayal Raid at a 3-renown clan, roared against the rival, can swing 20+ Standing.

**Concrete tensions.**
- Early deeds are sung more often (the Book is small), so early reputation compounds.
- Open play earns immediate effect but reveals; cloaking defers and gambles.
- A Gift placed now protects against future slurs and forgives past raids, but only at that clan.
- Silver arrives at one per round, so you must choose which reckonings deserve it.
- Gatherings come at known times, so the timing of Standing matters.

**Reading the opponent** relies on hard evidence. A rumour that verse 57 was harsh, plus "no Betrayal" on a sung opponent Raid at Morr, together bound what the opponent's cloaked Morr verses can be. That decides whether to hush them, and whether a quarrel will blame you or them.

## What a player must remember
1. **The record of every verse:** clan, actor, card or "cloaked", witness and round omens.
   - Appears once, when played.
   - Used whenever it is called: anywhere from 1 to 480 verses later, often 20k+ tokens later.
   - Forgetting it means answering blind. You waste Silver, or fail to hush a 6–24 point swing.
2. **Feast positions and values per player per clan.**
   - Decide Betrayal penalties (w) and blame for every later quarrel at that clan.
   - Used for the rest of the game.
   - Forgetting leads to a betraying Raid, or to feasting into a crime-prone clan.
3. **Gift positions and values.**
   - Decide Rebound for later Slurs and Forgiveness for earlier Raids.
   - A Gift played in round 70 rewrites the meaning of a Raid from round 3.
4. **Your own unforgiven Raids per clan,** including your own cloaked ones, which the position does not show.
   - You need the values to pick the right amends Gift.
5. **Quarrel verses.** Blame is fixed by the feast history before the quarrel, not by today's state.
6. **Revealed facts about cloaked verses:** rumours, named triggers, and exclusions implied by "no Betrayal" or "not Forgiven".
   - Each constrains specific old verses. They are used when those verses or their dependents are called.

**The position does NOT show:**
- any verse content;
- which verses are cloaked, sung or rumoured;
- feasts, gifts or raids by clan;
- the opponent's byre;
- the history of answers.

It shows only Standings, Silver, renown, score track, round, omens, verse count, own hand and own byre.

## Late-reference mechanism
Each reckoning names a uniformly random verse number from the entire Book. Its resolution depends on that verse's raw details and on other arbitrary old verses: the most recent earlier Feast, the earliest earlier or later Gift, and the feast history at the offender before a quarrel. When a line is logged, nobody can know whether it will ever be called, or whether it will become the trigger for another verse.

Rumours also target random old cloaked verses. They re-interpret those verses, and every verse whose context depends on them.

## Sufficient statistic and the 1,000-token note
**Minimal decision-sufficient summary.** Essentially the whole Book, as records of the form:
- n, clan, actor, identity (or allowed set), witness and omen;
- quarrels as O, V, v.

All of it is needed, for three reasons:
- any verse can be called next;
- forgiveness depends on future Gifts;
- blame and betrayal depend on still-uncertain cloaked feasts.

**Size.** In compact legible notation a record is about 7 tokens.

| load | verses | summary size |
|---|---|---|
| 1 | 480 | ≈3,400 tokens |
| 2 | 960 | ≈6,700 tokens |
| 3 | 1,920 | ≈13,400 tokens |

Even aggressive bit-packing (about 3 tokens per record) gives ≈1,500 tokens at load 1.

**Not an incrementally maintained current-state table.**
- A new Gift retroactively forgives specific old Raids.
- A rumour or a sung trigger line re-identifies specific old cloaked verses, and through them the blame for specific quarrels.
- The state needed is an event list, not running sums.

**Best 1,000-token note at load 1** (about 140 records):
- Small planning tables (~150 tokens):
  - most recent Feast value per player per clan;
  - maximum Gift per player per clan;
  - unforgiven Raid values per player per clan;
  - blame candidates per clan.
- The ~120 highest-stakes verses: harsh verses under a Funeral, Betrayals, verses at contested high-renown clans.

**What it drops.**
- About 70% of verse records: low-value kind deeds, most quarrels, and constraint details on opponent cloaks.
- So about 65% of called verses are answered from priors.
- Each of the ~80 answers per player is worth roughly 1–3 Standing in expectation with knowledge and about 0 without.
- That is ~100+ Standing per game, concentrated in Gathering swings.

**Honesty.**
- A printed "memory aids" table equals the planning tables above. It captures deed planning (betrayal, amends, rebound, complicity) almost fully.
- It captures nothing about reckoning answers, which need the specific called record.
- Memory value therefore rests mainly on reckonings.

## Memory value under a uniform opponent model
All memory-carrying facts are hard:
- open deeds;
- sung verses (fully revealed);
- triggers named in sung lines, and the exclusions they imply;
- rumours;
- quarrels and omens.

Even if both players played everything Open, each reckoning would still demand recall of a random old public record and its context. The opponent's choices never need to be read as evidence.

## Seat balance
- The start player alternates every round, which balances deed order and the first answer.
- Answerers alternate within each round.
- R is even, so each seat starts R/2 rounds and holds the final deed equally often across rounds.
- Gatherings follow the reckonings, so there is no last-deed sniping before scoring.
- A komi of 0.5 to Player 2 offsets Player 1 acting first in round 1, where verses are sung most often, and removes ties.
- Tune the komi on load-0 self-play toward a 50% win rate.

## Why simple play loses
- **Greedy one-move lookahead** raids for immediate Cattle and plays open harsh deeds. Those deeds are re-sung later as Betrayals or at Funerals, and the greedy player loses banners worth far more. It also never banks Silver for the reckonings that matter.
- **Random play** feasts and then raids the same clan, slurs into Rebounds, and wastes Silver on Roars against itself.
- **First-legal-move play** always plays slot 1 Open at Barr. That creates predictable single-clan play, and every other clan is ceded.
- **Deep search wins** because it values deeds by their discounted future singings, Forgiveness cover and Gathering timing.

## Closest existing games and how this differs
**Published games.**
- *El Grande* (periodic area-majority scoring, a hidden castillo) and *Inis* (Celtic clans, influence).
  - Grudgesong has no pieces or territory. Standing changes only through deeds, and through the replay of recorded deeds drawn at random from a growing Book.
  - Clan reactions are order-dependent rules over that Book (Betrayal, Forgiveness, Rebound, complicity).
- *Twilight Struggle* events: here no event cards are drawn. The "events" are the players' own past acts.
- It is not Concentration: there is no matching, and recall serves Silver allocation.
- It is not Love Letter, Coup or poker: there is no bluff-calling and no betting.

**Benchmark games.**
- **Hearsay Hustings.** Tales relay across a network; here there is no relay. A single random verse is re-judged by fixed precedence rules.
- **Spurious Hands.** Registry verdicts on old lots judge provenance chains; here verdicts are re-singable, multipliable by an answer, and depend on later events (Forgiveness).
- **Belated Salon.** Critics judge a chosen epoch; here a single uniformly random record is judged.
- **Lamproom Inquest.** Uses challengeable testimony; there is no testimony here.
- **Leat Assize.** Uses noise slips; there are none here.
- **Monsoon Forwards.** Uses public contracts; there are none here.
- **Homing Season.** Recycles cards; here nothing returns to play.
- **Wreck Almanac.** Deduces a permutation; nothing here is a permutation.
- **Forced reveals.** None exist; cloaking is an optional per-deed choice.

## Determinization sampler
**Schedule.** Verse n's kind and actor are fixed by the round schedule: four deeds by known seats, then two quarrels.

**Full-history view.**
- Each opponent cloaked verse that has never been sung has an allowed identity set D_n ⊆ 12. Intersect into it every unary constraint:
  - rumour class or value;
  - named triggers, which fix type and value;
  - exclusions: a sung non-Betrayal Raid at T excludes Feast for all earlier A-verses at T; "earliest/most recent" naming excludes the intervening verses; not-Forgiven excludes later Gift ≥ v.
- All observable effects of a cloaked verse occur only when it is sung, which reveals it. So constraints are exactly unary.
- Sample each D_n uniformly and independently. Then sample the opponent's hand as two independent uniform cards.
- Derive the opponent's byre from open Raids plus sampled cloaked Raids.
- Future chance is drawn fresh.
- Cost: ~160 categorical draws, about 0.2 ms in Python.

**Subset view** (present only, last 8k tokens, or a 1,000-token note).
- Records outside the remembered part are sampled from priors:
  - omens: uniform;
  - deeds: clan uniform, mode 50/50, identity uniform, witness uniform;
  - quarrels: uniform pair and value;
  - the player's own forgotten cloaked deeds: the same priors.
- Remembered or noted facts become the same unary constraints.
- Visible Standings and own byre are taken as given state, not used as aggregate constraints. This is exact for future dynamics and avoids global constraints.
- Cost: ≤480 records × ~4 draws, about 1–2 ms.

## Size estimate
- **Decisions:** 120 / 480 / 960 / 1,920 at loads 0 / 1 / 2 / 3.
- **Branching:**
  - Deeds: 2 slots × 2 modes × 6 clans = 24.
  - Answers: up to 4, fewer when Silver is low.
- **Action ids:** 24 + 4 = 28.
- **Chance nodes per round:** about 25, each with ≤30 outcomes.
  - Omens: 2 nodes.
  - Witness and draw: 8 nodes.
  - Quarrels: an ordered pair (30 outcomes) and a value, for each of 2 quarrels.
  - Reckoning draw: a 3-stage chunked draw for each of 2 reckonings.
  - Rumour: a 2–3 stage draw.
- **Events:** about 1.2 log lines per decision.
- **Playout:** about 2,500 nodes at load 1. Per-(player, clan) verse indices make resolution O(verses at the clan), giving about 20–30 ms in Python.

## Risks
1. **Note compressibility is near the threshold.** A bit-packed note (~3 tokens per record, ~1,500 tokens) plus the planning tables could close much of the gap.
   - Mitigation: raise the number of quarrels per round. This adds verses without adding decisions.
2. **Answers may be too weak or too strong.**
   - If Pass is near-optimal, memory stops paying.
   - If Roar swings dominate, reckoning-draw luck decides games.
   - Calibrate the Silver cap/income and the Roar cost on load 0.
3. **Cloaking balance.** If cloaked harsh deeds plus rumours make deed choice trivial, skill gaps shrink. Tune Cattle per Raid value and the rumour rate.

## Mechanics tags
Neutral actors with event memory; random recitation of old events; order-dependent reputation (betrayal, forgiveness, rebound, complicity); hidden deferred actions; area majority with periodic scoring; resource-limited response multipliers; unary-constraint deduction.
