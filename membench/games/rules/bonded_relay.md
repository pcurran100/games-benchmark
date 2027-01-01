# Bonded Relay

Two couriers work a caravan road. Crates of hidden value tiles crawl down the road on a fixed clock to the bonded **Yard**, where players claim them by sealing. Along the way customs glimpses them and couriers secretly swap tiles between them. You win by working out what each crate holds *now*, from who packed it, what customs saw, and which crates were exchanged, and when.

## Components
- A road of {S} stations (each holds at most 3 crates), then the Yard (station {Y} for walking).
- Crates, numbered 0, 1, 2, ... in order of dispatch. Each has two slots, **a** and **b**, holding one tile each, and can carry up to 2 notches and one seal.
- Each player has a private bag of {NT} value tiles: {K} each of -3, -1, +1, +2, +4. Tile values are never 0, so every tile is positive or negative.
- Each player has {W} warrants. Player 1 gets +1.5 komi, so there are no draws.

## Turns
There are {T} turns; Player 0 moves in odd turns, Player 1 in even turns. Both couriers start at station 1 and the clock hand at station {S}. A turn has four steps.

1. **Refill.** You draw from your bag until you hold 4 tiles (or the bag is empty). Only you see what you draw.
2. **Act.** Choose one action ("here" = your courier's station):
   - **Walk** 1 to 3 stations forward or back (the Yard counts as station {Y}).
   - **Dispatch** (only with your courier at station 1): put 2 of your hand tiles into a new crate at station 1. The higher tile goes in slot a. Not allowed if station 1 holds 3 crates. Only you see the values.
   - **Haul:** move one crate from here (a road station) to the next station if it has room. From station {S} the crate goes into the Yard (which opens first, see below).
   - **Inspect** (road only, costs a warrant): privately see both slots of one crate here.
   - **Exchange:** pick two crates here (road or Yard), each with fewer than 2 notches; then secretly pick one slot of each. Those two tiles swap and both crates gain a notch. Everyone sees which crates; only you know which slots. You do not see the values you move.
   - **Seal** (Yard only): put your seal on an unsealed crate.
3. **Customs.** Chance picks a random slot of a random crate on the **inner road** (stations 1 to {R}) and announces its **value**; then a random slot of a random crate on the **outer road** (stations {R1} to {S}) and announces only its **sign** (positive or negative). A check is skipped if its part of the road is empty. The Yard is never checked.
4. **Clock.** All crates at the station the hand points to move to the next station, lowest number first, as many as fit. Then the hand steps back one station (from station 1 it wraps to station {S}). So every crate moves one station per {S}-turn cycle unless hauled or blocked.

## The Yard opens
Whenever crates are about to enter the Yard (by the clock from station {S}, or by a haul from station {S}), the Yard **opens** first, and once more after turn {T}. Every crate in it is opened: both slot values are announced. A sealed crate scores its sum for the sealer (this may be negative); an unsealed crate scores nothing. Opened crates leave the game. Exchanges and seals are not allowed in turns {T1} and {T}.

## Winning
After the final opening, the higher score wins (Player 1 adds 1.5).

## What you can see
The position shows the road and the Yard (crate numbers, notches, seals), both couriers, the clock hand, scores, warrants, bag sizes, the opponent's hand size and your own hand. It does not show: crate contents, who dispatched a crate, customs results, opened values, which crates were exchanged with which, your own exchange slots, inspection results, or what is left in the bags. These appear once, in the game log, and must be remembered. A crate's two tiles were in order (a not lower than b) when it was packed, until exchanges moved them.
