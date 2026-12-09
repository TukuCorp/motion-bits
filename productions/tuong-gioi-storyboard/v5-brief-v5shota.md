# Brief v5shota: build v5 shots with Flow clips

Folder: productions/tuong-gioi-storyboard (this folder). Plan: ../../plans/2026-12-09-tg-ink-v5-motion-plan.html (read DEC-004, DEC-008, DEC-009, PHASE-05 and every Gotcha/Routing rule). Shot rules: runs/SHOT-TEMPLATE-v5.md. Builder: runs/ink/tools/build_anim.py (clips config: see v5-v5splice.md section 2; --draft: see v5-v5popfix.md section 2). Clip pool: runs/tools/flow_queue.tsv and notes v5-v5flowday.md, v5-v5flow2.md (which clips are good, which have smears and where). End frames: panels/ink/poses/. Beat slot lengths: beats.json. Worked examples: runs/ink/shots/b03.v5.config.json (drawn in-between chain) and b07.v5.config.json (Flow clip splice). Today 2026-12-09.

## Goal
Build v5 shots b01, b05, b09a, b09b, b09c, b11: each runs/ink/shots/<beat>.v5.mp4 that passes its gate, ready for the 60 s edits.

## Why
v4 read as a slideshow. v5 shots need real motion: Flow clips for big moves, in-house tweens between drawn end frames for subtle moves (DEC-004 and the Routing rule). Two render lanes run in parallel (the other lane builds the other shots); the laptop has 8 threads.

## Per-shot notes (caller's review of the pool)
- b01: f01t2 (sorcerer pulls hand back; small invented energy curl is acceptable) then f02 (smoke thrust; only its first ~1.2 s and last ~0.8 s are clean, mid-clip purple ribbons smear). Drawings: panel, b01_p1, b01_p2.
- b05: the strongest material. f12 (1280x720, tips backward), f13 (tumble curl), f14 (head-first). Chain them panel -> p1 -> p2 -> p3 through the clips; avoid f12t2 (640x360).
- b09a: f24 (axe swing, good; speed streaks are from the end frame). f23 is near-static: use an in-house tween panel -> b09a_p1 instead, then f24.
- b09b: f26 (mountain rises, good). f25 is near-static: in-house tween panel -> b09b_p1, then f26 (b09b_p1 -> b09b_p2).
- b09c: f27 (phoenix wing beat); mid-beat the wings smear toward the heroes (pop_local 13.6): use only the clean start and end, or fall back to an in-house tween panel -> b09c_p1 if no clean span exists.
- b11: f30 (blink, clean, already pop_local 1.9), then in-house tween b11_p1 -> b11_p2 (tear falls; f31 row is inhouse).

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
Run: hc send t1d6 "v5shota finished: <p>/6 shots pass, failing <list or none>, tests <PASS|FAIL>, notes v5-v5shota.md"
