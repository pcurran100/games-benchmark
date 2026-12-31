# Belated Salon

## Pitch (2 sentences)
Two curators hang paintings from a shared public market onto six walls, where later paintings cover earlier ones. Each season both players secretly seat a critic on the jury, and that critic will judge one chosen past or present epoch of the hanging history: paintings long since buried are scored by tastes nobody knew when they were hung.

## Components
- **Paintings**, created by chance and numbered #1, #2, … in order of appearance. Each has five features: Palette (Red, Ochre, Green, Blue, Violet), Subject (Portrait, Landscape, Still life, Abstract), Frame (Gilt, Plain, Carved), Artist (Amsel, Brix, Corvo, Dunst, Elkan, Fenn) and Size 1–3. Each feature is drawn independently and uniformly.
- **Six walls.** Each wall is a stack in which only the top painting is visible.
- **A market** of 4 face-up paintings.
- **Critics**, drawn as i.i.d. chance. Each critic has one *taste* and one *clause*.
  - The taste is one of the 18 Palette, Subject, Frame or Artist values.
  - The clause is one of Free, Kin, Rival, Opener or Lit, giving 90 critic types.
- **A jury bench.** Seated critics ("jurors") lie face-down on it, each with a secret era slip. Each bench slot is marked with its patron and the season it was seated.
- **A score track.**

## Rules
**Parameters by load:** seasons N, epoch length L (in seasons), announcement delay d1 and verdict delay d2 (see Load parameter). Epoch k covers seasons (k−1)L+1 … kL.

**Setup:** walls are empty. Deal 4 market paintings. Each player privately receives 2 critics. Scores start at 0.

**Season s:**
1. **Draw.** Each player privately draws one critic, so each hand holds 3.
2. **Seat.** The start player, then the other, seats one critic from their hand face-down on the bench. They also secretly choose its **era**: the current epoch or any of the 7 preceding epochs that exist. This is one decision with at most 3×8 options.
3. **Hang.** There are 14 hangs, alternating, and the start player hangs first. A hang means taking one market painting and placing it on top of any wall. The market slot is refilled at once by chance.
   - Then, if any jurors are face-down, chance picks one uniformly. The log says *nod* if the just-hung painting, as placed, would count for that juror (taste, clause and era, with Lit judged now). Otherwise it says *unmoved*. Which juror was picked is not revealed.
4. **Announce.** Each juror seated in season s−d1+1 has its taste announced aloud. The card stays face-down.
5. **Verdict.** Each juror seated in season s−d2+1 is revealed and scores, then it is discarded face-down.

Player 1 starts odd seasons and Player 2 starts even seasons.

**Scoring a juror** (patron X, taste A, clause C, era E): a painting counts if it was hung during epoch E, has feature A, and meets C.
- **Free:** always.
- **Kin:** when hung, it covered a painting that shares at least one Palette, Subject, Frame or Artist value with it.
- **Rival:** when hung, it covered a painting hung by the *other* player (relative to its own hanger).
- **Opener:** it was the first painting hung on its wall in its season.
- **Lit:** at the verdict, it is among the top three paintings of its wall.

Each counted painting of size z gives points as follows:
- If X hung it, X scores 2z.
- Otherwise its hanger and X each score z.

The verdict line lists the catalogue numbers of the counted paintings and the points.

**End:** after season N, all remaining jurors receive verdicts in seating order. Player 2 receives +0.5 komi. The higher score wins, and draws are impossible.

**Observations:** every public event is one log line. You see your own critic draws in full, and the opponent's draws only as "Player 1 draws a critic."

**Legal actions:**
- Hang: market slot (4) × wall (6) = 24 options.
- Seat: hand slot (3) × era (1–8).

## Load parameter
| load | seasons N | epoch L | d1 / d2 | bench max | decisions |
|---|---|---|---|---|---|
| 0 | 8 | 1 | 1 / 2 | 4 | 8×16 = 128 |
| 1 | 26 | 2 | 1 / 2 | 4 | 26×16 = 416 |
| 2 | 52 | 4 | 2 / 4 | 8 | 832 |
| 3 | 96 | 8 | 3 / 6 | 12 | 1,536 |

Each season has 14 hangs and 2 seats, which is 16 decisions. As load rises, the history an era can reach grows: 8 epochs is 16, 32 or 64 seasons at loads 1, 2 and 3. Jurors also stay unidentified longer, more of them share the bench (so nods are harder to attribute), and each epoch holds more paintings to recall. The rules themselves do not change.

**Tokens per season** (readable lines, characters/4):
- Per hang, about 72 tokens:
  - hang line, about 38: "Season 14, hang 6: Player 2 takes #233 (Violet still life, carved, size 3, by Corvo) from slot 2 and hangs it on Wall 5, covering #198."
  - refill line, about 21;
  - bench-glance line, about 13: "Bench glance (5 face-down): unmoved."
- 14 hangs give 1,008 tokens.
- Overhead: header (8), two draw lines (22), two seat lines (20), two announcements (30), two verdicts (2×(50 + 2 per listed match)).
  - Matches per verdict are about 2.5L, so verdicts cost about 120, 140 and 180 tokens at loads 1, 2 and 3.

**History tokens at the last decision:**
- Load 1: 26 × 1,208 ≈ 31.4k, plus final verdicts ≈ **32k**. That is 416 decisions at about 77 tokens/decision.
- Load 2: 52 × 1,228 ≈ **64k**, over 832 decisions.
- Load 3: 96 × 1,268 ≈ 122k, plus final verdicts of 6 seasons' jurors ≈ **125–128k**, over 1,536 decisions (under 2,000).
- Load 0: 8 × ~1,150 ≈ 9k tokens, over 128 decisions.

## Hidden information and chance
- **Private information:**
  - your critic hand;
  - the taste, clause and era of your own seated jurors.
- **Gradually uncovered:**
  - opponent jurors' tastes, at the announcement;
  - their clause and era, only at the verdict;
  - evidence before that, from the nods and unmoved glances;
  - evidence from the opponent's market choices and wall placements in context;
  - the opponent's unseated hand critics are never revealed.
- **Chance:** painting features, critic draws, and which juror glances. The market is shared, so painting luck is symmetric.
- **Limiting critic-draw luck:** each season you pick from 3 critics × up to 8 eras. Your past portfolio almost always contains some good taste/clause/era combination, so chance mostly shapes what each player knows.

## Why it is strategically deep
- **Portfolio vs. target.** You hang paintings before you know which critics you will hold. A broad portfolio means many taste×clause combinations in your name within each epoch, which keeps future critic draws useful. A targeted portfolio feeds the critics you already hold.
- **Retrospective vs. prospective seating.**
  - A past era is safe and leaks nothing: such a juror is always "unmoved" by new hangs. Its yield is capped by what already happened.
  - The current era can yield more, but your hangs, and the juror's nods, expose it. The opponent can then deny you: take the matching paintings, place them so they fail Kin or Rival, steal openers, or bury your Lit paintings.
- **Placement is double-edged.**
  - Covering the opponent's top painting earns you Rival credit, but it is the opponent's painting that slips out of the light.
  - Kin choices determine which features lie beneath.
  - Openers are raced at the start of each season.
- **Expiry.** An epoch leaves the era menu after 8 newer epochs exist. Strong epochs must be cashed in before they expire, which competes with seating for the present.
- **Reading the opponent.** A taste announcement is the moment to re-read the opponent's last d1+ seasons.
  - Did they skip a Blue size-3 to grab a Blue onto a matching Subject? That suggests Kin.
  - Did they hang Blue on empty or fresh walls? That suggests Opener.
  - Were glances unmoved despite Blue hangs? That suggests a past era.

  The verdict then confirms or refutes the reading, which recalibrates your model of that opponent's style.

## What a player must remember
1. **Feature, hanger, size, epoch and covered-painting relation of every painting** (the portfolio).
   - Appears: at the hang.
   - Used: at seat decisions up to 8 epochs later. That is up to 16, 32 or 64 seasons, roughly 19k, 39k or 80k tokens back at loads 1–3.
   - Cost of forgetting: wrong era or critic choices, often 5–15 points per seating. At load 1 this is far outside an 8k window, so a short-window player can only seat current-era jurors and becomes predictable and deniable.
2. **Layers 2–3 of each wall.**
   - Appears: hung many turns ago.
   - Used: Lit verdicts, and deciding whether a hang pushes a rival painting out of the light.
3. **Opponent taste announcements** (spoken, never shown).
   - Appear: d1 seasons after seating.
   - Used: until the verdict, up to 3 seasons (~4k tokens) later at load 3.
   - Cost of forgetting: denial is aimed at the wrong taste.
4. **Glance results with their context** (which painting, which jurors were on the bench).
   - Appear: every hang.
   - Used: reinterpreted at each announcement, and once one juror's taste is known, the other jurors are decoded too.
5. **Opponent choices in context** (the market alternatives they declined, the wall tops they chose).
   - Used: for clause and era inference at announcements, d1 seasons later.
6. **Epoch boundaries and timing.** Which hangs fell in which epoch and season (Opener), and the order of covering (Kin and Rival depend on what lay underneath at that moment).

**The position does NOT show:**
- any painting below a wall top, or who hung it, its epoch, or what it covered;
- past market contents;
- announced tastes;
- glance results;
- past verdicts and eras;
- the opponent's hand;
- which of the opponent's paintings belong to which epoch.

## Why it is hard to summarise
**The best short note** (≤1,500 tokens) would hold:
- the announced tastes;
- the top three of each wall (about 200 tokens);
- a guess at each opponent juror;
- a compressed portfolio.

**Why the portfolio does not fit:** the exact portfolio is 18 tastes × 4 static clauses × 2 players × 8 live epochs = 1,152 point sums. Lit is dynamic. Even dense, the table exceeds the budget, and it grows in content per cell with load.

**Why pruning is lossy:** the writer must decide which cells to keep before knowing which critics they will draw in future seasons. Relevance appears later.

**What the note loses entirely:**
- the context of opponent choices (which alternatives were declined, what lay under each wall top), which only becomes interpretable after an announcement;
- glance results tied to the exact bench composition at that time, a joint constraint over many jurors.

**A printed memory-aid table**, listing portfolio sums, wall layers 2–3 and announced tastes, would capture most of the *scoring arithmetic*. I am being honest here: with such a table, the remaining full-history edge is opponent inference (clauses and eras of prospective jurors, glance decoding). That edge is real but soft. The design's claim rests on two points:
1. A ≤1,500-token note cannot hold the table at loads 2–3.
2. Inference requires raw context that no fixed table schema anticipates.

## Seat balance
- **Start player** (first pick of market and openers): alternates every season.
- **Seating order:** irrelevant, because seats are hidden.
- **N is even**, so Player 2 starts the final season and Player 1 makes the game's last hang, which shapes the final Lit evaluations. Player 2's 0.5 komi offsets this and removes draws.
  - The komi is small because only Lit jurors with current eras are affected.
  - Tune it to 0.5–2 in self-play so Player 1 wins 40–60%.

## Why simple play loses
- **Hangs score nothing immediately.** A greedy one-ply player sees no gain, so it plays essentially randomly. At best it chases visible bench verdicts and ignores portfolio, denial and expiry.
- **Random and first-legal players:**
  - build no coherent portfolio;
  - seat critics on empty eras;
  - feed the opponent Rival placements.
- **Strong search exploits them:** it denies their prospective jurors and cashes in its own retrospective epochs.
- **Immediate value conflicts with the long game:**
  - Taking a big painting for a held critic signals that critic.
  - Burying the opponent's Lit painting may cover your own Kin structure.
  - Seating for the present burns a strong past epoch that is about to expire.

## Closest existing games and how this differs
- **Isle of Skye / scoring-tile games:** criteria are public and apply forward. Here criteria are secret, delayed, chosen by a patron, and apply to a chosen *past window*.
- **Canvas** (layered art cards): layering and objectives are public and personal. Here the layers are shared, covered history becomes invisible, and order of covering matters (Kin, Rival).
- **Modern Art:** shares the gallery theme only. There is no auction or bidding.
- **Hidden objective games** (Ticket to Ride destinations): objectives are fixed early and apply forward. Here objectives are acquired late and retroactively aimed by the era choice, with leaky glances.

## Determinization sampler
**For player i:**
1. **Opponent's unseated hand.** Sample i.i.d. from the critic prior. This is exact under the standard policy-independence assumption.
2. **Opponent's face-down jurors.** Run Gibbs sampling over (taste, clause, era). Each juror's domain has ≤18×5×8 = 720 values, and is restricted to the announced taste if known.
   - The likelihood of each glance on that juror's bench interval is (1/n)·Σ over bench jurors of 1[the juror's match equals the observed result].
   - For each glance, precompute the boolean match vector over the 720 combinations from the painting and placement.
   - Run 3–5 sweeps. Cost: ≤12 jurors × ≤84 events × 720 in numpy, a few ms. This is near-exact.
3. **Glance selections.** Given the sampled jurors, resample which juror glanced uniformly among those consistent with each result. This is exact.
4. **Forgotten chance.** Painting features are independent per painting, so the forgetful sampler redraws them from the prior.
   - Remembered verdict lines force listed paintings to carry the taste and meet the clause, and force unlisted in-era paintings not to.
   - Each painting is constrained independently, so it can be sampled exactly by per-painting rejection over ≤1,080 feature combinations.
   - Forgotten opponent moves are redrawn by the generic sampler.

All chance is explicit and replayable.

## Size estimate
- **Decisions:** 128 / 416 / 832 / 1,536 at loads 0–3.
- **Branching:** hang 24, seat 3–24.
- **Action ids:** 24 hang + 24 seat = 48.
- **Chance nodes** (all ≤30 outcomes):
  - Palette×Subject (20), Frame×Size (9), Artist (6);
  - critic taste (18), clause (5);
  - glance (≤12).
- **Events:** about 3 lines per hang.
- **Playout:** load 1 has about 416 decisions + about 1,600 chance nodes. Verdicts are O(epoch paintings). That should be about 15–25 ms in Python.

## Risks
1. **Portfolio-table capture.** If retrospective seating dominates, the game reduces to accounting that a dense table captures. The memory edge over a large note could then shrink at load 1. Fix: restrict past-era jurors (e.g., halve their value) so that contestable prospective play and inference matter more.
2. **Weak interaction.** Retrospective verdicts are uncontestable apart from Lit, so skill gaps may show only in portfolio building. Search must still find denial to beat weaker players clearly, and 10 vs 1,000 simulations needs testing.
3. **Critic-draw variance and the komi.** Bad taste draws in late seasons, or a last-hang Lit swing, could decide close games. Watch seat-balance numbers and how often games are decided by ≤2 points.

## Mechanics tags
retroactive scoring; hidden delayed objectives; shared stacking/covering; public market drafting; staged reveal; soft-evidence inference; temporal windows (eras); denial
