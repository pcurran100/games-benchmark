#!/usr/bin/env bash
# 15 Dec 2026: annotated self-play (gmcts:1000, 12 games) for the games that pass all filters, for the books.
cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch
for g in turning_point mirror_locks lamplight_ledger tidepress silt_stargazers gaffers_frontier; do
  ./run.sh python -m scbench annotate --games "$g" --processes 2 > "results/logs/annotate_$g.log" 2>&1
  echo "annotated $g" >> results/logs/annotate_progress.log
done
echo queue18 done
