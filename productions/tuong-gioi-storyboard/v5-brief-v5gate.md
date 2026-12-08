# Brief v5gate: PHASE-01 motion gate

Folder: this folder (productions/tuong-gioi-storyboard/). Throwaway files go in runs/_tmp/v5/. Today is 2026-12-09 (ICT).
Plan of record: ../../plans/2026-12-09-tg-ink-v5-motion-plan.html — read it fully first (open it as text). Problem: the v4 ink teaser is a slideshow (frozen panels + camera move). v5 must have subject motion.
Hard rules: free/local only (no paid APIs, no downloads > 200 MB). UTF-8 everywhere (Python: encoding="utf-8"). Code files <= 1000 lines. One video render at a time (RAM is tight; check no other ffmpeg/python render is running before you start one). Never redraw characters in code: every frame is panel/pose/plate pixels + warps + overlays. Do not edit v4 files (runs/ink/shots/b??.config.json, build_shot.py logic, runs/ink/index.html). Do not git commit. Avoid the dollar sign in shell text. Do not paste raw logs/JSON dumps into your output file.
Look at your own keyframes/strips (open the PNGs) before claiming anything; be strict.
Another agent (v5anim) builds the animation builder and pilots (PHASE-02) and will import your gate; stay on PHASE-01.
Out of scope: PHASE-02..04, runs/ink/tools/build_anim.py, panels/.

## Task
Execute PHASE-01 of the plan (TASK-01-01 .. TASK-01-04) exactly, red/green:
1. The reference window is ALREADY downloaded: ../../source/binh-ngo/ref_showcase.mp4 (and a copy at runs/_tmp/v5/ref_showcase.mp4). Skip TASK-01-01's download.
2. A working prototype of the measurement exists: runs/_tmp/v5/motion_proto.py (measured: ref median moving 24.9 %, v4 film 3.5 %). Turn it into runs/tools/motion_gate.py with the plan's signatures (measure, shot_score, gate, CLI with --tier and --json, exit 0/1). Add hold-removal per the Specification.
3. Write runs/tools/test_motion_gate.py FIRST (plain asserts, exits 0/1), run it, see it fail, then implement until it passes. The static-still edge case: make the still with ffmpeg from panels/ink/b03.png into runs/_tmp/v5/still.mp4.
4. Run the gate on all 14 v4 shots (runs/ink/assets/shots/*.mp4), tiers from the plan's tier table, write runs/ink/MOTION-v4.md.

## Output
Files: runs/tools/motion_gate.py, runs/tools/test_motion_gate.py, runs/ink/MOTION-v4.md, and a report v5-v5gate.md (what you built, the test command and its literal output, the 14-row table, anything that deviated from the plan).

## Done when
python -X utf8 runs/tools/test_motion_gate.py exits 0 and MOTION-v4.md has 14 rows.

## Last action (mandatory)
hc send t1d6 "v5gate finished: tests <pass|fail>, v4 shots passing gate <n>/14, report v5-v5gate.md"
