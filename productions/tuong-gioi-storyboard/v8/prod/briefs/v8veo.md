# Brief v8veo (L2): Native-720p Veo 3.1 Lite F2V takes for Tưởng Giới v8 (cap 100 cr)

Project root: `C:/Users/tukum/Downloads/motion-bits`
Shot list (authoritative motion prompts & trims): `productions/tuong-gioi-storyboard/v8/prod/shots-v8.json`
Credit plan & budget: `productions/tuong-gioi-storyboard/v8/prod/CREDITS-ESTIMATE.md` (Expected 90 cr; **hard cap 100 cr**)
Approved keyframes (input from L1): `productions/tuong-gioi-storyboard/v8/prod/frames/` (`s01, s04, s06, s07, s08, s09a, s09b` start/end PNGs) and `productions/tuong-gioi-storyboard/v8/prod/lanes/v8nb3/NOTES.md`
Workflow & credit rules: `plans/2026-12-10-tg-v7-workflow.md` (sections 2–3)
Proven v7 Flow driver & notes (read-only references — copy/adapt into your lane dir, do NOT edit `v7/` or `runs/tools/`):
- `productions/tuong-gioi-storyboard/v7/lanes/v7flow/flow_v7_drive.js`
- `productions/tuong-gioi-storyboard/v7/lanes/v7flow/lane.py`
- `productions/tuong-gioi-storyboard/v7/lanes/v7flow/NOTES.md`
- `productions/tuong-gioi-storyboard/v7/CREDITS.md`

## Goal
Generate and visually verify native-720p (`1280x720`, 24 fps, 8 s) **Veo 3.1 Lite Frames-to-Video** takes for the **7 new F2V shots** (`s01`, `s04`, `s06`, `s07`, `s08`, `s09a`, `s09b`) within a **100-credit hard cap** (expected 90 cr: 7 Take 1s + up to 2 planned retakes on `s07`/`s09a`, max 10 takes total, `<= 2` takes per shot). Record every live credit quote and balance read in `productions/tuong-gioi-storyboard/v8/prod/CREDITS.md` and name the winning take + exact clean trim span for each shot in `NOTES.md` and `prod/takes/manifest.json`.

## Why
`s02`, `s03`, and `s05` reuse accepted v7 pilot takes (`v7_03`, `v7_05`, `v7_06`) at 0 credits, and `s10` uses a 0-credit `still+push` poster with `_title_paths.svg`. Shooting all 7 remaining F2V beats on Veo 3.1 Lite native 720p (10 cr flat per 8 s clip) completes the full 60 s silent cut inside the user-approved 100-credit cap.

## Shots in Scope (7 shots — do NOT shoot `s02`, `s03`, `s05`, or `s10`)

| Shot | Beat | Target trim dur (s) | Flow model & gen dur | Expected takes | Pass priority & strip watch-outs |
|---|---|---:|---|---:|---|
| `s01` | `b01` | `6.0` (`0.00–6.00`) | Veo 3.1 Lite F2V, **8 s** (10 cr) | 1 | 5yo Linh face sharp, hand vow + lamp flicker + drifting shadow feathers; ZERO teal leakage. |
| `s04` | `b04` | `4.0` (`0.00–4.00`) | Veo 3.1 Lite F2V, **8 s** (10 cr) | 1 | Diagonal coin/joss-paper rush, tumbling Linh silhouette clean, Phoenix wingbeat across moon. |
| `s06` | `b06` | `6.0` (`0.00–6.00`) | Veo 3.1 Lite F2V, **8 s** (10 cr) | 1 | Chú Cuội pointing + walking two paces level with 15yo Linh; Linh's face clear, lantern sway smooth, no extra figures. |
| `s07` | `b07` | `5.0` (`0.00–5.00`) | Veo 3.1 Lite F2V, **8 s** (10 cr) | **1–2** | High-complexity multi-figure fight: watch for axe/serpent limb smear or Linh silhouette melting. |
| `s08` | `b08` | `5.0` (`0.00–5.00`) | Veo 3.1 Lite F2V, **8 s** (10 cr) | 1 | Peaks rising left, dragon wave cresting right, Linh sprinting center ridge with `#2fbfa5` beam intact. |
| `s09a` | `b09` | `5.0` (`0.00–5.00`) | Veo 3.1 Lite F2V, **8 s** (10 cr) | **1–2** | Climax seal-break: watch Linh's face sharpness, clean `#2fbfa5` ring expansion burning talismans, Kim Quy eye opening teal. |
| `s09b` | `b09` | `3.0` (`0.00–3.00`) | Veo 3.1 Lite F2V, **8 s** (10 cr) | 1 | Intimate face CU: zero face melt, clean single blink + tear, faint grandma silhouette holds cleanly. |

## Tasks
1. **Preflight (before opening browser):**
   - Read `productions/tuong-gioi-storyboard/v8/prod/lanes/v8nb3/NOTES.md` and confirm all 14 F2V keyframes (`s01, s04, s06, s07, s08, s09a, s09b` start & end PNGs) exist under `productions/tuong-gioi-storyboard/v8/prod/frames/`. If any frame is missing, stop and report.
   - Create `productions/tuong-gioi-storyboard/v8/prod/takes/` and `productions/tuong-gioi-storyboard/v8/prod/lanes/v8veo/`.
   - Copy/adapt `v7/lanes/v7flow/flow_v7_drive.js` and `lane.py` into `v8/prod/lanes/v8veo/` (keep `v7/` and `runs/tools/` untouched). Keep the two-step `confirm_probe` (reads live cost text **without clicking**) -> `confirm_decide` (clicks plain `Approve` or `Reject` only after verifying cost & budget).
   - Extract `veo_motion_prompt` for each of the 7 shots from `shots-v8.json`. Verify **ZERO `@Linh` tokens** appear in any prompt (frames-only F2V; identity is already baked into the start/end frames).
   - Initialize `productions/tuong-gioi-storyboard/v8/prod/CREDITS.md` (modeled on `v7/CREDITS.md`, adding a `running_spent` column and hard cap `100 cr`).
2. **Account routing (Work `/u/0` first -> Personal Pro `/u/1`):**
   - Open ONE Helium tab on **Work `/u/0`**: `browse tabs --action new --browser helium --url https://flow.google.com/u/0/`. Read and log its balance in `prod/CREDITS.md`.
   - If `/u/0` prompts to sign in, switch accounts, pass 2FA, or solve captcha, **stop immediately, close tab, and report**.
   - **NEVER run 360p Omni on `/u/0`.** Use **Veo 3.1 Lite, 8 seconds, Frames to Video (10 cr flat)** only.
   - If `/u/0 >= 10 cr`, spend `/u/0` first down to `< 10 cr` (if `/u/0` hits a peak-hour non-subscriber block ~14:00–17:00 UTC, stop using `/u/0`).
   - When `/u/0 < 10 cr` or peak-blocked, close the `/u/0` tab, open a fresh tab on **Personal Pro `/u/1`** (`https://flow.google.com/u/1/`), read and log its starting balance in `prod/CREDITS.md`, and run remaining takes there. Never click Google's in-page account switcher.
3. **Pass 1 — Shoot Take 1 for ALL 7 shots first (`7 x 10 = 70 cr`):**
   - Order: `s01`, `s04`, `s06`, `s07`, `s08`, `s09a`, `s09b` (so every shot gets a take before any retake budget is spent).
   - For each shot:
     - Copy `<shot>_start.png` and `<shot>_end.png` to `C:/Users/tukum/AppData/Local/Temp/flow_v8_<shot>_{start,end}.png`.
     - Open a fresh Flow project tab on the active account, upload and attach start then end in order (verify `ingredients=2`).
     - Submit prompt in the proven v7 format:
       `"Make ONE video with Veo 3.1 Lite, 8 seconds, Frames to Video: first frame flow_v8_<shot>_start.png, last frame flow_v8_<shot>_end.png (10 credits). <veo_motion_prompt>"`
       (Always request **8 seconds** — Veo 3.1 Lite refuses shorter durations; assembly trims to target `dur`.)
     - Run `confirm_probe` and **read the live credit quote BEFORE approving**. Verify:
       1. Live quote says **10 credits** and **Veo 3.1 - Lite** (8-second).
       2. `running_spent + 10 <= 100`.
       If either fails, click **Reject**, log in `CREDITS.md`, close tab, and **STOP**.
     - Click plain **`Approve`** — **NEVER click `"Always approve in project"`**.
     - Wait for `"Open video in editor"` -> `"Download media"` -> **`"720p Original size"`**. Save MP4 to `productions/tuong-gioi-storyboard/v8/prod/takes/<shot>_t1.mp4`.
     - Note from v7: if the first download wait times out near 420 s while Flow finishes rendering, check the project page before retrying so you do not double-spend; read post-take balance from the project page ("Account details") or a fresh home tab (NOT `/edit/`). Immediately append the row + updated `running_spent` to `prod/CREDITS.md`.
     - If Flow's safety filter deletes a clip (`"Video has been deleted"` persisting across checks), log `flow_deleted` (0 net credits, refunded within ~1 h), reword the prompt once more neutrally, and retry.
     - Immediately verify each downloaded MP4:
       - `ffprobe` confirms `1280x720`, ~7.9–8.0 s, h264.
       - Build 3 fps contact strip: `ffmpeg -y -i productions/tuong-gioi-storyboard/v8/prod/takes/<shot>_t1.mp4 -vf "fps=3,scale=320:-2,tile=6x4" -frames:v 1 productions/tuong-gioi-storyboard/v8/prod/lanes/v8veo/<shot>_t1_strip.png`.
       - **Visually inspect `<shot>_t1_strip.png`** right away: record verdict (`accept` or `retake-candidate` with exact defect) and best clean trim span `[in, out]` of exact length `dur` (`s01`: 6.0 s, `s04`: 4.0 s, `s06`: 6.0 s, `s07`: 5.0 s, `s08`: 5.0 s, `s09a`: 5.0 s, `s09b`: 3.0 s) that avoids any tail reversal or mid-clip smear.
     - Close the project tab cleanly after reading balance.
4. **Pass 2 — Selective Take 2 retakes (ONLY if needed AND `running_spent + 10 <= 100`):**
   - Remaining budget after Pass 1 is `<= 30 cr` (up to **3 retakes max**, `<= 2` takes per shot).
   - Only shoot Take 2 (`<shot>_t2.mp4` + `<shot>_t2_strip.png`) for shots whose Take 1 failed visual strip check (face melt, heavy morph smear, frozen action, wrong direction/teal error — expected candidates `s07` and `s09a`). Adjust the prompt slightly to fix the specific Take 1 defect.
   - Skip Pass 2 completely for any shot whose Take 1 already passes cleanly (saving credits is good!).
   - **HARD STOP at `running_spent == 100` credits** — never click Approve if `running_spent + 10 > 100`.
5. **Write machine-readable manifest + NOTES + final reconciliation:**
   - Write `productions/tuong-gioi-storyboard/v8/prod/takes/manifest.json` mapping each of the 7 shot IDs to its winning file (`productions/tuong-gioi-storyboard/v8/prod/takes/<shot>_t<n>.mp4`), chosen take number, `trim_in`, `trim_out` (where `trim_out - trim_in == dur` from `shots-v8.json`, within `[0.0, clip_dur]`), and one-line visual verdict.
   - Finalize `productions/tuong-gioi-storyboard/v8/prod/CREDITS.md` with a Reconciliation section verifying every balance drop on `/u/0` and `/u/1` and confirming `total_spent <= 100`.
   - Write `productions/tuong-gioi-storyboard/v8/prod/lanes/v8veo/NOTES.md` with: winners table (shot, file, `trim_in`, `trim_out`, ffprobe facts), per-take strip inspection verdicts, credit reconciliation matching `prod/CREDITS.md`, and confirmation all Helium tabs are closed.

## Constraints
- **HARD CREDIT CAP: 100 credits total spent across `/u/0` and `/u/1`.** Stop immediately before any Approve that would push `total_spent > 100`. Max `<= 2` takes per shot.
- **Read live credit quote before EVERY Approve.** Never click `"Always approve in project"`.
- **Account order:** `/u/0` first if `>= 10 cr` (and not peak-blocked), then `/u/1`. Never run 360p on `/u/0`. Never sign in, switch accounts inside Google UI, or pass 2FA/captcha.
- **Model:** Veo 3.1 Lite F2V, native 720p, **8 s only** (`10 cr` flat), frames-only (no `@Linh`).
- **Helium serial:** ONE tab at a time, own tab only, always close all your tabs in `finally`.
- **No warps/heat-haze.** Raw Flow takes only.
- **Writes:** ONLY under `productions/tuong-gioi-storyboard/v8/prod/takes/`, `productions/tuong-gioi-storyboard/v8/prod/lanes/v8veo/`, and `productions/tuong-gioi-storyboard/v8/prod/CREDITS.md`. Do NOT edit `shots-v8.json`, `v8/prod/frames/`, `v7/`, or `runs/tools/`. Never commit. Do not launch subagents.

## Out of scope
NB3 image edits, `s02`/`s03`/`s05` reshoots, `s10` video, audio, assembly, YouTube upload.

## Done when
- All 7 shots (`s01, s04, s06, s07, s08, s09a, s09b`) have an accepted native-720p (`1280x720`) MP4 under `productions/tuong-gioi-storyboard/v8/prod/takes/`, each `ffprobe`-verified and 3 fps strip-inspected under `v8/prod/lanes/v8veo/`.
- `productions/tuong-gioi-storyboard/v8/prod/takes/manifest.json` lists the winner path and exact `[trim_in, trim_out]` span for all 7 shots.
- `productions/tuong-gioi-storyboard/v8/prod/CREDITS.md` reconciles every balance read and confirms `total_spent <= 100`.
- `productions/tuong-gioi-storyboard/v8/prod/lanes/v8veo/NOTES.md` summarizes winners, trims, strip verdicts, and credits.
- All Helium tabs closed.

## Last action (mandatory)
Run without `--wait`:
`hc send t1j6 "v8veo finished: <ok|stopped: reason>, notes productions/tuong-gioi-storyboard/v8/prod/lanes/v8veo/NOTES.md"`
