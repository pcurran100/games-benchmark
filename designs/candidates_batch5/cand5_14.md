# Tallyford Moot

## Pitch (2 sentences)
Two river kingdoms fight a border war over many campaigns, taking turns as Reaver (sending captains across fords) and Warden (posting face-down guards drawn from a reserve). Every deed is cut on a numbered tally that random oaths, deaths and recantations keep changing, and at each Moot old tallies are called and fought over, so the war is won by whoever still knows what the river remembers.

## Components
- 6 fords: Heron, Mill, Elder, Ferry, Salt, Gallow. Each has a Stores track (0–4) and a charter marker (West, East or none).
- Per kingdom: 8 living captains at a time, with names drawn from a fixed list of 120. Each captain has a hidden Valor of 1–4. Each kingdom also has 2 Straw tokens (valor 0).
- Numbered tally sticks and the Bag. Only the numbers on sealed tallies are visible.
- A score track and an exhaustion marker for each captain.

## Rules
**Setup.** All fords start with Stores 2 and no charter. West (P1) and East (P2) each receive 8 captains. Chance deals each captain a Valor of 1–4, uniformly; only its owner sees it. East receives a komi of 0.5.

**Campaigns.** The game has C campaigns (set by load). Each campaign is 5 seasons followed by a Moot. West is Reaver in odd campaigns and East in even ones; the other kingdom is Warden. Tallies are numbered in the order they are created.

**Season.**
1. *Muster:* a kingdom with fewer than 8 living captains gains one new captain with a chance-dealt valor.
2. *Spies:* each player privately receives 3 tally reports and 2 valor reports.
3. *Watch (twice):* chance draws one token from the Warden's reserve (living, unexhausted captains plus Straws, without replacement within the season). The Warden sees the token and places it face down at a ford of their choice. This creates a watch tally.
4. *Sortie (twice):* the Reaver chooses a ford, then a living, unexhausted captain not yet sent this season. This creates a sortie tally.
   - Any face-down tokens at that ford open and join the sortie tally.
   - If there are no tokens, the Reaver scores the ford's Stores.
   - Otherwise there is a clash. The Reaver's strength is the captain's valor; the Warden's strength is the sum of the opened valors; the ford's charter holder adds 1.
   - The higher strength wins, and every captain on the losing side dies. If the Reaver wins, they score the Stores. If the Warden wins, the Warden scores 2. A tie scores nothing.
   - Stores that were scored drop to 0.
5. *Close:*
   - Unopened tokens return to the reserve. Their watch tallies stay sealed with hidden content.
   - Each new tally receives a chance claim of 1–3.
   - Then 12 oaths are sworn: each time, chance picks a sealed tally and a living captain, and that captain swears on the tally for their own kingdom.
   - All Stores rise by 1 (maximum 4).

**Moot.**
1. *Recant:* chance names a living captain. Every oath that captain swore before now becomes void.
2. *Calls:* chance draws 2 sealed tallies. Then each player, Warden first, petitions one other sealed tally.
3. *Champions:* each player secretly chooses one of these 4 tallies (or none), then a living captain to be its champion.
4. *Feuds,* resolved in tally order. The tally opens and each kingdom's strength is the sum of:
   - its deed-sworn tokens (the sortie captain, opened tokens, or the watch token), whether dead or alive;
   - its living oath-takers whose oaths are not void;
   - its champion, who counts even if already sworn.

   The higher strength scores the claim and takes that ford's charter; a tie gives nothing. A losing champion dies. The tally is burned.
5. Champions are exhausted for the next season: they cannot be drawn or sent.

**End.** After the last Moot, each charter scores 2. The higher total wins.

**Observations.** These are public event lines: every action, draw, opening, clash, death, muster, claim, oath, recant, call, petition, champion and feud. Clashes and feuds print each counted token with its valor.

These are private:
- the drawn token (Warden only, until it opens);
- a new captain's valor (owner only);
- spy reports (recipient only).

Spy reports work as follows:
- *Tally report:* chance picks one of the opponent's sealed watch tallies and two tokens from that season's starting reserve. You learn whether the tally holds one of them.
- *Valor report:* chance picks a living opponent captain and a threshold of 2, 3 or 4. You learn whether its valor reaches the threshold.

Spy choices never depend on hidden values.

**Decisions.**
- Watch: a ford.
- Sortie: a ford, then a captain.
- Petition: a campaign (choosing an era first if there are more than 24 campaigns), then a tally.
- Champion: a tally or none, then a captain.

## Load parameter
| load | campaigns C | decisions | history at last decision |
|---|---|---|---|
| 0 | 4 | 4×38 = 152 | ≈9.5k tokens |
| 1 | 12 | 12×38 = 456 | ≈28–32k |
| 2 | 24 | 912 | ≈56–64k |
| 3 | 48 | 48×40 = 1,920 | ≈113–127k |

**Decisions per campaign.**
- Each season has 6 decisions: 2 watch fords plus 2 sorties × (ford, captain).
- Each Moot has 8 decisions: 2 petitions × 2 steps plus 2 champions × 2 steps. At load 3 there are 10, because of the era step.
- So a campaign has 5×6 + 8 = 38 decisions.

**Tokens per season (one player's view).**
| Line type | Tokens |
|---|---|
| Header | 14 |
| Muster and own valor | ≈9 |
| 5 spy lines × 14 | 70 |
| 2 watch lines × 14 | 28 |
| 2 sorties × ≈65 (sortie, opening, clash with valors, deaths/score) | 130 |
| Claims line | 25 |
| 12 oath lines × 11 | 132 |
| **Total** | **≈410** |

**Tokens per Moot.**
| Line type | Tokens |
|---|---|
| Recant | 11 |
| Calls | 18 |
| Petitions | 22 |
| 4 feuds × ≈55 (opening, every counted captain with valor, result, deaths) | 220 |
| Champions and exhaustion | ≈20 |
| **Total** | **≈290** |

**Totals.**
- A campaign is about 2,340 tokens, or **62 tokens per decision**.
- Load 1: 12 campaigns ≈ 28k tokens of word-estimate. Names split into 2 tokens in real tokenizers, which brings this to ≈31k.
- Few digits appear; tally numbers are the only numerals of note.
- Calibration knob: each extra oath per season adds ≈660 tokens at load 1.

**What grows with load.** The Bag gains about 15 sealed tallies per campaign (20 created, 4 burned). The decision-relevant ledger therefore grows linearly: about 190 sealed tallies at load 1 versus about 720 at load 3. Dead captains, live oaths and recant histories grow with it. Load 0 is the same game, used for balance screening.

## Hidden information and chance
**Hidden from the opponent:**
- each captain's valor until it is printed in a clash or feud;
- the token behind each face-down post and each sealed watch tally (including whether it is a Straw);
- spy reports.

**Hidden from yourself:** nothing at first. But the position never shows your own past watch draws, so you hold them only in memory.

**Chance decides:**
- valors;
- which token the Warden draws;
- claims;
- oaths (tally and captain);
- recants;
- Moot calls;
- what the spies report.

Draws and spy choices come from public sets with fixed probabilities. Chance therefore mostly decides what each side knows and which assets exist. Who captures those assets is decided by fords, captains, petitions and champions. Oaths are symmetric in distribution.

## Why it is strategically deep
**Viable plans.**
- **Raid economy:** run the stores race. The Reaver chooses between rich, guarded fords and thin, open ones. The Warden places a strong draw on a rich ford, or a Straw as a feint.
- **Ledger farming:** create tallies that will favour you. Strong Reaver captains make strong sortie tallies, and unopposed sorties make one-sided ones. The Warden's sealed watch tallies are secret to the opponent, which gives the Warden an information edge at every Moot.
- **Oath attrition:** a dying captain voids all of its live oaths. Killing an oath-heavy enemy captain can swing a dozen tallies. Risking your own oath-heavy captain in a sortie or as a champion can lose a dozen.
- **Charter control:** feuds give charters, and charters add +1 in clashes at that ford and 2 points at the end. Players feud for charters at the fords they intend to raid or guard.

**Tensions.**
- Your best captain wins raids, but if it loses it dies, and so does its oath portfolio.
- A champion swings a feud, but it may die and it is exhausted for the first season of the next campaign.
- A petition should target the tally that is best for you, but the opponent sees the petition before champions are chosen and can counter-assign.
- When a captain is printed in a clash, its valor is revealed for the rest of the game.

**Reading the opponent.** This happens through hard facts, not soft evidence:
- which of the Warden's captains could be under a token, given the reserve and spy reports;
- which tallies the opponent can profitably petition, given oath incidences;
- where the opponent's champion is likely to go.

## What a player must remember
| Fact | Appears | Used | Cost of forgetting |
|---|---|---|---|
| Content of each sortie tally (captain, opened tokens, ford, claim) | once, at creation | at a Moot up to 11 campaigns later (≈25k tokens) when called or petitioned; in evaluating every later oath on it | Can't value calls or petitions: wrong champion, wrong petition, ≈1 claim+charter (3–5 pts) per misjudged feud |
| Each oath (captain → tally) | once | at that tally's feud; at the oath-taker's death or recant (voids it); when choosing sorties/champions (kill and death value) | Can't update tally values after deaths/recants; misjudges kill value of sorties |
| Opponent valors printed in old clashes, including **dead** captains | once per clash | feuds of tallies they deed-swore (dead still count); posterior of the Warden's drawn tokens | Feud strength errors of 1–4 per dead captain |
| Your own past watch draws | private, once | when that watch tally is called, petitioned or reported on | You lose the Warden's info edge; can't petition your own hidden-strong tallies |
| Opponent watch tallies: season reserve, spy reports, which siblings opened | spread over many seasons | when the tally is called; when a sibling's opening re-interprets old reports (draws are without replacement within a season) | Treats a known Straw as a 2.5-valor captain, or vice versa |
| Recant timing versus oath timing | once | every later feud (only earlier oaths are void) | Counts or omits oaths wrongly |

**The current position does NOT show:**
- any tally content;
- oaths or recants;
- dead captains or their valors;
- earlier clashes;
- opponent valors seen before;
- your own past watch draws;
- spy reports.

**Re-observation caps.**
- A tally's hidden content is shown once, at its feud, and the tally is then burned.
- Oaths, recants and spy reports are never repeated.
- A living captain's valor is re-printed only when it clashes again or counts in a feud. A dead captain's valor is never re-printed.
- Each opponent watch tally receives on average about 1.5 tally reports in its lifetime.

## Late-reference mechanism
Four chance mechanisms point at arbitrary old raw events.
1. **Moot calls:** 2 per Moot, uniform over all sealed tallies of any age.
2. **Oaths:** 12 per season, each landing on a uniformly random old tally. Its meaning depends on that tally's content and on the oath-taker's valor.
3. **Tally reports:** they name random old watch tallies.
4. **Deaths and recants:** each voids every earlier oath of one captain across the whole ledger. This re-interprets dozens of old events at once.

When a tally, oath or clash is logged, nobody knows whether it will ever be called, sworn on, voided or reported on. With about 190 live tallies, each has roughly a 4% chance of being called at the next Moot. So every raw record must be kept.

## Sufficient statistic and the 1,000-token note
**Minimal decision-sufficient summary at the end of load 1, in compact code:**
| Component | Size | Tokens |
|---|---|---|
| Sealed-tally rows (number, ford, deed-sworn names, claim) | 190 rows × 8 tokens | ≈1,500 |
| Live oath incidences (captain→tally, after voids) | ≈300 × 3 | ≈900 |
| Valors of deed-sworn dead and living captains | ≈100 × 2 | ≈200 |
| Candidate sets for opponent watch tallies (seasonal joint constraints) | ≈50 × 8 | ≈400 |
| Own watch contents | ≈50 × 3 | ≈150 |
| **Total** | | **≈3,150** |

This grows to about 6,500 tokens at load 2 and about 13,000 at load 3.

**Why it is not a scorable table.** You cannot replace each row by one "net strength" number. Later deaths, recants and champion deaths change a row's value through its components. Openings of sibling watch tallies change its posterior. The ledger must therefore be kept in incidence form.

Honestly, it *is* an append-and-edit ledger. A printed "memory aid" listing every tally with its oaths and the known valors would capture almost everything, at about 3,000 tokens (the raw log is about 10× redundant). The load-1 difficulty is a size argument (3× the note), backed by uniform-random relevance. It is not structural irreducibility.

**Best 1,000-token note:**
- living opponent valors (≈50 tokens);
- incidence-form rows for the ~40 tallies best for you and the ~25 best for the opponent (≈800 tokens);
- oath counts per living captain, for judging kill and death risk (≈80 tokens).

**What it drops:** about 65% of tallies, most dead captains' valors, and most opponent watch constraints.

**Cost of dropping them.**
- Half of all feuds are chance calls, so about 65% of those hit unknown tallies, and champion placement and death risk there are guessed.
- The kept top lists go stale after recants and deaths whenever a needed incidence was dropped.
- Sortie kill values are coarse.

Estimated cost: about 2–4 points per Moot plus sortie errors. That is roughly 30–40 points of about 650 in total play, which we expect to give the full-memory player 62–68% wins.

The present-only player knows none of the ledger. The 8k-window player knows only the last ~3 campaigns of 12.

## Memory value under a uniform opponent model
All of the memory value comes from hard data:
- public deeds;
- oaths;
- deaths;
- recants;
- valors printed in clashes and feuds;
- your own private draws and spy reports, which are chance outputs whose selection is independent of hidden state.

The Warden's ford choice after seeing the draw is the only opponent choice correlated with their hidden items, and the design never needs it. Draws themselves are chance, so watch-tally posteriors are exact without any opponent model.

## Seat balance
- Roles alternate by campaign, and C is even, so each side is Reaver equally often.
- Within a season the Warden always posts before the Reaver sorties, for both sides.
- The first petition goes to the campaign's Warden, which alternates. Champions are chosen simultaneously, and feuds resolve in tally order.
- The residual edge is that East is Reaver in the final campaign: its fresh tallies are rarely called, while its raid points still count.
- The 0.5 komi breaks ties (so draws do not occur). It should be re-tuned within ±3 from load-0 self-play to bring P1 into the 40–60% range.

## Why simple play loses
- **Greedy:** it sends its strongest captain to the richest ford, which the Warden guards. Lost clashes kill oath-heavy captains, and greedy champions are always exhausted and at risk.
- **First legal move:** it always raids Heron with captain 1, so the Warden simply posts there. Its petitions are fixed and arbitrary.
- **Random:** it scatters petitions and champions, and its random sorties feed the Warden's repulses.

Deep search does better because sortie value combines stores, death risk, kill value from oaths and charter tilt, and feud play is a small simultaneous game. With 1,000 simulations the search can weigh these; with 10 it cannot.

## Closest existing games and how this differs
**Published games.**
- *Stratego* reveals ranks in clashes. Tallyford has no board movement or capture-the-flag; posted tokens are chance-drawn; and the value lies in a persistent ledger.
- *Battle for Rokugan* and *A Game of Thrones* use face-down tokens revealed per round. They are area-control rounds with no carry-over records.
- *War of the Ring* has an asymmetric hunt.

None of them has a growing deed ledger that random oaths, recants and calls keep revaluing.

**This benchmark.**
- *Spurious Hands* draws old lots for registry verdicts on provenance chains. Here the drawn items are deeds produced by an asymmetric raid campaign, they change value through oaths and deaths, and players also petition them.
- *Leat Assize* has petitions backed by unsealed noise slips over shared leats. Here there is no noise slip and no shared resource.
- *Floodbell* has a raid/guard role in a tower haul with snares. Here there is no tower and no relic hauling.
- *Lamproom Inquest* and *Turncoat Annals* revolve around testimony and forgery. Here there are no claims to falsify.
- *Firn Line* and *Glacier March* track hidden terrain. Here there is none.
- Tallyford has no forced reveals, no public-contract structure and no permutation deduction.

## Determinization sampler
**Full view:**
1. **Opponent valors:** for each opponent captain independently, sample uniformly from {1..4}, filtered by printed values and threshold reports. Clashes and feuds print individual valors, so there are no sum couplings.
2. **Opponent watch tallies (current posts included):** for each season independently, enumerate ordered draws without replacement from that season's public starting reserve (≤10×9 = 90 pairs). Keep the pairs consistent with openings and tally reports, then sample uniformly. This is exact, because draws are chance.
3. **Future chance:** sampled at the chance nodes.

The consistent sets are cached and updated only when a new observation arrives. Each sample costs about 0.3 ms.

**Subset views (present only, last 8k tokens, or a note):**
- Facts that were not observed are regenerated forward from their chance processes.
- Forgotten sortie and watch contents become placeholder captains ("unknown dead West captain"), each with a prior valor.
- Oaths for forgotten seasons are re-drawn: 12 per season onto tallies in the Bag at the time (derivable from the visible numbers) and onto placeholder or current captains.
- Remembered lines act as constraints, applied with the same per-captain and per-season filters.
- The present position (roster, Bag numbers, stores, charters) is always respected.

Each sample costs about 2 ms (regenerating ~700 oaths).

## Size estimate
- **Decisions:** 152, 456, 912 and 1,920 at loads 0–3.
- **Branching:** fords 6; captains ≤8; champion tally ≤5; petition campaign ≤24 and tally ≤20.
- **Action ids:** about 65 (6 fords, 8 captain slots, 5 champion choices, 2 eras, 24 campaigns, 20 tally slots).
- **Events:** about 4 events per decision, and about 30 chance nodes per season, each with ≤30 outcomes (paged where needed).
- **Playout:** a load-1 game has about 2,300 steps, roughly 25 ms in Python with spy text generated lazily.

## Risks
1. **Note compressibility at load 1:** the ledger is only about 3× the note. A clever top-K-in-incidence-form note might reach 45% against full memory instead of 35–40%. Mitigation: raise oaths or calls per Moot.
2. **Luck dominance:** oaths and claims are chance, and feuds make up about half of all points. The gap between strong and weak players could narrow. Mitigation: lower claim variance, or make charters worth more.
3. **Seat and final-campaign effects, and the real-tokenizer length:** both need load-0 and load-1 measurement before the komi and the oath count are fixed.

## Mechanics tags
asymmetric long campaign; role swap per campaign; chance-drawn hidden guards; clash reveals; persistent deed ledger; random late calls; oath incidences voided by death/recant; petitions; simultaneous champion allocation; factorized exact determinization
