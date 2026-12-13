#!/usr/bin/env bash
cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch
for g in mirror_locks silt_stargazers; do
  ./run.sh python -m scbench ladder --games "$g" --processes 5 > "results/logs/ladder_$g.log" 2>&1
  ./run.sh python -m scbench annotate --games "$g" --processes 5 > "results/logs/annotate_$g.log" 2>&1
done
echo queue3 done
