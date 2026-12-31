# Touchbook

## Pitch (2 sentences)
Two composers ring six-bell "leaves" into one long shared peal and score whenever a new leaf echoes, bell for bell and in order, a stretch rung long ago, with long echoes, old echoes and stretches named by a random Composer citation worth the most. Leaves can also be rung muffled: a muffled leaf blocks the rival's echoes, sits silent for 12 turns, then reveals itself and scores for any later passage that repeated it.

## Components
- 12 bells, written in ringing notation `1 2 3 4 5 6 7 8 9 0 E T`.
- Leaves: rows of 6 bells. Chance creates each leaf when it is needed, one bell at a time, each bell uniform over 12. There is no finite deck.
- The peal: an append-only line of numbered strikes. Each strike is *audible* (bell public) or *silent* (face-down).
- A market of 2 face-up leaves, a hand of 4 private leaves per player, and 2 muffle tokens per player.
- One Composer citation slot, which holds a strike index or is empty.
- A score track.

## Rules
**Setup.** Chance deals each player 4 private leaves and fills the market with 2 public leaves. Scores start at 0, and P1 receives a komi of +1.5. The game lasts T turns (see Load). Players alternate, P1 first.

**Turn.** The active player chooses, in one action:
- a **leaf**: one of their 4 hand leaves or one of the 2 market leaves;
- a **direction**: forward, or retrograde (bells reversed);
- **open** or **muffled**. Muffled is legal only if the player has a free muffle token.

The leaf's 6 bells are appended as the next 6 strikes. If the leaf came from the hand, the player draws a new private leaf. If it came from the market, chance refills that market slot publicly.

**Definitions.** A *stretch* is a run of consecutive audible strikes. Two stretches *match* if they have the same bells in the same order.

**Open ring: Echo.** Find the longest stretch of length L ≥ 3 that ends at one of the 6 new strikes and matches an earlier stretch ending before it begins. Among equal lengths, use the source with the oldest end. Score by L:

| L | 3 | 4 | 5 | 6 | 7+ |
|---|---|---|---|---|---|
| Points | 1 | 3 | 6 | 10 | 15 |

Points are doubled (a *long echo*) if the source ends at least 900 strikes before the new stretch begins. A stretch may run back into the previous leaf, so the tail you leave becomes the start of your rival's stretch.

**Open ring: Theme.** If a citation is open and any stretch of ≥ 3 that ends at a new strike matches a stretch inside the cited theme, the ringer scores +6 and the citation closes.

**Muffled ring.** The leaf is silent and scores nothing now. Its strikes match nothing, so stretches cannot pass through it. It uses one muffle token. At the start of the 12th turn after it was rung, it *unmuffles*:
- its bells are announced (as rung) and the token returns;
- its ringer scores *Anticipation*: the longest stretch L ≥ 3 lying inside the leaf that matches a stretch rung entirely after it, by either player, scored on the table above without doubling;
- from then on its strikes are audible, so new stretches spanning it exist.

**Composer.** After every 8th turn, chance draws a strike index p, uniform among indices ≤ (last strike − 300). The theme is the audible strikes among p … p+5. The log shows only "Composer cites strike p", and this replaces any open citation.

**Observations.** Every ring line shows the slot type (hand or market), the strike range, and, for open rings, the direction and bells. Muffled rings show "silent". Echo, Theme, unmuffle, Anticipation and Composer results, and market refills, are public lines. Your own draws are private. The rival sees only "P2 draws a leaf".

**End.** After turn T, every silent leaf unmuffles and scores Anticipation. The highest total wins. Komi is a half-point, so draws cannot happen.

**Bound.** T turns of exactly one decision each.

## Load parameter
Rules are identical at every load. T grows; the citation age (300 strikes) and long-echo age (900 strikes) stay fixed, so the citable and doubling region grows with the peal.

| load | T (decisions) | strikes | log tokens/decision | history at last decision |
|---|---|---|---|---|
| 0 | 120 | 720 | ~65 | ~7.8k |
| 1 | 500 | 3,000 | ~65 | ~32.5k |
| 2 | 1,000 | 6,000 | ~65 | ~65k |
| 3 | 2,000 | 12,000 | ~65 | ~130k |

Tokens per decision, as seen by one player:

| Line | Example | Tokens |
|---|---|---|
| Ring line | "T213 P1 rings hand leaf retro open: s1273-1278 = 4 E 1 9 T 0." | ~30 |
| Echo line | "Echo 5 of s811-815, age 458: P1 +6." (or "No echo.", ~4) | ~16 average |
| Draw or market refill | | ~10 |
| Unmuffle + Anticipation | ~25 tokens, about every 4th turn | ~7 |
| Composer line | ~12 tokens, every 8th turn | ~2 |
| **Total** | | **≈ 65** |

Every line carries bells, indices or points. There is no filler.

## Hidden information and chance
- **Hidden, per player:** 4 hand leaves (24 bells) and up to 2 silent leaves. For a silent market leaf, only the direction is unknown.
- **Uncovering:** open rings reveal hand leaves; unmuffling reveals silent leaves 12 turns later.
- **Chance:**
  - leaf creation: 6 nodes × 12 outcomes;
  - citation index: decimal digits, each a node with ≤ 10 outcomes, weighted by how many eligible indices follow each digit.
- **What chance controls:** which bells exist and which old strike is cited. Points come from choosing leaf, direction, timing and muffles against a history both players saw.

## Why it is strategically deep
1. **Harvest vs. feed.** Every open leaf becomes a permanent public source, and it qualifies for doubling once it is 900 strikes old. Ringing a common-looking leaf now may hand your rival a long echo later.
2. **Tail exposure.** Spans of 7+ (15 or 30 points) need the previous leaf's end plus the new leaf. A ring is scored for itself and for the stretch-starts it offers the rival's 4 hidden leaves plus the 2 visible market leaves.
   - Retrograde changes which end is exposed.
   - Muffling erases the tail entirely, but scores nothing now.
3. **Hand tempo.** Holding a leaf costs a slot. A leaf that nearly matches an old passage may become a long echo once the tail lines up, or once a nearby silent leaf unmuffles and joins two old fragments.
4. **Market denial.** Both market leaves are public. Taking the one that would echo or claim the theme next turn is often better than your own best echo.
5. **Theme races.** Only the index is shown. Knowing what strikes p…p+5 were tells you whether you, your rival (through the market), or nobody can hit it soon. That decides whether to spend this turn on the theme or bank an echo.
6. **Prophecy and muffle timing.** A muffled leaf scores for later repetition by either player. With 2 tokens and a 12-turn delay, players must choose between muffling defensively at the moment of greatest exposure and muffling a leaf they expect to see repeated.

Several plans are viable: an old-echo harvester, a tail-denier/muffler, and a theme hunter. Reading the opponent means estimating their hand-plus-market threat against each candidate tail, which is a hard computation over public history.

## What a player must remember

| Fact | First appears | Used | Cost of forgetting |
|---|---|---|---|
| Every audible stretch (bells, order, index) | ring line | any later ring; long echoes need age ≥ 900 strikes (≥150 turns, ≥9.7k tokens) | misses echoes and their doubling; misjudges own options and rival threats |
| Contents of unmuffled leaves | unmuffle line | spanning stretches across formerly silent gaps, for the rest of the game | loses new sources in mid-history |
| Bells at cited indices | ring line ≥ 300 strikes (≥ 50 turns) earlier; uniform over history, median age ≈ half the game (~16k tokens at load 1) | next ≤ 8 turns | about +6 per citation, ~60 citations at load 1 |
| Earliest occurrence of each stretch | ring line | doubling eligibility and source choice | wrong value of an echo |

**What the position shows:** turn number, scores, the last leaf rung (or "silent"), the strike ranges of silent leaves and whose they are, the market, own hand and own silent leaves, muffle tokens, and the current citation index.

**What the position does NOT show:** any strike older than the last leaf, the contents of unmuffled leaves, past citations, echo and Anticipation results, or the opponent's past draws.

**Re-observation is capped:**
- each strike appears in the position for at most one turn;
- a stretch is re-quoted in the log only if a later ring echoes it, and then only that stretch;
- a citation never shows bells.

## Late-reference mechanism
- **Composer citations.** Chance names an arbitrary old strike index. Which index cannot be known when the strike is rung.
- **Echo scoring.** Every echo is itself a rules-driven reference to whichever old stretch happens to match a leaf drawn long after it. The draw is chance, so whether a given old stretch will ever matter is unknowable when it is logged.
- **Unmuffling.** This re-interprets the old neighbourhood: stretches that did not exist (the gap broke them) appear 12 turns later, at old indices.

## Sufficient statistic and the 1,000-token note
**The minimal sufficient statistic is the audible peal itself, with silent gaps marked.**
- Any future query, meaning the tail plus any of 12^6 possible leaves in either direction, can match any substring.
- Doubling depends on exact earliest positions.
- No count, bitmap or current-state table answers these queries more compactly than the string. A table of present 4-grams is already about as large as the string.

**Size of the peal:**

| load | strikes | plain notation (~7 tokens per leaf) | information | packed code |
|---|---|---|---|---|
| 1 | 3,000 | ~3,500 tokens | ~10.7k bits | ~1,200–1,500 tokens |
| 2 | 6,000 | ~7k tokens | | |
| 3 | 12,000 | ~14k tokens | | |

The statistic is append-only, but unmuffles fill gaps in the middle.

**Best ~1,000-token note at load 1** (plain notation):
- keep the ~900 most recent strikes, because they feed tails and the 7+ spans;
- add an index of earliest positions for a few hundred 3-grams.

**What it drops:** about 60% of the peal, specifically the old region where all doubling and most citations live.

**Expected cost:**
- loses most theme races (~60 × 6 points at stake);
- misses or mis-values most long echoes;
- misjudges rival threats from old sources.

We expect the full-memory player to win ≥ 65% of games.

**Honest caveat.** An aggressively packed code (about 3 bells per token) could fit ~70–80% of the load-1 peal. Against such a note the margin shrinks to coverage of ~20–30% of sources plus earliest-age errors. At loads 2–3 even a packed note is 2.5–5× over budget.

**A printed "memory aids" table** (scores, open citation, silent leaves) captures none of this. The decision-relevant fact is the string.

## Memory value under a uniform opponent model
Memory value comes from the public peal, not from the opponent's choices.
- The value of every option (own echo, theme hit, doubling) and of every threat (rival's best echo against the tail you leave) is a deterministic function of the remembered string.
- The rival's hidden leaves are iid uniform in the model, and that assumption costs nothing here.
- The hard constraints are the exact bells and indices from ring and unmuffle lines, and equalities implied by echo lines.
- Hiding cannot remove memory value. If both players never muffle, the full history still decides every echo.

## Seat balance
| Edge | Who has it |
|---|---|
| Rings into an empty peal (few echoes early) | P1 disadvantaged |
| First to exploit a tail | P2 advantaged |
| Final ring cannot be exploited | P2 advantaged |

Both seats ring exactly T/2 leaves, and citations land after even-numbered turns, so both get equal chances at them. Komi of +1.5 to P1 (a half-point, so no draws) offsets about half of one typical opening echo plus the last-ring edge. It will be tuned in load-0 self-play to 40–60%, expected range 0.5–4.5.

## Why simple play loses
- **Greedy** maximises the echo now:
  - ignores tail exposure, so it routinely opens 7+ spans worth 15–30 to the rival;
  - never denies the market;
  - never holds a leaf for a doubling;
  - muffles never, or at random.
- **Random** play wastes muffles, offers tails freely, and ignores themes.
- **First-legal** play always rings hand slot 1, forward and open, which is predictable and feeds the rival.

Deep search weighs the rival's 2 visible and 4 hidden leaves against each candidate tail. That is exactly where 1,000 simulations beat 10.

## Closest existing games and how this differs
**Published games:**
- *Simon*: repeat a sequence. Touchbook never asks you to replay anything; it scores optional matches against an ever-growing shared string, and both players' choices compete.
- *Dominoes/Triominoes*: match the open end. Here the "end" is a multi-strike stretch and the matching partner is any old passage, not the board edge.
- *Scrabble*: placing strings that score against existing structure. Touchbook has no spatial board; value comes from history order and age.
- None of the forbidden list applies: there are no bids, bluff calls, tricks, or pair-flipping.

**Benchmark games:**
- *Tidepress* (runs in a sliding window): scores local runs, not old-substring matches.
- *Long Bore Post* (FIFO returns): content comes back mechanically; here nothing returns.
- *Belated Salon* (critics judge a chosen past epoch): closest in spirit, but it judges hangings by majority. Ours is exact sequence matching built from players' own new leaves.
- *Spurious Hands* and *Leat Assize*: share only the "chance cites an old item" device.
- *Fogbound Peal*: shares the bell theme. Its summary is not listed, so if its core is substring echo scoring, re-theme or drop this design.
- Not forced-reveal: muffling is an optional, rationed choice.

## Determinization sampler
**Full view.** The unknowns are:
- the rival's 4 hand leaves: 24 iid uniform bells;
- the rival's silent leaves: iid uniform, or a coin flip for direction if the leaf came from the market;
- future chance.

None of these affects any observation until it is revealed, so independent uniform sampling is exact. Cost is about 30 RNG calls (~20 µs). The public substring index is shared across samples.

**Subset view** (present only, last 8k tokens, or a note):
1. Forgotten strikes are unknown.
2. Build a union-find over strike indices from remembered lines: echo lines equate a source range with known new bells; unmuffle lines and note entries fix values.
3. Draw remaining strikes uniformly.
4. Negative evidence ("No echo", "longest is exactly L") is enforced by local repair: re-check each remembered ring's result and resample only the forgotten strikes inside the offending source window, up to 3 tries.

This is exact for the equalities and approximate for the negatives.

Cost: rebuilding the hashed substring index (lengths 3–8) over 3,000 strikes is about 15k inserts, roughly 8 ms per sample. A forgetful player uses 8–16 samples per decision.

## Size estimate
- **Decisions:** 120 / 500 / 1,000 / 2,000 at loads 0–3.
- **Branching:** 24 options when a muffle token is free, 12 when not.
- **Action ids:** 24 (6 leaf slots × 2 directions × open/muffled).
- **Events per decision:** about 4 log lines plus 6 chance nodes.
- **Playout:** per turn, 6 strikes × ~6 rolling-hash inserts, ~40 lookups and 6 RNG calls, about 150 operations. A load-1 random playout takes roughly 20–30 ms in Python.

## Risks
1. **Packed-note summariser at load 1.** A ~3 bells/token code covers most of the peal, so the summary test may land near 0.60. Fixes: lengthen leaves to 8, or move to 16 bells, both of which raise the information in the history.
2. **Draw luck and greedy strength.** If tail exposure is weaker than expected, greedy echo-maximising may reach >35%. Fixes: steepen the 7+ value, add a third market leaf, tune Anticipation (for example +2) so muffling is a real strategic choice.
3. **Echo lines re-quote old content.** This gives the 8k-window player fragments of the deep peal. Echoes are sparse (one stretch each), but if the window test falls short, echo lines could cite the source index only, without the length.

## Mechanics tags
sequence echoes; substring matching against history; age-scaled scoring; late reference by chance citation; delayed reveal (muffle/unmuffle); tail control; open market denial; hand management; retrograde orientation; append-only shared stream
