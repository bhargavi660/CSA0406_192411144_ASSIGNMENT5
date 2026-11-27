#!/bin/bash
set -e

THRESHOLD="${1:-85}"
ALERT_LOG="${2:-/tmp/disk_alert.log}"

df -hP | awk 'NR > 1 {gsub(/%/, "", $5); if ($5 >= '"$THRESHOLD"') print $1, $5 "%", $6}' > "$ALERT_LOG"
cat "$ALERT_LOG"
