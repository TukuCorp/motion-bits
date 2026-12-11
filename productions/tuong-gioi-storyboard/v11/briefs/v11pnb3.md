# Brief v11pnb3: pilot keyframes for v11 (b07 Thạch Sanh, b11 Sơn – Thủy), NB3 at 0 credits

Project root: `C:/Users/tukum/Downloads/motion-bits`
Beats (authoritative): `productions/tuong-gioi-storyboard/v11/beats-v11.json` ids **b07** and **b11**: use `start_frame_prompt_en`, `end_frame_delta_en`, `staging`, `action_verb`, `others_motion`.
Rules: `plans/2026-12-11-tg-v11-workflow.md` sections 0, 1, 3 (R1 integrated painting, R2 staging, R3 every body mid-action, R4 aftermath end frame, R6 nothing the shot can't show, R10 fix it in the still).
Proven NB3 driver (copy into `productions/tuong-gioi-storyboard/v11/pilot/lanes/v11pnb3/`, do not edit the original): `productions/tuong-gioi-storyboard/v10/pilot/lanes/v10pnb3/` (`nb3_drive.js`, `run_nb3.py`, `post.py`, `balance.py`, `NOTES.md` has what worked and the overlay quirks). Pose check: `productions/tuong-gioi-storyboard/runs/tools/pose_check.py`.
Identity reference (copy to `C:/Users/tukum/AppData/Local/Temp/` before attaching): `productions/tuong-gioi-storyboard/v7/lanes/v7bible/linh_sheet.png` (face, hair, clothes only).

## Goal
Four PNGs at 1920x1080 (2K download → `cv2.INTER_LANCZOS4`; load with `cv2.imdecode(np.fromfile(...))`) in `productions/tuong-gioi-storyboard/v11/pilot/frames/`, Personal Pro `/u/1`, 0 credits:
1. `b11_start.png` FIRST (Sơn – Thủy has priority): prompt = `start_frame_prompt_en` verbatim (it starts with the STYLE_LOCK) + linh_sheet attached. Must show: Linh on her staging third at about her `linh_height_pct` (≥ 15 %, face readable in 3/4, NOT a tiny back view in the centre), both gods caught mid-wind-up (body leaning, arm drawn), boulder whole, wave coiled, sky lit by one source. Drop tiny details a wide shot cannot show.
2. `b11_end.png`: NB3 edit of the approved start (start attached as the only ingredient) with `end_frame_delta_en` + "Keep the camera, the valley layout, the palette and Linh's identity unchanged." It must read as the AFTERMATH (boulder gone, wave split by the rock wall, Linh moved along the spine).
3. `b07_start.png` and 4. `b07_end.png` the same way for Thạch Sanh (Thạch Sanh mid-wind-up with the axe, Chằn Tinh rearing with fire, Linh braced on her third at ≥ 30 % height).

## Gates
- `python -X utf8 productions/tuong-gioi-storyboard/runs/tools/pose_check.py <start> <end>` prints OK for both pairs AND `changed` is between **0.15 and 0.35** (R4: aftermath, not a near-copy). Paste the exact output in NOTES.md.
- Look at every frame yourself: Linh's position and height match `staging` within ±10 %, her face is readable, the opponents are mid-action, no text. Measure Linh's bounding-box height and note it.

## Constraints
- 0 credits. If any image call quotes > 0 credits or shows Approve/Reject, click Reject and stop.
- NB3 calls ≤ 16. Tries per frame: b11 up to 3, b07 up to 2. Keep superseded attempts as `<name>_vN.png` in the lane folder.
- Personal Pro `/u/1` only. Never sign in, switch accounts in Google's UI, or pass 2FA/captcha: stop, close your tab, report.
- ONE Helium tab, yours only, opened with `browse tabs --action new --browser helium --url <url>`, closed in a `finally`.

## Out of scope
Veo, video, audio, other beats, editing beats-v11.json, other folders, publishing.

## Done when
1. The four PNGs exist at 1920x1080 and `v11/pilot/lanes/v11pnb3/sheet.png` shows them labelled next to linh_sheet.
2. Both pose_check lines OK with changed in [0.15, 0.35].
3. Balance before = after (home page read).
4. `v11/pilot/lanes/v11pnb3/NOTES.md` starts with ≤ 10 summary lines (outcome, balance before/after, calls, Linh height per frame, defects), then details.

## Report-back (mandatory last action)
`hc send t1m0 "v11pnb3 finished: b07 + b11 pairs in v11/pilot/frames, pose_check changed b07=<x> b11=<y>, 0 cr"`
