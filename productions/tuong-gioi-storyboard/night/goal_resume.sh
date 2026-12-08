#!/bin/bash
# Resume paused /goal on tgink lanes once they go idle (they were interrupted by esc for a brief amendment). Runs 40 min.
for i in $(seq 1 80); do
  for l in tgink-s01 tgink-s02 tgink-s03 tgink-s04 tgink-s05; do
    st=$(hc get $l 2>/dev/null | grep -o '"state":"[a-z]*"' | tail -1)
    if echo "$st" | grep -q idle && hc read $l --lines 0 2>/dev/null | grep -q 'goal paused'; then
      hc send $l "/goal resume"; echo "$(date +%T) resumed $l"
    fi
  done
  sleep 30
done
