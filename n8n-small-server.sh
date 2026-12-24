#!/usr/bin/env bash
# Does n8n start with little memory? Starts it once with a limit and watches it for three minutes.
#   ./n8n-small-server.sh LIMIT HEAP      LIMIT: MB the container may use, or "none".  HEAP: MB for Node's --max-old-space-size, or "none".
# No swap is allowed, so the limit is a hard one. Memory is counted the way `docker stats` does, twice a second. Needs Linux with cgroup v2, and Docker.
set -euo pipefail
limit=$1 heap=$2 image=${IMAGE:-n8nio/n8n:2.50.19} seconds=${SECONDS_TO_WATCH:-180}
opts=(); [ "$limit" = none ] || opts+=(--memory "${limit}m" --memory-swap "${limit}m"); [ "$heap" = none ] || opts+=(-e "NODE_OPTIONS=--max-old-space-size=$heap")
log=$(mktemp); docker pull -q "$image" >/dev/null
docker run -d --name app --restart unless-stopped -p 127.0.0.1:8099:5678 -v appdata:/home/node/.n8n "${opts[@]}" "$image" >/dev/null
trap 'docker rm -f app >/dev/null 2>&1; docker volume rm appdata >/dev/null 2>&1 || true' EXIT
began=$EPOCHREALTIME page=never
while t=$(awk -v a="$EPOCHREALTIME" -v b="$began" 'BEGIN { printf "%.1f", a - b }') && awk -v t="$t" -v e="$seconds" 'BEGIN { exit !(t < e) }'; do
  pid=$(docker inspect -f '{{.State.Pid}}' app); cg=/sys/fs/cgroup$(cut -d: -f3 "/proc/$pid/cgroup" 2>/dev/null | head -1 || true)
  if [ "$pid" != 0 ] && [ -r "$cg/memory.current" ]; then
    awk -v t="$t" -v c="$(cat "$cg/memory.current" 2>/dev/null || echo 0)" '$1 == "inactive_file" && c > 0 { printf "%s %.1f\n", t, (c - $2) / 1048576 }' "$cg/memory.stat" >> "$log" 2>/dev/null || true
  fi
  if [ "$page" = never ]; then code=$(curl -s -o /dev/null -m 1 -w '%{http_code}' http://127.0.0.1:8099/ || true); [ "$code" != 200 ] || page=$t; fi
  sleep 0.4
done
peak=$(sort -k2 -n "$log" | tail -1 | awk '{ printf "%.0f", $2 }'); rest=$(awk -v s="$((seconds - 60))" '$1 >= s { n++; x += $2 } END { printf "%.0f", n ? x / n : 0 }' "$log")
restarts=$(docker inspect -f '{{.RestartCount}}' app); last=$(curl -s -o /dev/null -m 5 -w '%{http_code}' http://127.0.0.1:8099/ || true)
awk 'NR % 4 == 1 { print "READ", $1, $2 }' "$log" >&2
echo "--- its processes, resident MB" >&2; docker top app -eo pid,rss,args 2>/dev/null | awk 'NR > 1 { r = $2; $1 = $2 = ""; printf "PROC %.0f %s\n", r / 1024, substr($0, 3, 110) }' >&2 || true
echo "--- the last lines it wrote" >&2; docker logs --tail 12 app >&2 2>&1 || true
echo "WHY Node ran out of its own heap $(docker logs app 2>&1 | grep -c 'heap out of memory' || true) times, the kernel killed something for going over the limit $(sudo -n dmesg 2>/dev/null | grep -c 'Memory cgroup out of memory' || true) times" >&2
echo "SMALL,$limit,$heap,$page,$peak,$rest,$restarts,$last"
