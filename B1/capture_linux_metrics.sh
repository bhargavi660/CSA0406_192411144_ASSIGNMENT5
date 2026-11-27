#!/bin/bash
set -u

outdir="${1:-B1/outputs}"
mkdir -p "$outdir"

ps aux > "$outdir/ps-aux.txt"
top -b -n1 > "$outdir/top.txt"
free -h > "$outdir/free.txt"
vmstat 1 5 > "$outdir/vmstat.txt"
if command -v iostat >/dev/null 2>&1; then iostat -x 1 3 > "$outdir/iostat.txt"; else echo "NOT EXECUTED - iostat not installed" > "$outdir/iostat.txt"; fi
df -h > "$outdir/df.txt"
if command -v ss >/dev/null 2>&1; then ss -tulpn > "$outdir/ss.txt"; else echo "NOT EXECUTED - ss not installed" > "$outdir/ss.txt"; fi
cat /proc/meminfo > "$outdir/proc-meminfo.txt"
sysctl vm.swappiness > "$outdir/swappiness.txt"
cat /proc/self/status > "$outdir/proc-self-status.txt"
