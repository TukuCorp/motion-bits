# Brief hbt-s09: build and render Shot 9 of "Tưởng Giới" (Hai Bà Trưng motion comic)

Folder: `C:/Users/tukum/Downloads/motion-bits`.
Work only in `productions/tuong-gioi-haibatrung/shots/s09/`. Throwaway files go in `_mb/hbt-s09/`. Today is 2026-12-07 (+07).

Context: 60-second *Tưởng Giới* teaser (`productions/tuong-gioi-haibatrung/`) in the exact flat-vector motion-comic style of Vạn Tích / Vinamation's *Hai Bà Trưng* (`teardown/hai-ba-trung/contact.jpg`). Pilot Shot 1 (`productions/tuong-gioi-haibatrung/shots/s01/sheet.jpg`) passed look-check and sets the visual bar. Other lanes are building other shots in parallel.

Out of scope: other shot folders; editing `productions/tuong-gioi-haibatrung/shared/comic-engine.js` (import from it; put shot-specific helpers in `shots/s09/scene.js`); editing `productions/tuong-gioi/` or `productions/tuong-gioi-binhngo/`.

Decided:
- Canvas: **1920×1080 (16:9), 24 fps**, duration **exactly 6.0 s**.
- Renderer: `python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-haibatrung/shots/s09 --width 1920 --height 1080 --fps 24 --duration 6.0 --out productions/tuong-gioi-haibatrung/shots/s09/s09.mp4 --stills`

## The Shot — s09: Cuội & Cây Đa Lớn (Cyan Sky Heroic Tableau) (6.0 s)
- **Visual Action:** Exact homage to ref #14 (profile CU against cyan sky) -> ref #19 (memorial pale-cyan sun sky tableau!): (0.0-2.2s) crisp profile close-up of Linh looking fiercely upward against a pale cyan sky (#CAEBE4), arm raised holding the glowing gold Tortoise Shell, bold cream rim-light; (2.2-6.0s) hard cut to wide low-angle heroic tableau beneath a luminous white sun in pale cyan sky (#CAEBE4) — Linh (crimson/white) and Chú Cuội (sage-green) stand resolute before the monumental Banyan tree (Cây Đa Lớn) as golden light radiates from the root seal.
- **Camera / Transition:** Sharp profile CU -> hard cut at t=2.2s -> held heroic low-angle wide tableau with gentle light rays.
- **Palette & Reference Homage:** Ref #14 & #19: iconic pale cyan release sky (#CAEBE4), bright white sun disc, crimson + sage + gold-bronze contrast.

## Mandatory Visual Rules (from `teardown/hai-ba-trung/contact.jpg` & Pilot s01!)
1. **Clean flat-vector motion comic:** 2–3 flat cel tones per form, olive-brown contours (`#484A31`), bright cream rim-lights (`#FFF9EA`), smooth sky/haze gradients — grain-free drama frames!
2. **Sleek character proportions:** Natural short necks, clean 3/4 or profile jawlines, confident almond eyes, expressive brows, crisp hair locks — NO stiff cylindrical necks or staring symmetrical oval faces!
3. **Depth of field (`drawBlurredLayer`):** Use smooth Gaussian blur on foreground silhouettes / rack-focus planes where specified!
4. **Vietnamese text:** Always use NFC precomposed UTF-8 strings (never split combining diacritics with char-by-char spacing!).
5. **Corner badge:** Call `drawCornerBadge(ctx, W, H)` on every drama frame (omit on pitch-black credits).
6. **Deterministic `window.renderAt(t)`:** No `Math.random()` inside `renderAt(t)`.

## Task
1. Look at `teardown/hai-ba-trung/contact.jpg` (especially the referenced frame numbers!), `productions/tuong-gioi-haibatrung/shots/s01/sheet.jpg`, and `productions/tuong-gioi-haibatrung/shared/comic-engine.js`.
2. Build `productions/tuong-gioi-haibatrung/shots/s09/index.html` and `scene.js` (<= 900 lines).
3. Run `--only-stills` first, **LOOK at `sheet.jpg` with your own eyes**, refine any composition/diacritic/DOF issues (1–2 fast rounds), then render the full `s09.mp4` with `--stills`.
4. Write `productions/tuong-gioi-haibatrung/shots/s09/NOTES.md` with ffprobe output and honest visual self-check.

## Done when
`s09.mp4` exists (ffprobe confirms 6.0 s, 1920×1080, 24 fps, audio stream), `sheet.jpg` exists and was visually checked, `NOTES.md` exists.

## Last action (mandatory)
hc send t18k "hbt-s09 finished: s09.mp4 6.0s, sheet productions/tuong-gioi-haibatrung/shots/s09/sheet.jpg"
