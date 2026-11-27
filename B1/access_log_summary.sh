#!/bin/bash

log="/tmp/access.log"

cat > "$log" <<'EOF'
10.0.0.5 - - [27/Nov/2026:12:00:00] - 10800 200
10.0.0.5 - - [27/Nov/2026:12:01:00] - 10800 200
10.0.0.5 - - [27/Nov/2026:12:02:00] - 10800 200
10.0.0.5 - - [27/Nov/2026:12:03:00] - 10800 200
10.0.0.1 - - [27/Nov/2026:12:04:00] - 0 302
10.0.0.2 - - [27/Nov/2026:12:05:00] - 0 403
10.0.0.3 - - [27/Nov/2026:12:06:00] - 0 404
EOF

echo "Status summary:"
awk '{print $7}' "$log" | sort | uniq -c | awk '{printf " %s %s\n", $2, $1}'

echo "Busiest client:"
awk '{print $1}' "$log" | sort | uniq -c | sort -rn | head -1 | awk '{printf " %s %s\n", $2, $1}'

echo "Total bytes sent: $(awk '{sum += $6} END {print sum}' "$log")"
