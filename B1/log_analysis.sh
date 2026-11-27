#!/bin/bash
set -e

LOG_FILE="${1:-/var/log/nginx/access.log}"
OUTPUT="${2:-/tmp/log_analysis.txt}"

if [ -f "$LOG_FILE" ]; then
  awk '{print $1}' "$LOG_FILE" | sort | uniq -c | sort -rn > "$OUTPUT"
else
  echo "Log file not found: $LOG_FILE" > "$OUTPUT"
fi

cat "$OUTPUT"
