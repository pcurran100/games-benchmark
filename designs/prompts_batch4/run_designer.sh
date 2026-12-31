#!/usr/bin/env bash
# Usage: run_designer.sh NN  -> one independent `claude -p` designer session (no tools), output to OUT dir.
# Env: OUT (raw json dir), CAND (candidate markdown dir). Run from anywhere; sessions start in $OUT (empty scratch).
set -u
nn=$1; here=$(cd "$(dirname "$0")" && pwd)
p="$here/designer_$nn.md"
sys=$(sed -n '1,/^USER:/p' "$p" | sed '$d' | sed 's/^SYSTEM: //')
usr=$(sed -n '/^USER:/,$p' "$p" | sed '1d')
cd "$OUT"
[ -s "$CAND/cand4_$nn.md" ] && exit 0
printf '%s' "$usr" | timeout 1800 claude -p --output-format json --tools "" --append-system-prompt "$sys" > "$OUT/raw_$nn.json" 2> "$OUT/err_$nn.txt"
python -c "import json,sys; d=json.load(open(sys.argv[1],encoding='utf-8')); open(sys.argv[2],'w',encoding='utf-8').write(d['result'].strip()+'\n'); print(sys.argv[3], d.get('total_cost_usd'), d['usage'].get('output_tokens'), d.get('duration_ms'))" "$OUT/raw_$nn.json" "$CAND/cand4_$nn.md" "$nn" >> "$OUT/log.txt" 2>&1 || echo "$nn FAILED" >> "$OUT/log.txt"
