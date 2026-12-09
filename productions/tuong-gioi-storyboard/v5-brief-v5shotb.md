# Brief v5shotb: build v5 in-house tween shots

Folder: productions/tuong-gioi-storyboard (this folder). Plan: ../../plans/2026-12-09-tg-ink-v5-motion-plan.html (read DEC-004, DEC-008, DEC-009, PHASE-05 and every Gotcha/Routing rule). Shot rules: runs/SHOT-TEMPLATE-v5.md. Builder: runs/ink/tools/build_anim.py (clips config: see v5-v5splice.md section 2; --draft: see v5-v5popfix.md section 2). Clip pool: runs/tools/flow_queue.tsv and notes v5-v5flowday.md, v5-v5flow2.md (which clips are good, which have smears and where). End frames: panels/ink/poses/. Beat slot lengths: beats.json. Worked examples: runs/ink/shots/b03.v5.config.json (drawn in-between chain) and b07.v5.config.json (Flow clip splice). Today 2026-12-09.

## Goal
Build v5 shots b02, b04, b06, b08, b10, b12: each runs/ink/shots/<beat>.v5.mp4 that passes its gate, ready for the 60 s edits.

## Why
v4 read as a slideshow. v5 shots need real motion: Flow clips for big moves, in-house tweens between drawn end frames for subtle moves (DEC-004 and the Routing rule). Two render lanes run in parallel (the other lane builds the other shots); the laptop has 8 threads.

## Per-shot notes (caller's review of the pool)
All in-house (Flow made these near-static or wrong): tween between consecutive drawings plus warps/camera per the template.
- b02: panel -> b02_p1 (feather shadows drift lower) -> b02_p2 (shadow princess's hand raised, feathers scattering).
- b04: panel -> b04_p1 (Linh bows lower over the beads). Very subtle: lean on candle/smoke warps and a slow push.
- b06: panel -> b06_p1 (turtle lifts head, eyes wider) -> b06_p2 (Linh on tiptoe, reaching). An older runs/ink/shots/b06.v5.config.json exists from an earlier pilot; reuse what works.
- b08: panel -> b08_p1 (moon lady drifts up); lantern glow and mist warps.
- b10: panel -> b10_p1 (turtle eye half open) -> b10_p2 (fully open, glowing gold).
- b12: panel -> b12_p1 (sprout taller, second leaf). This is under the title card at the end: keep it calm.

## Tasks (per shot, in the order listed)
1. Write runs/ink/shots/<beat>.v5.config.json. Shot length = the beat's slot length in beats.json. Flow clips: use only the clean span (skip smears/invented events noted above), retime with speed, crossfade in/out of the held drawings like b07. In-house: tween only between consecutive drawings (panel -> p1 -> p2), plus the usual subtle warps/camera from the template.
2. Tune with --draft renders only (output under runs/_tmp/v5/<beat>/), gate each draft: python -X utf8 runs/tools/motion_gate.py <mp4> --tier <tier from SHOT-TEMPLATE-v5.md> --pop --json. Max 3 tune rounds per shot. Look at a strip of each draft (ffmpeg fps=3 tile 4x3).
3. When the draft passes (or after round 3), ONE full render to runs/ink/shots/<beat>.v5.mp4 plus _noov.mp4, k1-k5 and strips as for b03/b07. Gate the full render and write runs/ink/shots/<beat>.v5.gate.json (normal + no_overlays).
4. Never run two renders at once in this lane.

## Constraints
Do NOT edit runs/ink/tools/build_anim.py, clip_player.py, anim_outputs.py or runs/tools/motion_gate.py (build_anim.py is at the 1000-line cap and the other lane shares them). If a shot truly needs a builder change, stop that shot, describe the change in your notes, and move on. Do not touch shots outside your list, b03.v5*, b07.v5*, the plan, flow_queue.tsv, or any Flow/agy tool. No browser, no credit spend, no new packages, no git commits.

## Out of scope
Edit lists, assembly, audio, upload.

## Check / Done when
Every listed shot has <beat>.v5.mp4 (ffprobe 1920x1080, 30 fps, duration = slot length +- 0.05 s) and <beat>.v5.gate.json, or a written reason why not. python -X utf8 runs/tools/test_motion_gate.py and test_build_anim.py still print ALL PASS. Notes in v5-<lane>.md: table beat | source (clip ids / drawings) | tier | score | cam_mean | pop | pop_local | pass | rounds | what still looks wrong (strip frame).

## Last action (mandatory)
Run: hc send t1d6 "v5shotb finished: <p>/6 shots pass, failing <list or none>, tests <PASS|FAIL>, notes v5-v5shotb.md"
