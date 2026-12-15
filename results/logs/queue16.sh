#!/usr/bin/env bash
# 15 Dec 2026: restart after the memory-pressure stop. 6 processes (was 11) to use less memory.
# Two passes: the second applies the (a)/(c) near-miss confirmations. Finished steps are skipped.
cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch
GAMES="turning_point silt_stargazers mirror_locks gaffers_frontier lamplight_ledger tidepress \
 homing_season tollwater_delta ferrymans_assay saros_seals ink_interdict hock_thaw slag_ledger monsoon_forwards \
 monsoon_ropewalk meridian_ledger firn_line waggle_toll shelfmark brimful lanternwalk \
 index_fossil fogbound_peal cinder_stacks switchyard_harvest notch_foil calving_season rumour_rose"
for pass in 1 2; do
  ./run.sh python -m scbench pipeline --processes 6 --games $GAMES >> results/logs/pipeline_gmcts.log 2>&1
done
echo queue16 done
