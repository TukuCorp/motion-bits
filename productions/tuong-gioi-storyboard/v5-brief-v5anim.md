# Brief v5anim: PHASE-02 animation builder + pilots

Folder: this folder (productions/tuong-gioi-storyboard/). Throwaway files go in runs/_tmp/v5/. Today is 2026-12-09 (ICT).
Plan of record: ../../plans/2026-12-09-tg-ink-v5-motion-plan.html — read it fully first (open it as text). Problem: the v4 ink teaser is a slideshow (frozen panels + camera move). v5 must have subject motion.
Hard rules: free/local only (no paid APIs, no downloads > 200 MB). UTF-8 everywhere (Python: encoding="utf-8"). Code files <= 1000 lines. One video render at a time (RAM is tight; check no other ffmpeg/python render is running before you start one). Never redraw characters in code: every frame is panel/pose/plate pixels + warps + overlays. Do not edit v4 files (runs/ink/shots/b??.config.json, build_shot.py logic, runs/ink/index.html). Do not git commit. Avoid the dollar sign in shell text. Do not paste raw logs/JSON dumps into your output file.
Look at your own keyframes/strips (open the PNGs) before claiming anything; be strict.
Another agent (v5gate) is writing runs/tools/motion_gate.py (PHASE-01) right now. A background agy job (runs/_tmp/v5/gen_poses.py) is generating pose drawings into panels/ink/poses/ (b03_p1..p3, b07_p1..p4) and plates into panels/ink/plates/ (b06_bg, b10_bg); it writes panels/ink/poses/DONE-<beat>.txt when each beat is done. Do NOT call agy yourself and do not regenerate images.
Out of scope: motion_gate.py and its test (v5gate's), PHASE-03/04, TASK-02-01/02 (pose generation, video probe — handled by the caller).

## Task
1. TASK-02-03: write runs/tools/test_build_anim.py (golden cases from the plan's PHASE-02 Test Specs) and runs/tools/pose_check.py's test cases in the same file; run, see them fail.
2. TASK-02-04: implement runs/ink/tools/build_anim.py (imports helpers from build_shot.py; if build_shot.py needs a tiny change to be importable, e.g. an if __name__ guard, that is the only allowed change) and runs/tools/pose_check.py. Features: poses (hold_frames, blend cut|smear|dissolve), warps (sway|wave|rotate|breathe in feathered polygon masks, never on faces), bleed, plate (TASK-02-07 depth plates), --no-overlays, keyframes + a 12-fps 4x3 strip PNG. Get tests green.
3. When DONE-b03.txt / DONE-b07.txt exist: run pose_check on every pose; drop poses that fail. Write configs runs/ink/shots/b03.v5.config.json and b07.v5.config.json following the plan's tier table (b03 A+: Linh rises 3 poses + bag/hair sway + paper particles + boy head turn; b07 B: chain whip poses on twos + smear + wheel-spoke rotate warp + dust; camera nearly still during pose runs). Render b03.v5.mp4 and b07.v5.mp4 (4.0 s each, 1920x1080, 30 fps, same durations as v4 shots) + keyframes + strips (runs/ink/shots/b03.v5_strip.png, b07.v5_strip.png).
4. TASK-02-07: when panels/ink/plates/b06_bg.png exists, render a depth-plate trial runs/ink/shots/b06.v5.mp4 (+ strip) and check the subject edge at 200 % crop for halos in 3 keyframes (save the crops, look at them).
5. When runs/tools/motion_gate.py exists and its test passes, gate each pilot at its tier, both normal and --no-overlays render. Iterate (<= 6 renders per shot) until it passes or you hit the cap.
6. TASK-02-06: write runs/SHOT-TEMPLATE-v5.md (config schema, pose prompt pattern, gate commands, failure fixes found).
If a pose looks wrong (identity drift, pop), say so and fall back to warps for that motion instead of using it.

## Output
build_anim.py, pose_check.py, test_build_anim.py, the 3 pilot renders + strips + keyframes, SHOT-TEMPLATE-v5.md, and report v5-v5anim.md: per shot the gate JSON (normal + no-overlays), poses used/dropped with pose_check numbers, halo verdict for b06, renders count, honest self-score 1-5 on art fidelity, camera, FX, style, story read, subject motion.

## Done when
Tests exit 0; b03.v5 and b07.v5 exist with strips; gate results recorded (or a clear reason they are missing).

## Last action (mandatory)
hc send t1d6 "v5anim finished: b03 gate <pass|fail> <score>, b07 gate <pass|fail> <score>, b06 plates halo <ok|fail>, report v5-v5anim.md"
