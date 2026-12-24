#!/usr/bin/env bash
# Measures one app three times on the same machine: its first start, at rest, and a restart.
#   ./start-and-rest.sh NAME IMAGE PORT DATA_FOLDER [KEY=value ...]
# Memory is counted the way `docker stats` does (memory.current less inactive_file), twice a second. Needs Linux with cgroup v2, and Docker.
set -euo pipefail
name=$1 image=$2 port=$3 data=$4; shift 4
start_s=${START_S:-120} rest_from=${REST_FROM:-300} rest_to=${REST_TO:-420}
envs=(); for e in "$@"; do envs+=(-e "$e"); done
log=$(mktemp)
docker pull -q "$image" >/dev/null
docker run -d --name app -p "127.0.0.1:8099:$port" -v "appdata:$data" "${envs[@]}" "$image" >/dev/null
trap 'docker rm -f app >/dev/null 2>&1; docker volume rm appdata >/dev/null 2>&1 || true' EXIT

now_mb() { # MB in use now, or nothing while the container is not up
  local pid cg; pid=$(docker inspect -f '{{.State.Pid}}' app); [ "$pid" != 0 ] || return 0
  cg=/sys/fs/cgroup$(cut -d: -f3 "/proc/$pid/cgroup" 2>/dev/null | head -1); [ -r "$cg/memory.current" ] || return 0
  awk -v c="$(cat "$cg/memory.current")" '$1 == "inactive_file" { printf "%.1f\n", (c - $2) / 1048576 }' "$cg/memory.stat"
}
watch_for() { # FROM TO: every reading between these two seconds after $began, one a line; prints when the page first answered
  local ready=""
  while t=$(awk -v a="$EPOCHREALTIME" -v b="$began" 'BEGIN { printf "%.1f", a - b }') && awk -v t="$t" -v e="$2" 'BEGIN { exit !(t < e) }'; do
    if awk -v t="$t" -v s="$1" 'BEGIN { exit !(t >= s) }'; then m=$(now_mb || true); [ -z "$m" ] || echo "$t $m" >> "$log"; fi
    if [ -z "$ready" ] && [ "$1" = 0 ]; then code=$(curl -s -o /dev/null -m 1 -w '%{http_code}' http://127.0.0.1:8099/ || true); if [ "$code" -ge 200 ] && [ "$code" -lt 500 ]; then ready=$t; echo "page after ${t}s" >&2; fi; fi
    sleep 0.4
  done
  [ -n "$ready" ] || [ "$1" != 0 ] || { echo "no page within $2 seconds" >&2; docker logs --tail 15 app >&2; exit 1; }
}
highest() { sort -k2 -n "$log" | tail -1 | awk '{ printf "%.0f", $2 }'; }
average() { awk '{ s += $2 } END { printf "%.0f", s / NR }' "$log"; }

began=$EPOCHREALTIME
watch_for 0 "$start_s"; first=$(highest); awk 'NR % 4 == 1 { print "FIRST", $1, $2 }' "$log" >&2
: > "$log"; watch_for "$rest_from" "$rest_to"; rest=$(average)
: > "$log"; docker restart app >/dev/null; began=$EPOCHREALTIME
watch_for 0 "$start_s"; again=$(highest); awk 'NR % 4 == 1 { print "RESTART", $1, $2 }' "$log" >&2
echo "RESULT,$name,$image,$first,$rest,$again"
