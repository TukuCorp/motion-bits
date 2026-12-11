# Brief v10pnb3: pilot keyframes for v10 (b04 layers, b06 pair, b11 pair), NB3 at 0 credits

Project root: `C:/Users/tukum/Downloads/motion-bits`
Beats (authoritative prompts): `productions/tuong-gioi-storyboard/v10/beats-v10.json` (ids b04, b06, b11: use `image_prompt_en`, `layers`, `motion_notes`)
Proven NB3 driver (read-only; copy and adapt into `productions/tuong-gioi-storyboard/v10/pilot/lanes/v10pnb3/`, do NOT edit v8, v9 or runs/tools). The v9 pilot lane already adapted it for the painterly look, start from THAT copy:
- `productions/tuong-gioi-storyboard/v9/pilot/lanes/v9pnb3/` (driver scripts, `NOTES.md` with what worked: native NB3 transparent layers gave a clean alpha with no halo)
- `productions/tuong-gioi-storyboard/v8/prod/lanes/v8nb3/NOTES.md`
- `productions/tuong-gioi-storyboard/runs/tools/pose_check.py`
Identity reference (copy to `C:/Users/tukum/AppData/Local/Temp/` before `setInputFiles`): `productions/tuong-gioi-storyboard/v7/lanes/v7bible/linh_sheet.png` (face, hair, clothes only; picture STYLE comes from the prompt).

## STYLE_LOCK (paste this sentence verbatim at the start of EVERY NB3 prompt)
"Painterly semi-realistic matte painting, visible oil brush texture, near-black shadows with one warm or cold light source, cold teal fog, big simple readable shapes, no text, no letters, no watermark."

## Goal
Make verified keyframes at `1920x1080` PNG (resize from 2K with `cv2.INTER_LANCZOS4`; load with `cv2.imdecode(np.fromfile(...))`) in `productions/tuong-gioi-storyboard/v10/pilot/frames/`, on Personal Pro `/u/1`, 0 Flow credits:
1. **b04 layers** (for 2.5D parallax, no Veo): `b04_bg.png` = b04 `image_prompt_en` WITHOUT Linh, WITHOUT the turtle elders and WITHOUT fog banks (empty misty lakeshore plate with moon, far hills, still water). `b04_turtles.png` = RGBA, the three huge elder turtles (like hills rising from the water) on a TRANSPARENT background, painted in the same light. `b04_fog.png` = RGBA, one wide soft fog bank, transparent background, alpha fading to 0 at all edges. `b04_linh.png` = RGBA, Linh alone, small, on tiptoe at the shore looking up, jade glow `#2fbfa5` on her bag, transparent background. Use Nano Banana 3's native transparent-background request in the Flow image editor (worked in the v9 pilot). For `b04_linh.png` also write a 200% edge crop over mid-grey (`b04_linh_edge200.png`) to check halos.
2. **b06 pair** (Veo Lite): `b06_start.png` from b06 `image_prompt_en`; `b06_end.png` = NB3 edit of the start frame (attach the start as the first ingredient) with delta: "Same scene about six seconds later: the iron chain has whipped across, the coin sacks have burst into a ball of orange fire with gold coins flying outward, a thick smoke column rising, sparks arcing; Linh, the wooden wheel and the palette unchanged."
3. **b11 pair** (Veo Fast epic): `b11_start.png` from b11 `image_prompt_en` drawn at the build-up moment: Sơn Tinh's boulder mid-air and still whole, Thủy Tinh's dragon wave arched high but not yet broken, lightning just starting; `b11_end.png` = edit with delta: "Same scene about seven seconds later: the boulder has shattered against the wave in a white-orange burst of spray and rock fragments, the wave breaking against a risen rock wall, a forked lightning bolt lighting the whole valley; the two gods, Linh, the jade glow and the palette unchanged."
Make every start/end frame SIMPLE for animation: big readable shapes, no fine noise (reference insight: simplify before Veo, fix every defect in the still, not in the video prompt).

## Why
Pilot of the 90 s v10 film (v8 story, painterly look). The pilot judges look and motion before the full run: b04 is a layered parallax (0 cr), b06 and b11 go to Veo frames-to-video.

## Constraints
- Hard cap: 0 credits. If any call quotes more than 0 credits or shows Approve/Reject for an image generation, click Reject and stop.
- NB3 calls <= 22. Retry a failing frame at most once. Keep superseded attempts in the lane folder as `<name>_v1.png`.
- Personal Pro `/u/1` only. Never sign in, switch accounts in Google's UI, or pass 2FA or a captcha: if one appears, stop, close your tab and report.
- ONE Helium tab at a time, your own tab only, close it in a `finally`. Open it with `browse tabs --action new --browser helium --url <url>`.
- No text, letters or watermarks in the pictures except Flow's small sparkle (mask later).
- Run `python -X utf8 productions/tuong-gioi-storyboard/runs/tools/pose_check.py <start> <end>` for b06 and b11; both must print OK (ssim_bg >= 0.80, changed 0.02-0.35). Aim for changed >= 0.08. If b11 fails because the whole sky changes, re-edit once with the sky/valley layout fixed.

## Out of scope
Veo, video, audio, other beats, editing JSON, editing v7/v8/v9 folders, publishing.

## Done when
1. All PNGs above exist at 1920x1080 (RGBA ones keep alpha) and are opened and inspected by you via a contact sheet `v10/pilot/lanes/v10pnb3/sheet.png` (all frames labelled; RGBA ones shown over a checkerboard).
2. pose_check OK on both pairs (paste the exact output in NOTES.md).
3. Credit balance before and after are equal (read from the project home page, not /edit/).
4. `v10/pilot/lanes/v10pnb3/NOTES.md`: balance before/after, NB3 call count, table of deliverables, retries, defects, Linh identity notes.

## Report-back (mandatory last action)
`hc send t1m0 "v10pnb3 finished: frames in v10/pilot/frames, NOTES.md written, 0 cr spent"`
