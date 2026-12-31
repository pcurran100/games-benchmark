# scbench v0.2: Batch 4 Review (30 designs)

## Calibration notes

Before scoring, three points shaped every memory-track judgement below.

1. **A useful hidden world that is a current-state table repeats Glacier March.** Queue contents, recipe tables, ring bits and convoy contents are all tables of this kind. A printed memory aid captures them, however large the history behind them.
2. **Our search players will not show soft behavioural evidence.** Many designs rest summary resistance on "the opponent's choices in context". The reference samplers draw opponent moves under a uniform (or near-uniform) policy prior, so this edge will not appear in (g), (h) or the note/aid comparison. It counts only if the design's own sampler carries a behaviour likelihood.
3. **Summary resistance comes from late references to arbitrary old raw events.** The strongest designs have chance or the opponent later point at an old event that must be re-read: registry verdicts on archived lots, unsealed noise slips for a random old season, scribes turning at hidden times. A design is weakest when the decision-relevant statistic can be maintained incrementally.

A cross-cutting concern: in several designs the core skill is **concealment** (hiding lies, stashes, deficits or bundles). IS-MCTS tends to assume that hidden things are found. It may therefore play the honest or low-concealment strategy. That collapses the game into a state where the remembered evidence never matters, and (g) fails.

## Score table

LR = memory_long_range, SR = summary_resistance, LF = length_feasible, CR = creativity_room, EH = exploit_headroom, Impl = implementable, NBR = needs_better_reference. A dash means the score does not apply to that track.

| id | name | track | orig | depth | LR | SR | LF | CR | EH | Impl | risk flags | NBR | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01 | Seedline | mem | 4 | 4 | 4 | 4 | 4 | 3 | – | 3 | speed, sampler, a, h | no | REVISE |
| 02 | Sealwheel Quay | mem | 3 | 3 | 4 | 2 | 4 | 2 | – | 3 | summary, g, b | no | REJECT |
| 03 | Lamproom Inquest | mem | 3 | 3 | 4 | 3 | 4 | 3 | – | 3 | c, sampler, summary, g | yes | REVISE |
| 04 | Long Bore Post | mem | 3 | 3 | 5 | 2 | 4 | 3 | – | 5 | summary, b | no | REJECT |
| 05 | Weighbridge Night | mem | 4 | 3 | 3 | 3 | 4 | 3 | – | 4 | h, summary, b | no | REVISE |
| 06 | Muslin Wheel | mem | 3 | 3 | 4 | 2 | 3 | 2 | – | 3 | summary, sampler, b | no | REJECT |
| 07 | Slackwater Timetable | mem | 3 | 3 | 4 | 2 | 4 | 3 | – | 4 | summary, a, b | no | REJECT |
| 08 | Canker & Comb | mem | 4 | 3 | 3 | 3 | 4 | 3 | – | 3 | h, sampler, speed, a | no | REVISE |
| 09 | Tell Season | mem | 4 | 4 | 4 | 2 | 4 | 4 | – | 4 | summary, g | yes | REJECT (memory); see cross-track |
| 10 | Bonded Relay | mem | 4 | 3 | 3 | 3 | 4 | 3 | – | 3 | summary, b, sampler | no | REVISE |
| 11 | Writ & Tithe | mem | 2 | 3 | 4 | 3 | 4 | 3 | – | 4 | summary, g | yes | REJECT |
| 12 | Hagmoss | mem | 4 | 4 | 4 | 3 | 4 | 4 | – | 4 | h, c | yes | REVISE |
| 13 | Millrace Writs | mem | 3 | 3 | 4 | 2 | 4 | 3 | – | 4 | summary, b | no | REJECT |
| 14 | Turncoat Annals | mem | 3 | 3 | 5 | 4 | 4 | 3 | – | 3 | sampler, speed | no | REVISE |
| 15 | Belated Salon | mem | 4 | 3 | 4 | 2 | 4 | 4 | – | 3 | summary, b | no | REJECT (memory) |
| 16 | Lantern Cant | mem | 4 | 3 | 4 | 3 | 4 | 3 | – | 3 | sampler, g, summary | yes | REVISE |
| 17 | Hearsay Hustings | mem | 5 | 3 | 3 | 3 | 3 | 3 | – | 3 | e, summary, a | no | REVISE |
| 18 | Turncoat Chancery | mem | 4 | 4 | 4 | 3 | 4 | 3 | – | 3 | summary, g, c | yes | REVISE |
| 19 | Leat Assize | mem | 4 | 3 | 5 | 4 | 4 | 3 | – | 3 | g, sampler, speed | yes | REVISE |
| 20 | Bellpit Firing | mem | 4 | 3 | 3 | 2 | 4 | 3 | – | 4 | summary, a | no | REJECT |
| 21 | Chartwire | mem | 4 | 3 | 4 | 4 | 4 | 3 | – | 3 | sampler, g, a | yes | REVISE |
| 22 | Harbour Cant | mem | 4 | 3 | 4 | 3 | 4 | 3 | – | 4 | h, summary | no | REVISE |
| 23 | Dead Letter Rack | mem | 3 | 3 | 4 | 2 | 4 | 3 | – | 4 | summary, b | no | REJECT |
| 24 | Spurious Hands | mem | 4 | 3 | 4 | 4 | 4 | 3 | – | 4 | a, f, b | no | REVISE |
| 25 | Night Dial | cre | 3 | 4 | – | – | – | 4 | 3 | 5 | e, c | no | ACCEPT |
| 26 | Crevasse & Splay | cre | 4 | 3 | – | – | – | 3 | 2 | 4 | b, f, d | no | REVISE |
| 27 | Catchnet | cre | 4 | 4 | – | – | – | 4 | 3 | 5 | c, d | yes | ACCEPT |
| 28 | Heartnote | cre | 3 | 3 | – | – | – | 4 | 2 | 5 | b, e | no | ACCEPT |
| 29 | Fogbar Pilots | learn | 3 | 3 | – | – | – | 3 | 4 | 5 | c, b | yes | ACCEPT |
| 30 | Floodbell | learn | 3 | 3 | – | – | – | 3 | 4 | 5 | c, b | yes | REVISE |

## Notes per design

**01 Seedline.** Closest published games: Genotype, breeding simulators.
- **New:** deduction over a growing, inbred, shared pedigree. A delivery's meets/fails line moves a whole clan jointly, which is genuine joint state that marginals cannot hold.
- **Main risk:** per-season trials re-announce a latent locus for every living plant. That feeds recency and weakens (h). The loopy-pedigree Gibbs sampler (~5 ms per determinization) also threatens speed.
- **Revise:**
  - Drop the per-season trials; latent loci are shown only at debut and through deliveries.
  - Forbid parent×offspring crosses so loop cutsets stay small.

**02 Sealwheel Quay.** Closest published games: Decrypto, Enigma-style puzzles, El Grande majorities.
- Memory here is "store ciphertext until the key arrives". Once decoded, the relevant state is a small per-(port, kind) total table.
- The designer concedes the note keeps 80–90% at load 1 and that the memory aid equals the history. The resistance is volume only.
- **Reject:** SR 2.

**03 Lamproom Inquest.** Closest: Cheat / I Doubt It, Sheriff of Nottingham, and benchmark games Saros Seals / Tidewatch Manifest.
- **New:** custody intervals across recycled cards, plus coroner pair-facts that link pages far apart.
- **Main risk:** the core skill is lying where the opponent cannot connect evidence, which is concealment that IS-MCTS undervalues. Eight witnesses a night also risk making every lie provable.
- **Revise:**
  - Cut witnesses to about 4, mostly pair and source facts.
  - Score unchallenged testimony only at the Final Sitting, so prosecution evidence must be carried the whole game.

**04 Long Bore Post.** Closest: coin-row games, Patchwork's market, Homing Season (benchmark).
- A clean, exactly-sampled "remember what went into the tubes" game.
- Its useful memory is a per-slot contents table (~1.3k tokens at load 1). That is exactly the Glacier March failure, and the designer admits it.
- **Reject for memory.** It would make a good calibration/control game for the memory-aid baseline.

**05 Weighbridge Night.** Closest: Amidakuji, shell games, Mr. Jack.
- **New:** a partially observed sorting network with hidden-weight comparators, plus an exact vectorised per-row hypothesis sampler.
- **Main risk:** the slip-to-exit delay is only ~13k tokens at load 1, barely past the 8k window. Two crier statements per action may collapse rows quickly.
- **Revise:**
  - Cut to 1 crier statement per action.
  - Raise D at load 1 to about 20 rows, giving a delay of ≥20k tokens.

**06 Muslin Wheel.** Closest: Alchemists, Zendo, Mastermind.
- The persistent recipe world is a small table: wool cells fit in a note, as the designer admits.
- Silk composite constraints are the only resistant part, and search will struggle to use them.
- **Reject:** SR 2.

**07 Slackwater Timetable.** Closest: Patchwork's ring, Homing Season.
- Dual-period pairing of convoys is clever, but the memory is a convoy-contents state table, which a printed aid captures.
- The blind first lap adds luck.
- **Reject:** SR 2, and it shares a core loop with 04.

**08 Canker & Comb.** Closest: Pandemic, Minesweeper, Silt & Stargazers (benchmark).
- **New:** hidden values evolve under public threshold dynamics, so a wither re-interprets old window counts.
- **Main risk:** the persistent hidden content is mostly one strain bit per tree, and two gusts per turn let recency re-estimate rot bands. A forgetful redraw of opponent actions forces a full trajectory rebuild, which hurts speed.
- **Revise:**
  - Use one coarser gust per turn.
  - Make strain observable only while sporing, so strain facts are rare and old.

**09 Tell Season.** Closest: Mamma Mia!, Focus/DVONN stack control.
- A strong game with hidden ownership of LIFO segments, a Forecast calendar and bluffing with eras.
- For memory, the hard value is a stack diagram (≈1k tokens at load 1). The rest is behavioural inference that uniform samplers ignore.
- **Reject for memory.** A short version (S=4, ~40 rounds) is promising for creativity or learning; burial habits are fully revealed at digs.

**10 Bonded Relay.** Closest: shell game, Mascarade, pickup-and-delivery games.
- **New:** stale customs glimpses combined with secret partial swaps along a clocked conveyor, with openings back-propagating through exchange chains.
- **Main risk:** an exact inner-road check every turn makes contents near-public. The Yard seal/flush endgame may degenerate into parity races.
- **Revise:**
  - Make inner checks sign-only beyond station S/3.
  - Make Flush automatic on intake, removing a degenerate decision.

**11 Writ & Tithe.** Closest: Sheriff of Nottingham, Monsoon Forwards / Tidewatch Manifest (benchmark).
- "Sign a public contract, fill it secretly, audit later" duplicates Monsoon Forwards' core loop.
- The lying economy is also concealment-centred.
- **Reject:** originality 2.

**12 Hagmoss.** Closest: Fury of Dracula, Letters from Whitechapel, Scotland Yard, Battleship.
- **New:** symmetric hidden movement over anonymous, overwritable, round-stamped trails, with stashes whose very existence is masked. Per-walker-night FFBS gives an exact sampler.
- **Main risk:** two fog lifts per round may localise walkers within the night. Hiding stashes is concealment that search undervalues.
- **Revise:**
  - Use one fog lift per round.
  - Show stamps older than the current night only as "old tracks", so old-night reconstruction must come from memory.

**13 Millrace Writs.** Closest: Stockpile, cut-and-choose.
- Per-harvest-group residual sums are independent and incrementally maintainable. The designer admits a printed table captures most.
- **Reject:** SR 2.

**14 Turncoat Annals.** Closest: Timeline, Wreck Almanac (benchmark), Cryptid.
- **New:** sources turn to a consistent forgery at hidden times, so a letter's truth depends on when it was written. A shift in a turning window forces raw letters to be re-read, which is "poisoned transitivity". This is the best re-interpretation mechanism in the batch.
- **Main risk:** the multimodal annealed MCMC sampler (~0.5 s warm-up per decision) threatens both speed and determinization quality. The core also borders on Wreck Almanac.
- **Revise:** simplify the world so the sampler becomes near-exact.
  - Give independent years per event instead of the exact two-per-year constraint.
  - Use a coarse turning-phase grid.
  - Allow at most one forged year per event.
  - Then sample by turning-phase enumeration plus per-event conditionals.

**15 Belated Salon.** Closest: Canvas, Isle of Skye, Modern Art.
- Retroactive era judging is original. But the decision-relevant memory is a portfolio count table that is computable at hang time, so it is capturable.
- **Reject for memory.** A 6–8 season version could suit creativity.

**16 Lantern Cant.** Closest: Decrypto, El Grande's castillo, Mastermind.
- **New:** an arithmetic cipher on a ring whose signals have permanent hidden majority effects. A hidden rekeying swap retroactively re-segments old hoists.
- **Main risks:**
  - The leak rate needs careful calibration.
  - The branching particle filter (21× per retrim) can degenerate.
  - Choosing low-leak pairs is concealment.
- **Revise:**
  - Make retrims public in which pair was swapped but not the values, so the sampler stays tractable.
  - Tune lookout width so an untouched key cracks about once a season.

**17 Hearsay Hustings.** Closest: Twilight Struggle / El Grande, Pandemic.
- The most original mechanism in the batch (provenance-tracked relay with grudges).
- Almost everything is public, and prior seasons are fully revealed. The hidden information is ≤8 current-season cards, so (e) may fail. The memory is a huge public state that a complete aid prints.
- **Revise:**
  - Keep tale contents hidden until each matter's next airing; do not reveal them at season end.
  - Reduce Fate noise.

**18 Turncoat Chancery.** Closest: Ticket to Ride tickets, hidden-agenda games, Sheriff.
- **New:** situational, time-varying mandates, where loyalty is a function of the context at each choice. That is exactly "soft evidence meaningful only with its situation".
- **Main risk:** the memory value lives in behaviour likelihoods, so (g) depends on the sampler's behaviour model being decent. A per-cable code nearly fits at load 1.
- **Revise:**
  - Make the softmax behaviour likelihood mandatory in the reference sampler.
  - Add a second situational type keyed to past state (e.g., "House that rose most in the last 10 rounds") so context cannot be flag-compressed.

**19 Leat Assize.** Closest: Sheriff of Nottingham, Avenhaus inspection games, The Resistance.
- **New:** chance unseals the noise slips of a random old season, so any of ~384 raw gauge lines can become decisive later. This gives genuine unknown relevance and the strongest structural summary resistance.
- **Main risk:** if search judges borrowing too dangerous, it plays honestly, nobody runs deficits, and memory stops mattering. A sampler with particles, DP and Gibbs is heavy.
- **Revise:**
  - Make deficits structurally common: rights expire each season unless used, so drawing ahead of licence is routine.
  - Give petitions a non-zero partial payoff for small deficits, so that "honest" is not an equilibrium.

**20 Bellpit Firing.** Closest: Tzolk'in, Homing Season, Viticulture aging.
- The hidden world is about 40 ring bits at load 1, which is a small table. Tampering adds little beyond the marginals.
- **Reject:** SR 2.

**21 Chartwire.** Closest: Cryptid, Figgie, Sheriff.
- **New:** couriers are exposed later, so hundreds of raw clauses must be un-mixed. Trio/order clauses couple sites, and charters return to regions about 17k tokens later.
- **Main risk:** doctoring and planted misbeliefs are signalling that IS-MCTS cannot model. Sampler mixing under many doctoring choices is a concern.
- **Revise:** drop doctored resale, or keep only truthful resale. That keeps the core as provenance plus courier exposure over a drifting world.

**22 Harbour Cant.** Closest: Decrypto, Cryptid, Samurai-style majorities.
- **New:** opponent crates are recorded only as two-word disjunctions over a lexicon that later drifts, and customs reveals propagate through whole epochs.
- **Main risk:** the lexicon may settle quickly from visits and gossip, so recency suffices. A crate-candidate list fits in a note at load 1.
- **Revise:**
  - Use V=2 visits per tide.
  - Make rebirths more frequent than swaps, so 2–4 words are always uncertain and old-epoch clauses keep mattering.

**23 Dead Letter Rack.** Closest: Old Maid, Gin Rummy discard tracking.
- The dominant memory is the deterministic rack queue ledger, a state table again. Town-local sum constraints are small.
- **Reject:** SR 2, and it shares a loop with 04.

**24 Spurious Hands.** Closest: Cryptid / Search for Planet X, Modern Art theme.
- **New:** the registry later names an arbitrary archived lot. A verdict is useless unless its old chain is remembered, so relevance is unknown when the chain appears. Threshold-in-time semantics also re-interpret era-stamped answers.
- **Main risks:**
  - Most decisions are Passes, so skill is concentrated in few decisions (f, b).
  - The end-of-game vault reveal adds variance.
- **Revise:**
  - Raise the purse to about 18 per era and cut N_e by roughly 20%.
  - Raise the past-lot share of registry announcements to 80%.

**25 Night Dial (creativity).** Closest: Lost Cities, Race for the Galaxy, Meridian Ledger (benchmark: secret filing).
- **New:** each card has three routes coupled through chair results that resize the opponent's log bonuses, and logging is timed against a public dial.
- **Main risk:** logs are mostly inferable from their slot round, which weakens (e).
- The strategy book with exceptions is good, and the design is very implementable.
- **Accept**, watching e and c.

**26 Crevasse & Splay (creativity).** Closest: Downfall of Pompeii, Stratego, Tigris & Euphrates.
- **New:** a deterministic flood cascade where holding redirects water and flooding improves land.
- **Main risks:** only ~55 decisions (f, d), and greedy sea-ward claiming may keep pace (b).
- **Revise:**
  - Give 3 actions per round.
  - Make spill control the decision that matters by doubling the crest inflow.

**27 Catchnet (creativity).** Closest: Colt Express, Tokaido / Formula D speed rules, Sushi Go triangular scoring.
- **New:** your Run sets the window in which the opponent's hidden pouch is tested, so movement is a shared timing instrument.
- **Main risk:** search tends to assume pouches are dodged perfectly, which undervalues bundling.
- **Accept**, constraining setup to exactly 2 hotspots as the designer proposes.

**28 Heartnote (creativity).** Closest: Sagrada, Ticket to Ride, Sushi Go.
- **New:** overlapping recipes on shared 5/3/1 ladders, where claiming a private accord publishes it. The +2 holder bonus creates a "double then reveal" tension.
- **Main risk:** greedy immediate claiming may be near-right (b).
- **Accept**, with a self-play check on greedy.

**29 Fogbar Pilots (learning).** Closest: Liar's Dice (split hidden sum), blackjack / Price Is Right, Can't Stop.
- **New:** a jointly hidden target contested spatially, with fuel and foul carry-over. Every tide fully reveals tiles, so habits ("stops at 1+t", "bluffs packet runs") are directly readable in records.
- **Main risk:** movement bluffing needs a better reference than IS-MCTS.
- **Accept.**

**30 Floodbell (learning).** Closest: Survive: Escape from Atlantis, Geister, Stratego.
- **New:** a capacity funnel, Snares as blockers, and a Ring that ends the phase. Climb-order habits are readable in records.
- **Main risk:** the 7 setup decisions are pure concealment, which IS-MCTS treats as near-indifferent. Its Geister lineage is close.
- **Revise:** deal values randomly, so the exploitable habits are climb, guard and Ring patterns rather than assignment. Tune North's last-move edge.

## Rankings

### 1. Memory track
Order is by expected chance of passing all memory filters while resisting summary:

1. **24 Spurious Hands**: unknown-relevance registry, tractable SAT/Gibbs sampler.
2. **19 Leat Assize**: random old-season unsealing; strongest raw-evidence dependence. It needs the anti-honesty fix.
3. **01 Seedline**: genuine joint pedigree state. It needs trials removed and the speed work.
4. **14 Turncoat Annals**: best re-interpretation mechanism, but the sampler must be simplified first.
5. **12 Hagmoss**: exact FFBS, long-delayed seasoned stashes.
6. **22 Harbour Cant**: drifting lexicon with disjunctive crate records.
7. **05 Weighbridge Night**: exact sampler; needs longer delay and fewer clues.
8. **21 Chartwire**: strong summary resistance, but needs the doctoring removed.
9. 18 Turncoat Chancery
10. 16 Lantern Cant (same loop family as 22)
11. 03 Lamproom Inquest
12. 10 Bonded Relay
13. 08 Canker & Comb
14. 17 Hearsay Hustings

**Recommended first (7, one per core loop):** 24, 19, 01, 14, 12, 22, 05.

Chartwire (21) is the first alternate if 14's simplified sampler fails. 14 and 24 are both "time-dependent truth" deduction. Their loops differ (drafting and claim racing versus buy/strike/audit economics), but do not implement both if the team wants maximal diversity; in that case prefer 24.

### 2. Creativity and learning
- **Creativity:** 27 Catchnet > 25 Night Dial > 28 Heartnote > 26 Crevasse & Splay. Implement 27 and 25; implement 26 after its revision.
- **Learning:** 29 Fogbar Pilots > 30 Floodbell. Implement 29. Floodbell needs random value dealing first.

## Cross-track suggestions
- **09 Tell Season**, short (S=4, ~40 rounds): strong creativity and learning candidate. Bury/bluff habits are fully revealed at digs.
- **15 Belated Salon**, short: creativity candidate (portfolio versus prospective seating).
- **04 Long Bore Post**: keep as a memory-track control. It is a pure memory game that a printed aid should solve, which is useful for validating the aid baseline itself.
- **29 Fogbar Pilots**: also a reasonable creativity candidate (lane allocation, packet versus farm).
- **27 Catchnet**: some learning value. Dodge and bundle habits show in drop counts.
- **30 Floodbell**: fits creativity if the learning headroom proves small.

## Patterns
1. **State-table memory, again.** Nine designs (02, 04, 06, 07, 13, 20, 23, and partly 09 and 15) make the useful memory a current-state table. Examples: queue/tube contents, recipe or ring tables, residual sums, portfolio counts. Designers correctly admit that a printed aid captures it. This is the Glacier March failure, repeated.
2. **Soft-evidence claims that search will not measure.** Most "hard to summarise" arguments end on "opponent choices in context". Reference samplers use uniform policy priors, so this edge is invisible to (g), (h) and the aid comparison. Only 18 and 24 build it into their samplers.
3. **Concealment-centred skill.** Designs 03, 09, 11, 12, 16, 19 and 21 make hiding, lying or borrowing central. IS-MCTS tends to play honestly, which can remove the very evidence that memory was meant to track.
4. **Load-1 weakness.** Nearly every design concedes the note nearly fits at load 1 and relies on loads 2–3.
5. **High per-turn re-observation.** Trials, two crier statements, two gusts, exact checks and two fog lifts let recency rebuild the state.
6. **Heavy samplers.** MCMC, particle filters and loopy Gibbs threaten playout and determinization budgets.
7. **Loop duplication.** 11 overlaps Monsoon Forwards, 14 borders Wreck Almanac, and 04/07/23 all build on Homing Season-style recycling.

**What the next designer prompt should require:**
- **Sufficient statistic in tokens.** State the minimal decision-sufficient statistic at each load, in tokens. Show it exceeds about 3k tokens at load 1 *and* is not a current-state table maintainable incrementally.
- **A late-reference mechanism.** Include a mechanism by which chance or rules later refer to an arbitrary old raw event that cannot be compressed at the time it is written. Registry and unsealing are the models to follow.
- **Memory value under a uniform policy.** Show memory value survives with a uniform opponent policy; behavioural evidence counts only if the sampler models it.
- **No concealment-only equilibrium.** Forbid designs where an honest or no-concealment strategy makes remembered evidence irrelevant.
- **Cap re-observation.** Limit per-turn public re-observation of persistent hidden state.
- **Exact samplers.** Prefer exact, forward-filtering or factorised samplers, and give measured cost per determinization.
- **Check against existing loops.** Check the core loop explicitly against the full existing-game list, including Homing Season, Monsoon Forwards and Wreck Almanac.

```json
{"candidates": [
{"id": "cand4_01", "name": "Seedline", "track": "memory", "closest_known": "Genotype: A Mendelian Genetics Game; breeding simulators", "originality": 4, "depth": 4, "memory_long_range": 4, "summary_resistance": 4, "length_feasible": 4, "creativity_room": 3, "exploit_headroom": "n/a", "implementable": 3, "risk_flags": ["speed", "sampler", "a", "h"], "needs_better_reference": "no", "verdict": "REVISE", "revision": "Remove per-season trials (latent loci only at debut and via deliveries); forbid parent x offspring crosses to bound loop cutsets.", "one_line": "Breeders cross plants from a shared, growing pedigree and fill genotype orders by deducing hidden alleles from scattered phenotype and delivery results."},
{"id": "cand4_02", "name": "Sealwheel Quay", "track": "memory", "closest_known": "Decrypto; Enigma puzzles; El Grande-style majorities", "originality": 3, "depth": 3, "memory_long_range": 4, "summary_resistance": 2, "length_feasible": 4, "creativity_room": 2, "exploit_headroom": "n/a", "implementable": 3, "risk_flags": ["summary", "g", "b"], "needs_better_reference": "no", "verdict": "REJECT", "revision": "", "one_line": "Clerks route crates to ports under a rotor cipher whose key is archived much later, contesting hidden delivery majorities."},
{"id": "cand4_03", "name": "Lamproom Inquest", "track": "memory", "closest_known": "Cheat/I Doubt It; Sheriff of Nottingham; Saros Seals/Tidewatch Manifest", "originality": 3, "depth": 3, "memory_long_range": 4, "summary_resistance": 3, "length_feasible": 4, "creativity_room": 3, "exploit_headroom": "n/a", "implementable": 3, "risk_flags": ["c", "sampler", "summary", "g"], "needs_better_reference": "yes (core skill is lying where evidence cannot connect; concealment undervalued by IS-MCTS)", "verdict": "REVISE", "revision": "Cut witnesses to ~4 per night, mostly pair/source facts; score unchallenged testimony only after the Final Sitting.", "one_line": "Keepers log face-down cards with free testimony that coroner facts and custody timelines can later prove false at scheduled challenges."},
{"id": "cand4_04", "name": "Long Bore Post", "track": "memory", "closest_known": "Coin-row games; Patchwork market; Homing Season", "originality": 3, "depth": 3, "memory_long_range": 5, "summary_resistance": 2, "length_feasible": 4, "creativity_room": 3, "exploit_headroom": "n/a", "implementable": 5, "risk_flags": ["summary", "b"], "needs_better_reference": "no", "verdict": "REJECT", "revision": "Keep as a memory-aid control game.", "one_line": "Players push capsules into long hidden FIFO tubes and collect whatever was inserted hundreds of turns earlier."},
{"id": "cand4_05", "name": "Weighbridge Night", "track": "memory", "closest_known": "Amidakuji; shell games; Mr. Jack", "originality": 4, "depth": 3, "memory_long_range": 3, "summary_resistance": 3, "length_feasible": 4, "creativity_room": 3, "exploit_headroom": "n/a", "implementable": 4, "risk_flags": ["h", "summary", "b"], "needs_better_reference": "no", "verdict": "REVISE", "revision": "One crier statement per action; raise D at load 1 to ~20 rows so slip-to-exit delay is >=20k tokens.", "one_line": "Porters set public swap and hidden-weight comparator junctions on rows of identical crates and track their own crates to their stalls."},
{"id": "cand4_06", "name": "Muslin Wheel", "track": "memory", "closest_known": "Alchemists; Zendo; Mastermind", "originality": 3, "depth": 3, "memory_long_range": 4, "summary_resistance": 2, "length_feasible": 3, "creativity_room": 2, "exploit_headroom": "n/a", "implementable": 3, "risk_flags": ["summary", "sampler", "b"], "needs_better_reference": "no", "verdict": "REJECT", "revision": "", "one_line": "Dyers privately experiment on a ring of vats with hidden seasonal hue permutations and race to fill colour orders."},
{"id": "cand4_07", "name": "Slackwater Timetable", "track": "memory", "closest_known": "Patchwork ring market; Homing Season", "originality": 3, "depth": 3, "memory_long_range": 4, "summary_resistance": 2, "length_feasible": 4, "creativity_room": 3, "exploit_headroom": "n/a", "implementable": 4, "risk_flags": ["summary", "a", "b"], "needs_better_reference": "no", "verdict": "REJECT", "revision": "", "one_line": "Two hidden ferry queues with different periods recycle forever while players plant ferries and book tides they remember as rich."},
{"id": "cand4_08", "name": "Canker & Comb", "track": "memory", "closest_known": "Pandemic; Minesweeper; Silt & Stargazers", "originality": 4, "depth": 3, "memory_long_range": 3, "summary_resistance": 3, "length_feasible": 4, "creativity_room": 3, "exploit_headroom": "n/a", "implementable": 3, "risk_flags": ["h", "sampler", "speed", "a"], "needs_better_reference": "no", "verdict": "REVISE", "revision": "One coarser gust per turn; strain observable only while sporing so strain facts are rare and old.", "one_line": "Beekeepers harvest and tend an orchard whose hidden rot and strains evolve by public rules, projecting old window counts forward."},
{"id": "cand4_09", "name": "Tell Season", "track": "memory", "closest_known": "Mamma Mia!; Focus/DVONN", "originality": 4, "depth": 4, "memory_long_range": 4, "summary_resistance": 2, "length_feasible": 4, "creativity_room": 4, "exploit_headroom": "n/a", "implementable": 4, "risk_flags": ["summary", "g"], "needs_better_reference": "yes (hidden seal ownership and era bluffing are concealment)", "verdict": "REJECT", "revision": "Consider a short version for creativity/learning.", "one_line": "Archaeologists bury finds on shared stacks where a hidden Seal claims every later layer above it until a calendar digs the site."},
{"id": "cand4_10", "name": "Bonded Relay", "track": "memory", "closest_known": "Shell game; Mascarade; pickup-and-delivery games", "originality": 4, "depth": 3, "memory_long_range": 3, "summary_resistance": 3, "length_feasible": 4, "creativity_room": 3, "exploit_headroom": "n/a", "implementable": 3, "risk_flags": ["summary", "b", "sampler"], "needs_better_reference": "no", "verdict": "REVISE", "revision": "Make inner customs checks sign-only beyond station S/3; make Flush automatic on intake.", "one_line": "Hidden-value crates crawl along a clocked road, glimpsed by customs and secretly tampered with, before a sealing race at the Yard."},
{"id": "cand4_11", "name": "Writ & Tithe", "track": "memory", "closest_known": "Sheriff of Nottingham; Monsoon Forwards; Tidewatch Manifest", "originality": 2, "depth": 3, "memory_long_range": 4, "summary_resistance": 3, "length_feasible": 4, "creativity_room": 3, "exploit_headroom": "n/a", "implementable": 4, "risk_flags": ["summary", "g"], "needs_better_reference": "yes (lying economy is concealment)", "verdict": "REJECT", "revision": "", "one_line": "Factors sign public crate contracts, fill them secretly, and audit each other's old crates from reconstructed goods flows."},
{"id": "cand4_12", "name": "Hagmoss", "track": "memory", "closest_known": "Fury of Dracula; Letters from Whitechapel; Scotland Yard; Battleship", "originality": 4, "depth": 4, "memory_long_range": 4, "summary_resistance": 3, "length_feasible": 4, "creativity_room": 4, "exploit_headroom": "n/a", "implementable": 4, "risk_flags": ["h", "c"], "needs_better_reference": "yes (hiding stashes is concealment)", "verdict": "REVISE", "revision": "One fog lift per round; show previous-night stamps only as 'old tracks'.", "one_line": "Two hidden poaching gangs cache pelts on a moor and raid each other's caches by reconstructing walks from anonymous, overwritten footprints."},
{"id": "cand4_13", "name": "Millrace Writs", "track": "memory", "closest_known": "Stockpile; cut-and-choose", "originality": 3, "depth": 3, "memory_long_range": 4, "summary_resistance": 2, "length_feasible": 4, "creativity_room": 3, "exploit_headroom": "n/a", "implementable": 4, "risk_flags": ["summary", "b"], "needs_better_reference": "no", "verdict": "REJECT", "revision": "", "one_line": "Players price cut-and-choose forward writs on hidden sacks flowing through silos of different lengths, using old sum reports."},
{"id": "cand4_14", "name": "Turncoat Annals", "track": "memory", "closest_known": "Timeline; Wreck Almanac; Cryptid", "originality": 3, "depth": 3, "memory_long_range": 5, "summary_resistance": 4, "length_feasible": 4, "creativity_room": 3, "exploit_headroom": "n/a", "implementable": 3, "risk_flags": ["sampler", "speed"], "needs_better_reference": "no", "verdict": "REVISE", "revision": "Simplify the world for a near-exact sampler: independent event years, coarse turning-phase grid, at most one forged year per event; sample by phase enumeration plus per-event conditionals.", "one_line": "Archivists draft relational letters from scribes who secretly turn to a consistent forgery mid-game and race to date events across editions."},
{"id": "cand4_15", "name": "Belated Salon", "track": "memory", "closest_known": "Canvas; Isle of Skye; Modern Art", "originality": 4, "depth": 3, "memory_long_range": 4, "summary_resistance": 2, "length_feasible": 4, "creativity_room": 4, "exploit_headroom": "n/a", "implementable": 3, "risk_flags": ["summary", "b"], "needs_better_reference": "no", "verdict": "REJECT", "revision": "Short version may suit creativity.", "one_line": "Curators layer paintings on shared walls while secretly seating critics who judge a chosen past epoch of the hanging history."},
{"id": "cand4_16", "name": "Lantern Cant", "track": "memory", "closest_known": "Decrypto; El Grande castillo; Mastermind", "originality": 4, "depth": 3, "memory_long_range": 4, "summary_resistance": 3, "length_feasible": 4, "creativity_room": 3, "exploit_headroom": "n/a", "implementable": 3, "risk_flags": ["sampler", "g", "summary"], "needs_better_reference": "yes (choosing low-leak signals is concealment)", "verdict": "REVISE", "revision": "Announce which pair a retrim swapped (not values) to bound particle branching; tune lookout width so an untouched key cracks about once per season.", "one_line": "Smugglers land hidden crates in coves via signals under a secret arithmetic key that the rival cutter gradually decodes."},
{"id": "cand4_17", "name": "Hearsay Hustings", "track": "memory", "closest_known": "Twilight Struggle; El Grande; Pandemic", "originality": 5, "depth": 3, "memory_long_range": 3, "summary_resistance": 3, "length_feasible": 3, "creativity_room": 3, "exploit_headroom": "n/a", "implementable": 3, "risk_flags": ["e", "summary", "a"], "needs_better_reference": "no", "verdict": "REVISE", "revision": "Keep tale contents hidden until the matter's next airing instead of revealing at season end; reduce Fate meeting noise.", "one_line": "Candidates plant tales and slurs that relay through a village network, with votes depending on who told whom, in what order, and whom villagers distrust."},
{"id": "cand4_18", "name": "Turncoat Chancery", "track": "memory", "closest_known": "Ticket to Ride tickets; hidden-agenda games; Sheriff", "originality": 4, "depth": 4, "memory_long_range": 4, "summary_resistance": 3, "length_feasible": 4, "creativity_room": 3, "exploit_headroom": "n/a", "implementable": 3, "risk_flags": ["summary", "g", "c"], "needs_better_reference": "yes (ghost/cover play is concealment)", "verdict": "REVISE", "revision": "Make the behaviour-likelihood importance resampling mandatory in the sampler; add a situational mandate keyed to recent history so context cannot be flag-compressed.", "one_line": "Spymasters endorse petitions under secret, changing, often situational mandates and later unmask the opponent's old cables."},
{"id": "cand4_19", "name": "Leat Assize", "track": "memory", "closest_known": "Sheriff of Nottingham; Avenhaus inspection games; The Resistance", "originality": 4, "depth": 3, "memory_long_range": 5, "summary_resistance": 4, "length_feasible": 4, "creativity_room": 3, "exploit_headroom": "n/a", "implementable": 3, "risk_flags": ["g", "sampler", "speed"], "needs_better_reference": "yes (borrowing is concealment; search may play honestly)", "verdict": "REVISE", "revision": "Make deficits structurally routine (unused rights expire each season) and give petitions partial payoff for small deficits so honesty is not an equilibrium.", "one_line": "Millers dig or draw from hidden shared leats watched by noisy pair gauges whose old noise slips are later unsealed to support petitions against deficits."},
{"id": "cand4_20", "name": "Bellpit Firing", "track": "memory", "closest_known": "Tzolk'in; Homing Season; Viticulture aging", "originality": 4, "depth": 3, "memory_long_range": 3, "summary_resistance": 2, "length_feasible": 4, "creativity_room": 3, "exploit_headroom": "n/a", "implementable": 4, "risk_flags": ["summary", "a"], "needs_better_reference": "no", "verdict": "REJECT", "revision": "", "one_line": "Founders pour hidden-cure bells into kilns on hidden, tamperable cyclic firing schedules and time strikes to lift or capture them."},
{"id": "cand4_21", "name": "Chartwire", "track": "memory", "closest_known": "Cryptid; Figgie; Sheriff of Nottingham", "originality": 4, "depth": 3, "memory_long_range": 4, "summary_resistance": 4, "length_feasible": 4, "creativity_room": 3, "exploit_headroom": "n/a", "implementable": 3, "risk_flags": ["sampler", "g", "a"], "needs_better_reference": "yes (doctoring and planted misbeliefs are signalling)", "verdict": "REVISE", "revision": "Remove doctored resale (truthful resale only) so the core is provenance plus courier exposure over a drifting world.", "one_line": "Brokers buy, resell and audit survey dossiers from partly crooked couriers, then price land contracts with take-or-give quotes."},
{"id": "cand4_22", "name": "Harbour Cant", "track": "memory", "closest_known": "Decrypto; Cryptid; Samurai/Medici majorities", "originality": 4, "depth": 3, "memory_long_range": 4, "summary_resistance": 3, "length_feasible": 4, "creativity_room": 3, "exploit_headroom": "n/a", "implementable": 4, "risk_flags": ["h", "summary"], "needs_better_reference": "no", "verdict": "REVISE", "revision": "Lower public visits to 2 per tide and make rebirths more frequent than swaps so 2-4 words stay uncertain and old-epoch clauses keep mattering.", "one_line": "Traders deliver hidden goods to stalls named in a drifting pidgin lexicon, inferring meanings and the rival's cargo majorities from market traffic."},
{"id": "cand4_23", "name": "Dead Letter Rack", "track": "memory", "closest_known": "Old Maid; Gin Rummy discard tracking", "originality": 3, "depth": 3, "memory_long_range": 4, "summary_resistance": 2, "length_feasible": 4, "creativity_room": 3, "exploit_headroom": "n/a", "implementable": 4, "risk_flags": ["summary", "b"], "needs_better_reference": "no", "verdict": "REJECT", "revision": "", "one_line": "Players force-exchange sealed letters and bury them in a deterministic rack queue while a coach delivers one town per round."},
{"id": "cand4_24", "name": "Spurious Hands", "track": "memory", "closest_known": "Cryptid; The Search for Planet X; Modern Art theme", "originality": 4, "depth": 3, "memory_long_range": 4, "summary_resistance": 4, "length_feasible": 4, "creativity_room": 3, "exploit_headroom": "n/a", "implementable": 4, "risk_flags": ["a", "f", "b"], "needs_better_reference": "no", "verdict": "REVISE", "revision": "Raise purse to ~18 per era and cut lots per era ~20% so fewer decisions are trivial passes; raise registry past-lot share to 80%.", "one_line": "Auction-house players judge provenance chains against a hidden ledger of forgery dates, with later registry verdicts naming long-archived lots."},
{"id": "cand4_25", "name": "Night Dial", "track": "creativity", "closest_known": "Lost Cities; Race for the Galaxy; Meridian Ledger", "originality": 3, "depth": 4, "memory_long_range": "n/a", "summary_resistance": "n/a", "length_feasible": "n/a", "creativity_room": 4, "exploit_headroom": 3, "implementable": 5, "risk_flags": ["e", "c"], "needs_better_reference": "no", "verdict": "ACCEPT", "revision": "", "one_line": "Observatories turn star cards into public instruments, secret dial-timed journal logs or hidden patron commissions."},
{"id": "cand4_26", "name": "Crevasse & Splay", "track": "creativity", "closest_known": "Downfall of Pompeii; Stratego; Tigris & Euphrates", "originality": 4, "depth": 3, "memory_long_range": "n/a", "summary_resistance": "n/a", "length_feasible": "n/a", "creativity_room": 3, "exploit_headroom": 2, "implementable": 4, "risk_flags": ["b", "f", "d"], "needs_better_reference": "no", "verdict": "REVISE", "revision": "Three actions per round; double crest inflow so spill control decides more positions.", "one_line": "Farmers claim delta plots and hide levees of unknown height while a deterministic flood cascade redirects water and deposits silt."},
{"id": "cand4_27", "name": "Catchnet", "track": "creativity", "closest_known": "Colt Express; Tokaido/Formula D speed rules; Sushi Go", "originality": 4, "depth": 4, "memory_long_range": "n/a", "summary_resistance": "n/a", "length_feasible": "n/a", "creativity_room": 4, "exploit_headroom": 3, "implementable": 5, "risk_flags": ["c", "d"], "needs_better_reference": "yes (search assumes hidden pouches are dodged, undervaluing bundles)", "verdict": "ACCEPT", "revision": "", "one_line": "Sorters hang hidden letter pouches that drop wherever the opponent stops a shared mail train, so each move sets the rival's delivery window."},
{"id": "cand4_28", "name": "Heartnote", "track": "creativity", "closest_known": "Sagrada; Ticket to Ride; Sushi Go", "originality": 3, "depth": 3, "memory_long_range": "n/a", "summary_resistance": "n/a", "length_feasible": "n/a", "creativity_room": 4, "exploit_headroom": 2, "implementable": 5, "risk_flags": ["b", "e"], "needs_better_reference": "no", "verdict": "ACCEPT", "revision": "", "one_line": "Perfumers layer drafted vials into flacons and claim overlapping public or secret accords on shared decaying ladders."},
{"id": "cand4_29", "name": "Fogbar Pilots", "track": "learning", "closest_known": "Liar's Dice; blackjack/Price Is Right; Can't Stop", "originality": 3, "depth": 3, "memory_long_range": "n/a", "summary_resistance": "n/a", "length_feasible": "n/a", "creativity_room": 3, "exploit_headroom": 4, "implementable": 5, "risk_flags": ["c", "b"], "needs_better_reference": "yes (bluffing by movement)", "verdict": "ACCEPT", "revision": "", "one_line": "Pilot cutters push through fog toward ships whose depth is the sum of both players' hidden tiles, and the deepest cutter not overshooting wins the fee."},
{"id": "cand4_30", "name": "Floodbell", "track": "learning", "closest_known": "Survive: Escape from Atlantis; Geister; Stratego", "originality": 3, "depth": 3, "memory_long_range": "n/a", "summary_resistance": "n/a", "length_feasible": "n/a", "creativity_room": 3, "exploit_headroom": 4, "implementable": 5, "risk_flags": ["c", "b"], "needs_better_reference": "yes (self-assigned hidden values and bait placement are concealment)", "verdict": "REVISE", "revision": "Deal relic values randomly so the exploitable habits are climb/guard/ring patterns; tune North's last-move edge.", "one_line": "Players haul secretly valued relics up a narrowing flooding tower while a Ringer raids or guards, with snares punishing raids."}
],
"memory_ranked": ["cand4_24", "cand4_19", "cand4_01", "cand4_14", "cand4_12", "cand4_22", "cand4_05", "cand4_21", "cand4_18", "cand4_16", "cand4_03", "cand4_10", "cand4_08", "cand4_17"],
"memory_recommended": ["cand4_24", "cand4_19", "cand4_01", "cand4_14", "cand4_12", "cand4_22", "cand4_05"],
"creativity_ranked": ["cand4_27", "cand4_25", "cand4_28", "cand4_26"],
"learning_ranked": ["cand4_29", "cand4_30"],
"other_recommended": ["cand4_27", "cand4_25", "cand4_29"],
"patterns": "Most rejected memory designs make the useful memory a current-state table (queue contents, recipes, ring bits, residual sums, portfolio counts), repeating Glacier March. Summary-resistance claims lean on contextual opponent behaviour that uniform-prior IS-MCTS samplers ignore. Concealment-centred skill risks an honest search equilibrium that removes the evidence memory should track. Load 1 is conceded as note-compressible almost everywhere. Per-turn re-observation is high, samplers are heavy, and some core loops duplicate Monsoon Forwards, Wreck Almanac and Homing Season. The next prompt should require: the minimal decision-sufficient statistic in tokens per load, shown not to be an incrementally maintainable state table; a mechanism by which chance later references arbitrary old raw events; memory value demonstrable under a uniform opponent policy unless the sampler models behaviour; no concealment-only equilibrium; capped re-observation; exact or factorised samplers with measured cost; and an explicit check against the existing-game list."}
```
