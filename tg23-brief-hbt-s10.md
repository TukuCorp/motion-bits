# Brief hbt-s10: build and render Shot 10 of "Tưởng Giới" (Hai Bà Trưng motion comic)

Folder: `C:/Users/tukum/Downloads/motion-bits`.
Work only in `productions/tuong-gioi-haibatrung/shots/s10/`. Throwaway files go in `_mb/hbt-s10/`. Today is 2026-12-07 (+07).

Context: 60-second *Tưởng Giới* teaser (`productions/tuong-gioi-haibatrung/`) in the exact flat-vector motion-comic style of Vạn Tích / Vinamation's *Hai Bà Trưng* (`teardown/hai-ba-trung/contact.jpg`). Pilot Shot 1 (`productions/tuong-gioi-haibatrung/shots/s01/sheet.jpg`) passed look-check and sets the visual bar. Other lanes are building other shots in parallel.

Out of scope: other shot folders; editing `productions/tuong-gioi-haibatrung/shared/comic-engine.js` (import from it; put shot-specific helpers in `shots/s10/scene.js`); editing `productions/tuong-gioi/` or `productions/tuong-gioi-binhngo/`.

Decided:
- Canvas: **1920×1080 (16:9), 24 fps**, duration **exactly 6.0 s**.
- Renderer: `python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-haibatrung/shots/s10 --width 1920 --height 1080 --fps 24 --duration 6.0 --out productions/tuong-gioi-haibatrung/shots/s10/s10.mp4 --stills`

## The Shot — s10: Tưởng Giới — Bảng Tên & Credit (6.0 s)
- **Visual Action:** Exact homage to ref #01 & #20: (0.0-0.6s) fade from black onto a crisp warm parchment card (#FBF5D9) with a hand-drawn crimson-gold Đông Sơn sun-tortoise emblem painting on cleanly beside bold Vietnamese title 'TƯỞNG GIỚI' / 'ĐỨA CON TRỞ VỀ'; (3.4-6.0s) gentle dissolve to pitch-black end credit block in clean white sans-serif ('Chuyển thể từ tiểu thuyết của Nhất Quang · Motion Comic Teaser · Vạn Tích Tribute') fading softly to black.
- **Camera / Transition:** Clean static card -> gentle dissolve to black credit block -> fade out.
- **Palette & Reference Homage:** Ref #01 & #20: warm parchment (#FBF5D9) + crimson/gold mark -> clean white sans-serif on pitch black.

## Mandatory Visual Rules (from `teardown/hai-ba-trung/contact.jpg` & Pilot s01!)
1. **Clean flat-vector motion comic:** 2–3 flat cel tones per form, olive-brown contours (`#484A31`), bright cream rim-lights (`#FFF9EA`), smooth sky/haze gradients — grain-free drama frames!
2. **Sleek character proportions:** Natural short necks, clean 3/4 or profile jawlines, confident almond eyes, expressive brows, crisp hair locks — NO stiff cylindrical necks or staring symmetrical oval faces!
3. **Depth of field (`drawBlurredLayer`):** Use smooth Gaussian blur on foreground silhouettes / rack-focus planes where specified!
4. **Vietnamese text:** Always use NFC precomposed UTF-8 strings (never split combining diacritics with char-by-char spacing!).
5. **Corner badge:** Call `drawCornerBadge(ctx, W, H)` on every drama frame (omit on pitch-black credits).
6. **Deterministic `window.renderAt(t)`:** No `Math.random()` inside `renderAt(t)`.

## Task
1. Look at `teardown/hai-ba-trung/contact.jpg` (especially the referenced frame numbers!), `productions/tuong-gioi-haibatrung/shots/s01/sheet.jpg`, and `productions/tuong-gioi-haibatrung/shared/comic-engine.js`.
2. Build `productions/tuong-gioi-haibatrung/shots/s10/index.html` and `scene.js` (<= 900 lines).
3. Run `--only-stills` first, **LOOK at `sheet.jpg` with your own eyes**, refine any composition/diacritic/DOF issues (1–2 fast rounds), then render the full `s10.mp4` with `--stills`.
4. Write `productions/tuong-gioi-haibatrung/shots/s10/NOTES.md` with ffprobe output and honest visual self-check.

## Done when
`s10.mp4` exists (ffprobe confirms 6.0 s, 1920×1080, 24 fps, audio stream), `sheet.jpg` exists and was visually checked, `NOTES.md` exists.

## Last action (mandatory)
hc send t18k "hbt-s10 finished: s10.mp4 6.0s, sheet productions/tuong-gioi-haibatrung/shots/s10/sheet.jpg"
