# Brief v7flow (S4): native-720p Flow video takes for the 3 pilot beats

Project root: `C:/Users/tukum/Downloads/motion-bits`
Storyboard: `productions/tuong-gioi-storyboard/v7/beats-v7.json` (`v7_03`, `v7_05`, `v7_06`).
Approved keyframes & probe notes: `productions/tuong-gioi-storyboard/v7/lanes/v7bible/` (`linh_sheet.png`, `v7_*_start/end.png`, `NOTES.md`).
Workflow & credit rules: `plans/2026-12-10-tg-v7-workflow.md` (section 3).
Proven Flow DOM selectors (read-only): `productions/tuong-gioi-storyboard/runs/tools/flow_drive.js`.

## Goal
Generate native 720p video takes (`1280x720`) in Google Flow for the 3 pilot beats (`v7_03` 8 s, `v7_05` 8 s, `v7_06` 6 s) within a **60-credit hard cap** and **<=2 takes per beat**, spending work account (`/u/0`, 50 free/day) credits FIRST on native-720p takes and using personal Pro (`/u/1`) only for overflow or peak-hour fallback. Log every balance read in `productions/tuong-gioi-storyboard/v7/CREDITS.md` and inspect a 3 fps contact strip per take.

## Why
Every v5-v6 Flow clip ran Omni 360p upscaled to 720p, which blurred faces (`v7nb3.md:69`). Veo 3.1 Lite generates **native 720p** at **10 credits flat** for 4 s, 6 s, or 8 s on both work free and personal Pro (`v7nb3.md:50`), so Take 1 across all 3 pilot beats costs 30 credits (fitting inside one day of free work credits).

## Tasks
1. **Read `v7/lanes/v7bible/NOTES.md`** first to verify all 6 keyframes exist and see whether the S3 UI probe confirmed combining Frames-to-Video + `@Linh`.
2. **Account order and model routing:**
   - Start on **work account (`/u/0`)**: open one Helium tab (`https://flow.google.com/u/0/`). Read and log balance BEFORE any take.
   - **NEVER run 360p Omni on `/u/0`** (free account cannot upscale 360p, `v7nb3.md:47,83`). On `/u/0`, use **Veo 3.1 Lite (native 720p, 10 credits flat)** for `v7_03` (8 s), `v7_05` (8 s), and `v7_06` (6 s).
   - If the S3 probe showed Frames-to-Video + `@Linh` works in one call, recreate `@Linh` on `/u/0` (0 credits, upload `linh_sheet.png`) before running work takes; otherwise attach the NB3-baked `<beat>_start.png` + `<beat>_end.png` frames directly (Linh is already locked inside both frames).
   - If `/u/0` drops below 10 credits or hits a peak-hour non-subscriber block (~14:00-17:00 UTC, `v7nb3.md:48`), close the `/u/0` tab, open `/u/1` (personal Pro) in a fresh tab, read its balance, and finish remaining takes there. Never click an in-page account switcher; always use explicit `/u/0/` vs `/u/1/` URLs.
3. **For each beat (`v7_03`, `v7_05`, `v7_06`) — Take 1:**
   - Copy `<beat>_start.png` and `<beat>_end.png` to `C:/Users/tukum/AppData/Local/Temp/` for upload.
   - Open new Flow project, upload frames, attach start then end in order, select **Veo 3.1 Lite** with the beat's `flow_dur` (`8s` for `v7_03`, `8s` for `v7_05`, `6s` for `v7_06`, 16:9), paste the beat's `flow_prompt` from `beats-v7.json` (strip `@Linh` token if `@Linh` is not attached in this mode).
   - Read the live confirmation cost BEFORE approving. Verify it matches `10 credits` (stop if cost is unexpected or would exceed the remaining 60-credit pilot budget). Click **`Approve`** — **NEVER click `"Always approve in project"`**.
   - Wait for `"Open video in editor"` -> `"Download media"` enabled -> download `"720p Original size"`. Move downloaded MP4 to `productions/tuong-gioi-storyboard/v7/lanes/v7flow/<beat>_t1.mp4`.
   - Read balance AFTER generation and immediately append a row to `productions/tuong-gioi-storyboard/v7/CREDITS.md`.
   - If Flow's filter deletes the clip (`"Video has been deleted"` persisting across checks, `runs/tools/flow_drive.js:276-294`), log `flow_deleted` (0 net credits, refunded within 1 h), reword the prompt once more neutrally, and retry.
4. **Verify every take immediately before deciding on Take 2:**
   - Run `ffprobe` on `<beat>_t1.mp4`: confirm `1280x720`, duration matches target (`~6-8 s`).
   - Build a 3 fps contact strip: `ffmpeg -y -i <beat>_t1.mp4 -vf "fps=3,scale=320:-2,tile=6x4" -frames:v 1 productions/tuong-gioi-storyboard/v7/lanes/v7flow/<beat>_t1_strip.png`.
   - **Look at the strip.** Accept Take 1 if Linh's face is clear and matches `linh_sheet.png`, the core action moves cleanly, and there is no face melt or morph smear.
   - Run **Take 2** (max 1 retake per beat, adjusting prompt wording to fix the specific Take 1 defect) ONLY if Take 1 fails visual check AND total pilot spend stays `<=60 credits`.
5. **Write `productions/tuong-gioi-storyboard/v7/lanes/v7flow/NOTES.md`** with per-beat winner (`<beat>_t<n>.mp4`), exact clean trim span (`in`/`out` seconds if any head/tail needs trimming), `ffprobe` facts, strip verdicts, and credit summary matching `v7/CREDITS.md`. Close your Helium tab.

## Constraints
- **Hard credit cap: 60 credits total across both accounts**, **<=2 takes per beat**.
- **Account order:** `/u/0` (work free) FIRST for native 720p takes -> `/u/1` (personal Pro) ONLY if `/u/0` < 10 credits or peak-blocked. Never run 360p on `/u/0`.
- **Helium serial:** own tab only, close tab when done. Never sign in, switch accounts inside Google UI, or pass 2FA/captcha.
- **No warps/heat-haze.** Raw Flow takes only.
- **Writes:** ONLY `productions/tuong-gioi-storyboard/v7/lanes/v7flow/**` and `productions/tuong-gioi-storyboard/v7/CREDITS.md`. Do not edit `runs/tools/`, `beats.json`, or any other file. Do not commit.

## Out of scope
NB3 image edits, audio mixing, final assembly, YouTube upload, non-pilot beats.

## Done when
- Three accepted native-720p clips exist under `productions/tuong-gioi-storyboard/v7/lanes/v7flow/` (`v7_03`, `v7_05`, `v7_06`), each with `ffprobe` verified and its 3 fps strip inspected
- `productions/tuong-gioi-storyboard/v7/CREDITS.md` reconciles every balance drop (`total_spent <= 60`)
- `productions/tuong-gioi-storyboard/v7/lanes/v7flow/NOTES.md` names the winning file and clean span per beat
- Helium tab is closed.

## Last action (mandatory)
Run without `--wait`:
`hc send t1j6 "v7flow finished: <ok|stopped: reason>, notes productions/tuong-gioi-storyboard/v7/lanes/v7flow/NOTES.md"`
