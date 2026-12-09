# Brief v5ver: render the three 60 s versions

Folder: productions/tuong-gioi-storyboard (this folder). Plan: ../../plans/2026-12-09-tg-ink-v5-motion-plan.html (read DEC-004, DEC-008, DEC-009, PHASE-05 and every Gotcha/Routing rule). Shot rules: runs/SHOT-TEMPLATE-v5.md. Builder: runs/ink/tools/build_anim.py (clips config: see v5-v5splice.md section 2; --draft: see v5-v5popfix.md section 2). Clip pool: runs/tools/flow_queue.tsv and notes v5-v5flowday.md, v5-v5flow2.md (which clips are good, which have smears and where). End frames: panels/ink/poses/. Beat slot lengths: beats.json. Worked examples: runs/ink/shots/b03.v5.config.json (drawn in-between chain) and b07.v5.config.json (Flow clip splice). Today 2026-12-09.

## Goal
runs/ink/tuong-gioi-ink-v5a.mp4, v5b.mp4, v5c.mp4 from the edit lists runs/ink/edl-v5{a,b,c}.json, measured.

## Why
Lower-bar decision DEC-011 in plans/2026-12-09-tg-ink-v5-motion-plan.html: ship the first upload with gate-passing shots; judge notes wait for v5.1. The edit lists already point at the fallbacks.

## Tasks
1. python -X utf8 runs/ink/tools/assemble_v5.py --edl runs/ink/edl-v5a.json --out runs/ink/tuong-gioi-ink-v5a.mp4 --check-only, same for b and c; then the real renders one at a time.
2. Measure each: ffprobe duration (60.0 +/- 0.1), 1920x1080 30 fps; python -X utf8 runs/tools/motion_gate.py <mp4> --tier A (score >= 0.15); loudness with ffmpeg ebur128 (target -14 +/- 1 LUFS integrated; if there is no audio track, say so, do not add one); a contact sheet per version (one frame per 2 s, runs/ink/tuong-gioi-ink-v5X_sheet.png). Look at each sheet yourself: no black frames, no missing shot, no wrong beat order.
3. Note: lane v5fix2 may re-render b02/b06/b08 while you work. If assemble_v5 caches segments, make sure a newer shot file invalidates its segment (read the cache logic; if it keys only on path, write that in notes, do not change assemble_v5.py).

## Constraints
Do not edit shots, edit lists or shared tools (assemble_v5.py, build_anim.py, motion_gate.py). One render at a time. No browser, credits, agy, packages or git commits.

## Check / Done when
Three mp4s exist with a measurement table in v5-v5ver.md (duration, size, gate score, LUFS, sheet path, anything that looks wrong).

## Last action (mandatory)
Run: hc send t1d6 "v5ver finished: v5a <ok|issue>, v5b <ok|issue>, v5c <ok|issue>, notes v5-v5ver.md"
