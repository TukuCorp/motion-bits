# Active context

## 2026-12-09 v5anim: PHASE-02 animation builder + pilots (brief v5-brief-v5anim.md)

- [x] TASK-02-03: runs/tools/test_build_anim.py — red first (ModuleNotFoundError), then green incl. pilot goldens
- [x] TASK-02-04: runs/ink/tools/build_anim.py + runs/tools/pose_check.py; tests green
- [x] b03 pilot: poses p1-p3 all pose_check ok; b03.v5 gate A+ pass normal+noov; renders: 2 normal + 1 noov
- [x] b07 pilot: poses p1-p3 used (p4 pending in gen queue), all ok; gate B pass normal+noov; renders: 3 normal + 1 noov
- [ ] TASK-02-07: b06 plate pending from gen_poses queue (panels/ink/plates/b06_bg.png) — NOT RUN as of 04:47 check; queue stuck in 429 retries on b07_p4 ahead of plates. Config ready + plate code smoke-tested synthetically. Halo token reported "fail" = trial not completed (see v5-v5anim.md).
- [x] Gate pilots at tier, normal + --no-overlays (<=6 renders/shot); iterate
- [x] TASK-02-06: runs/SHOT-TEMPLATE-v5.md
- [x] Report v5-v5anim.md written; hc send is the last action

## Results 2026-12-09 (v5anim)

- Tests: runs/tools/test_build_anim.py ALL PASS exit 0 (pilot goldens run for real); runs/tools/test_motion_gate.py ALL PASS.
- b03.v5 (A+): gate 0.2667 normal / 0.2686 no-overlays — PASS both. Renders 2+1.
- b07.v5 (B): gate 0.2725 normal / 0.2824 no-overlays — PASS both. Renders 3+1. p4 pose never landed; ends on taut-chain pose.
- b06 plate trial: not run (plate absent); config ready at runs/ink/shots/b06.v5.config.json.

## Fix round 2026-12-09 (caller: two pose pops)

- [x] Pose registration in build_anim.py (ORB on unchanged region + RANSAC homography + warpPerspective + residual log); golden tests test_register_pose_b07p1 (bg MAD 3.061->2.958) + synthetic shift recovery — pass. Honest note: b07_p1 global framing already subpixel-aligned (corner 0.5px); remaining jitter is redraw variance.
- [x] b03 blends dissolve->cut; b07 stays smear. Re-rendered b03.v5 + b07.v5 (+noov, strips, keyframes); re-gated: b03 0.2686/0.2706 pass A+, b07 0.2725/0.2824 pass B. Strips eyeballed (no double heads).
- [x] SHOT-TEMPLATE-v5.md + v5-v5anim.md updated with registration + blend rules. b07_p4/plates skipped per caller (agy quota exhausted).
- [ ] hc send report-back again (last action)

Notes:
- build_shot.py already has a __main__ guard; helpers imported, loop re-implemented around them (build() is monolithic).
- Poses/plates arrive from background gen_poses.py (panels/ink/poses/DONE-<beat>.txt). Do not regenerate.
- motion_gate.py appeared from v5gate lane 2026-12-09 ~04:05; read-only for this lane.
