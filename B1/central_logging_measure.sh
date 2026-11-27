#!/bin/bash
set -e

outdir="${1:-B1/outputs}"
mkdir -p "$outdir"
rm -rf "$outdir/ten-logs"
mkdir -p "$outdir/ten-logs"
for i in $(seq 1 10); do
  seq 1 10000 | awk -v i="$i" '{print "2026-11-27 server-" i " INFO line-" $0}' > "$outdir/ten-logs/server-$i.log"
done
cat "$outdir"/ten-logs/*.log > "$outdir/aggregated.log"

start=$(date +%s%N)
grep -R 'server-7.*line-9000' "$outdir/ten-logs" >/dev/null
end=$(date +%s%N)
echo "grep-ten-files-ms=$(( (end-start)/1000000 ))" > "$outdir/central-log-measure.txt"

start=$(date +%s%N)
grep 'server-7.*line-9000' "$outdir/aggregated.log" >/dev/null
end=$(date +%s%N)
echo "grep-aggregated-ms=$(( (end-start)/1000000 ))" >> "$outdir/central-log-measure.txt"
