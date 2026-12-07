# Brief hbt-s02: build and render Shot 2 of "Tưởng Giới" (Hai Bà Trưng motion comic)

Folder: `C:/Users/tukum/Downloads/motion-bits`.
Work only in `productions/tuong-gioi-haibatrung/shots/s02/`. Throwaway files go in `_mb/hbt-s02/`. Today is 2026-12-07 (+07).

Context: 60-second *Tưởng Giới* teaser (`productions/tuong-gioi-haibatrung/`) in the exact flat-vector motion-comic style of Vạn Tích / Vinamation's *Hai Bà Trưng* (`teardown/hai-ba-trung/contact.jpg`). Pilot Shot 1 (`productions/tuong-gioi-haibatrung/shots/s01/sheet.jpg`) passed look-check and sets the visual bar. Other lanes are building other shots in parallel.

Out of scope: other shot folders; editing `productions/tuong-gioi-haibatrung/shared/comic-engine.js` (import from it; put shot-specific helpers in `shots/s02/scene.js`); editing `productions/tuong-gioi/` or `productions/tuong-gioi-binhngo/`.

Decided:
- Canvas: **1920×1080 (16:9), 24 fps**, duration **exactly 6.0 s**.
- Renderer: `python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-haibatrung/shots/s02 --width 1920 --height 1080 --fps 24 --duration 6.0 --out productions/tuong-gioi-haibatrung/shots/s02/s02.mp4 --stills`

## The Shot — s02: Đêm Trăng & Lời Bà Kể (Spotlight Cradle) (6.0 s)
- **Visual Action:** Exact homage to ref #04 (spotlight cradle on dark indigo): single warm cream/gold conical top-down spotlight illuminating Grandmother cradling 5-year-old Linh in warm crimson/sage blankets against a deep dark navy-black background (#0D131A); soft glowing golden vector motifs of An Dương Vương's crossbow and white goose feathers drift gently inside the beam above them.
- **Camera / Transition:** Slow tender push-in (scale 1.00 -> 1.12) under the top spotlight cone.
- **Palette & Reference Homage:** Ref #04: deep dark navy-black surround, warm honey/parchment spotlight cone (#FBF5D9/#F1BB86), crimson & sage textiles, bright cream rim-lights.

## Mandatory Visual Rules (from `teardown/hai-ba-trung/contact.jpg` & Pilot s01!)
1. **Clean flat-vector motion comic:** 2–3 flat cel tones per form, olive-brown contours (`#484A31`), bright cream rim-lights (`#FFF9EA`), smooth sky/haze gradients — grain-free drama frames!
2. **Sleek character proportions:** Natural short necks, clean 3/4 or profile jawlines, confident almond eyes, expressive brows, crisp hair locks — NO stiff cylindrical necks or staring symmetrical oval faces!
3. **Depth of field (`drawBlurredLayer`):** Use smooth Gaussian blur on foreground silhouettes / rack-focus planes where specified!
4. **Vietnamese text:** Always use NFC precomposed UTF-8 strings (never split combining diacritics with char-by-char spacing!).
5. **Corner badge:** Call `drawCornerBadge(ctx, W, H)` on every drama frame (omit on pitch-black credits).
6. **Deterministic `window.renderAt(t)`:** No `Math.random()` inside `renderAt(t)`.

## Task
1. Look at `teardown/hai-ba-trung/contact.jpg` (especially the referenced frame numbers!), `productions/tuong-gioi-haibatrung/shots/s01/sheet.jpg`, and `productions/tuong-gioi-haibatrung/shared/comic-engine.js`.
2. Build `productions/tuong-gioi-haibatrung/shots/s02/index.html` and `scene.js` (<= 900 lines).
3. Run `--only-stills` first, **LOOK at `sheet.jpg` with your own eyes**, refine any composition/diacritic/DOF issues (1–2 fast rounds), then render the full `s02.mp4` with `--stills`.
4. Write `productions/tuong-gioi-haibatrung/shots/s02/NOTES.md` with ffprobe output and honest visual self-check.

## Done when
`s02.mp4` exists (ffprobe confirms 6.0 s, 1920×1080, 24 fps, audio stream), `sheet.jpg` exists and was visually checked, `NOTES.md` exists.

## Last action (mandatory)
hc send t18k "hbt-s02 finished: s02.mp4 6.0s, sheet productions/tuong-gioi-haibatrung/shots/s02/sheet.jpg"
