# Brief v5flow2: big-move Flow clips on the personal account

Folder: productions/tuong-gioi-storyboard (this folder). Plan: ../../plans/2026-12-09-tg-ink-v5-motion-plan.html (DEC-007, ASM-002, ASM-007, TASK-05-04/05 and the Flow gotchas). Driver notes: v5-v5pool.md. Today 2026-12-09.

## Goal
Generate Omni clips with the 720p upscale for the big-move rows on the PERSONAL account.

## Why
All end frames now exist (v5-v5nb3.md). Subtle rows were routed in-house (status inhouse) because Omni makes them nearly static (v5-v5flowday.md). The work account is at 8 credits for today.

## Tasks
1. Rows to run, in this order, skipping any not status=queued: f13, f14, f24, f26, f27, f02, f25, f30. Each: python -X utf8 runs/tools/flow_run.py --id <id> --account personal. One at a time. Check every mp4 is 1280x720; if it is 640x360, reopen that clip's project and retry the "720p Upscaled" download once (wait for the upscale to finish) before moving on.
2. Do NOT run f21 (Veo) or any row with status inhouse, flow_skip_b03 or flow_deleted. Do not use the work account. Stop if the personal balance drops by more than 40 credits in total.
3. If a run ends with FLOW_DELETED (Flow's filter deleted the clip; credits are refunded): append ONE new row to the TSV copying that row with take+1, status queued and a re-worded prompt (describe the motion more neutrally, e.g. "the student" instead of a name, no "pointing at"), and run it once. If it is deleted again, mark it flow_deleted and move on.
4. Any other failure: rerun that id once. A second failure: stop and report the last 20 lines of output.
5. For every new mp4: make a strip (ffmpeg -i runs/ink/flow/<id>_t<take>.mp4 -vf "fps=3,scale=320:-1,tile=4x3" -frames:v 1 runs/ink/flow/<id>_t<take>_strip.png), look at it, and run python -X utf8 runs/tools/motion_gate.py runs/ink/flow/<id>_t<take>.mp4 --tier B --pop --json. Raw 360p clips are expected to fail pop (it is checked after upscale and splice); record the numbers anyway.

## Constraints
Browse only, tabs you open, close them (the driver does). Never sign in, switch accounts or click "Always approve". No agy calls, no edits to driver code unless a run fails on a UI change (then fix minimally and note it). Do not edit the plan, shot configs or renders. No git commits.

## Out of scope
Personal account, upscales, splicing, new end frames.

## Check / Done when
Each listed row is done, flow_deleted, or skipped with a reason; the TSV credits column for rows run today sums to the balance drop you observed; notes in v5-v5flow2.md: a table id | status | credits | score | pop | pop_local | one line on what the clip shows and whether it matches the prompt (invented events, objects appearing from nothing).

## Last action (mandatory)
Run: hc send t1d6 "v5flow2 finished: <n> done, <d> deleted, personal credits <before>-><after>, notes v5-v5flow2.md"
