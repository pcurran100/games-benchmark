# v0.2 plan: what is missing, what was measured, what to do next

*16 December 2026. Proposed by Claude. Branch `worktree-v02`. Updated 31 December 2026 with the lead's
decisions (see the end): membench is the memory track, targets 32k / 64k / 128k tokens, per-track scores plus
one aggregate, repaired opponent as default.*

## Short answer

1. **Play real models first.** No language model has yet finished a game in this benchmark. Everything
   below was measured with search players, so it shows what the games *can* measure, not what a model does.
2. **Fix measurement before adding many games.** With 4–8 games per cell only huge effects are visible in
   win rate. Per-move measures are far more sensitive, and v0.2 adds three.
3. **Split the benchmark into three tracks**, because no single game set tests everything: creative use of
   a book, learning over repeated games, and memory of a long game.
4. **Stronger opponents: yes, but better search, not trained networks.** The default opponent was weak
   because of a search setting that can be fixed cheaply.

## Your questions

### Are the games too short?
**For memory, yes. For creativity, no.** In the six v0.1 games measured, the history at the last move is only
about 500–950 tokens (characters / 4; a real tokenizer may give up to twice that). Rules and book are longer
than the history, so a compression method mostly compresses static text. The new long game, Glacier March,
reaches about 2,700 / 5,400 / 9,300 / 13,800 tokens of history at load levels 1–4 (SmolLM2 tokenizer). That is
still below our 16k target.

### Are we testing memory, or using it properly?
**Some v0.1 games do, some do not.** A search player with full memory played the same player with all
history forgotten (0.5 = memory is irrelevant):

| memory matters | no effect detected |
|---|---|
| Saros Seals 0.90, Silt & Stargazers 0.88, Ferryman's Assay 0.85, Monsoon Ropewalk 0.64 | Gaffer's Frontier 0.61, Slag Ledger 0.60, Mirror Locks 0.60, Turning Point 0.57, Tidepress 0.54, Meridian Ledger 0.53, Lamplight Ledger 0.52 |

(n = 40 each; Monsoon 60, Saros, Mirror, Turning Point and Lamplight 30. A true score of about 0.65 could be
missed in the right-hand column.) Long-game candidates: Firn Line 0.84, Lanternwalk 0.80, Waggle Toll 0.76,
Tollwater Delta 0.73; Monsoon Forwards 0.59 shows no clear effect.

Two design problems:
- **Unfair comparison in the v0.1 configs (fixed in the v0.2 ones).** The KV method compressed rules, book and
  history; the text method cut only book and history, and deleted the start of the book.
- **KV eviction is single-shot.** Each move is a fresh prompt, so the cache never grows over a game. A
  streaming conversation (one cache for the whole game) is needed to test accumulating eviction. Not built;
  it needs a GPU.

### Do games build on early strategy?
**Yes, early mistakes cost a lot, in every game, but usually less than later ones.** A search player that
plays randomly in one third of the game scores this against its normal self (0.5 = no cost; 40 games per cell):

| | early third | middle third | last third |
|---|---|---|---|
| average of 11 games | 0.21 | 0.14 | 0.17 |
| Saros Seals (the only game where early play clearly matters most) | 0.10 | 0.31 | 0.35 |
| Tidepress (early play matters least) | 0.39 | 0.40 | 0.36 |

This measures the cost of bad early play. It does not show that an early *strategy* pays off later, or that
multi-step plans exist: **that is still untested**. What is shown is that early *information* matters later: full
memory beats remembering only the last 16 log entries in Ferryman's Assay (0.85) and Firn Line (0.83), and the last
64 in Glacier March load 3 (0.70). No game carries
anything from one game to the next; match mode now adds that.

### Do we test learning rate?
**Not in v0.1; now possible.** In *match mode* a player meets the same opponent several times and can read
its earlier games; the control plays the same deals without them. This needs an opponent worth learning
about. Knowing exactly how the greedy opponent plays is worth +0.17 in Tidepress, +0.13 in Turning Point
and +0.13 in Slag Ledger (95% intervals above 0). In the other eight there is no clear gain, and in Meridian
Ledger the result was negative. So use Turning Point and Slag Ledger, and build more exploitable opponents.

### Do the games depend on creativity?
**They leave room for it, but the v0.1 score could not see it.** It counted the best move as
"conventional", so a novel move could at most tie. *Creativity v3* asks instead: when the advice is clearly
beatable, does the player find a clearly better move? With the greedy player as the advisor:

| player | finds a better move when one exists | average gain when it deviates |
|---|---|---|
| search (200 simulations) | 0.70 | +0.077 |
| greedy (imperfect copy of the advisor, because of ties) | 0.23 | +0.018 |
| random | 0.29 | −0.055 |

Better moves exist in about a third of positions. Limits: move values come from simulated play, so plans that
the simulation cannot see are undervalued, and near-threshold labels are noisy. Finding a better move is also
skill, not only creativity; the book and no-book conditions are what separate them.

### More strategy documents, of varying quality?
**Vary the quality, not the quantity.** All v0.1 books have one quality level. v0.2 adds *misleading* books:
the normal book with one or two rules replaced by false ones. A false rule is only used if following it was
measured to be costly (9 were tried, 4 accepted, with the acceptance rule set in advance):

| game | false rule | average cost per move | positions where it is costly |
|---|---|---|---|
| Turning Point | outer_after_collapse | 0.32 | 93% |
| Lamplight Ledger | drop_charter | 0.27 | 94% |
| Saros Seals | challenge_high | 0.26 | 89% |
| Saros Seals | colour_claims | 0.12 | 97% |

(The Turning Point rule was first rejected for too few positions, 12; the sample was enlarged to 72 for all
three Turning Point rules and only this one passed.) This directly measures whether a model, or a compressed
one, keeps trusting a wrong book. A *weak* (vague but true) book is the next variant; not built.

### Do we need trained opponents?
**Not yet.** The default opponent `gmcts:50` was too weak: a player that looks one move
ahead (greedy) beat or tied it in four games. The causes were cheap to fix: the search took its first guess
at each move from a single guess of the hidden cards, and trusted its move hints too little. With 8 guesses
and sharper hints (`gmcts:50:w8:t0.08`), at the same 50 simulations:

| 11 games, 40 games each | old | repaired |
|---|---|---|
| average score against greedy | 0.59 | **0.71** |
| repaired against old | | **0.61** (95% interval about 0.56–0.65) |

The setting was chosen on four of these games with other deals; the table uses fresh deals. It scores at least
0.60 against greedy in 10 games; Meridian Ledger (0.53) is still a near tie. The old figure comes from a separate
run. The ladder, the filters and the creativity reference still use the old search: re-running them is open.
Trained networks would need an observation encoding per game and retraining for every rule change, so they
only make sense after the game set is frozen. For *learning rate*, variety (opponents with a fixed, findable
weakness) matters more than strength.

### Do we just need more games?
**Not first.** The 11 games cover creativity. The gap is in long games: one exists. Add 3–4 long games from
the existing candidates (Firn Line, Lanternwalk, Tollwater Delta, Waggle Toll all depend on memory) before
designing new ones. Scaling to 40–60 stays deferred, as you decided.

## Glacier March, the first long game

Two players climb one hidden glacier over many rounds. What they learn about its ice stays useful for the whole
game, and announced quakes move the ice, so old facts must be updated, not just stored. (Search players, 60
simulations, 40 games per cell; 0.5 = no difference.)

| load | history tokens | full memory vs none | full memory vs last 64 log entries | search vs greedy | 200 vs 10 simulations |
|---|---|---|---|---|---|
| 1 | 2,700 | 0.86 | 0.50 | 0.55 | 0.63 |
| 2 | 5,400 | 0.98 | 0.60 | 0.70 | 0.48 |
| 3 | 9,300 | 1.00 | 0.70 | 0.65 | not run |
| 4 | 13,800 | not re-run | not re-run | not re-run | not run |

- **Good:** memory decides the game, and old facts appear to matter more as the load rises (0.50, 0.60, 0.70; only
  the last is clearly above 0.5).
- **Weak:** thinking longer does not clearly help. It tests memory, not deep planning, and would not pass the
  v0.1 skill filter as it stands.
- **Weak:** the second player has a small advantage (the first player won 45%, 46% and 43% at loads 1–3; 45% of 440 games
  together). Comparisons swap seats, so they stay fair.
- The first runs used a wrong score scale that made the search lose to greedy (0.13 at load 2). They were
  discarded and repeated, except load 4.

Because a wrong move can be *proved* to be a memory failure from the player's own log (using an edge it has
already seen to be hollow, or paying to learn something it already knows), the game gives a forgetting rate
without needing many games, broken down by how long ago the fact was shown.

## Statistical power

Games needed per condition for 80% power: 98 to see a win-rate change of 0.2, 392 for 0.1, 1,568 for 0.05
(69 / 275 / 1,098 if deals are paired with correlation 0.3). So win rate is a headline for large effects only;
conclusions about memory methods should rest on the per-move measures.

## Work order

| step | what | needs |
|---|---|---|
| 1 | Finish the v0.1 shakedown: a real model beats random and answers in a legal format | free Kaggle GPU (in progress, other session) |
| 2 | Run `configs/v02_creativity.yaml`, `v02_learning.yaml`, `v02_memory.yaml`, small first | same GPU |
| 3 | Keep only measures where a real model sits clearly between random and search | results of 2 |
| 4 | Streaming conversation protocol, so KV eviction accumulates over a game | GPU |
| 5 | Port 3–4 long games; forgetting errors for each | no GPU |
| 6 | Weak books; more exploitable opponents for learning | no GPU |
| 7 | Freeze v0.2, then consider scaling | your decision |

## Decisions (31 December 2026)

1. **Scores:** one score per track, normalised between random (0) and the search reference (1), plus an
   aggregate: the unweighted mean of the tracks with a bootstrap CI, always shown with the per-track scores.
   Memory methods are reported relative to full context at a stated compression level. Accepted for now.
2. **Default opponent:** the repaired search `gmcts:50:w8:t0.08`. The likely final form is an opponent ladder
   with stronger (possibly trained) opponents at the top. The ladder, filters and creativity reference are
   re-run with it.
3. **Long-game memory is part of v0.2** as its memory track (the membench work: `membench/`,
   `docs/membench/`). Targets: **32k / 64k / 128k tokens of real history**, relevant and hard to summarise,
   no filler. Glacier March (up to 13.8k) is a first step, not the target; this replaces the 16k target above.

## Learning track: scope (31 December 2026)

Learning in general, not only learning about one opponent: how quickly the model improves over repeated games
(score per game, games needed to reach a level, tokens spent), and whether memory methods help it learn with fewer
games or fewer tokens. Opponent exploitation (match mode) is one part. Every compression or eviction method is
compared with LLMLingua-2 and an LLM summary at the same compression level.

**Design (proposed by Claude, 31 Dec 2026; log: [logs/crealearn-games.md](logs/crealearn-games.md)).**
- **Matches** of K = 10 games of Slag Ledger, the same deals for every condition. Two parts: against greedy
  (a fixed habit worth +0.13 when known) and against a rotation of the repaired search and greedy (what carries
  over is then mostly about the game, not one opponent).
- **Measures** (`scbench/learning.py`), each paired with the no-memory control `nocarry` on the same deals, 95% CIs
  over matches: score per game index (learning curve); area under the curve (mean score over the match); slope per
  game; **games to level** (first game where the 3-game trailing mean reaches the control's mean + 0.1); **tokens
  to level** (prompt + output + memory-method + own-notes tokens up to that game). Per-move regret where novelty
  analysis exists. Game 1 carries nothing, so conditions should agree there (pairing check).
- **Conditions** (`configs/v02_learning.yaml`): no carried records; full records; records at 50% of the
  compressible context by LLMLingua-2 (pending, other branch), LLM summary and SnapKV (same level by
  construction: the `at_level` wrapper sets the text method's ratio so that 50% of everything before the current
  decision is kept, as a KV press with ratio 0.5 does); the model's own notebook (≤ 1,000 tokens, rewritten after
  each game).
- **Genuinely long:** a Slag Ledger record is ~5,000 Qwen2.5 tokens (measured), so carried records reach ~45k
  tokens at game 10 (prompts up to ~50k; YaRN factor 2 for every condition). No budgets on short contexts.
- **Cost (dry run, 2× T4):** ~124 h for the full config (4 matches × 2 opponent parts × 6 conditions), mostly
  re-reading the carried records at every move. **Prefix caching** (records are a fixed prefix within a game)
  would cut the long conditions ~5× (estimate: carry 37 h → 7 h), to roughly 35–40 h in total. Until then, run
  one opponent part first (~62 h) or build prefix caching.

## Not covered yet (integrate later)

Recorded on 31 December 2026; v0.2 stays focused, these come back later.

- **Weak books** (vague but true advice); only misleading books exist.
- **Learning rate beyond two games:** opponents with findable weaknesses in more games; games that get
  harder over time; escalating opponents across a match.
- **KV eviction that accumulates over a game:** the streaming conversation protocol (needs a GPU).
- **Interaction of memory methods with creativity and learning:** one shared set of memory methods run on
  all three tracks, so trade-offs between tracks can be seen.
- **Early strategy paying off later** (multi-step plans): only the cost of bad early play is measured.
- **Progressive revelation** (as a design axis) and **forced-reveal games** (may need a solved or trained
  reference player).
- **ideabench** (research-idea search over Kaggle corpora, branch `worktree-ideabench-design`).
- **Trained opponents** at the top of the ladder.
