#!/usr/bin/env bash
# Shows the most memory a Docker Compose project uses while you watch it.
#   ./peak-memory.sh PROJECT [SECONDS]
# Start it, then start the app in another window. It looks again and again until the time is over (60 seconds if you do not say).
set -euo pipefail
project=${1:?usage: ./peak-memory.sh PROJECT [SECONDS]}
seconds=${2:-60}
peak=0
end=$((SECONDS + seconds))
while [ "$SECONDS" -lt "$end" ]; do
  ids=$(docker ps -q --filter "label=com.docker.compose.project=$project")
  if [ -n "$ids" ]; then
    # shellcheck disable=SC2086
    now=$(docker stats --no-stream --format '{{.MemUsage}}' $ids | awk '
      match($1, /^[0-9.]+/) { n = substr($1, 1, RLENGTH); u = substr($1, RLENGTH + 1)
        if (u ~ /^G/) n *= 1024; else if (u ~ /^K/) n /= 1024; else if (u == "B") n /= 1048576; sum += n }
      END { printf "%.0f", sum }')
    if [ "$now" -gt "$peak" ]; then peak=$now; echo "new peak: $peak MB"; fi
  fi
  sleep 1
done
echo "$project used at most $peak MB"
