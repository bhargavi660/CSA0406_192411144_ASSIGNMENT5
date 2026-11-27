#!/bin/bash
set -e

outdir="${1:-A1/outputs}"
mkdir -p "$outdir"
cat /proc/meminfo > "$outdir/meminfo.txt"
sysctl vm.swappiness > "$outdir/swappiness.txt"
cat /proc/self/status > "$outdir/proc-status.txt"
grep -hE 'processor|model name|^flags' /proc/cpuinfo | head -n 8 > "$outdir/cpuinfo.txt"
grep -R '' /sys/fs/cgroup/cpu.max /sys/fs/cgroup/memory.max 2>/dev/null > "$outdir/cgroup-limits.txt" || true
touch "$outdir/permission-demo.txt"
chmod 640 "$outdir/permission-demo.txt"
stat -c 'path=%n mode=%a owner=%U group=%G type=%F' "$outdir/permission-demo.txt" > "$outdir/permission-stat.txt"
