# Brief hbt-s01: build and render pilot Shot 1 of "Tưởng Giới" in Hai Bà Trưng motion-comic style

Folder: `C:/Users/tukum/Downloads/motion-bits`.
Work only in `productions/tuong-gioi-haibatrung/shots/s01/`. Throwaway files go in `_mb/hbt-s01/`. Today is 2026-12-07 (+07).

Context: We are producing a 60-second *Tưởng Giới* teaser (`productions/tuong-gioi-haibatrung/`) reverse-engineered from Vạn Tích / Vinamation's *Hai Bà Trưng* flat-vector motion comic (`teardown/hai-ba-trung/shots.md`, `teardown/hai-ba-trung/contact.jpg`). This is **Pilot Shot 1 (`s01`)**: once approved by the coordinator, it sets the visual bar for shots 2–10.

Out of scope: editing `productions/tuong-gioi/`, editing `productions/tuong-gioi-binhngo/`, editing `productions/tuong-gioi-haibatrung/shared/comic-engine.js` (import from it; put shot-specific helpers in `shots/s01/scene.js`), paid APIs, external image downloads.

Decided:
- Canvas: **1920×1080 (16:9), 24 fps**, duration **exactly 6.0 s** (144 frames).
- Renderer: `python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-haibatrung/shots/s01 --width 1920 --height 1080 --fps 24 --duration 6.0 --out productions/tuong-gioi-haibatrung/shots/s01/s01.mp4 --stills`
- Visual Style: **Clean flat-vector motion comic** (Vạn Tích style) — 2–3 flat cel tones per form, olive-brown contours (`#484A31`), bright cream rim-lights (`#FFF9EA`), warm parchment/gold/crimson/sage palette, NO ink-wash noise, NO papercraft shadows!

## The Shot (Shot 1 — Khai Màn & Bản Đồ Tưởng Giới, 6.0 s)
Exact homage to `teardown/hai-ba-trung/contact.jpg` **frames #02 and #03** (hero poster -> geometric pattern-wipe -> stylized infographic map):
- **0.0–2.8 s (Hero Poster, ref #02):**
  - Warm golden-crimson heroic poster composition of **Linh** (left-center, black shoulder-length bob, determined expression with expressive brows/eyes, crimson collar/cloak + angular gold-bronze Đông Sơn spiral-meander breastplate, holding the glowing ancient Tortoise Shell aloft) paired with **Chú Cuội** (right-midground, sage-green tunic & bronze band, looking out over a misty realm of silhouetted banyan roots and distant ancient banners in warm haze).
  - Crisp 2–3 tone cel shading, bold olive-brown contours, bright cream rim light along shoulders/hair/arms, slow heroic push-in (scale 1.00 -> 1.07).
- **2.8–3.8 s (Geometric Pattern-Wipe, ref #02 -> #03):**
  - Stylized patterned tiles/strips (red herringbone, yellow dot-field, navy wave) sweep diagonally across the frame from top-left to bottom-right, cleanly dissolving the poster into the map!
- **3.8–6.0 s (Infographic Map of Tưởng Giới, exact ref #03):**
  - Stylized flat-vector folk map of the realm of *Tưởng Giới*:
    - Central glowing yellow dotted island/continent (**`XỨ THANH GIANG`**) with an ornamental red star-sun burst (`LÀNG ĐA · CÂY ĐA LỚN`) and river curves.
    - Surrounding dark crimson herringbone highland (`MỎ KIM TIỀN`, `CỔ LOA`).
    - Deep navy wave-patterned sea (`BIỂN ĐÔNG`) on the right.
    - Clean hatched serif Vietnamese map labels fading in crisply (`TƯỞNG GIỚI`, `XỨ THANH GIANG`, `MỎ KIM TIỀN`, `CÂY ĐA LỚN`), with a subtle animated golden dotted journey path connecting the lake -> Xứ Thanh Giang -> Mỏ Kim Tiền -> Cây Đa Lớn!
  - Subtle corner badge (`drawCornerBadge`) throughout.

## Visual Quality Bar (LOOK at `teardown/hai-ba-trung/contact.jpg` #02 & #03 before coding!)
1. **Unmistakably Vạn Tích motion-comic polish**: crisp vector curves, clean geometric armor plates with Đông Sơn meander motifs (`drawMeanderBand`), expressive anime-meets-Vietnamese-comic faces (brows, eyes, nose shadow, lips, bright rim-light edge) — NOT stick figures or crude ovals!
2. **Pattern-wipe transition** at `t = 2.8–3.8s` must be genuinely graphic and crisp (visible herringbone/dot/wave geometry).
3. **Infographic map** at `t = 4.0–6.0s` must look like a dead-ringer for `teardown/hai-ba-trung/contact.jpg` #03: bold yellow dotted landmass, rich crimson herringbone background land, navy scalloped-wave sea, crisp readable Vietnamese serif labels!
4. **Deterministic `window.renderAt(t)`**: zero `Math.random()` inside `renderAt(t)`.

## Task
1. Read `teardown/hai-ba-trung/contact.jpg` (especially frames #02 & #03) and `productions/tuong-gioi-haibatrung/shared/comic-engine.js`.
2. Build `productions/tuong-gioi-haibatrung/shots/s01/index.html` and `scene.js` (<= 900 lines).
3. Run `--only-stills` first with `scripts/render_html_shot.py` to check `frames/start.png` (poster), `frames/mid.png` (pattern-wipe!), and `frames/end.png` (infographic map) + `sheet.jpg`.
4. **LOOK at `sheet.jpg`, `frames/start.png`, and `frames/end.png` with your own eyes!** Critique against `teardown/hai-ba-trung/contact.jpg` #02 & #03 and refine up to 2–3 iterations until crisp and faithful!
5. Render the full MP4:
   `python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-haibatrung/shots/s01 --width 1920 --height 1080 --fps 24 --duration 6.0 --out productions/tuong-gioi-haibatrung/shots/s01/s01.mp4 --stills`
6. Write `productions/tuong-gioi-haibatrung/shots/s01/NOTES.md` with render command, ffprobe output, and honest visual self-check.

## Hard rules
1. Windows: pass `C:/...` paths to native tools. Avoid the dollar sign in shell strings.
2. No raw HTML/JSON/base64 dumps to terminal.
3. Keep every code file <= 1000 lines.

## Done when
- `productions/tuong-gioi-haibatrung/shots/s01/s01.mp4` exists; ffprobe confirms 6.0 s, 1920×1080, 24 fps, with audio stream.
- `frames/start.png`, `frames/mid.png`, `frames/end.png`, and `sheet.jpg` exist and you inspected them.
- `NOTES.md` exists.

## Last action (mandatory)
hc send t18k "hbt-s01 finished: s01.mp4 6.0s, sheet productions/tuong-gioi-haibatrung/shots/s01/sheet.jpg, notes productions/tuong-gioi-haibatrung/shots/s01/NOTES.md"
If blocked or partial, still send with true state.
