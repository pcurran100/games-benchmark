# Hoardwrit

## Pitch (2 sentences)
Guild merchants buy market wares by showing coins from hand. The coins are kept, the opponent pockets any overpayment as change, and wares are sealed face-down into strongboxes that a random docket opens later. At random times the Assize recalls an arbitrary old turn of yours and asks whether you were secretly holding a bigger coin of some guild than the largest one you showed, so every payment you make sets your past exposure and the evidence your rival can later combine.

## Components
- Deck: G guilds × values 1–12. Guilds are Salt, Wool, Iron, Wine, Silk, Tin and Amber, and G depends on load. The guild is printed on the card back.
- Stock: face-down; the guild on its top back is visible. Market: 5 face-up cards.
- Two strongboxes: rows of face-down slots labelled by turn and letter (57A, 57B, 57C). Nobody may look inside a slot, the owner included.
- Score track. Player 2 starts with komi of 2.5 points.

## Rules
**Setup.** Shuffle the deck into the stock. Deal 4 cards to each hand; opponents see each other's backs. Deal 5 cards face-up to the market. Turns are numbered 1…T and alternate, Player 1 first.

**A turn** (A is active, B is the opponent):
1. **Toll.** Choose a market card X and a payment.
   - The payment is a set of hand cards with total ≥ value(X), containing at least one card of X's guild.
   - It must be minimal: removing any card makes it invalid.
   - The payment cards are revealed by name and then returned to hand.
   - A scores value(X). B scores the change, i.e. the total minus value(X).
   - **cap** = the highest revealed value. A takes X, and the market refills from the stock.
   - *Destitute:* if no payment exists, A reveals the whole hand, takes nothing, and cap = 12.
2. **Draw.** A draws two cards from the stock (their backs are public).
3. **Seal.** A chooses exactly three hand cards not revealed this turn (Destitute: seal down to 4).
   - A card of value ≤ cap goes face-down into a new slot (tA, tB, tC).
   - A card above cap is shown face-up and shuffled into the stock.
   - A's hand returns to 4.
4. **Docket.** Open two random face-down slots of A that are at least 4 turns old (fewer if fewer exist). Then keep opening random ones until the stock holds at least 8 cards. Each opened card is announced and shuffled into the stock.
5. **Writ.** Chance offers two distinct past turns of B, each at least 6 turns old, drawn uniformly. A either passes or names one offered turn and one guild.
   - Let H be B's hand at that turn's payment, minus the cards B revealed in it.
   - If H held a card of the named guild above that turn's cap, the highest such card E is announced and A scores value(E) − cap.
   - A (turn, guild) pair can succeed only once; a repeat counts as a failure.
   - On a failure B scores 3.

**Observations.** Each event is one line:
- payments (cards named) and drafts, with the change;
- draw backs, seal backs and slot labels, and face-up identities;
- market refills and docket openings (slot and card);
- writ offers, indictments and outcomes (E or "none").

Each player also sees the faces of their own draws.

**End.** After turn T the higher score wins (komi rules out ties). Cards left in hands and slots score nothing.

## Load parameter
| load | G (cards) | T turns | decisions (3/turn) | tokens/turn | history at last decision |
|---|---|---|---|---|---|
| 0 | 4 (48) | 48 | 144 | ~175 | ~8k |
| 1 | 5 (60) | 176 | 528 | ~180 | ~32k |
| 2 | 6 (72) | 352 | 1,056 | ~182 | ~64k |
| 3 | 7 (84) | 680 | 2,040 | ~188 (3-digit turns) | ~128k |

Each turn has 3 decisions: toll, seal and writ. A pass is a decision too.

**Lines per turn**, in readable words:

| Line | Tokens |
|---|---|
| Payment/draft line, ~2.5 cards | ~26 |
| Draws | ~15 |
| Refill | ~11 |
| Seals (3 backs/labels, sometimes a face-up identity) | ~26 |
| Docket openings, ~2.4 × 15 | ~36 |
| Writ offer (two turns) | ~17 |
| Indictment | ~16 |
| Outcome | ~18 |
| **Total** | **~180 (~60 per decision)** |

What grows with load:
- the number of cards, each with a custody timeline;
- the pool of indictable turns, since offers are uniform over the whole past (at load 3, up to ~340 opponent turns back);
- the number of closed slots (the stock floor is fixed, so the slots hold about 60% of the deck).

## Hidden information and chance
**Hidden:**
- each hand's faces (the backs are public);
- the contents of every strongbox, including your own;
- the stock order.

**Chance:**
- deck draws, which decide who holds which identity;
- docket openings, which decide which exits become public and when;
- writ offers, which decide which old turn is examined.

None of these awards points directly. Points come only from drafts, change and writs that the players choose. Luck mainly shapes what can be proven.

## Why it is strategically deep
- **Showman.** Overpay to include your highest coin. This gives zero writ liability and a high cap, so your seals can go face-down, but it feeds your rival change.
- **Hoarder.** Pay minimally and keep big coins hidden, betting that the rival cannot prove you held them.
- **Laundering.** Seal hoarded coins face-down at once on high-cap turns, so their exit times surface only when the docket picks the slot, often late or never.
- **Market tempo.** Draft expensive cards (points, and a chance to show high coins), or take the card the rival can afford, possibly forcing them Destitute.
- **Prosecution.** Pick the offered turn and guild with the best expected excess, and weigh it against the 3-point penalty for a failure.

The key tension is change now versus liability later. Liability is worth only P(offered) × P(provable) × excess, so the right overpay depends on what the rival can deduce. That in turn depends on exactly which of your coins have public entry and exit times.

## What a player must remember
| Fact | Logged | Used | Cost of forgetting |
|---|---|---|---|
| Opponent's payment at each turn (cards, hence cap) | every turn | at a writ on that turn; mean offer age ≈ T/2 ≈ 88 turns ≈ 16k tokens at load 1 | blind indictments, about −3 per failure |
| Draft events (a public identity entering a hand) | once | proves that a card was held from then on | lost certain wins |
| Opponent blind-draw guild/time sequence | every turn | narrows *when* a later-seen card was acquired | wider candidate windows |
| Seal labels, guilds, caps | every turn | an opened slot dates the card's exit; the cap bounds its value | mis-dated exits |
| Docket openings (card, slot) | random, any time later | close custody intervals retroactively for every earlier turn | missed new proofs |
| Writ outcomes and used (turn, guild) pairs | per writ | pins identities in the past; avoids repeat failures | −3 each |
| Own custody history (which coins you hid on which cheap turns) | every turn | choosing whether revealing a coin now proves your past | self-incrimination |

**The position does NOT show:**
- past payments, caps or change;
- which cards were drafted when, or the guilds of past draws;
- labels and contents of opened slots;
- writ outcomes and used (turn, guild) pairs;
- your own slot contents.

**Re-observation is rare:**
- A hidden hand card is seen only when its owner chooses to pay with it, or through one writ per (turn, guild) pair.
- A slot is seen exactly once, when it opens.
- Hand backs give only guild counts.

## Late-reference mechanism
Each writ offers two uniformly random old turns of the opponent. To judge an offer you need:
1. that turn's payment (the cap, and which cards were shown);
2. the opponent's guild counts at that moment;
3. every later event that dates the custody of those cards: subsequent reveals, docket openings whose labels give exit times, and earlier writ outcomes.

A docket opening at turn 140 ("slot 87B: Salt 11") together with a turn-40 draft of Salt 11 proves Salt 11 was held through turns 40–87. That makes every cheap, non-showing turn in that range a certain Salt indictment.

When a payment is logged, nobody knows which future opening will bracket it, or which turn the Assize will draw. The docket and the Assize are independent chance draws over the whole past.

## Sufficient statistic and the 1,000-token note
At load 1 the minimal decision-sufficient summary is:
- **Per opponent turn (88 turns):** cap, shown cards, and hand guild counts. About 14 tokens each, ≈1,250 tokens.
- **Per card (60 cards, ~4 custody cycles):** public entries (draft, or return-to-stock time), sightings, and exits (face-up seal, or opened slot with its label). ≈2,000 tokens.
- **Opponent blind-draw guild sequence:** ≈350 tokens.
- **Own custody exposure:** ≈500 tokens.
- **Used pairs:** ≈150 tokens.

That is ≈4,000 tokens at load 1, ≈8,000 at load 2 and ≈16,000 at load 3.

This is an event index, not a current-state table:
- Entries never expire, because any turn ≥ 6 old can be offered.
- The meaning of old entries changes with every opening. One opening can resolve which of three ambiguous blind draws was which card, and that re-dates several custody intervals at once.

**The best 1,000-token note at load 1** would keep:
- the caps of opponent turns (~180 tokens);
- a list of already-proven (turn, guild, excess) liabilities (~300);
- the current candidate sets for the opponent's hand and slots (~300);
- the used pairs (~200).

It must drop the raw sightings and draw timelines. So it cannot turn *new* openings into new proofs about old turns, and it misjudges probabilistic indictments.

Estimated cost: roughly 40% of writ value, about 1.5 points per writ round. That is ~100+ points over 88 writs, against a typical margin of 40–80 points.

A printed "memory aids" table with per-turn caps and shown cards plus per-card timelines would capture nearly everything. To be honest about it: it is a re-encoding of the log, and at ≥3,000 tokens it is not small.

## Memory value under a uniform opponent model
Every proof uses only hard constraints:
- revealed cards must be in hand;
- caps;
- public drafts;
- guild backs and counts;
- the label of an opened slot, which gives the exit time;
- writ outcomes.

Payment and seal choices are treated as uninformative. A full-memory player identifies certain and near-certain liabilities. A forgetful player sees only present guild counts and must guess, losing 3 per miss.

There is no honest escape. Showing your highest coin every turn eliminates liability but pays change every turn, so the equilibrium contains hiding, and hiding is punished exactly by memory.

## Forced reveal: what the choice does
Every turn requires a payment (Destitute reveals everything), so 100% of turns contain a chosen reveal.

**Mechanical effects of the reveal:**
- It pays the toll.
- The change is scored by the opponent.
- It sets the cap, which decides which seals stay hidden.
- It shields this turn from writs below the cap.
- Showing a coin proves it was held now. That closes custody intervals and can certify your earlier hoarding of that coin.

**Why there is no always-safe reveal:**
- Minimality and the guild requirement restrict the options, often to 1–4 payments.
- A coin that is harmless to show (fresh, or already shown) may not form a minimal cover.
- The coin that protects this turn may have a dirty past.

What the opponent learns through hard constraints: identities in hand and the cap. What they learn only by asking "why that one?": "they avoided showing Wool 12, so they must be hoarding it." Search ignores this second channel.

## Reference player
IS-MCTS sees change, caps, seal legality, and future writs evaluated on sampled worlds, where the full past is sampled. The danger is that in-tree opponents in determinized worlds are omniscient, so every liability looks catchable.

**Fix:** in-tree writ decisions use a cheap public-provability model. An opponent indicts only liabilities provable from public custody intervals, computed from the event index in O(1) per card.

The remaining pure concealment and signalling share is about 25%: exploiting uniform-sampling blind spots and inferring from payment choices.

**Exactly solvable micro version:**
- 2 guilds × values 1–5, hand 2, market 2;
- 4 turns each, one writ at the end;
- about 10⁵–10⁶ information sets, solvable with external-sampling MCCFR.

The memory filters run unchanged with search.

## Seat balance
- Player 1 drafts first from a fresh market; Player 2 acts last.
- T is even, so both players get equal turns. Neither player's last 3 turns can be indicted.
- Komi starts at 2.5 for Player 2 and is to be tuned so that Player 1 wins 40–60% in self-play.
- Change and writs are symmetric.

## Why simple play loses
- **Greedy** (maximise value(X) − change): it hoards blindly and indicts at random, so it bleeds about 3 points per miss and gets caught on provable liabilities.
- **Random:** it overpays, and fails indictments roughly 70% of the time.
- **First-legal:** it always names the first guild, so it fails and repeats pairs.

Deep search balances change against provable exposure and prosecutes only high-EV pairs.

## Closest existing games and how this differs
- **Race for the Galaxy / San Juan:** pay with cards, but the cards are discarded. Here they are shown and kept, overpayment funds the rival, and payments become evidence.
- **Arboretum:** a hidden hand matters at scoring, but only at the end. Here every past hand is audited at random turns.
- **Clue:** showing cards answers suggestions. Here there are no suggestions or matching, and showing is a cost.
- **Benchmark designs:**
  - Lamproom Inquest: proves free *testimony* false. Hoardwrit has no claims; liability is mechanical hoarding below the cap.
  - Writ & Tithe: audits contract fulfilment.
  - Spurious Hands: registry verdicts on lots.
  - Turncoat Chancery: unmasks cables.

  None uses show-and-keep payment with change, cap-gated face-down sealing, or random audits of past hand contents.

## Determinization sampler
The sampler is exact forward-filtering backward-sampling, run per guild. Backs are public, so guilds factorize given uninformative choices.

**State per guild:** a partition of the cards whose location is unknown to me into {stock, opponent hand, opponent closed slots}. About 500–2,000 states.

**Transitions:**
- an opponent blind draw is uniform from the stock;
- a seal moves a uniform eligible hand card ≤ cap into the slot set.

**Observations:**
- reveals and face-up seals;
- my own draws;
- openings, inserted at the seal time ("the card sealed at s was c");
- writ outcomes, inserted at the payment time.

**Costs:**
- incremental filtering: O(S·n) per event;
- a writ outcome re-filters from turn t: ≤0.3 s per real move with numpy;
- backward sampling: ~2 ms per sample at load 1, ~6 ms at load 3.

**Forgetful variants** start filtering at the first remembered event, with a uniform prior consistent with the public counts at that point. Summary facts enter as constraints. Forgotten turns that are offered get a generic model: cap from an empirical distribution, and a hidden hand drawn from that guild's pool.

## Size estimate
- Decisions: 144 / 528 / 1,056 / 2,040 by load; branching about 3–20.
- Action ids, about 119:
  - toll: market index × hand bitmask = 75, plus Destitute;
  - seal: 35 three-subsets of 7;
  - writ: 2 × 7, plus pass.
- A toll with more than 25 legal options is split into card-then-payment.
- About 9 events per turn.
- A random load-1 playout takes ~176 turns × ~0.1 ms ≈ 20 ms.

## Risks
1. **Change rate miscalibrated.** If change is too cheap, Showman dominates and writs dry up. If it is too dear, everyone hides and writs reduce to guild guessing. The change multiplier needs tuning.
2. **Budget slightly exceeded.** About 528 decisions at load 1 (above ~500) and 2,040 at load 3 (above ~2,000).
3. **Re-filtering cost and in-tree writ model.** Re-filtering on writ outcomes and the quality of the provability model could slow or bias search.

## Mechanics tags
forced reveal; reveal-as-payment; change to opponent; cap-gated sealing; hand-history audit; custody-interval deduction; random late reference; per-guild FFBS
