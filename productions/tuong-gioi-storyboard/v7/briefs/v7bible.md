# Brief v7bible (S3): Linh visual bible and 3 pilot beat keyframes in Flow NB3

Project root: `C:/Users/tukum/Downloads/motion-bits`
Storyboard: `productions/tuong-gioi-storyboard/v7/beats-v7.json` (read `style`, `linh`, and the 3 pilot beats `v7_03`, `v7_05`, `v7_06`).
Workflow rules: `plans/2026-12-10-tg-v7-workflow.md` (sections 2 and 3).
Proven Flow DOM selectors (read-only reference): `productions/tuong-gioi-storyboard/runs/tools/flow_drive.js` and `productions/tuong-gioi-storyboard/v5-v5nb3.md`.
Pose check tool (read-only): `productions/tuong-gioi-storyboard/runs/tools/pose_check.py`.

## Goal
Produce a locked Linh character sheet, Flow Character `@Linh`, clean world stills, and approved start + end keyframes (`1920x1080` PNG) for the 3 pilot beats (`v7_03`, `v7_05`, `v7_06`) using Google Flow Nano Banana 3 on the personal Pro account (`/u/1`) at **0 credits**, plus a visual `identity_sheet.png` and a 0-credit UI probe checking whether Flow allows combining Frames-to-Video with `@Linh`.

## Why
v4-v6 drew every panel from text alone without a character sheet, so Linh's face, hair, and outfit changed across shots and busy ink speckle caused blurry faces in motion (`v6-final_sheet.png`; `v7tx.md:23-26,45`). Solving identity, framing, and clean ink texture in 0-credit NB3 stills prevents wasting video credits.

## Tasks
1. **Open one Helium tab on personal Pro Flow** (`browse tabs --action new --browser helium --url https://flow.google.com/u/1/`). Read and log the credit balance BEFORE any generation (`Account details` or `.header-user-button` -> `<n> AI credits`). If prompted to sign in, switch accounts, pass 2FA, or solve captcha, stop and report immediately.
2. **Use `panels/ink/b12.png` as the monochrome ink-wash style anchor** (copy to `C:/Users/tukum/AppData/Local/Temp/` when uploading via `setInputFiles`), paired with `beats-v7.json`'s `style.ink` wording (bold dark ink silhouettes, smooth pale silver-grey fog, single `#2fbfa5` teal accent, clean faces with minimal speckle).
3. **Generate Linh Master Character Sheet (`linh_sheet.png`)** in NB3 (native 2K, 0 credits): plain pale rice-paper background showing full-body front view, three-quarter view, back view, and a large sharp face close-up portrait of Linh using the exact `linh` descriptor in `beats-v7.json`. Inspect the downloaded PNG; retry at most twice if views disagree or look glossy/3D. Save best 2K image resized to `1920x1080` (`cv2.INTER_LANCZOS4`) at `productions/tuong-gioi-storyboard/v7/lanes/v7bible/linh_sheet.png`.
4. **Create Flow Character `@Linh` on `/u/1`:** crop/save 1-2 clean plain-background views from `linh_sheet.png` (or use NB3 Image Extract, 0 credits) and create a Flow Character named `Linh` in the project (`research/v7nb3.md:40`). Record the exact Flow UI steps in `NOTES.md`.
5. **Generate start keyframes for the 3 pilot beats (`v7_03_start.png`, `v7_05_start.png`, `v7_06_start.png`):** in each NB3 generation, attach `linh_sheet.png` + `b12.png` (style anchor) and use the beat's `nb3_start_prompt` from `beats-v7.json`. Check visually that Linh's face, chin-length black bob (parted slightly left), white T-shirt, dark jeans, and cloth bag match `linh_sheet.png` and her face occupies ~22-38% of frame height (large and clear, not distant). Download 2K (`2720x1530`) and resize to `1920x1080` PNG.
6. **Generate end keyframes (`v7_03_end.png`, `v7_05_end.png`, `v7_06_end.png`):** for each beat, NB3-edit the approved `<beat>_start.png` using `nb3_end_prompt` from `beats-v7.json` (attach `linh_sheet.png` too if needed to prevent face drift). Download 2K, resize to `1920x1080`, and run `python -X utf8 productions/tuong-gioi-storyboard/runs/tools/pose_check.py <start> <end>`: require `ssim_bg >= 0.80` and `changed_frac` in `[0.02, 0.35]` (aim for `>= 0.08` so video motion does not stall). Retry at most once per frame if `pose_check` fails or face drifts.
7. **0-credit UI probe (Frames-to-Video + `@Linh`):** open a new Flow video prompt on `/u/1`, test whether the UI allows attaching start + end frames AND referencing `@Linh` in one Veo 3.1 Lite (or Omni) prompt. Stop at the confirmation/cost screen, click **`Reject`** (spend **0 credits**), and log the exact wording and whether combining them works.
8. **Build `identity_sheet.png`:** assemble a clean grid PNG (`productions/tuong-gioi-storyboard/v7/lanes/v7bible/identity_sheet.png`) showing `linh_sheet.png` alongside all 6 keyframes (`v7_03/05/06` start & end) plus 2x zoomed face crops of Linh from each keyframe. Look at `identity_sheet.png` and verify consistency.
9. **Read credit balance AFTER all runs** (must equal balance before: **0 credits spent**), close your Helium tab, and write `productions/tuong-gioi-storyboard/v7/lanes/v7bible/NOTES.md`.

## Constraints
- **Credit cap: 0 credits.** If any prompt asks for positive video/image credits or shows `Approve/Reject` during an image edit, click **`Reject`** immediately and stop.
- **NB3 quota cap:** at most **25 NB3 calls** total (well inside Personal Pro's 75/day 2K limit).
- **Account:** Personal Pro (`/u/1`) ONLY (free `/u/0` lacks native 2K). Never switch accounts, sign in, or pass 2FA/captcha.
- **Helium serial:** own tab only, close your tab in `finally` before reporting.
- **Writes:** ONLY under `productions/tuong-gioi-storyboard/v7/lanes/v7bible/`. Do not edit `runs/tools/`, `beats.json`, or any other repo file. Do not commit. Do not launch subagents.

## Out of scope
Video generation (no clicking `Approve` on any video), audio, assembly, YouTube upload, non-pilot beats (`v7_01, v7_02, v7_04, v7_07, v7_08, v7_09`).

## Done when
- `productions/tuong-gioi-storyboard/v7/lanes/v7bible/linh_sheet.png` exists (`1920x1080`)
- All 6 keyframes (`v7_03_start/end.png`, `v7_05_start/end.png`, `v7_06_start/end.png`) exist (`1920x1080`) and pass `pose_check.py`
- `productions/tuong-gioi-storyboard/v7/lanes/v7bible/identity_sheet.png` exists and was visually inspected
- `productions/tuong-gioi-storyboard/v7/lanes/v7bible/NOTES.md` logs balance before/after (0 spent), NB3 call count (<=25), `pose_check` numbers, `@Linh` creation status, and the 0-credit Frames+`@Linh` probe result
- Helium tab is closed.

## Last action (mandatory)
Run without `--wait`:
`hc send t1j6 "v7bible finished: <ok|stopped: reason>, notes productions/tuong-gioi-storyboard/v7/lanes/v7bible/NOTES.md"`
