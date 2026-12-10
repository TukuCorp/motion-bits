# Brief v8nb3 (L1): NB3 2K keyframes (7 pairs + s10 poster) for Tưởng Giới v8

Project root: `C:/Users/tukum/Downloads/motion-bits`
Shot list (authoritative prompts): `productions/tuong-gioi-storyboard/v8/prod/shots-v8.json`
Workflow & style rules: `plans/2026-12-10-tg-v7-workflow.md` (sections 2–3)
Proven v7 NB3 driver & notes (read-only references — copy/adapt into your lane dir, do NOT edit `v7/` or `runs/tools/`):
- `productions/tuong-gioi-storyboard/v7/lanes/v7bible/nb3_drive.js`
- `productions/tuong-gioi-storyboard/v7/lanes/v7bible/run_nb3.py`
- `productions/tuong-gioi-storyboard/v7/lanes/v7bible/NOTES.md`
- `productions/tuong-gioi-storyboard/runs/tools/pose_check.py`

Fixed reference images (read-only — copy to `C:/Users/tukum/AppData/Local/Temp/` before `setInputFiles`):
- Ink style anchor: `productions/tuong-gioi-storyboard/panels/ink/b12.png`
- Linh master sheet (reused from v7): `productions/tuong-gioi-storyboard/v7/lanes/v7bible/linh_sheet.png`

## Goal
Generate and verify **15 native-2K NB3 keyframes** (resized to `1920x1080` PNG) on Personal Pro (`/u/1`) at **0 Flow credits** — start + end pairs for the 7 new F2V shots (`s01`, `s04`, `s06`, `s07`, `s08`, `s09a`, `s09b`) plus the text-free poster still for `s10` (`s10_start.png` only) — passing `pose_check.py` on all 7 pairs and visual inspection via `identity_sheet.png`.

## Why
Linh's canonical sheet (`linh_sheet.png`) and v7 pilot shots (`s02`, `s03`, `s05`) are already approved and reused at 0 credits. Locking clean, uncluttered monochrome ink-wash keyframes (with exact Linh identity, `#2fbfa5` token continuity, readable faces, and a 100% blank center on `s10`) in 0-credit NB3 stills prevents burning Veo video credits on framing, style, or identity defects.

## Shots in Scope (15 base images; skip `s02`, `s03`, `s05` and `s10_end`)

| Shot | Beat | Output files under `v8/prod/frames/` | Key visual checks |
|---|---|---|---|
| `s01` | `b01` | `s01_start.png`, `s01_end.png` | **5-year-old Linh** (face ~24–30% frame height) + grandmother inside pale mosquito net, oil lamp + crisp black ink shadow-play of Mỵ Châu & An Dương Vương on right net. **ZERO `#2fbfa5` teal, NO crossbody bag, NO turtle shell.** |
| `s04` | `b04` | `s04_start.png`, `s04_end.png` | Wide vertigo shot: black-ink vortex upper-left pouring diagonal coin/joss-paper waterfall; crisp small 15yo Linh silhouette tumbling head-first clamping glowing `#2fbfa5` shell bag; giant moon upper-right crossed by sweeping ink Phoenix. |
| `s06` | `b06` | `s06_start.png`, `s06_end.png` | Medium two-shot under hanging banyan roots: rustic Chú Cuội (conical hat on back, axe on shoulder) + 15yo Linh on his right (face ~22–26% height, holding warm grey-wash lantern, `#2fbfa5` shell peeking from crossbody bag); colossal moon + Chị Hằng silhouette right. |
| `s07` | `b07` | `s07_start.png`, `s07_end.png` | Dramatic low-angle cave pass: Thạch Sanh leaping with axe vs coiling horned Chằn Tinh right; Lý Thông lurking behind lower-right rock; small crisp 15yo Linh silhouette ducking past lower-left exit arch clutching `#2fbfa5` glowing bag. |
| `s08` | `b08` | `s08_start.png`, `s08_end.png` | Diagonal split-valley wide: Sơn Tinh raising peaks left vs Thủy Tinh riding dragon flood wave right; small crisp 15yo Linh sprinting center-bottom ridge holding glowing `#2fbfa5` turtle shell forward projecting teal beam. |
| `s09a` | `b09` | `s09a_start.png`, `s09a_end.png` | Sacred banyan-root arch medium-wide: 15yo Linh center-left (face ~24–28% height) raising glowing `#2fbfa5` shell overhead; right half colossal Thần Kim Quy head in roots + **blank** paper talismans (no text) -> end frame: expanding teal ring burns talismans to ash & Kim Quy's eye ignites `#2fbfa5`. |
| `s09b` | `b09` | `s09b_start.png`, `s09b_end.png` | Intimate close-up of 15yo Linh's face (~32–38% height, 3/4 front) gazing camera-right, upward `#2fbfa5` teal glow from below, faint translucent grandmother silhouette in halo behind shoulder -> end frame: single luminous tear slipped down cheek after slow blink. |
| `s10` | `b10` | `s10_start.png` ONLY | Radial cinema poster (NO horizontal lineup): 15yo Linh foreground center-bottom (face ~22–26% height) holding `#2fbfa5` shell + thin vertical teal thread; outer radial mythic tiers. **CRITICAL: broad ~35% center pale rice-paper area must be 100% BLANK — ZERO calligraphy, letters, text, or seal stamp.** |

## Tasks
1. **Setup (no browser yet):**
   - Create `productions/tuong-gioi-storyboard/v8/prod/frames/` and `productions/tuong-gioi-storyboard/v8/prod/lanes/v8nb3/`.
   - Copy/adapt `v7/lanes/v7bible/nb3_drive.js` and `run_nb3.py` into `v8/prod/lanes/v8nb3/` (keep `v7/` and `runs/tools/` untouched). Ensure your driver preserves the v7 ready-detection fix (require *visible* `"Open image in editor"` and no visible Stop button) and cost-guard (immediately Reject & stop if any positive cost or Approve/Reject dialog appears).
   - Extract exact `nb3_start_prompt` and `nb3_end_prompt` for `s01, s04, s06, s07, s08, s09a, s09b` and `nb3_start_prompt` for `s10` from `productions/tuong-gioi-storyboard/v8/prod/shots-v8.json`. Never attach any rough sketches (`v8/sketches/b0*.svg` or `b0*.png`).
   - Copy `b12.png` and `linh_sheet.png` to `C:/Users/tukum/AppData/Local/Temp/` for `setInputFiles`.
2. **Open ONE Helium tab on Personal Pro (`/u/1`):**
   - `browse tabs --action new --browser helium --url https://flow.google.com/u/1/`
   - Read and log the credit balance BEFORE any generation (from home/project page header avatar / Account details, NOT `/edit/`).
   - If Flow prompts to sign in, switch accounts, pass 2FA, or solve captcha, **stop immediately, close tab, and report**.
3. **Generate the 8 start frames (`s01, s04, s06, s07, s08, s09a, s09b, s10`):**
   - For each shot, attach `linh_sheet.png` + `b12.png` (from Temp) and submit the shot's `nb3_start_prompt` verbatim.
   - Verify the agent reports `0 credits` / `Free`. **If any call quotes > 0 credits or shows Approve/Reject radios, click Reject and STOP immediately.**
   - Download via `"Open image in editor"` -> `"Download media"` -> `"2K Original size"`. Resize to `1920x1080` PNG (`cv2.INTER_LANCZOS4`) and save to `productions/tuong-gioi-storyboard/v8/prod/frames/<shot>_start.png`.
   - Visually inspect each start frame before generating its end frame:
     - Style matches `b12.png` (clean monochrome ink wash, smooth fog, no glossy 3D/photo, no heavy face speckle, single `#2fbfa5` teal accent — and ZERO teal/bag/shell in `s01`).
     - Identity matches `linh_sheet.png` (5yo younger version in `s01`, 15yo canon in `s04..s10`).
     - Face height fits acting-shot target (~22–38% on `s01, s06, s09a, s09b, s10`).
     - `s10_start.png` has a **100% blank pale rice-paper center (~35% area)** with ZERO generated text, kanji, letters, or seal.
     - Retry at most once (max twice on `s10`) if a start frame fails framing, identity, teal leakage (`s01`), or center text (`s10`); keep superseded attempts in `lanes/v8nb3/` as `<shot>_start_v1.png`.
4. **Generate the 7 end frames (`s01, s04, s06, s07, s08, s09a, s09b` — NOT `s10`):**
   - Copy the approved `<shot>_start.png` to `C:/Users/tukum/AppData/Local/Temp/` and attach it as the **first** (and sole) ingredient (proven v7 method; attach `linh_sheet.png` as second ingredient only on retry if face drifts).
   - Submit the shot's `nb3_end_prompt` verbatim. Confirm `0 credits` / `Free` (stop immediately if > 0).
   - Download `"2K Original size"`, resize to `1920x1080` PNG (`cv2.INTER_LANCZOS4`), save to `productions/tuong-gioi-storyboard/v8/prod/frames/<shot>_end.png`.
   - Run `python -X utf8 productions/tuong-gioi-storyboard/runs/tools/pose_check.py productions/tuong-gioi-storyboard/v8/prod/frames/<shot>_start.png productions/tuong-gioi-storyboard/v8/prod/frames/<shot>_end.png`:
     - Require `OK` (`ssim_bg >= 0.80` and `0.02 <= changed_frac <= 0.35`).
     - Aim for `changed_frac >= 0.08` on action shots (`s01, s04, s06, s07, s08, s09a`) so Veo motion does not stall; `s09b` (intimate blink+tear CU) may be lower (`0.02–0.12`) and still pass.
     - Retry at most once per end frame if `pose_check.py` fails or face/background drifts.
5. **Build and visually inspect `identity_sheet.png`:**
   - Save `productions/tuong-gioi-storyboard/v8/prod/lanes/v8nb3/identity_sheet.png` showing `linh_sheet.png`, all 15 frames (`s01..s10` start/end), plus 2x zoomed face crops of Linh from acting/portrait frames (`s01, s06, s09a, s09b, s10`), clearly labelled.
   - Open and inspect `identity_sheet.png` and `s10_start.png` yourself to confirm consistency and zero center text on `s10`.
6. **Closeout:**
   - Read credit balance AFTER all runs (from home/project page, NOT `/edit/`). Must equal balance before (**0 credits spent**).
   - Close your Helium tab (`finally`) and verify `browse tabs` shows none of your tabs left open.
   - Write `productions/tuong-gioi-storyboard/v8/prod/lanes/v8nb3/NOTES.md` containing:
     - Balance before/after (`0` spent) and total NB3 call count (`<= 30`).
     - Table of all 15 deliverables under `v8/prod/frames/` (`1920x1080` verified) + retries kept in `lanes/v8nb3/`.
     - Exact `pose_check.py` output for all 7 pairs (`s01, s04, s06, s07, s08, s09a, s09b`).
     - Visual inspection notes on `identity_sheet.png` (5yo vs 15yo Linh match, zero teal on `s01`, `#2fbfa5` shell continuity `s04..s10`, 100% blank text-free center on `s10`).
     - Confirmation Helium tab is closed.

## Constraints
- **Hard credit cap: 0 credits.** If ANY call quotes `> 0` credits or shows Approve/Reject radios for an image generation, click **Reject** and stop immediately.
- **NB3 call cap: <= 30 calls** (base 15 + up to 15 retries, well within Personal Pro's 75/day 2K quota).
- **Account:** Personal Pro (`/u/1`) ONLY. Never sign in, switch accounts inside Google UI, or pass 2FA/captcha.
- **Helium serial:** ONE tab at a time, own tab only, always close your tab before finishing.
- **Writes:** ONLY under `productions/tuong-gioi-storyboard/v8/prod/frames/` and `productions/tuong-gioi-storyboard/v8/prod/lanes/v8nb3/`. Do NOT edit `shots-v8.json`, `v7/`, `runs/tools/`, or any other file. Never commit. Do not launch subagents.

## Out of scope
Video generation (no Veo/Omni calls), `@Linh` character edits, `s02`/`s03`/`s05` frames, `s10_end.png`, audio, assembly, YouTube upload.

## Done when
- All 15 PNGs (`1920x1080`) exist under `productions/tuong-gioi-storyboard/v8/prod/frames/`: `s01_{start,end}`, `s04_{start,end}`, `s06_{start,end}`, `s07_{start,end}`, `s08_{start,end}`, `s09a_{start,end}`, `s09b_{start,end}`, `s10_start`.
- All 7 pairs pass `pose_check.py` (`ssim_bg >= 0.80`, `changed_frac` in `[0.02, 0.35]`).
- `productions/tuong-gioi-storyboard/v8/prod/lanes/v8nb3/identity_sheet.png` exists and was visually inspected (including blank text-free center on `s10_start.png`).
- `productions/tuong-gioi-storyboard/v8/prod/lanes/v8nb3/NOTES.md` logs balance before/after (`0` spent), call count (`<= 30`), all 7 `pose_check` results, and visual verdicts.
- Helium tab is closed.

## Last action (mandatory)
Run without `--wait`:
`hc send t1j6 "v8nb3 finished: <ok|stopped: reason>, notes productions/tuong-gioi-storyboard/v8/prod/lanes/v8nb3/NOTES.md"`
