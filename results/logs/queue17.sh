#!/usr/bin/env bash
# 15 Dec 2026: fast evaluation (early stopping, stop at first failure, adjacent-pair ladder) of the 14
# batch-3 games, 9 processes, two passes (second applies near-miss confirmations). Resumable.
cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch
GAMES="slag_ledger lanternwalk tollwater_delta ferrymans_assay saros_seals ink_interdict meridian_ledger hock_thaw \
 monsoon_ropewalk firn_line shelfmark brimful waggle_toll monsoon_forwards"
for pass in 1 2; do
  ./run.sh python -m scbench pipeline --processes 9 --games $GAMES >> results/logs/pipeline_gmcts.log 2>&1
done
echo queue17 done
