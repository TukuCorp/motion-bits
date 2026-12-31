#!/bin/bash
# batch.sh seg:take ... : one paid Omni run per item, in order; stops at the first refusal.
cd "$(dirname "$0")/.."
for x in "$@"; do s=${x%%:*}; n=${x##*:}
  python -X utf8 ../../../scripts/omni.py --video previs/out/$s.mp4 --ref look/son2.png look/thuy3.png look/place2.png --prompt @prompts/$s.txt --seconds 10 --out takes/$s$n.mp4 || exit 2
  python -X utf8 src/strip.py takes/$s$n.mp4 4
done
