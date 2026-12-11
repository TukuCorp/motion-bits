# Brief v9pnb3: pilot keyframes for v9 (b01 layers, b05 pair, b10 pair), NB3 at 0 credits

Project root: `C:/Users/tukum/Downloads/motion-bits`
Beats (authoritative prompts): `productions/tuong-gioi-storyboard/v9/beats-v9.json` (ids b01, b05, b10: use `image_prompt_en`)
Proven NB3 driver (read-only; copy and adapt into `productions/tuong-gioi-storyboard/v9/pilot/lanes/v9pnb3/`, do NOT edit v8 or runs/tools):
- `productions/tuong-gioi-storyboard/v8/prod/lanes/v8nb3/nb3_drive.js`, `run_nb3.py`, `setup.py`, `NOTES.md`, `build_sheet.py`
- `productions/tuong-gioi-storyboard/runs/tools/pose_check.py`
Identity reference (copy to `C:/Users/tukum/AppData/Local/Temp/` before `setInputFiles`): `productions/tuong-gioi-storyboard/v7/lanes/v7bible/linh_sheet.png` (use it for her face, hair, clothes only; the picture STYLE comes from the prompt: painterly semi-realistic matte painting, NOT ink-wash).

## Goal
Make 5 verified keyframes at `1920x1080` PNG (resize from 2K with `cv2.INTER_LANCZOS4`; load with `cv2.imdecode(np.fromfile(...))`) in `productions/tuong-gioi-storyboard/v9/pilot/frames/`, on Personal Pro `/u/1`, 0 Flow credits:
1. `b05_start.png` from beat b05 `image_prompt_en`, and `b05_end.png` = NB3 edit of the start frame (attach the start as first ingredient) with this delta: "Same scene a few seconds later: the tide-host has advanced closer, the lead boat larger in the middle of the frame, banners blown further right, the near fog bank shifted right, the shore torch leaning; Linh, the shore rocks and the palette unchanged."
2. `b10_start.png` from b10 `image_prompt_en`, and `b10_end.png` by edit: "Same scene a beat later: the fireball has expanded to fill the center-right, the two thrown figures are higher and further right mid-arc, burning arrows are now landing on the lead boat's deck, more smoke columns; Linh, her boat and her raised jade shell unchanged."
3. `b01_bg.png`: b01 `image_prompt_en` WITHOUT Linh (an empty spot on the foreground right where she will be composited), no people in the foreground; elder silhouettes in the background stay.
4. `b01_linh.png`: RGBA, Linh alone (black chin-length bob, white t-shirt, dark rolled jeans, canvas crossbody bag, leaning three-quarter over a table as in b01, jade glow `#2fbfa5` on her hands and chin), on a TRANSPARENT background. Try Nano Banana 3's native transparent-background / layer feature in the Flow image editor. If it is not available in the UI, do NOT cut her out of a finished panel (known to leave seams): stop on this item, record what the UI offers, and continue with items 1-3.
For b01 add a 200% crop of the alpha edge (`b01_linh_edge200.png`) over a mid-grey background to check for halos.

## Why
This is the pilot for the 90 s v9 film. The pilot judges the look and motion before the full run: b05 and b10 go to Veo frames-to-video, b01 is a 2.5D parallax from two layers (bg plate + Linh layer) in ffmpeg.

## Constraints
- Hard cap: 0 credits. If any call quotes more than 0 credits or shows Approve/Reject for an image generation, click Reject and stop.
- NB3 calls <= 16. Retry a failing frame at most once. Keep superseded attempts in the lane folder as `<name>_v1.png`.
- Personal Pro `/u/1` only. Never sign in, switch accounts in Google's UI, or pass 2FA or a captcha: if one appears, stop, close your tab and report.
- ONE Helium tab at a time, your own tab only, close it in a `finally`. Open it with `browse tabs --action new --browser helium --url <url>`.
- No text, letters or watermarks in the pictures except Flow's small sparkle.
- Run `python -X utf8 productions/tuong-gioi-storyboard/runs/tools/pose_check.py <start> <end>` for b05 and b10; both must print OK (ssim_bg >= 0.80, changed 0.02-0.35). Aim for changed >= 0.08.

## Out of scope
Veo, video, audio, other beats, editing JSON, editing v7 or v8 folders, publishing.

## Done when
1. The 4 PNGs of items 1-3 plus `b01_linh.png` (or the stop note) exist at 1920x1080 and are opened and inspected by you via a contact sheet `v9/pilot/lanes/v9pnb3/sheet.png` (all frames labelled).
2. pose_check OK on both pairs (paste the exact output in NOTES.md).
3. Credit balance before and after are equal (read from the project home page, not /edit/).
4. `v9/pilot/lanes/v9pnb3/NOTES.md`: balance before/after, NB3 call count, table of deliverables, retries, what the transparent-layer UI offered, notes on Linh identity and any defects.

## Report-back (mandatory last action)
`hc send t1m0 "v9pnb3 finished: frames in v9/pilot/frames, NOTES.md written, 0 cr spent"`
