#!/usr/bin/env bash
# annotated self-play for newly passing batch-3 games (books follow)
cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch
for g in "$@"; do
  ./run.sh python -m scbench annotate --games "$g" --processes 2 > "results/logs/annotate_$g.log" 2>&1
  echo "annotated $g" >> results/logs/annotate_progress.log
done
