# Brief v5flowday: spend today's work-account Flow credits on the queued pool rows

Folder: productions/tuong-gioi-storyboard (this folder). Plan: ../../plans/2026-12-09-tg-ink-v5-motion-plan.html (DEC-007, ASM-002, ASM-007, TASK-05-04/05 and the Flow gotchas). Driver notes: v5-v5pool.md. Today 2026-12-09.

## Goal
Generate Omni clips for the queued rows of runs/tools/flow_queue.tsv on the WORK account until its balance is below 10, and leave each clip checked and logged.

## Why
The work account's 50 free credits/day do not roll over. The driver (runs/tools/flow_run.py + flow_drive.js) is proven: f17 and f18 ran end to end today (36 -> 28 -> 24 credits).

## Tasks
1. Rows to run, in this order, skipping any that is not status=queued: f19, f05, f06, f07, f09. Each: python -X utf8 runs/tools/flow_run.py --id <id> --account work. One run at a time. The driver stops itself below 10 credits; when it does, stop.
2. Do NOT run f21 (Veo, 10 credits) and do NOT use --account personal (the caller decides when personal credits are spent).
3. If a run ends with FLOW_DELETED (Flow's filter deleted the clip; credits are refunded): append ONE new row to the TSV copying that row with take+1, status queued and a re-worded prompt (describe the motion more neutrally, e.g. "the student" instead of a name, no "pointing at"), and run it once. If it is deleted again, mark it flow_deleted and move on.
4. Any other failure: rerun that id once. A second failure: stop and report the last 20 lines of output.
5. For every new mp4: make a strip (ffmpeg -i runs/ink/flow/<id>_t<take>.mp4 -vf "fps=3,scale=320:-1,tile=4x3" -frames:v 1 runs/ink/flow/<id>_t<take>_strip.png), look at it, and run python -X utf8 runs/tools/motion_gate.py runs/ink/flow/<id>_t<take>.mp4 --tier B --pop --json. Raw 360p clips are expected to fail pop (it is checked after upscale and splice); record the numbers anyway.

## Constraints
Browse only, tabs you open, close them (the driver does). Never sign in, switch accounts or click "Always approve". No agy calls, no edits to driver code unless a run fails on a UI change (then fix minimally and note it). Do not edit the plan, shot configs or renders. No git commits.

## Out of scope
Personal account, upscales, splicing, new end frames.

## Check / Done when
Each listed row is done, flow_deleted, or skipped with a reason; the TSV credits column for rows run today sums to the balance drop you observed; notes in v5-v5flowday.md: a table id | status | credits | score | pop | pop_local | one line on what the clip shows and whether it matches the prompt (invented events, objects appearing from nothing).

## Last action (mandatory)
Run: hc send t1d6 "v5flowday finished: <n> done, <d> deleted, credits <before>-><after>, notes v5-v5flowday.md"
