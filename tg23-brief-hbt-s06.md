# Brief hbt-s06: build and render Shot 6 of "Tưởng Giới" (Hai Bà Trưng motion comic)

Folder: `C:/Users/tukum/Downloads/motion-bits`.
Work only in `productions/tuong-gioi-haibatrung/shots/s06/`. Throwaway files go in `_mb/hbt-s06/`. Today is 2026-12-07 (+07).

Context: 60-second *Tưởng Giới* teaser (`productions/tuong-gioi-haibatrung/`) in the exact flat-vector motion-comic style of Vạn Tích / Vinamation's *Hai Bà Trưng* (`teardown/hai-ba-trung/contact.jpg`). Pilot Shot 1 (`productions/tuong-gioi-haibatrung/shots/s01/sheet.jpg`) passed look-check and sets the visual bar. Other lanes are building other shots in parallel.

Out of scope: other shot folders; editing `productions/tuong-gioi-haibatrung/shared/comic-engine.js` (import from it; put shot-specific helpers in `shots/s06/scene.js`); editing `productions/tuong-gioi/` or `productions/tuong-gioi-binhngo/`.

Decided:
- Canvas: **1920×1080 (16:9), 24 fps**, duration **exactly 7.5 s**.
- Renderer: `python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-haibatrung/shots/s06 --width 1920 --height 1080 --fps 24 --duration 7.5 --out productions/tuong-gioi-haibatrung/shots/s06/s06.mp4 --stills`

## The Shot — s06: TIÊU ĐIỂM t=106s: Bàn Tay Nắm Mai Rùa (Rack-Focus Pivot) (7.5 s)
- **Visual Action:** EXACT HOMAGE to the user's linked t=106s focal moment (ref #10 & #11, shot_010.jpg -> shot_011.jpg)! Left half of frame is a HUGE soft-focus blurred foreground (drawBlurredLayer, blur 14px -> smoothly racking to 6px) showing Linh's crimson sleeve (#841A1C) and hand firmly gripping the ancient gold-bronze Tortoise Shell with a diagonal golden light-beam/relic edge cutting toward lower-right; background right half is RAZOR-SHARP (blur 0px -> gently softening to 4px as focus shifts) in blown-out hazy parchment doorway light (#FBF5D9) where the sage-green Thanh Giang Turtle Attendant steps into frame and bows deeply with hands clasped in oath!
- **Camera / Transition:** Signature shallow-DOF rack-focus pull + slow rightward camera pan revealing the bowing sage-green attendant in hazy doorway light.
- **Palette & Reference Homage:** Ref #10-#11 (t=106s): bold crimson-vs-sage split across frame, blown parchment doorway haze, crisp cream rim-light, deliberate Gaussian foreground blur.

## Mandatory Visual Rules (from `teardown/hai-ba-trung/contact.jpg` & Pilot s01!)
1. **Clean flat-vector motion comic:** 2–3 flat cel tones per form, olive-brown contours (`#484A31`), bright cream rim-lights (`#FFF9EA`), smooth sky/haze gradients — grain-free drama frames!
2. **Sleek character proportions:** Natural short necks, clean 3/4 or profile jawlines, confident almond eyes, expressive brows, crisp hair locks — NO stiff cylindrical necks or staring symmetrical oval faces!
3. **Depth of field (`drawBlurredLayer`):** Use smooth Gaussian blur on foreground silhouettes / rack-focus planes where specified!
4. **Vietnamese text:** Always use NFC precomposed UTF-8 strings (never split combining diacritics with char-by-char spacing!).
5. **Corner badge:** Call `drawCornerBadge(ctx, W, H)` on every drama frame (omit on pitch-black credits).
6. **Deterministic `window.renderAt(t)`:** No `Math.random()` inside `renderAt(t)`.

## Task
1. Look at `teardown/hai-ba-trung/contact.jpg` (especially the referenced frame numbers!), `productions/tuong-gioi-haibatrung/shots/s01/sheet.jpg`, and `productions/tuong-gioi-haibatrung/shared/comic-engine.js`.
2. Build `productions/tuong-gioi-haibatrung/shots/s06/index.html` and `scene.js` (<= 900 lines).
3. Run `--only-stills` first, **LOOK at `sheet.jpg` with your own eyes**, refine any composition/diacritic/DOF issues (1–2 fast rounds), then render the full `s06.mp4` with `--stills`.
4. Write `productions/tuong-gioi-haibatrung/shots/s06/NOTES.md` with ffprobe output and honest visual self-check.

## Done when
`s06.mp4` exists (ffprobe confirms 7.5 s, 1920×1080, 24 fps, audio stream), `sheet.jpg` exists and was visually checked, `NOTES.md` exists.

## Last action (mandatory)
hc send t18k "hbt-s06 finished: s06.mp4 7.5s, sheet productions/tuong-gioi-haibatrung/shots/s06/sheet.jpg"
