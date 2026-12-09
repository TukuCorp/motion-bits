# Brief v5judge: independent visual judge for the v5 teaser shots and versions

Folder: productions/tuong-gioi-storyboard (this folder). Today 2026-12-09. You are the judge; you did not build these shots. Builders: v5-v5splice.md (b03, b07), v5-v5shota.md and v5-v5shotb.md (other shots, arriving over the next hours), v5-v5edl.md (three 60 s edit lists). Plan (context only): ../../plans/2026-12-09-tg-ink-v5-motion-plan.html.

## Goal
Score every v5 shot, and later each 60 s version, by looking at the actual frames, and say plainly what fails.

## Why
The teaser must read as animation, not a slideshow of ink panels. Numbers from runs/tools/motion_gate.py measure motion but miss morph smears, ghost double-exposures, objects appearing from nothing and off-model faces. The caller (Claude) keeps only spot-checks and final sign-off.

## Quota budget (hard)
Your budget is 10 percentage points of the agy Gemini weekly quota. Before the first shot and before each batch, run: quota-axi --full | grep gemini_weekly (the number after "Gemini weekly" is percent remaining; it was 42 at launch). If it is at or below 32, stop, write what you have, and send the report-back with "budget stop". Look at strips and keyframes (PNG), never whole videos frame by frame.

## Per-shot task
For each beat with runs/ink/shots/<beat>.v5.mp4 (b03, b07 now; others as they land, see "More shots"):
1. Look at runs/ink/shots/<beat>.v5_strip_full.png, <beat>.v5_strip_1s.png, k1-k5 PNGs, the source panel panels/ink/<beat>.png, and the gate JSON runs/ink/shots/<beat>.v5.gate.json.
2. Score 1-5 on each line: motion_reads (it is clearly animated, the main action is legible), continuity (no pops, ghost doubles, smears, objects appearing/vanishing), on_model (faces, hands, props stay the same character/style as the panel), ink_style (black-and-white ink wash, teal accents only where the panel has them; Veo watermark in a corner is accepted), story (the move fits the beat; read the beat's line in beats.json).
3. Verdict: PASS if every line >= 4 and the gate JSON says pass; else FAIL with the strip frame numbers and one concrete fix (e.g. "drop clip span 1.6-2.2 s", "slow tween 2", "use in-house tween instead of Flow").
4. Append a row to runs/ink/judge-v5.md (table: beat | motion_reads | continuity | on_model | ink_style | story | gate | verdict | frames | fix) and runs/ink/judge-v5.json (list of objects, same fields).

## More shots
After the first batch, send the report-back (below) and wait. The caller will send you "judge: <beats>" when new shots land and later "judge versions" with three contact sheets for v5a/v5b/v5c; judge those the same way (plus pacing 1-5 and a ranking with one reason each) into runs/ink/judge-v5-versions.md.

## Constraints
Read-only except runs/ink/judge-v5.md, runs/ink/judge-v5.json and runs/ink/judge-v5-versions.md. No image generation, no renders, no edits to shots, configs, code or the plan. No browser. No git commits.

## Report-back (run after each batch)
hc send t1d6 "v5judge: <n> judged, <p> pass, fail <beats or none>, gemini_weekly <x>%, see runs/ink/judge-v5.md"
