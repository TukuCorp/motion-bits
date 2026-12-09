# Brief v5popfix: active-span local pop check + --draft render mode

Folder: productions/tuong-gioi-storyboard (this folder). Plan: ../../plans/2026-12-09-tg-ink-v5-motion-plan.html (read DEC-009, TASK-02-09, TASK-05-00). Previous lane notes: v5-v5splice.md (sections 1 and 3). Today 2026-12-09.

## Goal
1. Make the region-local pop check (pop_local in runs/tools/motion_gate.py) stop flagging sustained motion that passes through a region that is otherwise quiet, while still catching 1-frame snaps.
2. Add a --draft render mode to the builder (TASK-05-00) so later shot tuning is ~4x faster.

## Why
The user accepted runs/ink/shots/b07.v5.mp4 as-is: its pop_local is 4.126 (block [2,0], top-right, steps 50/65/70 ~10.5 vs a whole-shot block median 2.57) because the chain whips through a quiet corner for ~20 frames. That is a false positive of comparing each step to the region's WHOLE-SHOT median. Tuning renders took ~5 min each in the last lane; the gate only samples 480 px wide at 8 fps, so drafts suffice for tuning.

## Tasks
1. Red first: in runs/tools/test_motion_gate.py add a golden that runs/ink/shots/b07.v5.mp4 PASSES pop_local (pop_local_pass true). Run it and confirm it FAILS with the current code.
2. Fix pop_local in runs/tools/motion_gate.py: per region, compare each step against the median of that region's ACTIVE steps (steps whose in-region diff is above a small noise floor, e.g. > 25% of the region's max step or a fixed floor you measure), not all steps. Keep a minimum active-run length so a single isolated spike in an otherwise still region still scores high (a snap is 1-2 frames; sustained motion is >= ~6 sampled steps). Pick the rule by measurement, document it in a code comment.
3. All existing goldens must still hold, especially: runs/_tmp/v5/b03.v5_r2.mp4 must still FAIL pop_local (it was 2.838), the still must pass, and runs/ink/shots/b03.v5.mp4 must still pass. If one rule cannot satisfy all four, report the numbers instead of loosening the r2 golden.
4. TASK-05-00: add --draft to runs/ink/tools/build_anim.py: render 960x540 at 12 fps, skip keyframe PNGs and strips. build_anim.py is at exactly 1000 lines, so move code out (e.g. strip/keyframe writers to a new runs/ink/tools/anim_outputs.py) to make room; keep every file <= 1000 lines. Golden in runs/tools/test_build_anim.py: a draft of runs/ink/shots/b07.v5.config.json renders in <= 30% of the full render's wall time (measure the full time once and record it as a constant in the test with a comment) and its gate score (motion_gate.py --tier B) is within +-0.02 of the full render's 0.3765. Write drafts under runs/_tmp/v5/, never over runs/ink/shots/*.mp4.
5. Run python -X utf8 runs/tools/test_motion_gate.py and python -X utf8 runs/tools/test_build_anim.py; both must print ALL PASS. Re-gate b03 (--tier A+ --pop) and b07 (--tier B --pop) with the new code and rewrite runs/ink/shots/<beat>.v5.gate.json.

## Constraints
Free/local only. No new pip packages. Do not re-render or change runs/ink/shots/b03.v5* or b07.v5* media or configs. Do not touch other shots, panels or the plan file. Max 3 attempts at the pop rule, then report what fails. At most one render running at a time. No git commits.

## Out of scope
New shots, Flow, agy, assembly, upload.

## Check / Done when
Both test scripts ALL PASS; b07 pop_local_pass true and b03.r2 pop_local_pass false with the new rule; draft golden passes; notes in v5-v5popfix.md (rule chosen, old vs new pop_local for b03, b03.r2, b07, still; full vs draft wall time and score).

## Last action (mandatory)
Run: hc send t1d6 "v5popfix finished: b07 pop_local <x> <pass|fail>, b03r2 <y> <fail|pass>, draft <t>% time dscore <d>, tests <PASS|FAIL>, notes v5-v5popfix.md"
