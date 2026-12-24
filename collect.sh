#!/usr/bin/env bash
# Reads the results of one or more runs into start-and-rest.csv. With several runs, each figure is the middle one:  ./collect.sh RUN_ID ...
set -euo pipefail
for id in "$@"; do gh run view "$id" -R 1clickops/self-hosted-app-memory --log | grep -oE 'RESULT,[^ ]+' | sort -u; done | python3 -I -c '
import sys, statistics as st
from collections import defaultdict
d = defaultdict(list)
for l in sys.stdin:
    _, app, image, *mb = l.strip().split(","); d[app, image].append([int(x) for x in mb])
print("app,image,first start (MB),at rest (MB),restart (MB),runs")
for (app, image), r in sorted(d.items()): print(app, image, *(round(st.median(c)) for c in zip(*r)), len(r), sep=",")
' > start-and-rest.csv
cat start-and-rest.csv
