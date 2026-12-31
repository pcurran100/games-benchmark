# Seedline

Two hybridisers (Player 0 and Player 1) cross plants from a shared, growing family tree and fill public orders that ask for exact hidden genotypes. The game lasts {SEASONS} seasons.

## Plants and genes
- Every plant has {LOCI} loci, {FIRST} to {LAST}. At each locus it carries two alleles, X (dominant) or x (recessive): genotype **XX** (pure), **Xx** (split) or **xx** (recessive). Loci are inherited independently. Genotypes never change and are never shown directly.
- Phenotype at a locus: **dom** if the plant has at least one X, **rec** if it is xx.
- Loci {FIRST}-{LASTEXT} are **exterior**: their phenotypes are always visible on the table. Loci {FIRSTLAT}-{LAST} are **latent**: a plant's latent phenotypes are shown only once, when it appears (2 random latent loci, its "debut").
- Each plant has an id (#n), a place (a player's bed, at most {BED} plants, or the shared Exchange, at most {EXCH}) and an age.

## Setup
Each bed gets {FOUND} founders and the Exchange {FOUNDEX}. At each locus a founder is XX (1/4), Xx (1/2) or xx (1/4). Founders are announced with their exterior and debut phenotypes, without parents. Three orders are drawn.

## Orders
An order lists 2, 3 or 4 loci (value 3, 6 or 10; chance 50%, 35%, 15%), each with a requirement: pure (XX), split (Xx) or rec (xx; never on an exterior locus). An order expires after 6 seasons (the end season is shown). A filled or expired order is replaced at once.

## A season
0. **Top-up.** If the Exchange holds fewer than 2 plants, new founders (drawn like setup founders, announced without parents, age 0) are added to it until it holds 2.
1. **Sprouting.** Every cross declared in the previous season yields 4 seedlings, in declaration order. At each locus a seedling gets one random allele from each parent. Each seedling is announced with its parents, exterior phenotypes and 2 random debut latent phenotypes. It goes to the bed of the player who declared the cross; if that bed is full, to the Exchange; if the Exchange is full, its oldest plant is composted first.
2. **Actions.** Player 0 acts first in odd seasons, Player 1 in even seasons. Players alternate single actions, 3 actions each:
   - **Cross:** choose a seed parent in your bed (age at least 1, not yet a seed parent this season), then a pollen parent in your bed or the Exchange (age at least 1, a different plant). A plant crossed with its own parent or offspring sets no seed (announced; the action is spent).
   - **Test** (-1 point): choose a plant in your bed or the Exchange, then a locus. You privately learn its genotype there. The opponent sees only the plant and the locus.
   - **Deliver:** choose an order, then a plant in your bed. For each listed locus "meets" or "fails" is announced (not the genotype). If all meet you score the order's value; otherwise you lose 2 points. The plant leaves either way.
   - **Buy** (-1 point): move an Exchange plant into your bed (needs space).
   - **Cull:** move a plant from your bed to the Exchange (if the Exchange is full, its oldest plant is composted).
   - **Pass.**
   A choice with only one option is made automatically.
3. **Upkeep.** Every plant ages by 1; plants that would reach age 5 leave. Founders start at age 1; seedlings sprout at age 0. Expired orders are replaced.

Scores may be negative.

## Winning
After season {SEASONS} the higher score wins. Ties: fewer failed deliveries wins; if still tied, Player 1 wins.

## What you can see
The position shows the season, scores, failed-delivery counts, actions left, open orders, this season's declared crosses, and every plant on the table with id, place, age and exterior phenotypes. It does not show parents, latent phenotypes, delivery results, test results (yours or the opponent's), plants that have left, or past orders. Those appear once, in the game log.
