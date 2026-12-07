# Brief bn-s04: build and render Shot 4 of "Tưởng Giới" (Bình Ngô ink-wash)

Folder: `C:/Users/tukum/Downloads/motion-bits`.
Work only in `productions/tuong-gioi-binhngo/shots/s04/`. Throwaway files go in `_mb/bn-s04/`. Today is 2026-12-07 (+07).

Context: 60-second *Tưởng Giới* teaser (`productions/tuong-gioi-binhngo/`) in the exact monochrome *thủy mặc* ink-wash style of *Bình Ngô Đại Chiến | Tiền Truyện* (`teardown/binh-ngo/contact.jpg`). Pilot Shot 1 (`productions/tuong-gioi-binhngo/shots/s01/sheet.jpg`) passed look-check and sets the visual bar. Other lanes are building other shots in parallel.

Out of scope: other shot folders; editing `productions/tuong-gioi-binhngo/shared/ink-engine.js` (import from it; put shot-specific helpers in `shots/s04/scene.js`); editing `productions/tuong-gioi/` or `productions/tuong-gioi-haibatrung/`.

Decided:
- Canvas: **1920×824 (ultrawide 2.33:1), 24 fps**, duration **exactly 6.0 s**.
- Renderer: `python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-binhngo/shots/s04 --width 1920 --height 824 --fps 24 --duration 6.0 --out productions/tuong-gioi-binhngo/shots/s04/s04.mp4 --stills`

## The Shot — s04: Mâm Lễ Rơi Xuống Hồ (6.0 s)
- **Visual Action:** Dynamic two-beat sequence: (0-2.5s) foreground ancestral altar bowl & crimson glowing incense embers shatter in slow-mo dark ink & crimson splatter; (2.5-6.0s) sweeping tilt-pan across a mist-shrouded dark ink lake shore as Linh's silhouette plunges backward into mirror-black water, sending expanding concentric white and teal (#10B090) portal ripples across the frame.
- **Camera / Transition:** Dynamic tilt-pan from shattering altar foreground to plunging lake ripple wipe.
- **Color & Accent Discipline:** Crimson (#8B1212) incense/embers shatter -> Teal (#10B090) portal ripples on monochrome ink water.

## Mandatory Visual Rules (lessons from Pilot s01!)
1. **HIGH-KEY PALE SILVER-MIST SKY + PITCH-BLACK SUMI-E SILHOUETTES** (except s11 title card which is pitch black): keep the backdrop misty pale grey-silver (`#B8BCBE`–`#E6E7E4`) with dark ink wash clouds so foreground figures pop as razor-sharp `#0B0C0D` sumi-e silhouettes with thin white rim-lights!
2. **NO cartoon oval faces, NO big white cartoon eyes, NO tube arms!** Render characters as sweeping, heroic angular ink silhouettes (tattered cloaks, windswept bob hair, dramatic profiles, dry-brush rim highlights).
3. **Strict 2-accent palette:** >=93% monochrome greyscale/ink/paper; ONLY Hero Teal (`#10B090`) and/or Danger Crimson (`#8B1212`/`#C21E1E`) as specified above.
4. **Vietnamese text:** Always use NFC precomposed UTF-8 strings (never split combining diacritics with char-by-char spacing!).
5. **Deterministic `window.renderAt(t)`:** No `Math.random()` inside `renderAt(t)`; seed everything at init with `mulberry32`.

## Task
1. Glance at `teardown/binh-ngo/contact.jpg`, `productions/tuong-gioi-binhngo/shots/s01/sheet.jpg`, and `productions/tuong-gioi-binhngo/shared/ink-engine.js`.
2. Build `productions/tuong-gioi-binhngo/shots/s04/index.html` and `scene.js` (<= 900 lines).
3. Run `--only-stills` first, **LOOK at `sheet.jpg` with your own eyes**, fix any readability/diacritic/contrast issues (1-2 fast rounds), then render the full `s04.mp4` with `--stills`.
4. Write `productions/tuong-gioi-binhngo/shots/s04/NOTES.md` with ffprobe output and honest visual self-check.

## Done when
`s04.mp4` exists (ffprobe confirms 6.0 s, 1920×824, 24 fps, audio stream), `sheet.jpg` exists and was visually checked, `NOTES.md` exists.

## Last action (mandatory)
hc send t18k "bn-s04 finished: s04.mp4 6.0s, sheet productions/tuong-gioi-binhngo/shots/s04/sheet.jpg"
