# Switchyard Harvest

## Pitch (2 sentences)
Two co-operatives send face-down harvest wagons into a shared tree of railway switches. Every wagon passes three switches, and the opponent throws two of them. Each lever token is limited and each throw stays in place, so players are bluffing about cargo, guessing at hidden wagons and fighting over the majority in each silo all at once.

## Components
- A binary switch tree: switch S1 (level 1) → S2/S3 (level 2) → S4–S7 (level 3) → 8 silo sidings A–H (S4→A/B, S5→C/D, S6→E/F, S7→G/H). Each switch points Left or Right.
- 8 silo tiles. Each shows a crop (Wheat, Corn, Grape, Apple; 2 silos per crop) and a base value. Each crop's two silos have values {2,5} or {3,4}.
- 24 wagon cards (4 crops × 6). Wagon backs show only a neutral rail car. Players mark ownership with their colour marker.
- 6 lever tokens per player.

## Rules
**Setup.** Shuffle the silo tiles onto A–H face up, with the rule that a crop's two silos never share a level-3 switch (redeal if they do). Each crop independently gets values {2,5} or {3,4} (coin flip). Set every switch randomly to L or R, face up. Deal each player 9 wagons secretly. The other 6 stay face down and unused. Each player takes 6 lever tokens.

**Structure.** The game has two Harvests of 11 turns each. Player 1 starts Harvest 1 and Player 2 starts Harvest 2. Turns alternate. On turns 1–8 of a Harvest the active player dispatches, so each player dispatches 4 wagons per Harvest. Turns 9–11 are flush turns with no dispatch. Switches, silo contents and tokens carry over from Harvest 1 to Harvest 2.

**A turn (in order):**
1. *Throw (optional).* Spend 1 lever token to flip any one switch, occupied or not. Otherwise pass.
2. *Advance.* Every wagon in the network moves one node, deepest first, along the current setting of the switch it sits on. A wagon leaving a level-3 switch enters its silo and is revealed. If its crop matches the silo, its owner scores 1 point at once. If not, it stays in the silo as *spoilage*.
3. *Dispatch (turns 1–8 only).* Place one wagon from your hand face down on S1, which the advance has just emptied.

The result is that the opponent throws S1 just before your wagon leaves it, you throw its level-2 switch, and the opponent throws its level-3 switch. Any throw also redirects every later wagon that reaches that switch.

**Actions.** Throw: pass, or switch 1–7 (only if you have a token left). Dispatch: one crop you still hold. Your 9th wagon is never played.

**Information.** Public: switch states, tokens, the full throw history, silo tiles, which player owns each wagon in transit, and revealed wagons. Private: your own hand and the contents of your own wagons in transit. Unused cards are hidden from both players.

**Scoring and end.** The game ends after turn 11 of Harvest 2, when the network is empty again (22 turns in all). Each silo's effective value is its base value minus the spoilage wagons in it (minimum 0). The player with strictly more matching wagons in a silo scores its effective value. A tie scores nothing for either player. Add these to the delivery points. The higher total wins. If totals are tied, the player with more matching deliveries wins. If that is also tied, the game is a draw.

## Hidden information and chance
- **Hidden:** each player's remaining hand, and the crop of each of their wagons while it is in transit (at most 2 of a player's wagons are in the network at once). The 6 unused cards are hidden from both players.
- **Chance:** silo layout and values, initial switch settings and the hand deal. All of these except the hands are public.
- **Why chance mostly affects knowledge:** every crop has two silos with the same total base value (7). Every player gets 9 cards from a 4×6 pool and chooses 8, so a lopsided hand costs little. The deal mainly decides what the opponent can deduce. Every wagon is revealed when it arrives, at most 3 moves after dispatch, so hidden information comes out gradually. Nothing is revealed all at once at the end; when the game ends everything is known except the two unplayed cards, which do not score. The outcome comes from about 38 decisions, each of which affects later turns.

## Why it is strategically deep
- **One throw per turn, three demands on it.** On every turn, the opponent's new wagon sits on S1, your own wagon sits on a level-2 switch, and the opponent's older wagon sits on a level-3 switch. You can throw only one switch: misroute their new wagon, steer your own wagon, misroute their older wagon, or pre-set a level-3 switch your own wagon will reach next.
- **Throws stay in place.** Flipping S2 to steer your wagon also sets the route for wagons that arrive there later, and some of those may belong to the opponent. Pre-setting switches is a long-term investment the opponent can undo, but only by spending a token. With 6 tokens over 22 turns, players must choose when to use them, and spending early can leave you without one when it matters.
- **Choosing cargo is a bluff.** You pick the crop knowing S1's current setting. The opponent must guess whether you are relying on that setting or expecting a flip. They infer your crop from the switch states, your past throws and the cards still unaccounted for. What you have already revealed narrows down what you can still be holding.
- **Majority versus spoilage.** Misrouting an opponent's wagon into a silo you are winning spoils your own silo. Dumping your own off-crop wagon into a silo the opponent leads is a legitimate denial move. A tie cancels the silo, so a single wagon can kill an opponent's lead.
- **Greedy play is exploitable.** The 1-point delivery is small compared with silo values of 2–5. A player who just maximises immediate points wastes tokens, leaves switches set in ways the opponent can use, and makes their cargo easy to read.
- **No dominant strategy.** Always flipping S1 runs out of tokens and is easy to bluff against. Never throwing hands the opponent the network. Committing to one crop is easy to deny with a tie or spoilage.

## Closest existing game and how this differs
The closest are marble-routing toys with flip-flop switches (Digi-Comp II, Turing Tumble, Gravitrax) combined with El Grande-style majorities per area. Neither family has hidden payloads, opponent-controlled switches, or inference about what is in transit, and the toys have no opponent. Ticket to Ride also has hidden destinations, but those are fixed goals pursued by building, not routing decisions that interlock and alternate between players. There is no betting, no challenge or calling, no simultaneous reveal and no tricks. The core loop is a shared, persistent switch network where each wagon's route is decided alternately by owner and opponent while its contents stay hidden.

## Determinization sampler
The unknown multiset is the 24-card pool minus your own 9 cards minus all revealed opponent wagons. The opponent's hidden cards are their k wagons in transit plus their h cards in hand, so h + k cards in total. Deal them uniformly from the unknown multiset. The leftover cards are the unused pool. Every deal is consistent because play adds no constraints beyond the card counts, so no rejection step is needed. Optionally, weight samples by a simple model of how likely the opponent's dispatch and throw choices were, for example with a softmax over one-ply value.

## Size estimate
- Decisions: per Harvest, 8 turns × 2 decisions (throw, dispatch) plus 3 flush throws = 19. That gives 38 per game (19 per player).
- Branching: throw decisions have up to 8 options, dispatch decisions 1–4. Combined per-turn branching is at most 32.
- Distinct action ids: 12 (0 = pass, 1–7 = throw switch Sk, 8–11 = dispatch Wheat/Corn/Grape/Apple). A combined variant would use 8×4 = 32 ids.
- State: 7 switch bits, at most 3 wagons in transit, contents of 8 silos, 2 hands, 2 token counts. Very small.
- Termination: exactly 22 turns.

## Mechanics tags
hidden-payload, network-routing, persistent-shared-state, area-majority, bluffing, deduction, tempo, limited-actions, denial
