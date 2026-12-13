# Silt & Stargazers

Players are numbered Player 0 (moves first) and Player 1.

## Components
- 8 fields in a row, numbered 1-8, each hiding an elevation tile. The tiles are a permutation of 1-8.
- 3 farm tokens per player. Each farm has a growth value (0-3), and each field has a silt count.

## Setup
3 random fields are shown privately to Player 0, and 3 of the other 5 are shown privately to Player 1. Nobody is shown the last 2. Each player has 3 farms in supply. **Komi:** Player 0 starts with 1 point and Player 1 with 0. (The design's komi went to Player 1, but self-play showed Player 1 is already slightly favoured.)

## Turn structure
There are 7 rounds. Player 0 starts the odd rounds and Player 1 starts the even rounds. Each round has 4 actions in snake order (Start, Other, Other, Start), so round 1 is P0, P1, P1, P0 and round 2 is P1, P0, P0, P1. Each player takes 14 actions.

After the 4th action of round r, the round ends:
1. **Flood:** the field with elevation r floods, and its elevation becomes public. Any farm on it is destroyed, and that token is lost for good. A flooded field can never be used again.
2. **Silt:** the nearest unflooded field on each side of the flooded field gains 1 silt, if such a field exists.
3. **Growth:** every surviving farm gains 1 growth, up to a maximum of 3.

## Actions (one per action slot)
- **Sow field f:** place a farm from your supply on f, which must be unflooded and empty (one farm per field). The farm starts at growth 0.
- **Harvest field f:** remove your farm from f and score its growth plus the silt on f. The silt on f resets to 0, and the farm goes back to your supply so you can sow it again.
- **Survey field f:** privately learn the elevation of f. The field must be unflooded and its elevation unknown to you (not shown to you at setup, not already surveyed).
- **Pass:** always legal.

## Information
All actions are public, including which field was surveyed (but not the result). So are floods, flooded elevations, growth, silt and scores. Each player privately knows only the fields shown to them at setup and their own survey results. You never learn which fields your opponent was shown, but nobody can survey a field they already know.

## End and scoring
After the round-7 end, only the elevation-8 field is left. A farm on it automatically scores its growth plus silt for its owner. The higher total wins, and equal totals are a draw.

## Notes
- A farm on elevation e can be harvested up to its owner's last action in round e.
- A farm needs 3 round-ends to reach full growth. Harvesting early wastes actions, and harvesting late loses the token.
- The elevation-8 field never floods and collects silt from many floods.
- Sowing a field blocks it from your opponent, and it also hints at what you know.
