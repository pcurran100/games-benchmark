# Cinder Stacks

## Pitch (2 sentences)
A wildfire is spreading outward through a 5x5 archive, and each archivist secretly holds a catalog of four rooms they must keep from burning. On each turn you either push the fire one room further or spend a scarce salvage token to seal a room. Every move you make also tells your rival where your catalog might be, and lets you look for a fork against theirs.

## Components
- 5x5 grid of archive rooms. The centre room (C3) starts burning. The 8 rooms around the centre (orthogonal and diagonal) form the **Inner ring** and are worth 2 points each. The 16 border rooms form the **Outer ring** and are worth 1 point each.
- 24 catalog cards, one per non-centre room, split into an Inner deck (8) and an Outer deck (16).
- 10 salvage tokens, 5 per player.
- Burn markers, plus salvage markers in each player's colour.

## Rules
**Setup.** Shuffle each deck. Deal each player 2 Inner and 2 Outer catalog cards face down; these are their **catalog rooms**. The other 16 cards are set aside unseen. Mark C3 as burning. Each player takes 5 salvage tokens. Player 1 (P1) moves first.

**Frontier.** A room is on the frontier if it is neither burnt nor salvaged and is orthogonally adjacent to at least one burnt room.

**Turn structure.** Players alternate turns. On your turn you must take exactly one action:
- **Ignite X:** X must be a frontier room. X burns. If X is in either player's catalog, that player immediately and truthfully announces "Lost X" and reveals that card. Otherwise nothing is announced.
- **Salvage X:** X must be a frontier room and you must have at least 1 salvage token. Spend a token and place your salvage marker on X. A salvaged room can never burn, and fire cannot spread through it. Nothing is revealed about who owns it.

Ignite is legal whenever the frontier is non-empty, so a turn can never be skipped.

**Information.** Everything on the board is public: which rooms are burnt, which are salvaged and by whom, the token counts, and every "Lost" announcement. You see only your own four catalog cards. Unannounced cards stay hidden until the game ends.

**End.** The game ends as soon as the frontier is empty at the start of a turn. Each turn removes one room from play, so the game lasts at most 24 turns.

**Scoring.** Reveal all catalogs. Each player scores the point values of their catalog rooms that are not burnt, whether salvaged or never reached. Rooms salvaged by the opponent still count for their owner. The higher score wins. On a tie, the player with more unused salvage tokens wins. If that is also tied, Player 2 wins, which offsets P1's first-move advantage. There are no draws.

## Hidden information and chance
- **Hidden:** each player's 4 catalog rooms are hidden from the opponent. Neither player knows which 16 rooms are neutral, except by elimination.
- **What chance decides:** only the deal. The deal is stratified so that every player holds exactly 2 Inner and 2 Outer rooms, which makes every hand worth the same 6 points with the same mix of exposure: Inner rooms are near the fire and hard to defend, Outer rooms are far away and easy to wall off.
- **Why chance mostly affects knowledge, not outcome:** layout still matters, since rooms clustered together are easier to fork than rooms spread apart. But no hand is stronger on paper, and the board, tokens and all moves are public and deterministic. After the deal, the result depends on routing the fire, spending tokens well and reading the opponent. A player who infers the rival's rooms and hides their own will usually win.

## Why it is strategically deep
- **Tempo and exposure.** Igniting a room puts its neighbours on the frontier, and your opponent moves next. If you ignite next to your own catalog room, you hand the opponent a chance to burn it. Each ignition therefore expands the fire away from your rooms and toward theirs, which leaks information about both.
- **Forks.** You can save only one frontier room per turn. Igniting a room that exposes two opposing catalog rooms at once guarantees that one of them burns. To find a fork you must infer their layout. To avoid one you must wall off early, which costs tokens and may give your position away.
- **Salvage is a triple-purpose resource.** A salvage can be:
  - real protection,
  - a wall that cuts the fire off from a region,
  - a pure tempo pass, which is often a bluff.

  The opponent cannot tell which. With only 5 tokens for 4 catalog rooms, every decoy or wall is a token you may lack later. Once a player runs out of tokens they must ignite every turn, which creates true zugzwang where a player is forced to open a path toward their own rooms.
- **Hard and soft inference.** "Lost" announcements give certain facts. Patterns of ignitions and salvages give probabilistic evidence. Deliberately igniting a neutral room right next to one of your own, or salvaging a neutral room, plants false signals at a real cost.
- **No dominant strategy.** Each policy has a counter:
  - "Always salvage your own rooms the moment they reach the frontier" reveals them, wastes tempo and invites forks.
  - "Always ignite toward the opponent" exposes your own rooms on the same frontier.
  - "Pass with salvages" runs out of tokens and then loses to zugzwang.

  The right balance depends on the opponent's likely rooms and token count.

## Closest existing game and how this differs
The closest are hidden-objective territory games such as the secret destination tickets in Ticket to Ride, and to some degree the hidden goals in Hex-like blocking games. They differ in three concrete ways:
- **Shared hazard, not personal routes.** Neither player owns pieces on the board. Both players steer one shared, monotonically growing fire, and every move either expands it or seals one frontier room.
- **Ownership acts on scoring, not movement.** Hidden ownership changes only the score, never which moves are legal. Inference is therefore about where to aim the shared hazard.
- **Salvage is a deliberately ambiguous action.** There is no bidding, no challenge or call, no simultaneous reveal and no tricks.

It is also not Battleship-like: you never probe a cell to learn its contents. Information leaks only through each player's free choices, plus the forced "Lost" announcements when a catalog room burns.

## Determinization sampler
From player i's viewpoint, the opponent's catalog is 2 Inner rooms and 2 Outer rooms chosen from the rooms not in i's own catalog. Constraints:
1. Every room announced "Lost" by the opponent must be in their catalog.
2. Every room that burned without an announcement must not be in their catalog. The same holds for rooms burned with an announcement from player i.

Sampling procedure:
1. Start the opponent's catalog with their announced rooms.
2. Fill the remaining Inner slots uniformly from the unburnt Inner rooms that are not in i's catalog. Do the same for Outer slots.

Every sample produced this way is consistent, so no rejection is needed. There are at most C(6,2)·C(14,2) = 1365 possible hands, so exact enumeration is also cheap. An optional opponent model can reweight samples, for example by downweighting hands containing rooms the opponent left exposed on their own frontier. The 16 neutral cards need no sampling because they are never revealed during play.

## Size estimate
- **Decisions per game:** each turn resolves one room, so a game lasts at most 24 decisions. A typical game runs 16-24 decisions, plus 1 chance node for the deal. The deal can be implemented as 8 sequential chance draws.
- **Branching factor:** the frontier is usually 3-10 rooms, and each room offers Ignite or Salvage (while tokens remain). That gives about 4-20 legal actions per turn, roughly 10 on average.
- **Distinct action ids:** 25 cells × 2 actions = 50 player action ids. Adding 24 chance ids for dealing cards gives 74 total.
- **State:** each cell is one of {unburnt, burnt, salvaged-P1, salvaged-P2}, plus 2 token counters, 8 dealt catalog rooms and the announcement flags.

## Mechanics tags
hidden-objectives, shared-hazard, spreading-front, tempo, forks, zugzwang, bluffing-by-action, deduction, limited-resource, area-denial
