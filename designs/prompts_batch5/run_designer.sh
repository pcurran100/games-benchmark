#!/usr/bin/env bash
# Usage: run_designer.sh NN  -> one independent `claude -p` designer session (no tools, no MCP), output to OUT dir.
# Env: OUT (raw json dir), CAND (candidate markdown dir). Sessions start in $OUT (empty scratch).
# A per-id lock directory ($OUT/lock_NN) guarantees each designer runs at most once (batch 4 ran one twice).
set -u
nn=$1; here=$(cd "$(dirname "$0")" && pwd)
p="$here/designer_$nn.md"
sys=$(sed -n '1,/^USER:/p' "$p" | sed '$d' | sed 's/^SYSTEM: //')
usr=$(sed -n '/^USER:/,$p' "$p" | sed '1d')
cd "$OUT"
[ -s "$CAND/cand5_$nn.md" ] && exit 0
mkdir "$OUT/lock_$nn" 2>/dev/null || { echo "$nn SKIPPED (lock exists)" >> "$OUT/log.txt"; exit 0; }
printf '%s' "$usr" | timeout 2400 claude -p --output-format json --tools "" --strict-mcp-config --append-system-prompt "$sys" > "$OUT/raw_$nn.json" 2> "$OUT/err_$nn.txt"
python -c "
import json,sys
d=json.load(open(sys.argv[1],encoding='utf-8')); r=d.get('result','').strip()
ok=(not d.get('is_error')) and r.count(chr(10)+'## ')>=10 and not r.startswith('API Error')
print(sys.argv[3], d.get('total_cost_usd'), d['usage'].get('output_tokens'), d.get('duration_ms'), '' if ok else 'INVALID')
if ok: open(sys.argv[2],'w',encoding='utf-8').write(r+chr(10))
" "$OUT/raw_$nn.json" "$CAND/cand5_$nn.md" "$nn" >> "$OUT/log.txt" 2>&1 || echo "$nn FAILED" >> "$OUT/log.txt"
# An invalid or failed session (e.g. network error) leaves no candidate; its lock is renamed so a deliberate retry is possible.
[ -s "$CAND/cand5_$nn.md" ] || mv "$OUT/lock_$nn" "$OUT/failed_lock_${nn}_$(date +%s)"
