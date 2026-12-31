# Night Dial

## Pitch (2 sentences)
Two rival observatories turn one deck of star cards into instruments, secret night-journal entries, or hidden pledges to wealthy patrons, while a public sky dial decides which constellation is overhead each round. Each card can serve one of three scoring routes, and the opponent sees only where your cards went, not what they were.

## Components
- **Sky deck:** 48 cards in 4 constellations (Lyre, Crown, Hound, Swan), values 1–6, two copies of each.
- **Patron deck:** 9 cards, each with a demand and a point value:
  - Lens Grinder: three cards of one value (9)
  - Cardinal: two pairs of different values (10)
  - Cartographer: one card of each constellation (8)
  - Astronomer Royal: three cards of one constellation (7)
  - Navigator: three consecutive values (7)
  - Abbess: cards totalling 20 or more (7)
  - Duchess: two 6s (6)
  - Almoner: three cards of value 2 or less (6)
  - Twins: two identical cards (6)
- **Dial:** shows the overhead constellation.
- **Boards:** each player has a Dome (face-up mounts) and a Journal (15 numbered log slots).

## Rules
**Setup.** Shuffle the sky deck. Deal each player 3 hidden cards and lay 3 cards face-up as the **Horizon**. Shuffle the patrons and reveal 3. A chance node sets the Dial's starting constellation. Player B starts with 2 points. Matches alternate seats.

**Rounds.** There are exactly 15 rounds. A takes a turn, then B. In round r the overhead constellation is the start constellation advanced r−1 steps (Lyre→Crown→Hound→Swan→Lyre).

**Turn: three decisions.**
1. **Draw.** Take one Horizon card (public) or the top deck card (private). Refill the Horizon from the deck. The deck has 39 cards and the game makes 30 draws, so it never runs out.
2. **Choose** one of the 4 cards in your hand.
3. **Place** it in one of five ways:
   - **Mount:** face-up in your Dome.
   - **Log:** face-down in Journal slot r (the current round).
   - **Commission P1, P2 or P3:** face-down on your side of that patron. Then check whether some subset of your cards there meets the patron's demand. If it does, reveal all your cards there and claim the patron for its points. Your revealed cards go to a face-up discard. The opponent's cards under that patron are discarded unseen. Reveal a new patron if one remains.

Your hand returns to 3 cards each turn. Cards left in hand at the end score nothing.

**Observations.** You see all face-up cards, your own hidden cards, and the number and position of the opponent's face-down cards. Each event is one line, for example: "B drew from deck; B logged face-down in slot 7 (Swan overhead)" or "A took Horizon Crown-4; A commissioned under Navigator (2 cards)".

**End and scoring.** After round 15, reveal everything.
- **Patrons:** each claimed patron scores its printed points.
- **Chairs:** for each constellation, the player whose mounted cards of that constellation have the higher total value scores 5. Ties score nothing.
- **Observations:** each mounted card of constellation c supports up to two logs of c. You choose which logs are supported, so use your best ones. Unsupported logs score 0. A supported log scores its value plus a **clear bonus** if it was logged in a round when c was overhead. The clear bonus is +3 if your c mount total is at least the opponent's, otherwise +1.
- **Unclaimed patrons:** the player with more cards under an unclaimed patron scores 2.

Highest total wins. If tied, the player with more claimed patrons wins. If still tied, A wins.

**Bound.** The game always lasts exactly 30 turns and 90 decisions.

## Hidden information and chance
Hidden information:
- Each player's hand.
- Deck order and the 9 cards never drawn.
- Every log.
- Every commission.
- Commissions discarded unseen.

Chance happens only at the shuffles, the Dial start, the Horizon refills and the patron reveals. All of these change what each player knows and can choose from, not the scoring.

Information comes out gradually:
- Horizon takes put a known card into the opponent's hidden zones.
- A log slot's round suggests its constellation. A log made on Swan night is probably a Swan, but it may be a bluff.
- Commission counts show how close a race may be, but piles can contain decoys.
- Claims reveal whole piles.
- The face-up discard narrows down the unseen cards.

The three face-up Horizon cards limit draw luck. A weak hand is usually still playable through a different route.

## Why it is strategically deep
Every card is a three-way resource, and the routes couple to each other:
- Mounts feed chairs by **value** and support logs by **count**.
- The chair result also decides the size of every clear bonus in that constellation.
- So a mount can be scoring, enabling and an attack on the opponent's journal, all at once.

Commissions turn patron demands into races with hidden progress. Losing a race destroys the cards you committed, so entering a race, abandoning it, or bluffing it are all real choices.

The Dial runs on a known schedule. That creates timing problems: hold a Hound 6 for Hound night in two rounds, or use it now while a patron is still open? The opponent's draws (deck or Horizon) and placements leave a readable trail. Inferring their journal colours tells you which chairs are worth contesting, because flipping a chair costs them 2 points per clear log.

## Competing plans and room for creativity
1. **Stargazer.** Mount cheap low-value instruments in two constellations (count gives support), then log 5s and 6s on their nights for 8–9 points each. This plan is weak to chair attacks.
2. **Chair Lord.** Mount high cards across three constellations for 10–15 points of chairs. This also cuts the opponent's clear bonuses. Leftover low cards go into the journal.
3. **Patron Broker.** Draw mostly from the deck to stay unreadable, build sets under two patrons, and claim 15–20 points while burning the opponent's committed cards.
4. **Spoiler / hybrid.** Place decoy commissions to deflect races, log off-colour bluffs to bait wasted chair mounts, and switch routes when one is contested.

**Typical open positions.**
- *Swan 5 on Swan night, Lens Grinder open with one 5 already committed.* Logging it clear is worth about 8. Committing it puts you a card from 9 points. Both are roughly equal. Mounting it is clearly worse unless the Swan chair is close.
- *A Horizon Crown 2 versus a deck draw.* Taking the 2 gives you support for your Crown logs. The deck draw hides your plan. The deck draw is better if the opponent is probably racing you for the Almoner.
- *Round 12, behind on Hound by 3.* You can mount a Hound 4 to flip the chair (5 points plus possibly −2 per opponent clear Hound log). Or you can log your Lyre 6 clear. The right choice depends on your read of their slots 2, 6 and 10, which were Hound nights.

**Where a strong player deviates:**
- Logging a low off-colour card on a night that strongly suggests a constellation, to bait wasted mounts.
- Abandoning a patron after a single opponent commission whose earlier Horizon takes all fit its demand.
- Mounting a 6 purely to cancel the opponent's clear bonuses without winning the chair: a tie still blocks the chair points, and it changes nothing about bonuses, so only a strict lead counts.

## What a strategy book would say
1. **Log 5s and 6s on their own night.** *Wrong when* the support cap is full, or the opponent leads that chair. Mounting the card to flip the chair gains 5 points plus 2 per clear log.
2. **Mount low, log high.** *Wrong when* a chair is within reach: a high mount wins the chair and protects all your clear bonuses.
3. **Abandon a patron where the opponent has two or more cards.** *Wrong when* their public Horizon takes show those cards can't fit the demand (for example, two Crowns under the Cartographer), so the pile is partly a decoy.
4. **Draw from the deck to stay unreadable.** *Wrong when* a Horizon card completes the opponent's visible race. Hate-drafting it is worth more than secrecy.
5. **Never commission decoys.** *Wrong in* the last 3–4 rounds: a dead card under an untouched patron wins the 2-point majority and can scare off an opponent with one card there.
6. **Keep your hand matched to the next three nights.** *Wrong when* a patron race is live: tempo beats the clear bonus.
7. **Don't contest a chair you trail by 6 or more.** *Wrong when* the opponent's logs on that constellation's nights suggest three or more clear logs, so the swing is 5 + 6.
8. **Spread mounts over three constellations.** *Wrong for* a committed Stargazer. Two constellations with double support beat thin coverage.

## Seat balance
- A chooses from the Horizon first. B acts last in every round and has the final turn.
- B's 2-point start is a tunable lever. Self-play should tune it to 1–3 points so that A wins 40–60%.
- Matches alternate seats.
- The tie-break rarely matters because scores spread across many components.

## Why simple play loses
- **Greedy one-move lookahead** values mounts poorly, because their effect only shows at game end. It ignores support caps and walks into lost patron races, losing its commissions.
- **Random play** splits cards across routes and leaves logs unsupported.
- **First-legal play** always takes the first Horizon card and mounts everything. That wins a few chairs but scores about half of what a planner scores.
- **Strong search** gains from timing logs to the Dial, inferring hidden piles, and choosing races. That builds a long strength ladder over 90 decisions, with no single final reveal deciding the result.

## Closest existing games and how this differs
- **Lost Cities** (colour × value cards): there are no ascending expeditions and no discard-pile duel. Cards split three ways into chairs, schedule-timed logs and hidden races, with 6 values and 4 constellations.
- **Race for the Galaxy / Innovation** (multi-use cards): here the use is chosen by placement, not by card text, and the opponent sees the use but not the card.
- **Ticket to Ride** (hidden goals): the goals are public patrons with **hidden progress** and decoys, and losing a race destroys the cards you committed.
- **Area-majority games:** chairs here also change the value of the opponent's hidden logs, and the public Dial schedule ties logging to timing.

## Determinization sampler
From player i's view:
- **Unseen pool:** all 48 cards minus face-up cards, minus i's own cards, minus revealed claim piles.
- **Known-location constraints:** each opponent Horizon take is a known card. It must sit in an opponent hidden slot created at or after the take (hand, a later log, or a later commission), or in the unseen-discard of a patron claimed after the take.

Procedure:
1. Assign each known card to a uniformly chosen eligible slot.
2. Shuffle the rest of the pool into the remaining opponent slots, the discarded-unseen slots, the deck and the leftovers.
3. Constraint check: an opponent pile under an **open** patron must not already meet its demand, or it would have auto-claimed. For each violating pile, swap one non-known card with a random pool card from elsewhere until valid. This is a local fix of one to three swaps per pile, not whole-game rejection sampling.

The result is near-exact under a uniform opponent-policy prior. The patron deck order is sampled by a plain shuffle of the unrevealed patrons.

## Size estimate
- **Decisions:** exactly 90 player decisions per game, plus about 35 chance nodes (Horizon refills, patron reveals, Dial).
- **Branching:** draw 4, card 4, place 5. That is about 80 per turn.
- **Distinct action IDs:** 13:
  - Draw H1/H2/H3/Deck: 4
  - Hand slots 1–4, sorted: 4
  - Mount / Log / Commission P1–P3: 5
- **Playout cost:** list and counter updates only, with a demand check of at most 5 cards. A random playout takes roughly 0.5–1 ms in Python.

## Risks
- **Route balance.** Clear logs (up to 9 points per card) may dominate patrons (about 2.5 points per card). Tune with the +3/+1 clear bonus, the support cap and patron values. Check route win rates in self-play.
- **Hidden information may matter too little** if logs are almost always on-colour. Bluff logs must sometimes be correct, or the bonus will need adjusting.
- **Decoys could become a degenerate strategy.** Watch the unclaimed-patron +2 bonus.
- **Choice structure.** Choosing a card before its placement could produce obvious choices. If too few positions are open, merge them into one 20-option decision.
- **Late-game routes.** Routes may collapse late. Check that patrons still appear in rounds 12–15.

## Mechanics tags
Multi-path tableau building · multi-use cards · hidden commitments · hidden-progress set-collection races · scheduled timing (public dial) · area majority coupled to scoring · open/blind drafting · bluff placement · inference from draw trails
