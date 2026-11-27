#!/bin/bash
set -u

outdir="${1:-A4/outputs}"
mkdir -p "$outdir"
lsns > "$outdir/lsns.txt" 2>&1
cat /proc/self/cgroup > "$outdir/cgroup.txt"
grep -R '' /sys/fs/cgroup/cpu.max /sys/fs/cgroup/memory.max 2>/dev/null > "$outdir/cgroup-limits.txt" || true
unshare --user --map-root-user --pid --fork true > "$outdir/unshare.txt" 2>&1
