# Brief v5nb3: remaining end frames via Flow Nano Banana 3 image edit (personal account, 0 credits)

Folder: productions/tuong-gioi-storyboard (this folder). Plan: ../../plans/2026-12-09-tg-ink-v5-motion-plan.html (TASK-05-02 and the Flow gotchas). Driver to extend: runs/tools/flow_run.py + runs/tools/flow_drive.js (read v5-v5pool.md and v5-v5flowday.md first). Today 2026-12-09.

## Goal
Every row of runs/tools/flow_queue.tsv with status needs_end gets its end frame drawn through Google Flow's Nano Banana 3 image edit on the PERSONAL account, checked, and the row set to queued.

## Why
agy's weekly image cap is spent until ~2026-12-15. Flow's Nano Banana 3 edit on the personal Pro account is free (tested today: "Free (0 credits)", balance unchanged at 1,046) and passed pose_check on b09b.

## Tasks
1. Add an image-edit mode to the driver: python -X utf8 runs/tools/flow_run.py --edit-end <flow_queue id> --account personal. Steps measured today:
   - Open https://flow.google.com/u/1/ in a new Helium tab (browse tabs new, browser helium; parse the JSON tab id), click the "New project" button.
   - Copy panels/ink/<beat>.png to C:/Users/tukum/AppData/Local/Temp/flow_<beat>.png. Click button "Add ingredients to the prompt box", setInputFiles on button "Upload media", click "I agree" if shown, wait ~12 s, press Escape. The upload did NOT auto-attach: click "Add ingredients to the prompt box" again, click option "flow_<beat>.png Image", then "Add to prompt" if present; confirm one button "Ingredient".
   - Fill textbox "What do you want to create?" with: "Edit this image (flow_<beat>.png), make ONE image, same size and 16:9 framing: <delta from runs/tools/pose-queue.tsv for that end_png> Keep the composition, framing, camera, background, line weight, ink-wash texture, lighting and every other character pixel-identical; change ONLY what is described. Tell me the credit cost before generating." and press Enter.
   - The reply must say "Free (0 credits)". If it states any credit cost above 0, or shows Approve/Reject radios with a cost, click Reject and stop the whole run (report it). Free edits generate without an approve click; wait for "Your edited image is ready." (~50 s).
   - Click the image tile in the grid (it opens /edit/...), click the button whose name matches /Download/, click menuitem "2K Original size (2K)". The file lands in C:/Users/tukum/Downloads named like flow_<beat>.png_<hash>.png; take the newest file created after the click.
   - Resize with cv2 (INTER_LANCZOS4) to the panel's exact size and write to the row's end_png path; delete the raw download. Close the tab.
2. Run python -X utf8 runs/tools/pose_check.py panels/ink/<beat>.png <end_png> --json. ok=true -> set the row status queued. ok=false -> retry once with the same prompt in a new project; a second fail -> status end_failed and keep the image as <name>_rejected.png.
3. Read balance (Account details) before the first and after the last edit; it must not drop.
4. Run all needs_end rows, one at a time. If Flow deletes an image or refuses, mark end_failed and continue.
5. Make one contact sheet runs/ink/flow/nb3_ends_sheet.png (panel | end frame pairs, 480 px wide each) and look at it; for each pair note whether the change matches the delta and nothing else moved.

## Constraints
Personal account only (/u/1/), browse only, your own tabs, never sign in or switch accounts, never click "Always approve". Zero credit spend. Do not run video generations. Keep files <= 1000 lines. Do not edit the plan or renders. No git commits.

## Out of scope
Video clips, splicing, the work account.

## Check / Done when
No needs_end rows remain (each is queued or end_failed); every queued end_png passes pose_check; balance before = after; notes in v5-v5nb3.md: table id | end_png | ssim_bg | changed_frac | ok | one-line visual note.

## Last action (mandatory)
Run: hc send t1d6 "v5nb3 finished: <q> end frames queued, <f> failed, credits <before>-><after>, notes v5-v5nb3.md"
