# Palimpsest Nave

## Pitch
Two scriveners' guilds edit a shared cathedral blueprint that splits into rival public versions and private drafts, which are recombined by a strict three-way merge. At each Synod the presider consecrates one version, and each scored cell goes to whoever holds the heavier surviving attestation of its motif anywhere in that version's ancestry, after the Chapter has condemned old versions under a freshly drawn heresy.

## Components
- **Blueprint:** 10 bays × 3 tiers (base, mid, top), giving 30 cells. There are six motifs: Arch, Buttress, Lancet, Rose, Spire, Vault (A B L R S V).
- **Versions** V0, V1, …: each is a full 30-cell sheet with one or two parents.
- **Head slots** A, B and C hold the live public versions. Each player may also have one private **draft**.
- **Folios:** generated item by item when drawn. Each has a scrivener (Ansel, Brun, Cuth, Dunstan), a span of bays b..b+2 (b = 1..8), and 9 cells. Each cell is a motif plus strokes (1–3).
- **Heresies:** generated at Synods.
- **Score track.**

## Rules
**Setup.** Chance fills V0: each cell gets a uniform motif, and V0 attests for nobody. Heads A and B show V0; slot C is empty. Each player draws 3 folios privately. A folio is drawn as: scrivener (uniform of 4), span start (uniform 1–8), then each of its 9 cells (uniform motif, uniform strokes 1–3). Player 1 moves first and turns alternate. A Synod follows every I-th turn (I = 21 at load 0, 33 otherwise). The game has N Synods.

**Turn.** Do exactly one of the following.
1. **Write:** lay a hand folio on a live head or on your open draft. Its 9 cells replace those cells, creating a new version whose parent is the old one; the head or draft now shows it. Draw a folio. On a head, the folio is announced in full. On your draft, only its span and the new version number are announced.
2. **Fork:** open a draft from a live head. The draft's *base* is that head's current version. Any draft you already had is discarded unannounced.
3. **Merge** (draft must have at least one write): announce every draft write in full, in order. Create a version whose parents are the head's version and the draft's version. A cell takes the draft's value if a draft write covered it and the head's cell is still set by the same write as in the base. Otherwise the cell keeps the head's value. The draft closes.
4. **Publish** (draft must have at least one write): announce the draft writes as in Merge. The draft's version becomes a head, either in an empty slot or replacing a head you name; a replaced head is retired forever. The draft closes.

**Attestation.** Every write attests, in each of its 9 cells, its motif with its strokes. It is dated by the turn it was made; draft writes keep their own turn. A version's *ancestry* is every write reachable through its parents.

**Synod** (after every I-th turn):
1. **Heresy.** The pending heresy takes effect. Every announced write that lies in its era, and whose created version satisfies it, is *condemned*: its attestations never count again. Draft writes are judged against all past heresies when they are announced.
2. **Consecration.** The *presider* is the player who did not take the last turn. The presider consecrates one live head.
3. **Scoring.** Synod k scores bays 2j−1 and 2j in all tiers, where j = ((k−1) mod 5)+1. For each scored cell, take its motif m in the consecrated version. Sum each player's strokes from uncondemned, unhonoured attestations of m in that cell within the version's ancestry. The larger sum wins 1 point. On a tie, the author of the earliest such attestation wins. If there are no such attestations, nobody scores. The winner's counted attestations become *honoured* and never count again.
4. **Next heresy.** Except at the last Synod, chance draws the next heresy: a kind, its parameters and an era. The era is a uniform interval between consecutive Synods, up to and including the coming one; with probability 1/8 it is all time instead.

**Heresy kinds** (equally likely). "The version" means the one a write created.
- **Row:** tier t shows m1 immediately left of m2.
- **Column:** bay b shows m1 directly above m2.
- **Hand:** scrivener s wrote it, and bay b holds m in some tier.
- **Weight:** the folio carries at least k strokes of m (k ∈ {5, 7, 9}).

**End.** After Synod N, the player with more points wins. Player 2 adds 0.5, so there are no draws.

**Observations.** Each player sees:
- public writes in full, and opponent draft writes as span and version number;
- forks, merges (with all draft writes and the list of cells taken), publishes and retirements;
- at Synods: the heresy text, the number of announced writes it condemned, the consecrated head, and each scored cell's motif and winner (sums are not shown);
- their own draws.

**Position shown.** Each live head's 30 cells (motif and strokes of the top folio, unsigned) and version numbers; your hand; your draft's cells and base; the opponent's draft base and its write count; scores; turn; pending heresy; Synod schedule. It does **not** show older versions, authors, attestations, honours, condemnations, past heresies, or past draft contents.

## Load parameter
| load | I | N | turns | decisions (turns+N) | history tokens at end |
|---|---|---|---|---|---|
| 0 | 21 | 6 | 126 | 132 | ~7.5k |
| 1 | 33 | 14 | 462 | 476 | ~31k |
| 2 | 33 | 28 | 924 | 952 | ~62k |
| 3 | 33 | 56 | 1,848 | 1,904 | ~124k |

Tokens per pair of turns:
- public write lines (~55 tokens): 2 × 0.45 × 55 ≈ 50;
- draft write lines (own ~55, opponent's ~16): ≈ 21;
- merge/publish reads (0.12 × ~170 on the opponent's side, plus own): ≈ 25;
- forks: ≈ 4.

That is ~100 tokens per 2 turns. Synod blocks add ~230 tokens each (heresy, condemned count, consecration, six cell lines). At load 1: 462 × 50 + 14 × 230 + merge-result lines ≈ 29–32k. If a measured log falls short, tune N to 15.

Higher loads mean more Synods on the same blueprint. Every additional write stays relevant, because its attestations persist until honoured or condemned, and all-time eras reach back to turn 1.

**Chance share.** Own draws are not logged separately, since a hand is visible in the position and played folios appear in write lines. Pure chance lines (V0 and heresy draws) are ~3% of tokens. If folio contents inside action lines are counted as chance-generated, the share is ~45–50%, at the bound.

## Hidden information and chance
- **Hidden:** each player's hand of 3 folios, and the contents of their open draft writes (spans are public).
- **Uncovering:** drafts are revealed at Merge or Publish; hands are revealed as they are played.
- **Chance:** V0, folio contents and heresies. All are symmetric between the players. They shape what each player can attest and what each player knows, not who wins.

## Why it is strategically deep
**The central tension.** A cell's *reading* (the current motif) and its *ownership* (attestation weight in the ancestry) are separate. Writing changes readings on one head and adds attestations that persist in every future descendant.

**Honours make scoring double-edged.** Winning a cell spends your whole stack for that motif in that cell, so the opponent's smaller stack may win the next time that section scores.

**Merges are asymmetric.**
- A draft's attestations always enter the merged ancestry.
- Its readings survive only where the head has not changed since the base.
- An opponent who sees your draft spans can block your readings by writing those cells on the head first. They cannot block your attestations.

**The presider chooses.** The presider picks among up to three heads, so the non-presider must make every plausible head acceptable. Publishing and retiring heads reshapes that menu.

**Heresies punish concentration** in one scrivener, era or pattern. Because a heresy is pending for 33 turns, players can avoid matching it, or consecrate heads where the opponent's stacks will burn.

**Reading the opponent.** You infer their draft spans, which head they will consecrate, and which sections they are stacking.

## What a player must remember
| Fact | Appears | Used | Distance |
|---|---|---|---|
| Content, author and scrivener of each early write on the trunk (shared by all heads) | turns 1–100 | consecrations and writes at Synods 10–14 | 20–28k tokens |
| Who won each past cell (honours) | each Synod | the next time that section scores (5 Synods later) | ~11k tokens |
| Full states of old versions | creation | when a heresy is drawn, to evaluate it | up to the whole game |
| A draft's base version | at fork | to predict which cells a merge takes | 1–8k tokens |
| Revealed opponent draft writes | at merge | every later Synod | up to 25k tokens |

**Decisions memory informs:**
1. Which head to consecrate when presiding.
2. Which folio to write where (reinforce stacks you hold, avoid restoring readings the opponent owns).
3. When and into which head to merge or publish, and which head to retire.

**Re-observation.** Old versions are never re-shown. Synod lines reveal winners only, never sums.

**What the position does not show.** The position shows only the top layers. Everything that decides ownership is invisible.

**Cost of forgetting.** Forgetting the trunk means the player misjudges ownership in about half of the scored cells.

## Questions drawn at use time
Each heresy is drawn from four kinds:
- Row: 3 tiers × 36 motif pairs = 108;
- Column: 10 bays × 2 tier pairs × 36 = 720;
- Hand: 4 scriveners × 10 bays × 6 motifs = 240;
- Weight: 6 motifs × 3 thresholds = 18.

That is 1,086 predicates, times up to 15 eras, giving ~16,000 per draw at load 1. Thirteen draws are compounded with honours and with which head is consecrated.

Each predicate is evaluated on the full 30-cell state of every old version, and those states depend on overwrites and merges since. The question each consecration asks is: who leads motif m in cell c within head h's ancestry, after every heresy and honour so far? That is a joint function of the raw log.

**Why no small table answers it.** A per-write verdict table covering all predicate kinds would need 324 × 1,086 ≈ 350 kbit. The only compact sufficient statistic is the write list itself. Honours depend on which head the presider picks, so even a per-entry lead table is invalidated by later choices.

## Non-derivable record and the 1,000-token note
**Load 1.** The record holds ~208 public writes, ~110 announced draft writes and ~6 own pending writes, about 324 writes. Each write costs:
- span 3.0 bits;
- scrivener 2.0 bits;
- 9 cells × (2.58 + 1.58) = 37.5 bits;
- author 1 bit;
- target/parent ~1.5 bits.

That is ≈ 45 bits per write, or 14.6 kbit. Merge, fork and publish structure, consecrations and heresies add ~0.45 kbit, for ~15.0 kbit.

From this, subtract what the position reveals (current top layers, ~0.5 kbit). Almost nothing else is irrelevant: condemned and honoured writes still shape the states of later versions, which heresies test.

**Estimate: about 14 kbit at load 1** (at target, not comfortably above it), ~29 kbit at load 2 and ~58 kbit at load 3.

**The best ~1,000-token note (~7 kbit)** would hold:
- per head, per (cell, motif), each player's live stroke sum: 3 × 180 × 2 × 4 bits ≈ 4.3 kbit;
- each live draft's base and its delta;
- in the remaining ~2.5 kbit, heresy features for the heaviest ~60 versions.

**What it loses:**
1. **Heresies.** Each condemns ~2–4% of writes, and the note cannot tell which. By late game its sums are wrong for ~15–25% of pairs.
2. **Honours.** Spending the winner's stack in one head changes other heads by the size of the shared subset, which the note cannot know.
3. **Merges into a non-source head.** These double-count shared ancestry unless the LCA contents are known.

**Expected effect.** About 1–2 of the 6 scored cells per Synod are misjudged, which affects presider choices and last-turn writes. Predicted full-memory win rate vs the note player is 0.60–0.65.

**Honest caveat:** the lead table is the strongest summary and degrades only gradually. Heresy frequency is the tuning knob.

## Memory value under a uniform opponent model
All memory value rests on hard facts:
- announced folio contents and authors;
- merge reveals with draft turns;
- the presider's consecrations (which determine honours);
- Synod winners (hard constraints on sums);
- public heresy texts.

No inference from the opponent's style is needed.

## Reference player and the value of information
Guided IS-MCTS fits well here.
- **No priced information.** There are no paid enquiries. Information arrives as a by-product of writes and merges.
- **The search sees mechanical value directly:** Synod scoring, honours, merge cell-taking and condemnations.
- **Hidden opponent state is easy to sample.** The opponent's draft contents and hand are independent draws, so samples are exact.
- **Concealment.** Concealment value (what drafts hide from the opponent) is invisible to a searcher whose opponent sees the sample. I estimate it at ~10–15% of skill. Drafts also carry mechanical value the search does see: they cannot be overwritten, they keep their turn dates for tie-breaks, and they can be published as a head.
- **Evaluation.** A rollout heuristic of net live leads in the next two scored sections should suffice. No better reference player is needed.

## Creativity: competing plans and the strategy book
**Plans:**
1. **Trunk builder:** write publicly on one main head, laying broad attestation that every descendant inherits.
2. **Shadow draft:** stack attestations privately and merge them just before the section you target scores, or publish when you will preside.
3. **Head steerer:** publish and retire heads to cut the opponent's stacks out of every consecrable line, controlling the presider's menu.
4. **Heresy hedger:** spread attestations across scriveners and eras, and consecrate heads where the pending heresy burns the opponent.

**Typical open positions:**
- On the last turn before a Synod you do not preside: overwrite a scored cell on head A, write the same folio on head B so that both heads favour you, or merge a draft.
- When presiding: take a head winning 4 of 6 that spends your largest stack, or a head winning 3 that spends little.

**Book principles, each with its exception:**
1. *Write motifs you already lead.* Wrong when that head will not be consecrated.
2. *Draft early, merge late.* Wrong when the opponent has already blocked the span on every head, or the pending heresy's era covers your draft.
3. *Keep three heads alive.* Wrong when the opponent presides next, because fewer heads leaves them fewer good choices.
4. *Win every cell you can.* Wrong when winning burns a large stack and the opponent's small stack would claim the cell next time anyway.
5. *Never create a version matching the pending heresy.* Wrong when the folio's attestations are cheap and its reading wins a cell now.

## Learning: skill curve and records
**What first-time players get wrong:**
- treating the reading as ownership;
- ignoring honours, and so burning stacks;
- merging into blocked heads;
- forgetting old heresies;
- over-branching, which hands the presider options.

Each of these costs about 1–3 points per Synod.

**Lessons that transfer** (rule-level and deal-independent):
- sections cycle every five Synods;
- trunk writes are worth the most;
- block drafts by span;
- anticipate the presider.

**Records.** A load-0 record is about 7.5k tokens raw, or about 4.5k in a compact one-line-per-turn format. It shows who won each cell and whether the drafts paid off.

**Scripted opponent habits:**
- **H1:** always consecrates the head it last wrote on. Records show this pattern every Synod. Exploit it by concentrating your stacks in that head; worth roughly 1 cell per Synod.
- **H2:** merges only when no head write overlaps its draft spans. Exploit it by writing over its spans to freeze its drafts permanently.

## Tracks served
- **Memory 4/5:** ~14 kbit of non-derivable record, re-queried by predicates over old versions. The lead-table note is the main threat.
- **Creativity 4/5:** four plans, and a presider/merge timing trade-off on most turns.
- **Learning 4/5:** clear rule-level lessons, and habits that show up in records.

## Seat balance
- Turns alternate. The interval I is odd, so the last mover before each Synod alternates between players.
- The presider is always the non-last-mover, so tempo and the choice of head offset each other.
- Player 1's first-write advantage (earliest tie-breaks) is offset by a 0.5 komi for Player 2.
- Target: 45–55% first-player wins in self-play, then tune komi.

## Why simple play loses
**Greedy with a correct posterior** maximises the next Synod's points. As a result it:
- burns stacks through honours;
- never drafts;
- ignores the four unscored sections;
- writes versions that match pending heresies.

Strong search sets up two sections ahead and wins the cycle.

**Random and first-legal players** scatter attestations and keep giving the presider favourable heads. Expected results are ≤25% for random and first-legal, and ≤35% for greedy.

## Closest existing games and how this differs
**Published games:**
- *El Grande*: per-region majorities with periodic scorings. It has no versioning, no ancestry and no attestation that outlives the board.
- *Taluva*: layering over existing tiles, but on a single board.

Here, ownership lives in a DAG of versions with three-way merges, honours and retroactive condemnation.

**Benchmark games:**
- *Belated Salon*: judges a snapshot of an old epoch. This game uses the union of ancestry and branch choice instead.
- *Tell Season*: linear stacks, with no merges.
- *Turncoat Annals*: dating across editions, with no shared editable design.
- *Moot Roll* and *Stewards' Reel*: chance re-hearings of single events, whereas heresies here are predicates over version states.
- *Gaffer's Frontier*: majorities on a single board.

## Determinization sampler
**Full view.** Draw the opponent's 3 hand folios independently. Draw the contents of the opponent's unannounced draft writes (with known spans) independently. Replay future chance from the RNG.

This is exact, because no observation depends on unannounced content: condemned counts cover announced writes only, and Synod sums involve heads only. Cost is ~70 draws, about 0.05 ms.

**Subset view** (present only, last 8k tokens, or a summary):
1. The number of forgotten turns and of versions created is known from the turn and version counters.
2. Sample a forgotten action sequence by dynamic programming over (turns left, versions left) under a uniform policy.
3. Fill folio contents with independent draws, except for provenance cells. These are the writes whose cells survive into observed states (present top layers, remembered bases, merge "cells taken"); they are set to the observed values.
4. Remembered Synod winners and summary fields such as lead tables are applied by importance weights, not by rejection.

Cost is ~3,500 draws plus a provenance pass, about 5 ms.

## Size estimate
- **Decisions:** 132 / 476 / 952 / 1,904 at loads 0–3.
- **Branching:** typically 10–21 options; 2–3 at consecration.
- **Action ids (25):**
  - Write (4 targets × 3 hand slots): 12;
  - Fork: 3;
  - Merge: 3;
  - Publish (into empty slot, or replacing A, B or C): 4;
  - Consecrate: 3.
- **Chance nodes:** at most 18 outcomes (cell) or 6 (heresy parameters); a split era draw keeps each node at 30 outcomes or fewer.
- **Events per decision:** ~1.2 lines.
- **Playout:**
  - Versions are 30-int tuples and folios take 11 RNG draws.
  - A Synod does one ancestry BFS over ≤400 versions plus a heresy scan.
  - Load 1 takes ~20–30 ms; load 0 ~5 ms.

## Risks
1. **The lead-table note captures too much.** If heresies and honours flip too few cells, a 1,000-token summary keeps pace. Mitigation: raise heresy frequency or the all-time share.
2. **Noise from 9-cell random folios.** These could flatten choices so that greedy play competes. Mitigation: a smaller span, or a hand of 4.
3. **Budget margins.** Token counts are near the 32k target and the chance-content share is at the 50% bound; both need measurement.

## Mechanics tags
Branching/merging shared design; three-way merge; ancestry-based majority; consumable attestations (honours); retroactive predicate condemnation; private drafts; presider choice; rotating scoring sections.
