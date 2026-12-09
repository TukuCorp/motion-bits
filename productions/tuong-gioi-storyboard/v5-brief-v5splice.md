# Brief v5splice: region-local pop check, splice Flow clip into b07, chain in-betweens into b03

Folder: productions/tuong-gioi-storyboard (this folder). Plan: ../../plans/2026-12-09-tg-ink-v5-motion-plan.html (read DEC-004, ASM-002, TASK-02-08, TASK-02-09, TASK-02-11). Shot rules: runs/SHOT-TEMPLATE-v5.md. Today 2026-12-09.

## Goal
Re-render pilots b03.v5 and b07.v5 so the big pose changes no longer snap, and make the pop check catch local snaps.

## Why
Pilot round 2 passed the motion gate but the reviewer failed both shots on a 1-frame pose snap (b03 lean->stand around 1 s strip F6->F7; b07 chain loop->strike). The pop metric missed it because it averages over the whole frame. New material now exists: drawn in-betweens panels/ink/poses/b07_p2a.png, b07_p2b.png (between b07_p2 and b07_p3) and b03_p1a.png, b03_p1b.png (between b03_p1 and b03_p2), all passing pose_check; and a Google Flow clip runs/ink/flow/b07_p2-p3_clean3s.mp4 (3.0 s, 1920x1080, 30 fps, chain whip from p2 to near p3; a small "Veo" watermark bottom-right is approved by the user, keep it).

## Tasks
1. TASK-02-09 red first: in runs/tools/test_motion_gate.py add a golden that the CURRENT runs/ink/shots/b03.v5.mp4 FAILS a new region-local pop check (copy it first to runs/_tmp/v5/b03.v5_r2.mp4 and point the golden at that copy). Run it, confirm it fails. Then implement in runs/tools/motion_gate.py: pop measured inside the union of changed-region masks (|frame - first frame| > 18 on gray, dilated 8 px; per-step mean abs diff inside that mask; score = max/median; threshold 2.0). Keep the old global pop fields; add pop_local_score, pop_local_pass, and make the CLI --pop print them. Existing goldens must still pass.
2. b07: add support in runs/ink/tools/build_anim.py for a config entry that plays a video segment in place of the panel for a time span ("clips": [{"src": ..., "start": s, "dur": d, "speed": x}]), composited under the same camera/overlays/warps as the panel. Update runs/ink/shots/b07.v5.config.json: hold p2, then the Flow clip retimed to about 1.0-1.5 s (speed up), then hold p3 (cut from the clip's last frame to p3 with a 2-frame smear if they differ). Keep the existing warps/overlays. If the clip cut to p3 pops, try ending the clip later or skipping p3.
3. b03: update runs/ink/shots/b03.v5.config.json pose sequence p1 -> p1a -> p1b -> p2 on twos/threes so the lean->stand move spans 4 drawings; use flow tweens only between consecutive drawings (DEC-004).
4. Render both (mp4, _noov.mp4, k1-k5, _strip_full.png, _strip_1s.png as before; keep build_anim.py <= 1000 lines, split if needed). Gate: b03 --tier A+, b07 --tier B, both with --pop. Target: gate pass, noov >= 60% of threshold, cam_mean <= 1.0, pop_local_pass true.
5. Run python -X utf8 runs/tools/test_motion_gate.py and python -X utf8 runs/tools/test_build_anim.py; both must print ALL PASS.

## Constraints
Free/local only. No new pip packages beyond what is already imported. Do not regenerate images or call agy/Flow. Do not touch other shots, panels or the plan file. No git commits.

## Out of scope
PHASE-03 shots, assembly, upload, agy judging (the caller does that).

## Check / Done when
Both test scripts ALL PASS; both renders exist; gate JSON for each written to runs/ink/shots/<beat>.v5.gate.json; notes in v5-v5splice.md (what changed, gate numbers, anything that still pops and at which strip frame).

## Last action (mandatory)
Run: hc send t1d6 "v5splice finished: b03 <pass|fail> pop_local <x>, b07 <pass|fail> pop_local <y>, tests <PASS|FAIL>, notes v5-v5splice.md"
