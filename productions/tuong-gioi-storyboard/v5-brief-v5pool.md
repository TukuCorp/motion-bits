# Brief v5pool: Flow shot pool list, end-frame queue, Flow browse driver (dry run only)

Folder: productions/tuong-gioi-storyboard (this folder). Plan: ../../plans/2026-12-09-tg-ink-v5-motion-plan.html (read DEC-004, DEC-007, DEC-008, DEC-009, ASM-002, ASM-007, PHASE-05 TASK-05-01..05). Shot rules: runs/SHOT-TEMPLATE-v5.md. Beats: runs/ink/shots/b*.md and panels/ink/b*.png. Today 2026-12-09.

## Goal
Everything needed to start spending Flow credits, without spending any: the shot pool list, the missing end-frame requests, and a browse driver tested up to (not past) the approve step.

## Why
The teaser needs three 60 s versions cut from one pool of ~25 Flow clips (start frame = panel or pose, end frame = an agy-drawn change). Clips are made in Google Flow through the user's own browser (Helium) with the browse tool only: no private Flow APIs, no gflow-cli, no cookies scraping (account risk, user decision).

## Tasks
1. TASK-05-01: write runs/tools/flow_queue.tsv, columns: id, beat, start_png, end_png, model, prompt, take, status, credits, account, out. About 25 rows covering all 15 panels (b01..b08, b09a, b09b, b09c, b10..b12) plus alternates for the strongest beats. Paths relative to this folder. Use existing pairs first: panels/ink/poses/ (b03_p1..p3 incl. p1a/p1b, b07_p1..p3 incl. p2a/p2b) and panels/ink/b*.png. model = "omni-flash-360p-4s" by default (4 credits); "veo-lite-8s" (10 credits) only as an alternate row. status = queued if both PNGs exist, else needs_end. One clear action per prompt (what moves, which direction), and every prompt ends with: "Locked camera unless stated. No new objects, no impact effects, keep the exact black-and-white ink-wash style." Read each panel image before writing its prompt; the motion must be something the panel's composition supports.
2. TASK-05-02: for every needs_end row whose end_png is not already in runs/tools/pose-queue.tsv, append a row there (same columns: window, beat, out, delta; window = next number after the last). One object/limb changed per delta, panel otherwise identical. Do NOT run agy or gen_poses.py (the user runs the queue per agy window).
3. TASK-05-03: write the driver. runs/tools/flow_drive.js = browse execute script(s) for the in-page steps; runs/tools/flow_run.py = Python wrapper that, for one TSV id: copies the two PNGs into C:/Users/tukum/AppData/Local/Temp (the browse file root), runs the browse CLI (browse execute --tab <id> --file <js>; native ~/.local/bin/browse.exe), moves the downloaded mp4 from C:/Users/tukum/Downloads to runs/ink/flow/<id>_t<take>.mp4, ffprobes it, and updates the TSV row (status, credits = balance drop, account, out). Flags: --id, --account work|personal (work = https://flow.google.com/u/0/, personal = https://flow.google.com/u/1/; never switch accounts or sign in yourself), --dry-run (stop before approving and click Reject), --min-credits 10 (read balance first; stop below it). Keep each file <= 1000 lines.
   Facts measured on Flow this morning (use them):
   - Open the tab in Helium: browse tabs --action new --browser helium --url <url>; the result is JSON, parse the tab id; close the tab at the end.
   - Balance: click button "Account details", read text matching /[0-9,]+ Google Flow credits/, then click "Close account panel" (its overlay blocks other clicks otherwise).
   - New project: the "+" / New project button on the account home.
   - Upload: click button "Add ingredients to the prompt box", then setInputFiles on button "Upload media" with both temp paths; click "I agree" if the rights dialog shows; wait ~15 s. In the last run both uploads were attached to the prompt automatically; check for two button "Ingredient" in the snapshot before trying option -> "Add to prompt".
   - Prompt: fill textbox "What do you want to create?" with e.g. "Make ONE video with Omni 1.2 Flash, 4 seconds, 360p, 16:9, Frames to Video: first frame <start name>, last frame <end name> (4 credits). <prompt>", press Enter. The agent replies with a confirmation offering radios "Approve", "Always approve in project", "Reject". Click the radio by its ref from a fresh snapshot (Approve for real runs, Reject for --dry-run). Never pick "Always approve".
   - Done: button "Open video in editor" appears (~75 s for Omni). Click it, click "Download media"; menu items are "360p Original size", "720p Upscaled" (personal Pro only, 0 credits, ~40 s), "270p Animated GIF". Work account: take "360p Original size" (Veo: its original size).
   - execute calls time out at 60 s by default; pass a longer timeout or split steps.
4. Dry run: run python -X utf8 runs/tools/flow_run.py --id <first queued id> --account work --dry-run once. It must reach the confirmation, click Reject, spend 0 credits (balance before = after), leave the TSV row queued, and close its tab. Do NOT approve any generation.

## Constraints
No Flow credit spend, no agy calls, no account switching, no new pip/npm packages, no private APIs. Work only in browser tabs you open. Do not edit the plan, shot configs or renders. No git commits.

## Out of scope
Real generations (the pilot runs next with the user watching), splicing, assembly, edit lists.

## Check / Done when
flow_queue.tsv parses with exactly 11 columns on every row and >= 25 rows; every needs_end row's end_png is in pose-queue.tsv; the dry run printed balance before and after (equal) and the confirmation text; notes in v5-v5pool.md (row count by beat, queued vs needs_end, dry-run log, anything in Flow's UI that differed from the facts above).

## Last action (mandatory)
Run: hc send t1d6 "v5pool finished: <n> rows (<q> queued, <e> needs_end), dry run <PASS|FAIL> credits <before>-><after>, notes v5-v5pool.md"
