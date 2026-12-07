# Brief hbt-s05: build and render Shot 5 of "Tưởng Giới" (Hai Bà Trưng motion comic)

Folder: `C:/Users/tukum/Downloads/motion-bits`.
Work only in `productions/tuong-gioi-haibatrung/shots/s05/`. Throwaway files go in `_mb/hbt-s05/`. Today is 2026-12-07 (+07).

Context: 60-second *Tưởng Giới* teaser (`productions/tuong-gioi-haibatrung/`) in the exact flat-vector motion-comic style of Vạn Tích / Vinamation's *Hai Bà Trưng* (`teardown/hai-ba-trung/contact.jpg`). Pilot Shot 1 (`productions/tuong-gioi-haibatrung/shots/s01/sheet.jpg`) passed look-check and sets the visual bar. Other lanes are building other shots in parallel.

Out of scope: other shot folders; editing `productions/tuong-gioi-haibatrung/shared/comic-engine.js` (import from it; put shot-specific helpers in `shots/s05/scene.js`); editing `productions/tuong-gioi/` or `productions/tuong-gioi-binhngo/`.

Decided:
- Canvas: **1920×1080 (16:9), 24 fps**, duration **exactly 4.5 s**.
- Renderer: `python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-haibatrung/shots/s05 --width 1920 --height 1080 --fps 24 --duration 4.5 --out productions/tuong-gioi-haibatrung/shots/s05/s05.mp4 --stills`

## The Shot — s05: Trao Mai Rùa & Giọt Nước Mắt (Double ECU) (4.5 s)
- **Visual Action:** Exact homage to ref #08 -> #09 (two crisp 2.25s hard-cut ECUs!): (0.0-2.25s) ECU of sage-green sleeves (#446A48/#6A9C67) presenting the ancient carved gold-bronze Tortoise Shell (with Đông Sơn spiral meander band & glowing runes) horizontally over the deep crimson floor; (2.25-4.5s) hard cut to tight ECU of Linh's honey-lit face (#F1BB86/#E19463), eyes gently shut, dark bob hair with bright cream rim-light, one hand lifting a finger to wipe a single glistening white tear.
- **Camera / Transition:** Two crisp static/micro-pan ECUs joined by a clean hard cut at t=2.25s.
- **Palette & Reference Homage:** Ref #08-#09: sage-green + gold-bronze over crimson -> warm honey skin tones, bright cream rim light, soft blurred warm parchment background.

## Mandatory Visual Rules (from `teardown/hai-ba-trung/contact.jpg` & Pilot s01!)
1. **Clean flat-vector motion comic:** 2–3 flat cel tones per form, olive-brown contours (`#484A31`), bright cream rim-lights (`#FFF9EA`), smooth sky/haze gradients — grain-free drama frames!
2. **Sleek character proportions:** Natural short necks, clean 3/4 or profile jawlines, confident almond eyes, expressive brows, crisp hair locks — NO stiff cylindrical necks or staring symmetrical oval faces!
3. **Depth of field (`drawBlurredLayer`):** Use smooth Gaussian blur on foreground silhouettes / rack-focus planes where specified!
4. **Vietnamese text:** Always use NFC precomposed UTF-8 strings (never split combining diacritics with char-by-char spacing!).
5. **Corner badge:** Call `drawCornerBadge(ctx, W, H)` on every drama frame (omit on pitch-black credits).
6. **Deterministic `window.renderAt(t)`:** No `Math.random()` inside `renderAt(t)`.

## Task
1. Look at `teardown/hai-ba-trung/contact.jpg` (especially the referenced frame numbers!), `productions/tuong-gioi-haibatrung/shots/s01/sheet.jpg`, and `productions/tuong-gioi-haibatrung/shared/comic-engine.js`.
2. Build `productions/tuong-gioi-haibatrung/shots/s05/index.html` and `scene.js` (<= 900 lines).
3. Run `--only-stills` first, **LOOK at `sheet.jpg` with your own eyes**, refine any composition/diacritic/DOF issues (1–2 fast rounds), then render the full `s05.mp4` with `--stills`.
4. Write `productions/tuong-gioi-haibatrung/shots/s05/NOTES.md` with ffprobe output and honest visual self-check.

## Done when
`s05.mp4` exists (ffprobe confirms 4.5 s, 1920×1080, 24 fps, audio stream), `sheet.jpg` exists and was visually checked, `NOTES.md` exists.

## Last action (mandatory)
hc send t18k "hbt-s05 finished: s05.mp4 4.5s, sheet productions/tuong-gioi-haibatrung/shots/s05/sheet.jpg"
