# Brief bn-s07: build and render Shot 7 of "Tưởng Giới" (Bình Ngô ink-wash)

Folder: `C:/Users/tukum/Downloads/motion-bits`.
Work only in `productions/tuong-gioi-binhngo/shots/s07/`. Throwaway files go in `_mb/bn-s07/`. Today is 2026-12-07 (+07).

Context: 60-second *Tưởng Giới* teaser (`productions/tuong-gioi-binhngo/`) in the exact monochrome *thủy mặc* ink-wash style of *Bình Ngô Đại Chiến | Tiền Truyện* (`teardown/binh-ngo/contact.jpg`). Pilot Shot 1 (`productions/tuong-gioi-binhngo/shots/s01/sheet.jpg`) passed look-check and sets the visual bar. Other lanes are building other shots in parallel.

Out of scope: other shot folders; editing `productions/tuong-gioi-binhngo/shared/ink-engine.js` (import from it; put shot-specific helpers in `shots/s07/scene.js`); editing `productions/tuong-gioi/` or `productions/tuong-gioi-haibatrung/`.

Decided:
- Canvas: **1920×824 (ultrawide 2.33:1), 24 fps**, duration **exactly 5.0 s**.
- Renderer: `python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-binhngo/shots/s07 --width 1920 --height 824 --fps 24 --duration 5.0 --out productions/tuong-gioi-binhngo/shots/s07/s07.mp4 --stills`

## The Shot — s07: Mai Rùa Nghe Tiểu Quy (5.0 s)
- **Visual Action:** Exact homage to ref #02 and #03 (ink map shot!): top-down aged sumi-e parchment/tortoise-shell map filled with hand-drawn mountain ridge hatching, ink rivers, jagged red danger veins (#8B1212) pulsing around 'MỎ KIM TIỀN', and a bold animated glowing teal (#10B090) route arrow drawing itself southeast across the map toward 'CÂY ĐA LỚN' with an ornate tree emblem.
- **Camera / Transition:** Slow cinematic map pan + slight zoom-in as the animated teal ink arrow traces the route.
- **Color & Accent Discipline:** Monochrome ink-parchment map + Crimson (#8B1212) danger veins + animated Teal (#10B090) route arrow.

## Mandatory Visual Rules (lessons from Pilot s01!)
1. **HIGH-KEY PALE SILVER-MIST SKY + PITCH-BLACK SUMI-E SILHOUETTES** (except s11 title card which is pitch black): keep the backdrop misty pale grey-silver (`#B8BCBE`–`#E6E7E4`) with dark ink wash clouds so foreground figures pop as razor-sharp `#0B0C0D` sumi-e silhouettes with thin white rim-lights!
2. **NO cartoon oval faces, NO big white cartoon eyes, NO tube arms!** Render characters as sweeping, heroic angular ink silhouettes (tattered cloaks, windswept bob hair, dramatic profiles, dry-brush rim highlights).
3. **Strict 2-accent palette:** >=93% monochrome greyscale/ink/paper; ONLY Hero Teal (`#10B090`) and/or Danger Crimson (`#8B1212`/`#C21E1E`) as specified above.
4. **Vietnamese text:** Always use NFC precomposed UTF-8 strings (never split combining diacritics with char-by-char spacing!).
5. **Deterministic `window.renderAt(t)`:** No `Math.random()` inside `renderAt(t)`; seed everything at init with `mulberry32`.

## Task
1. Glance at `teardown/binh-ngo/contact.jpg`, `productions/tuong-gioi-binhngo/shots/s01/sheet.jpg`, and `productions/tuong-gioi-binhngo/shared/ink-engine.js`.
2. Build `productions/tuong-gioi-binhngo/shots/s07/index.html` and `scene.js` (<= 900 lines).
3. Run `--only-stills` first, **LOOK at `sheet.jpg` with your own eyes**, fix any readability/diacritic/contrast issues (1-2 fast rounds), then render the full `s07.mp4` with `--stills`.
4. Write `productions/tuong-gioi-binhngo/shots/s07/NOTES.md` with ffprobe output and honest visual self-check.

## Done when
`s07.mp4` exists (ffprobe confirms 5.0 s, 1920×824, 24 fps, audio stream), `sheet.jpg` exists and was visually checked, `NOTES.md` exists.

## Last action (mandatory)
hc send t18k "bn-s07 finished: s07.mp4 5.0s, sheet productions/tuong-gioi-binhngo/shots/s07/sheet.jpg"
