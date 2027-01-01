# Quenchmark

## Pitch (2 sentences)
Two apprentices share one hearth: each loads secretly-targeted ingots into a row of slots and works the bellows, whose blast also heats the neighbouring slots. You score an ingot by quenching it at exactly its hidden target heat, while your rival tries to push it past that heat so it cracks.

## Components
- 36 ingot cards in four metals, nine of each. Tin has targets 2, 3, 4. Copper has 4, 5, 6. Silver has 6, 7, 8. Gold has 8, 9, 10. There are three copies of each target. The card back shows the metal; the face shows the target.
- A hearth of 7 slots in a row, each with a heat counter from 0 to 11.
- The Master's Ledger: per metal, one 3-point Mark and one 1-point Mark.
- 2 Tongs per player.
- A 60-turn Candle.
- Score track.

## Rules
**Setup.** Shuffle the ingots. Deal each player 3 cards as a hidden hand; hands stay sorted by metal, then target. Turn 3 cards face up as the Rack. The rest form the face-down Deck; the back of its top card is visible. Player A takes odd turns and B takes even turns. B starts with 1 point. Each player has 2 Tongs.

**Turn.** Take exactly one action. If none is legal, pass.
- **Load.** Choose a hand card, then an empty slot. The card goes face down in that slot as your piece, at heat 0. Then refill your hand: take one Rack card (refill the Rack from the Deck) or take the top Deck card. If both are empty, do not refill.
- **Bellows.** Choose an occupied slot. It gains +2 heat, and each occupied adjacent slot gains +1, whoever owns it. Next, check for cracks. Then, if you have a Tongs and own a piece within 1 of its target, you may spend a Tongs to Quench one of your pieces immediately.
- **Quench.** Choose one of your pieces and reveal it.

**Quench scoring.**
- *Exact* (heat = target): score the target, plus the highest Mark of that metal still in the Ledger.
- *Off by one* (heat = target ± 1): score half the target, rounded down.
- Otherwise: score 0.
- The card goes face up to the Scrap, and the slot's heat returns to 0.

**Crack.** A piece whose heat reaches target + 2 cracks at once. It is revealed and scrapped, its owner scores nothing, and the slot's heat returns to 0.

**Observations.** Each player sees:
- every hearth slot (owner, metal, heat);
- the Rack, the Scrap, the Deck size and the metal of its top card;
- the metals in the opponent's hand;
- both scores, the Ledger, and both players' Tongs;
- the targets of their own hand cards and their own pieces.

Every action, refill, reveal and crack is announced as one event line. Blind refills are announced by metal only.

**End.** The game ends after turn 60.
- Every piece still in the hearth is revealed, and its owner loses 2.
- A player who scored Exact quenches in all four metals gains +4 (Masterwork).
- Higher score wins. Ties go to the player with more Mark points, then to B.

## Hidden information and chance
- **Hidden from the opponent:** your hand targets and your loaded targets. Metals are always visible.
- **How it leaks:**
  - Survival gives a hard lower bound: an uncracked piece at heat h has a target of at least h − 1.
  - Quenches and cracks reveal cards outright.
  - Taking a Rack card publishes its exact target.
  - Behaviour leaks too: whom you heat, when you stop heating, and when you spend Tongs.
- **What chance does:** chance only shuffles the deck. It decides what each player knows and holds. Heat is deterministic and public, so winning comes from placement, tempo and inference.

## Why it is strategically deep
The central tension is **the exposure turn**. You cannot heat and quench in the same turn, except with your two Tongs. Whenever your own Bellows brings a piece to exactly its target, the rival moves next. Their +2 cracks the piece; their +1 on a neighbouring slot leaves it worth only half.

The rival does not know your target, though. You may have heated to target − 1 on purpose, so that their nudge completes your work. Each player therefore wants the *rival's* bellows to carry their pieces to target. That makes positioning on the 1-D hearth central:
- Neighbours share heat.
- End slots have only one neighbour.
- Clusters of your own pieces turn each of your blasts into two or three heat gains.

Attacks cost tempo, and counting decides whether they are worth it. Take a Gold at heat 8: it is target 8, 9 or 10. A +2 attack then cracks it, leaves it half value, or hands its owner a free Exact 10. Which result is likely depends on which Golds are already in the Scrap, in the Rack, or known to be in hands.

Four sub-skills combine:
- **Counting what is gone:** the odds of an attack.
- **Tempo:** avoid having two pieces at target at once, since you can quench only one per turn.
- **Denial:** cracks, and racing for the Marks.
- **Timing a switch:** stop loading big metals before the Candle ends; turn from building to spoiling; choose when to spend Tongs.

Each of these produces gains of several points.

## Competing plans and room for creativity
1. **Quick tin and copper.** Low targets, fast Exacts, and the 3-point Marks early. The exposure risk is small because the pieces are worth little.
2. **Gold kiln.** Golds in end slots with your own Silver beside them, so one blast heats both. Tongs are saved for the 9s and 10s.
3. **Parasite and saboteur.** Load cheap pieces next to the rival's high pieces, so your necessary bellows double as attacks. Counting tells you when to strike.
4. **Masterwork.** Use Rack picks to secure all four metals. This openly trades concealment for certainty.

**Typical open positions.**
- *Turn 31.* Your Silver sits at 6 (target 7) in slot 2, next to the rival's Copper at 3 in slot 3. You have two reasonable moves:
  - Bellows slot 1 (your Tin): Silver reaches 7 and is exposed, but the rival cannot tell 7 from 8.
  - Bellows slot 3: your Silver goes to 7, their Copper to 5, which might crack a 4.

  Each is about equally good. Loading a Gold into a far slot is a third reasonable plan. Bellows slot 2 is clearly bad, because it takes your Silver to 8.
- **Exits from an exact piece.** When your piece is exact and a rival piece sits next to it, the choices are: Quench now; spend a Tongs earlier; or leave it, betting that the rival's own needs will make them heat elsewhere.

**Where strong players deviate from obvious principles.**
- They deliberately leave a piece at exact when the rival's attack would also crack the rival's own neighbouring piece.
- They take a Rack Gold-10 purely to deny it.

## What a strategy book would say
1. **Never end a turn with a valuable piece at exact.**
   *Wrong when* every attack the rival has also heats their own near-target piece. Also wrong when they are short of turns before the Candle ends.
2. **Load in end slots, away from rival pieces.**
   *Wrong when* sitting beside a rival's hot Gold turns your routine bellows into a free attack.
3. **Race the 3-point Marks with Tin early.**
   *Wrong when* the rival's hand metals show no Tin. The Mark is then safe for later, and tempo is better spent on Gold.
4. **Draw blind to keep targets hidden.**
   *Wrong when* the Rack card is the last copy you need for Masterwork. Also wrong when it is a 10 the rival would otherwise take.
5. **Attack Gold at heat 8 only after counting the 8s and 9s that are gone.**
   *Wrong when* even gifting an Exact 10 costs the owner its Mark race or its Tongs.
6. **Stop loading Silver and Gold when fewer than about 10 turns remain.**
   *Wrong when* the new piece sits beside rival pieces that the rival must keep heating.
7. **Save Tongs for Gold.**
   *Wrong when* a Copper Exact decides a contested 3-point Mark, or when Masterwork hinges on it.

## Learnable structure and skill curve
**What a first-time player gets wrong, and what it costs.**
- Bellows their own piece straight to exact, then watches it crack or fall to half. Costs 4 to 9 points each time.
- Loads beside rival pieces and gifts them heat.
- Attacks Golds blindly and hands over Exact 10s.
- Lets two of their own pieces reach target in the same turn.
- Loads a Gold on turn 52 and takes the −2 penalty.
- Ends the game with unused Tongs.
- Takes Rack cards and so reveals targets.

**The lessons 3–10 games teach:**
- land your pieces at target − 1 and rely on the rival's heat;
- use clusters and end slots;
- count before attacking;
- stagger your quenches;
- make the endgame switch around turn 48–50;
- spend Tongs on high-value Exacts.

**Why they transfer.** These lessons depend on the fixed card list, the adjacency rule and the timing of the Candle. None of them depends on a particular deal.

**What a record shows.** A record (about 60 turns plus about 20 refills and reveals, each around 25 tokens, totalling roughly 2,500–3,000 tokens) makes each missing sub-skill visible:
- *Exposure:* "T23 A bellows s4: s4 Gold 7→9" followed by "T24 B bellows s4: s4 Gold(A) 9→11 CRACK target 9".
- *Endgame timing:* "END s6 Gold(A) unquenched −2".
- *Tongs timing:* "Tongs unused: A 2".
- *Counting:* an Exact 10 gifted by an attack.

**Why the rules alone do not give these away.** The rules never say that heating your own piece to exact is dangerous, or that neighbours are a weapon. These lessons emerge only from playing.

**How improvement is measured.**
- Score margin per game against a fixed IS-MCTS opponent over a series of 10 games.
- Games needed to reach a +0 margin.
- Tokens spent.
- Ablations with and without the carried records, and with records versus written notes.

## Exploitable opponent styles
- **Direct heater.** This script always bellows its own piece that is nearest to target, then quenches next turn. In its records, a direct bellows is almost always followed by an Exact quench. Exploit: after each of its direct bellows, answer with +2 on that slot. Expected gain is about +0.15 to +0.2 win rate.
- **Rack lover.** This script takes every Rack card of its leading metal, so its targets are mostly known. Exploit: precise cracks and denial picks.

## Reference player and the value of information
**Recommended player:** plain IS-MCTS with the exact constraint sampler below, plus an optional behaviour-aware reweighting. The reweighting resamples 8 worlds, weighting them by the assumption that the opponent quenches an exact piece about 80% of the time.

**Why search can credit information here.** All information arrives as a by-product of moves that have their own mechanical value: survival bounds, reveals, and Rack picks. Its value shows up in outcomes the search can see, namely cracks and whether an attack lands. Nothing is bought purely to see it.

**Main known blind spot.** Search will undervalue bluff-heating to target − 1. This is acceptable: it lowers search's strength somewhat, but its play is still sound.

## Tracks served
- **Learning: 4/5.** There are distinct, costly beginner errors, each visible as a single event line, and the lessons are independent of the deal.
- **Creativity: 3/5.** Four plans, and choices about adjacency and attacks, give genuinely open positions. Many turns are still forced quenches.
- **Memory: 1/5.** There is no natural long form; the game is a single short deal.

## Seat balance
A moves first into an empty hearth. B makes the last move of the game and starts with +1 point. The size of this bonus (komi) should be tuned in self-play to bring A's win rate within 40–60%. Seats alternate across a series. The tie-breaks are rarely reached, because scores of 30–60 points with odd, half-point quench values make exact ties uncommon.

## Why simple play loses
A greedy one-move player makes three systematic mistakes:
- It heats to exact because that maximises immediate expected value, and it cannot see the rival's reply.
- It quenches at half value instead of waiting.
- It ignores how heat spills onto neighbours.

Random and first-legal-move players crack their own pieces and pay end penalties. The exposure turn is exactly one reply deep, so depth of search pays immediately. We expect 1,000 simulations to clearly beat 10.

## Closest existing games and how this differs
- **Blackjack / Pontoon** (approach a threshold without busting). Here the owner *knows* their own threshold. The danger is the *rival* adding heat, and heat spills spatially between neighbours. There is no betting and no hitting from a deck.
- **Hock & Thaw** (a shared bust budget per lane). Here every piece has its own private threshold. Heat is spatial and spills over, and the rival's blasts are deliberate.
- **Bellpit Firing** (kilns, hidden cyclic schedules). Quenchmark has no schedule and no capture of pieces. Its core is a deterministic 1-D heat-spill row, the exposure turn, and inference from survival bounds.

Its core loop is not on the list of forbidden games.

## Determinization sampler
**Unknown cards:**
- the opponent's hand (metal known);
- the opponent's pieces (metal known, target ≥ heat − 1);
- the Deck top (metal known);
- the rest of the Deck (unknown).

**Per metal:**
1. Start from the remaining multiset of targets: 3 target types, at most 3 copies each.
2. Assign the known-metal positions sequentially.
3. At each position, choose target t with probability proportional to the number of valid completions, counted by memoized recursion over (position, remaining counts). There are at most about 10 positions and at most 64 count states.

The leftover cards of all metals are then shuffled into the unknown Deck positions. The result is exactly uniform given the hard constraints, with no rejection sampling. The optional behaviour reweighting is applied on top.

## Size estimate
- **Decisions per game:** about 60 turns, plus about 22 refills, about 22 slot choices and about 8 Tongs prompts. That is roughly 105 decisions per game, about 52 per player.
- **Branching:** at most 17 options at the top level; at most 7 for the slot choice, 4 for the refill, and 8 for Tongs.
- **Action ids:** load card (3), slot (7), bellows (7), quench (7), refill (4), Tongs decline (1). Total 29.
- **Playout:** integer arithmetic only, about 1–2 ms in Python.
- **Record:** about 2,500–3,000 tokens per game.

## Risks
1. **Attack strength is unknown.** Attacks could prove too strong, with exposure always punished, or too weak. Tuning knobs: the crack threshold (+2 versus +3), the number of Tongs, and the spill amount.
2. **The direct-heater habit may be too easy to exploit**, leaving a weak opponent pool.
3. **Forced quench turns may reduce the share of open positions** below 20%.
4. **The komi size is unknown** until self-play has been run.
5. **The full hearth (all 7 slots occupied)** could stall loading. If so, add a rule allowing a Quench at a loss.

## Mechanics tags
Hidden thresholds; spatial spill-over; push-your-luck sabotage; exposure tempo; card counting; race for Marks; endgame switch; one-shot resources (Tongs); deduction from survival bounds.
