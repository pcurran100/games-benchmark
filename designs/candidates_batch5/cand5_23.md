# Vizard Ball

## Pitch (2 sentences)
At a masked ball, both players and a crowd of Steward's footmen act through borrowed masks, and every move is logged without saying who made it. Players fight for majorities of roses in shared alcoves and pluck the oldest roses, while the Steward's guest book attributes random old moves, so the attribution of the whole history keeps being rewritten.

## Components
- **Alcoves:** A alcoves with public values. At load 1 there are 5, worth 3, 4, 5, 6 and 7. Each alcove holds a stack of identical, anonymous roses.
- **Masks:** M named masks (Heron, Fox, Lark, Hare, Owl, Stag, Swan, Wren, Lynx, Crane, Otter, Moth, Raven, Boar, Finch, Newt; then Kite, Mole, Ibis, Wolf; then Seal, Toad, Jay, Ram).
- **Patron cards:** one secret patron alcove per player.
- **Pockets:** each player keeps the roses they pluck face down.
- **The Steward:** a chance script of k footman lines per round.
- **The guest book:** a chance process that attributes old events.

## Rules
**Setup.** Shuffle the masks. Deal 3 masks privately to each player; the Steward holds the rest. Deal each player a secret patron alcove (uniform and independent). The game lasts R rounds.

**Round r** (both players act every round):
1. **Mask.** Chance privately hands each player one of their own masks at random: "R37: your mask is Heron."
2. **Choose.** Player 1, then Player 2, each pick one action in secret. Neither sees the other's choice.
   - **Lay@a:** put a rose on top of alcove a.
   - **Pluck@a:** remove the *oldest* rose at a into your pocket, face down. Only legal if a is non-empty.
   - **Glance@a:** privately learn who laid the oldest rose at a. Only legal if a is non-empty.
3. **Steward.** Chance writes k footman lines. Each line uses a mask that is, with probability 1−β, a uniform Steward-held mask, and otherwise a uniform mask from all M ("borrowed"). Footman verbs:
   - Lay@a: 25%.
   - Glance@a: 60%.
   - Change-hands: 15%. The named mask swaps holders with a uniformly random other mask. That second mask is never logged.
   - **Footmen never pluck.**
4. **Shuffle.** Each player's line is inserted at a uniformly random slot among the k+2 lines. Lines resolve in slot order and are logged anonymously: "R37.4 Heron lays at alcove 3." Your own line carries "(you)".
   - Your glance result is private: "R37.6 (you): oldest rose at alcove 3 is Player 2's."
   - A pluck or glance on a stack that has emptied fizzles, and this is logged.
   - Change-hands swaps take effect after all lines of the round, so the masks held are constant within a round.
   - If your mask moves, you privately see what you gave and what you received.
5. **Book.** Chance picks a uniformly random round at least 5 rounds old. The book logs two entries about it:
   - (a) the actor of a uniformly random line of that round: "Book: R12.7 was the Steward."
   - (b) the holder of a uniformly random mask at that round: "Book: at R12, Owl was with Player 2."

**End.** After round R:
- **Alcoves:** the player with more of their *own* standing roses at an alcove scores its value. The value is doubled for that player's patron alcove. Ties score nothing.
- **Pockets:** are turned over. Each plucked opponent rose scores +1, each own rose −1, each Steward rose 0.
- **Winner:** the higher total wins. If totals tie, the player with more standing roses wins; otherwise the game is a draw.

**Visible position** (all the table shows):
- the round number;
- each alcove's value and stack *height*;
- your current masks and your mask this round;
- your patron alcove;
- your pocket *count*.

**Not shown:**
- who laid any standing rose, or the order of layers in a stack;
- any past line, book entry or glance result;
- your own past actions;
- the opponent's masks, patron alcove or pocket contents.

## Load parameter
| load | R | M | A | k | decisions | lines/round | tokens/round | history at last decision |
|---|---|---|---|---|---|---|---|---|
| 0 | 50 | 12 | 4 | 8 | 100 | ~14 | ~180 | ~9k |
| 1 | 150 | 16 | 5 | 12 | 300 | ~18 | ~234 | ~35k |
| 2 | 240 | 20 | 6 | 14 | 480 | ~20 | ~260 | ~62k |
| 3 | 440 | 24 | 7 | 16 | 880 | ~22 | ~286 | ~126k |

**Lines per round at load 1:**
- 14 action lines;
- 1 private mask line;
- 2 book entries;
- about 0.6 glance results and 0.3 private hand changes.

That is about 18 lines. Each is a word-based line of about 13 tokens (mask names are words; numbers are only round, slot and alcove). This gives 18 × 13 ≈ 234 tokens per round, and 150 × 234 ≈ 35k tokens.

There are 2 decisions per round, so about 117 tokens of log per decision.

**What grows with load:**
- more rounds on the same evolving mask network;
- more masks, which enlarges the hidden holder state;
- more alcoves;
- deeper stacks, so the roses at the front come from further back.

## Hidden information and chance
**Hidden items:**
- each player's mask set over time;
- the actor of every anonymous line, and therefore the layer of every standing rose;
- each player's patron alcove;
- pocket contents;
- each player's private glance results;
- the unlogged partner of each Change-hands.

**What chance decides:**
- which mask you wear each round;
- the footman lines;
- slot order;
- the book entries.

Footman roses count for nobody and footmen never pluck. So chance almost only decides *what players know*; scores move only through player choices.

**Re-observation is capped:**
- a given line's actor is book-revealed with probability about 1/14 per book visit to its round, which is about 7% over a whole load-1 game;
- a given round-mask holder fact is revealed with probability about 6%;
- a rose's layer is otherwise seen only by a glance, and only once it has reached the front of its stack.

## Why it is strategically deep
- **Lay vs pluck.** A lay adds +1 to a majority. A pluck of an opponent rose swings 2, but it is wasted on a footman rose and costs 2 on your own. Every pluck is also self-attributing: footmen never pluck, so the opponent learns that mask was yours at that round.
- **The cost of a pluck lands later.** That attribution sharpens the opponent's beliefs about your nearby lines, and it marks your roses as targets when they later reach a front.
- **Glance is tempo spent on certainty.** It makes no rose, but it is anonymous because footmen glance constantly.
- **Placement and timing.** Early roses become front roses and get plucked. Late roses are safe but leave little time to react. Alcoves with deep footman fronts shelter your roses.
- **Allocation under uncertainty.** You must concentrate on swing alcoves, avoid over-winning, and guard your patron alcove without revealing it.
- **Viable plans:**
  - *harvester*: glance and pluck the opponent's early fronts;
  - *bricklayer*: late lays in sheltered alcoves;
  - *patron rush*;
  - *ghost*: never pluck, deny all hard attribution.

## What a player must remember
| Fact | Appears | Used | Cost if forgotten |
|---|---|---|---|
| Your own lays: alcove, round, position in stack | every round | to the end; front roses of round r are plucked about 60–100 rounds (14–23k tokens) later | You misjudge your own majorities. You pluck your own roses (−2). |
| Mask, verb and alcove of every non-own line | every round | whenever a book entry, glance or pluck later attributes that round, at any delay | You cannot re-attribute. |
| Change-hands chain (named mask, round, your private swaps) | about 1.8 per round | to map any holder entry back and forth to the rounds around it | Holder entries become useless. |
| Book entries | 2 per round | repeatedly: each constrains all lines of its round and the mask chain near it | Attributions are lost. |
| Your glance results | about 0.3 per round | until that rose is plucked, plus the round attribution they imply | Plucks become blind. |
| Opponent plucks (mask, round) | occasional | the whole game, as a pin on the opponent's mask set | A propagation anchor is lost. |

The position shows only stack heights. None of the facts above can be rebuilt from the last 8k tokens, which is about 34 rounds. In the last third of the game, fronts hold roses from rounds 20–80.

## Late-reference mechanism
Every round the book reaches back to a **uniformly random old round**:
- it names the actor of a random line (identified only by round and slot), and
- the holder of a random mask at that time.

When a line is logged, nobody can know whether its round will ever be audited, which slot will be chosen, or whether its roses will still stand near a front by then.

One attribution propagates through two hard constraints:
- **exactly one opponent line per round**, which re-labels the other 13 lines;
- **the opponent's line must use a mask in their set**, which flows through the Change-hands chain to neighbouring rounds.

Using an entry like "Book: R12.7 was Player 2" requires the raw round-12 lines and the swaps around them.

## Sufficient statistic and the 1,000-token note
The minimal decision-sufficient summary is the per-round factor graph of an HMM over the opponent's mask set:
- the per-round mask-activity counts and verb and alcove of each line, about 14 lines × 3 tokens;
- named swaps with rounds;
- all hard pins (book entries, glances, plucks);
- the stack-order index of each standing rose, mapped to its line.

At load 1:
- about 150 rounds × about 45 tokens of line content ≈ 6.7k;
- swaps ≈ 1.1k;
- pins ≈ 1.5k;
- even aggressively compressed, this exceeds 5k tokens.

It is **not** a current-state table. Future book entries re-weight past rounds, and smoothing needs the per-round likelihoods. The current filter vector (286 numbers) cannot absorb a later reveal about round 12. The summary grows linearly: about 9k at load 2 and about 17k at load 3.

**Best 1,000-token note** (kept by urgency):
- your own rose positions near each front and your per-alcove counts, about 250 tokens;
- the next about 6 front roses per alcove with P(opponent) and the round of each, about 200 tokens;
- expected opponent counts with spread per alcove, about 60 tokens;
- the top states of the current mask-set posterior, about 80 tokens;
- resolved attributions not yet at a front, about 400 tokens.

**What it drops:**
- the per-round candidate structure;
- the swap chain;
- activity counts.

So later book entries can only be used when they hit a stored rose exactly. Front predictions also degrade as plucks advance past the stored six.

**Expected cost of the note:** worse pluck targeting, at about 0.3 extra wasted or self plucks per 10 rounds, and misread swing alcoves late in the game. Estimated full-memory win rate is 62–68%.

**A printed "memory aids" table** of current marginals (own counts, front P(opponent)) is close to this note. It is good for about 20 rounds, then goes stale. That is honest, and it is the main risk.

## Memory value under a uniform opponent model
All memory value comes from hard constraints:
- the slot structure ("exactly one line is Player 2's");
- mask membership, with the activity likelihood depending on the borrow rate β;
- footmen never plucking;
- book actor and holder entries;
- your own glance results and private hand changes.

The opponent's choices are treated as uniform over their 15 actions. Nothing relies on reading intent.

## Seat balance
- Both players choose every round without seeing each other, and slots are random. There is no first-mover or last-mover edge.
- Chance treats both players identically, so komi is 0.
- The only asymmetry is the decision order inside OpenSpiel, and it carries no information.
- Tie-breaks are by standing roses, and draws are rare because values are distinct and the patron alcove is doubled.

## Why simple play loses
- **Greedy** (always lay where the expected majority gain is largest) never plucks and never glances. Search harvests its exposed early fronts at a 2-point swing each. Greedy also over-commits to alcoves the opponent's patron alcove lets them win anyway.
- **Random** plucks its own roses and footman roses, and spreads its lays thin.
- **First-legal** lays only at alcove 1, so it wins at most one alcove.
- **Deep search** balances shelter, tempo and information cost.

## Closest existing games and how this differs
**Published games:**
- *Mascarade*: secretly swapped roles, with claims and challenges. Vizard Ball has no claims; masks are only the attribution channel.
- *El Grande*'s Castillo: hidden majority placement. Here placements are anonymous rather than hidden.
- *Mr. Jack*: shared anonymous figures.

None of them has anonymous logs among a stochastic crowd, retroactive attribution, or plucking the oldest roses.

**Benchmark games:**
- *Hagmoss*: anonymous footprints rebuilt into walks. Here there are no walks or caches; attribution comes from slot exclusivity and mask chains.
- *Sealwheel Quay*: no cipher or key.
- *Turncoat Chancery*: unmasking there is by player choice and mandates; here chance audits random lines.
- *Long Bore Post*: Vizard Ball has oldest-first stacks, but they are shared majority areas, not personal collection tubes.
- *Spurious Hands*: shares random old references, but its core is provenance judgement.

Pluck is the only choice that reveals anything (an occasional, self-chosen reveal). This is not a forced-reveal game.

## Determinization sampler
**State.** The hidden state is the opponent's mask set S_r, one of C(M−3, 3) states (286 at load 1, 1,330 at load 3). Steward holdings are the complement of S_r and your own masks.

**Transitions.**
- Logged Change-hands on X: if X is in S, then S becomes S−X+Y with Y uniform over the eligible masks. Sparse, at most 12 successors.
- If the swap involved your mask, your private line fixes the partner.

**Emissions per round.**
- The product of footman mask likelihoods, which depends only on the count of lines whose mask is in S (computed from a state-by-mask incidence matrix times per-round mask counts).
- Times the sum over candidate lines ℓ with mask in S of P_opp(ℓ)/P_footman(ℓ).
- Hard pins (book entries, glances, plucks) zero out inconsistent states or lines.

**Procedure.**
- Forward messages are cached incrementally, about 11k operations per round.
- One sample takes three steps:
  1. backward-sample the path of S;
  2. per round, sample which candidate line is the opponent's (a categorical draw);
  3. sample the opponent's patron alcove uniformly.
- Everything else (the opponent's pocket, their glance results, stack layers) is then derived deterministically.
- Cost is about 1.5 ms per sample at load 1 and about 8 ms at load 3 (numpy).

**Subset views.**
- Forgotten rounds use the average transition kernel and a flat emission.
- Forgotten roses' layers are sampled from base rates, conditioned on the current stack heights and on any facts kept in the note.
- Present-only view: S is uniform and all layers come from base rates.

## Size estimate
- **Decisions:** 100 / 300 / 480 / 880 per game at load 0 / 1 / 2 / 3.
- **Branching:** 12–21 actions (3 verbs × A alcoves), with 24 distinct player action ids at most.
- **Chance:** about 26 chance nodes per round, each with at most 24 outcomes (mask, verb, slot, book).
- **Events:** about 9 logged lines per decision.
- **Playout speed:** about 4k chance nodes plus 300 decisions per load-1 playout, about 25–35 ms in plain Python. Speed-ups: incremental stacks as deques, and footman lines generated directly in slot order.

## Risks
1. **The note may be too good.** Front-of-stack marginals plus own counts might capture most of the value. The borrow rate β and the book frequency must be tuned so that full history attributes about 60% of opponent lines with confidence of at least 0.8 by the end, while a note manages less than 30%.
2. **Lay dominance.** If plucks rarely hit opponent roses, the game collapses to allocation. Tune the footman lay rate (25%) so that about 40% of front roses belong to players.
3. **Wrong ambiguity regime.** Attribution may end up almost certain, which makes the note sufficient, or hopeless, which removes memory value. β and the Change-hands rate set this and need simulation.

## Mechanics tags
anonymous actions, later attribution, hidden mask network, area majority, oldest-first plucking, retroactive audit, HMM inference, simultaneous turns
