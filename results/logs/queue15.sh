#!/usr/bin/env bash
# 15 Dec 2026: evaluate the last three batch-3 games after queue14 (second pass) finishes.
cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch
while pgrep -f "queue1[34].sh" >/dev/null; do sleep 60; done
for pass in 1 2; do
  ./run.sh python -m scbench pipeline --processes 11 --games shelfmark brimful lanternwalk >> results/logs/pipeline_gmcts.log 2>&1
done
echo queue15 done
