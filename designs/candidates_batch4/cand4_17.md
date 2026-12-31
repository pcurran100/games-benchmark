# Hearsay Hustings

## Pitch (2 sentences)
Two candidates for mayor plant secret tales and slurs in a village. The tales spread neighbour to neighbour, and each villager's vote depends on who told them what, in what order, and whom they have since learned to distrust. Village matters come back into the air season after season, so a whisper passed along the mill lane in season 1 can swing the season 12 election, but only for a player who remembers who heard it from whom.

## Components
- **Public map**: V numbered, named villagers. Each has a household size of 1–3 and fixed neighbours (degree 2–5; hubs are the Inn, Church, Market and Well). There is one published map per load.
- **Matter pool**: M village matters (Well, Mill tax, Bridge, School, Fair, Toll, Ferry, Bell, Orchard, Graveyard).
- **Per player per season**: a 9-card Tale deck (the 3 in-air matters × weights 1, 2, 3) and 2 Slur cards.
- Two agent pawns (Red, Blue) and a score track.

## Rules
**Setup.** Household sizes are drawn by chance and are public. Red's agent stands on villager 1 and Blue's on villager V. Scores start at 0.

**Cards.** A rumour card is either a *Tale* (one matter, weight 1–3, always favouring its owner) or a *Slur* (names one villager). When planted, a card gets a public id made of owner, season and plant order (R3b = Red's 2nd plant in season 3). Its content stays hidden from the opponent until the season's reveal.

**Season** (S seasons; Red moves first in odd seasons, Blue in even seasons).
1. Chance draws 3 matters "in the air". These are public.
2. Each player is privately dealt 6 Tales from their own 9-card season deck and 2 Slurs naming distinct random villagers.
3. The season lasts 120 turns, alternating. On each turn the mover takes exactly one action:
   - **Walk**: move own agent to a neighbouring villager.
   - **Plant**: place a hand card at the agent's villager, who hears it from the candidate. A Slur may not name that villager.
   - **Gather**: the agent's villager meets each of its neighbours, one at a time, in ascending number order.
   - **Listen**: the agent's villager privately reports two things. For each in-air matter, it names its earliest trusted Tale on that matter (id and content) or says "none". It also names its current grudge.

   After every turn comes **Fate**: chance picks a villager, then one of its neighbours, and the two meet.
4. Election, then reveal.

**Hearing.** Every villager keeps, forever, an ordered list of (rumour, teller) pairs. When u and w meet:
- u tells w the rumour u heard most recently among those w has neither heard from u nor told to u.
- At the same time, w tells u a rumour by the same rule.
- Either side may have nothing to tell.

Candidates count as tellers. Slurs travel exactly like Tales.

**Grudges.** A villager holds at most one grudge. When v hears a Slur naming X ≠ v from a teller who is not v's current grudge, v's grudge becomes X, replacing any earlier grudge. A telling is *trusted* while its teller is not v's current grudge. Candidates are always trusted. Changing a grudge can therefore restore old tellings.

**Stance.** v's stance on matter m is the sum, over all Tales on m from all seasons, of:
- weight × number of distinct trusted tellers (at most 3),
- counted + for Red and − for Blue.

The earliest trusted telling on m (by hearing order) counts once more.

**Election.** Each villager adds up its stances over the 3 in-air matters.
- Positive: its household votes Red.
- Negative: its household votes Blue.
- Zero: nobody gets its vote.

Each vote is announced. The player who moved second this season adds 1 (komi). Then every card planted this season is revealed. Unplanted cards are discarded unseen. Agents stay where they are.

**End.** The game always lasts exactly S × 120 turns. After season S, the higher total wins. Equal totals go to the player who moved second in season S.

**Observations.** Both players see:
- every walk;
- every plant (id only);
- every meeting (which id each side told);
- every fate draw;
- that a Listen happened (not its report);
- all votes and reveals.

Each player privately sees their own deal, the contents of their own plants, and their own Listen reports.

**Position shown.** Map, households, in-air matters, agent locations, season and turn, score totals, own hand.

**Not shown.** Any heard list, teller, hearing order, grudge or stance. Any planted content, own or opposing. Past in-air matters, votes, reveals and Listen reports.

## Load parameter
| load | seasons S | villagers V | matter pool M | decisions | ids revealed by end |
|---|---|---|---|---|---|
| 0 | 1 | 16 | 6 | 120 | 16 |
| 1 | 4 | 16 | 6 | 480 | 64 |
| 2 | 8 | 20 | 8 | 960 | 128 |
| 3 | 16 | 24 | 10 | 1,920 | 256 |

Each turn is one decision. Chance nodes are not counted as decisions.

**Tokens per decision** (characters/4, readable named lines):
- Walk line: ~10 tokens.
- Plant line: ~9 tokens (+5 for the owner's content).
- Gather: an 8-token header plus ~19 tokens per meeting ("Tanner meets Ivy: Ivy hears R4c from Tanner; Tanner hears B2e from Ivy.") × ~3.5 meetings ≈ 75.
- Listen: header plus 3 matter lines plus a grudge line ≈ 50.
- Fate line: ~19 tokens.

Assumed action mix: Walk 25%, Plant 13% (16 plants per 120 turns), Gather 45%, Listen 17%.

That gives 2.5 + 1.2 + 33.8 + 8.5 = 46 tokens, plus 19 for Fate = 65. Election and reveal add 16 vote lines and 16 reveal lines, about 260 tokens per season, or about 2 per decision. Total: **≈ 67 tokens per decision**.

| load | arithmetic | history at last decision |
|---|---|---|
| 0 | 120 × 67 | ≈ 8k |
| 1 | 480 × 67 | ≈ 32k |
| 2 | 960 × 67 | ≈ 64k |
| 3 | 1,920 × 67 | ≈ 129k |

**What grows with load, besides length:**
- More seasons on the same village means more revealed ids to remember (64, 128, 256).
- A larger village means more telling records.
- A larger matter pool means longer recurrence gaps. A matter is in the air with probability 3/M (0.5, 0.375, 0.3), so the expected gap between airings is 2, 2.7 and 3.3 seasons (≈ 16k, 21k, 27k tokens). The tail runs to 10+ seasons at load 3.

Load 0 has no recurrence. It is used only to screen balance and skill.

## Hidden information and chance
**Hidden from the opponent:**
- the matter and weight of your current-season Tales (played and in hand);
- the targets of your Slurs;
- your Listen reports.

Hidden information is uncovered gradually by Listens, which cost tempo, and fully at each season's reveal. Reveals happen at fixed times; they are not chosen. There is no forced-reveal mechanism.

**Chance nodes:**
- households (3 outcomes each);
- in-air matters (≤ 10 outcomes, drawn one at a time);
- Tale deal (≤ 9 outcomes, card by card);
- Slur targets (≤ 24);
- Fate villager (≤ 24), then neighbour slot (≤ 5).

Fate supplies about 20% of meetings. It adds noise symmetrically. Chance mostly decides what each side knows, while players decide where rumours go.

## Why it is strategically deep
**Viable plans:**
- **Anchors**: plant Tales directly on big households. These tellings are permanent and never cut by grudges, but each player has only 6 Tales per season.
- **Echo chambers**: Gather repeatedly inside triangles of villagers so a Tale reaches each villager from 3 trusted tellers. This is volume over speed.
- **Snipers**: aim a Slur so the resulting grudge cuts the hub that relayed most of the opponent's tellings. The catch: the target is dealt at random, the grudge also cuts your own tellings from that hub, and the opponent can overwrite the grudge with a counter-Slur.
- **Long game**: keep old Tales circulating in seasons when their matter is off-air, ready for its return.
- **Scouts**: Listen to learn which matters the opponent is pushing, and concede or contest them.

**Concrete tensions:**
- Gather broadcasts whatever is *freshest* at the villager, which is often the opponent's rumour.
- Planting makes your card freshest, but the opponent can plant on the same spot immediately afterwards.
- Walking spends tempo.
- First impression rewards speed, while multiplicity rewards saturation.

**Reading the opponent:** the opponent's choices carry information, but only in context.
- An opponent who gathers at the Inn right after Fate delivered their B5c there is probably pushing B5c on a contested matter.
- An opponent who walks away from a hub is probably conceding the matter it leans toward.

## What a player must remember
1. **Revealed contents of every id** (matter, weight, Slur target).
   - Appears: at season end, once.
   - Used: whenever that matter is next in the air, 1–10+ seasons later (8k–100k tokens).
   - Cost of forgetting: stances on recurring matters become unknowable, so effort is spent on lost villagers or wasted on won ones.
2. **Who told which id to whom.**
   - Appears: in every meeting line.
   - Used: whenever a grudge forms or is replaced, which cuts or restores all of one teller's tellings, possibly from many seasons ago. It also decides the ×1–3 multiplicity.
   - Cost of forgetting: Slur aiming and counter-Slurs are blind. This often swings 3–6 households.
3. **Hearing order at each villager.**
   - Used: for the first-impression bonus, which shifts to the *next* trusted telling when a grudge appears.
   - Used: for relay prediction. Each directed edge has a stack of untold rumours, and Gather plans need to know whether a meeting will carry your Tale or a stale or opposing one.
   - Cost of forgetting: Gathers become blind, and blind Gathers spread the opponent's rumours.
4. **Grudge history** (Slur tellings and their timing).
   - Used: every election. A Slur only takes effect if its teller was trusted at the moment of hearing.
5. **Your own planted contents this season.** The position shows only your hand.
6. **Current-season Listen results and the opponent's behaviour.** These are soft constraints on their unrevealed ids. They are used within the season, roughly 2–8k tokens later.
7. **Which matters were in the air when.** This explains past opponent behaviour and past votes, and calibrates how they play.

A player who keeps only the last 8k tokens sees about one season at load 1. They lose items 1–4 for every older season, which is exactly the state that decides recurring matters.

## Why it is hard to summarise
**The best 1,500-token note:**
- an id → content table (≈ 450 tokens at load 1; ≈ 1,800 at load 3, which already overflows);
- the current signed stance per (villager, matter) (96–240 cells);
- current grudges;
- id-level tellings of the opponent's still-unrevealed ids.

**What the note loses:**
- **Per-teller decomposition** (source 3). A grudge change adds or removes one teller's whole contribution. The note knows the total, not the parts, and can only hold the parts for a guessed few hubs. Which hub matters depends on Slur targets dealt later (source 1).
- **First-impression fallback** (source 4). This needs the ordered list per (villager, matter), not a sum.
- **Relay stacks.** These are about V × degree × (ordered untold ids): thousands of entries at load 2–3, growing with load. Without them, Gather outcomes can't be predicted.
- **Unrevealed opponent ids.** Their matters are unknown when the tellings happen, so the tellings cannot be folded into stances. The note must keep raw tellings or guess. The season-end reveal re-interprets the whole season (source 1).
- **Soft reads** (source 2). The reason "Blue gathered at Inn at turn 41" is informative is that B5c was freshest there. That depends on context the note has dropped.

**A memory-aid table printed in the position:** if it listed every remembered fact (contents, per-teller trusted counts, earliest tellings, grudges, relay stacks), it would essentially *be* the full public state. Honestly, it would capture almost everything except the soft behavioural evidence. But it runs to roughly 5k (load 1) to 20k+ (load 3) tokens, which is well beyond any note. A table restricted to contents plus stances, under 1,500 tokens, loses items 2–4. We expect that to cost a clear share of recurring-matter votes and all reliable Slur play.

## Seat balance
**First-mover edge:**
- the first plant gets the first-impression bonus;
- the first choice of hub.

**Second-mover edge:**
- the last action before the election (a final Gather);
- the chance to see the opponent's plants first.

**How they are neutralised:**
- The start player alternates each season, so over an even number of seasons each side moves first equally often.
- The second mover of each season receives +1 komi, roughly one small household, which is about what the first anchor is worth. This is tuned in {0, 1, 2} by load-0 self-play to reach 40–60%.
- Ties go to the final season's second mover. Totals run to 40–60 votes per season, so ties should be rare.

## Why simple play loses
- **Greedy (maximise the current election tally):**
  - plants its heaviest Tale wherever it stands;
  - Gathers whenever the tally ticks up, which spreads opposing Tales that were fresher;
  - never Listens or saves Slurs;
  - ignores off-air matters that will recur.

  Points arrive only at elections, so immediate gain conflicts with tempo, position and information.
- **Random:** wastes its 8 cards on small households, aims Slurs blindly, and walks aimlessly.
- **First legal move:** action order is Walk-slot-0 first, so it shuffles between two villagers and never plants. It scores roughly zero.

Search with 1,000 simulations should beat search with 10. The main reason is plant-then-Gather timing against the opponent's interposing replies. Slur value also depends on downstream grudge cascades several turns deep.

## Closest existing games and how this differs
- **Twilight Struggle and El Grande** (area influence with periodic scoring). In those games, influence is placed directly and counted where it sits. Here influence is mostly *relayed*, its strength depends on the number and identity of tellers, and it can be retroactively cut or restored through grudges.
- **Pandemic** (spread along a graph). That is cooperative, with anonymous cubes. Here every transfer has a provenance that matters later.
- **Telephone / Chinese Whispers.** That has no strategy and no scoring.
- **Werewolf / Secret Hitler** (village, elections, hidden roles). Those are social deduction among the players. Here the deduction is about neutral villagers' beliefs, which are produced by a deterministic hearing process.

None of this game's core (recency-ordered relay, distinct-teller multiplicity, single replaceable grudges, recurring matters) is a betting, bluff-calling, auction or forced-reveal loop.

## Determinization sampler
From player P's view, everything is public or P's own, except the opponent's current-season cards. Earlier seasons are fully revealed.

1. **Slurs.** For the opponent's played Slur ids (≤ 2), enumerate target pairs (≤ 24 × 23 = 552).
   - Keep only pairs that make every Listen of P's this season reproduce the reported grudge. Check by replaying grudge evolution at the listened villagers from the public telling log.
   - Sample uniformly from the survivors.
2. **Tales.** With trust now fixed, each P-Listen becomes per-id constraints:
   - the reported earliest Tale has an exact content;
   - opponent ids trusted-heard earlier at that villager are not on that matter;
   - "none" excludes the matter for all of them.

   Sample the played Tale ids' contents from the 9-card deck without replacement, under these allowed sets, by counting backtracking (at most 9P6 ≈ 60k assignments). This is exact.
3. **Remaining cards.** Unplayed hand cards are drawn from the remaining deck. Future chance is drawn fresh.

**Cost:** the candidate lists are cached and recomputed only when a new Listen arrives (milliseconds). Each draw is O(1).

**Exactness:** the only approximation is sampling Slurs before Tales. Votes impose no constraint, because contents are revealed before votes matter for later reasoning.

**Forgetful sampler compatibility:** all chance is explicit (Fate, deals, targets, airings). The forgetful sampler can redraw forgotten Fate meetings and opponent moves, then replay hearing deterministically. The cost is a linear replay, which is cheap.

## Size estimate
**Decisions per game:** 120 / 480 / 960 / 1,920 at loads 0–3.

**Branching factor:** ≤ 15, typically 8–12 (Walk ≤ 5, Plant ≤ 8, Gather, Listen).

**Distinct action ids:** 15 player ids (Walk 0–4, Plant 0–7, Gather, Listen). Chance outcomes are ≤ 24 per node.

**Events per decision:** about 3–6 lines, ≈ 67 tokens.

**Playout cost:**
- Each directed edge keeps a stack of untold ids, so a meeting is O(1).
- Hearing pushes onto deg ≤ 5 stacks.
- An election is O(V × in-air tellings).
- A load-1 game has ~480 turns, ~480 Fate draws and ~2,500 meetings, which is ~15k primitive operations, or about 10–20 ms in Python.

## Risks
1. **Runaway accumulation.** Old matters with heavy multiplicity could dominate later seasons, making new seasons feel decided. Tuning knobs: the teller cap of 3, 3 matters in the air, the Slur count.
2. **Cheap re-observation.** Listen may be cheap enough to let forgetful players re-learn first impressions. Or Fate noise may blur Gather prediction enough that relay stacks stop mattering. Either would shrink the full-history edge. Knobs: Listen reports only the earliest Tale, never stance or tellers; the Fate rate.
3. **Token estimate drift.** If strong play Gathers less, or late-game meetings often carry nothing, tokens per decision could fall to about 50 and "nothing new" lines would read like filler. Fixes: lengthen seasons or add a second Fate meeting per turn.

## Mechanics tags
rumour propagation; social network graph; provenance tracking; recency-ordered relay; first impression; trust/grudge cutting; area influence; periodic elections; recurring topics; hidden card contents; scouting; worker movement; zero-sum; fixed length.
