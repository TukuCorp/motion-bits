# Brief v5ab: Flow-only A/B teaser on minimal credits

Folder: productions/tuong-gioi-storyboard (this folder). Plan: ../../plans/2026-12-09-tg-ink-v5-motion-plan.html (read DEC-004, DEC-008, DEC-009, PHASE-05 and every Gotcha/Routing rule). Shot rules: runs/SHOT-TEMPLATE-v5.md. Builder: runs/ink/tools/build_anim.py (clips config: see v5-v5splice.md section 2; --draft: see v5-v5popfix.md section 2). Clip pool: runs/tools/flow_queue.tsv and notes v5-v5flowday.md, v5-v5flow2.md (which clips are good, which have smears and where). End frames: panels/ink/poses/. Beat slot lengths: beats.json. Worked examples: runs/ink/shots/b03.v5.config.json (drawn in-between chain) and b07.v5.config.json (Flow clip splice). Today 2026-12-09.

## Goal
runs/ink/tuong-gioi-ink-v5ab.mp4: a 60.0 s cut of the same beats (slots from runs/ink/beats.json, order as runs/ink/edl-v5a.json) made only from raw Flow clips, no in-house tweens, no splices, so it can be compared with the v5 versions.

## Why
A/B test: does a plain Flow-clip teaser read better than our panel-locked hybrid? The user wants the fewest credits possible.

## Tasks
1. Per beat, pick a source in this order (spend nothing if you can):
   a. An existing done clip in runs/tools/flow_queue.tsv whose start_png is the beat panel panels/ink/<beat>.png (best take, check width: prefer 1280x720). Several clips per beat are fine if they fit the slot.
   b. Otherwise one new Omni 1.2 Flash 4 s clip on the personal account, start frame = the panel only, no end frame, prompt = one sentence of the beat's main motion (read the beat row in runs/ink/shots/<beat>.md or the storyboard), ink-wash style words. Add a queue row (id ab01, ab02, ...; status per the existing conventions). If flow_run.py cannot do a start-only clip, add that option (--no-end) to flow_run.py / flow_drive.js minimally and dry-run it first.
   c. b03: Flow deletes every classroom clip. Do not try. Use the panel with a slow push-in (Ken Burns) and write that in notes.
2. Credit cap: at most 60 credits in total on personal (Omni 4 s = 4). Stop generating at the cap and use option c for what is left. Download 720p upscale (retry if a file is 640x360).
3. Write runs/ink/edl-v5ab.json in the same format as edl-v5a.json (each beat fills its slot exactly; speed-fit within 0.7-1.4x, else trim or hold the last frame). Sum must be 60.000 s; run assemble_v5.py --check-only.
4. Render only after lane v5ver is done (runs/ink/v5-v5ver.md does not exist yet; wait until productions/tuong-gioi-storyboard/v5-v5ver.md exists, checking every 2 min). Then: python -X utf8 runs/ink/tools/assemble_v5.py --edl runs/ink/edl-v5ab.json --out runs/ink/tuong-gioi-ink-v5ab.mp4. Measure duration, motion_gate --tier A, contact sheet runs/ink/tuong-gioi-ink-v5ab_sheet.png; look at the sheet.

## Constraints
Browse in Helium only, open your own tabs and close them; personal account (flow.google.com/u/1/); never sign in, switch accounts or click Always approve. Do not edit edl-v5a/b/c, shots, build_anim.py, motion_gate.py, assemble_v5.py. No agy, packages or git commits.

## Check / Done when
v5ab mp4 rendered and measured; notes v5-v5ab.md with a per-beat table (source clip, new or reused, credits) and the credit balance before/after.

## Last action (mandatory)
Run: hc send t1d6 "v5ab finished: <n> new clips, credits <before>-><after>, duration <s>, notes v5-v5ab.md"
