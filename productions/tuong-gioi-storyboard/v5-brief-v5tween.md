# Brief v5tween: pilot round 2 — in-betweens so poses flow, not snap

Folder: this folder (productions/tuong-gioi-storyboard/). Throwaway files go in runs/_tmp/v5/. Today is 2026-12-09 (ICT).
Plan of record: ../../plans/2026-12-09-tg-ink-v5-motion-plan.html — read it fully first (open it as text). Problem: the v4 ink teaser is a slideshow (frozen panels + camera move). v5 must have subject motion.
Hard rules: free/local only (no paid APIs, no downloads > 200 MB). UTF-8 everywhere (Python: encoding="utf-8"). Code files <= 1000 lines. One video render at a time (RAM is tight; check no other ffmpeg/python render is running before you start one). Never redraw characters in code: every frame is panel/pose/plate pixels + warps + overlays. Do not edit v4 files (runs/ink/shots/b??.config.json, build_shot.py logic, runs/ink/index.html). Do not git commit. Avoid the dollar sign in shell text. Do not paste raw logs/JSON dumps into your output file.
Look at your own keyframes/strips (open the PNGs) before claiming anything; be strict.
State: runs/ink/tools/build_anim.py (poses, warps, registration, bleed) renders b03.v5 and b07.v5; both pass runs/tools/motion_gate.py (0.269 / 0.273), but the visual judge failed them 2.0 / 1.8 (runs/ink/shots/JUDGE-pilots-v5.md): characters SNAP between 3 held poses (cuts), the chain teleports between poses, the camera is dead locked. Read runs/SHOT-TEMPLATE-v5.md and v5-v5anim.md first.
Out of scope: generating new images (agy quota is exhausted — use only existing panels/ink/poses/*), other beats, assembly, motion_gate's existing thresholds.

## Task
1. Red first: add a POP check to runs/tools/motion_gate.py: `pop_score(video) -> float` = the largest single-step jump (mean abs gray diff between consecutive frames at full 30 fps, 480 px wide, ignoring hard cuts > 40) divided by the shot's median step diff; gate fails when pop_score > 6 (tune the constant once on the evidence and document it). CLI flag --pop. Golden tests in runs/tools/test_motion_gate.py: current b03.v5.mp4 and b07.v5.mp4 FAIL the pop check (save copies as runs/_tmp/v5/b03.v5_r1.mp4, b07.v5_r1.mp4 first and test against the copies); a still passes. Run, see them fail where expected.
2. In-betweens: add pose-to-pose interpolation to build_anim.py, blend mode "tween" with "tween_frames" (default 8). Try in this order, keep the first that looks clean on b03:
   a) RIFE via rife-ncnn-vulkan (free, GitHub release zip, under 200 MB; runs on CPU/iGPU Vulkan) to make the in-between frames, applied only inside the changed-region mask (pose vs previous pose diff, dilated + feathered) so the background stays crisp;
   b) OpenCV optical-flow morph (DIS or Farneback both directions, warp each pose toward t, blend) inside the same mask;
   c) ffmpeg minterpolate=mi_mode=mci on the pose-transition segment only.
   Record which you used and why the others were dropped (with a frame you looked at).
3. Timing like hand animation: ease in/out on each transition (slow-in/slow-out), holds of 6-14 frames max, a small overshoot/settle (2-3 px warp) at the end of fast moves, and keep secondary warps (hair/cloth/bag/tarp/wheel) running continuously through holds so nothing is ever fully frozen.
4. Camera: replace the locked frame with a slow motivated push (b03: push toward Linh/teacher line, 1.10 -> 1.18; b07: low push plus a 3-4 frame impact shake when the chain lands). Camera must stay secondary: gate cam_mean <= 1.0 px.
5. b07 chain continuity: order poses p1 slack -> p2 arc -> p3 taut with tweens so the chain travels one readable path; add a directional ink-smear trail along the chain tip during the fastest tween; rotate wheel spokes visibly (more than now, no rim wobble: rotate only inside the spoke disc mask).
6. Re-render b03.v5 and b07.v5 (+ _noov). Make TWO strips per shot: runs/ink/shots/<b>.v5_strip_full.png (12 frames evenly over the whole 4 s) and <b>.v5_strip_1s.png (12 consecutive frames at 12 fps around the main transition). Open them and look.
7. Gate: motion gate at tier (b03 A+, b07 B) + --no-overlays + pop check must all pass. <= 6 renders per shot.
8. Update runs/SHOT-TEMPLATE-v5.md (tween rule, timing rule, camera rule, pop gate) and write report v5-v5tween.md: method chosen, gate JSONs (motion, noov, pop) before/after, render count, honest self-score on art fidelity, camera, FX, style, story read, subject motion, and "snapping remaining?" yes/no per shot.

## Done when
Both test files exit 0; both pilots pass motion + noov + pop gates; four strips exist.

## Last action (mandatory)
hc send t1d6 "v5tween finished: method <rife|flow|minterp>, b03 motion <s> pop <p>, b07 motion <s> pop <p>, report v5-v5tween.md"
