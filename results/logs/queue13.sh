#!/usr/bin/env bash
# 14 Dec 2026: re-evaluate every game with the guided reference agent (gmcts). Resumable: re-run
# this script after any crash; finished steps are skipped (scbench/pipeline.py).
cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch
./run.sh python -m scbench pipeline --processes 11 --games \
  turning_point silt_stargazers mirror_locks gaffers_frontier lamplight_ledger tidepress \
  homing_season tollwater_delta ferrymans_assay saros_seals ink_interdict hock_thaw slag_ledger monsoon_forwards \
  monsoon_ropewalk meridian_ledger firn_line waggle_toll \
  index_fossil fogbound_peal cinder_stacks switchyard_harvest notch_foil calving_season rumour_rose \
  >> results/logs/pipeline_gmcts.log 2>&1
echo queue13 done
