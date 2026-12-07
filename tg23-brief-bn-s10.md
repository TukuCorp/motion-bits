# Brief bn-s10: build and render Shot 10 of "Tưởng Giới" (Bình Ngô ink-wash)

Folder: `C:/Users/tukum/Downloads/motion-bits`.
Work only in `productions/tuong-gioi-binhngo/shots/s10/`. Throwaway files go in `_mb/bn-s10/`. Today is 2026-12-07 (+07).

Context: 60-second *Tưởng Giới* teaser (`productions/tuong-gioi-binhngo/`) in the exact monochrome *thủy mặc* ink-wash style of *Bình Ngô Đại Chiến | Tiền Truyện* (`teardown/binh-ngo/contact.jpg`). Pilot Shot 1 (`productions/tuong-gioi-binhngo/shots/s01/sheet.jpg`) passed look-check and sets the visual bar. Other lanes are building other shots in parallel.

Out of scope: other shot folders; editing `productions/tuong-gioi-binhngo/shared/ink-engine.js` (import from it; put shot-specific helpers in `shots/s10/scene.js`); editing `productions/tuong-gioi/` or `productions/tuong-gioi-haibatrung/`.

Decided:
- Canvas: **1920×824 (ultrawide 2.33:1), 24 fps**, duration **exactly 5.5 s**.
- Renderer: `python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-binhngo/shots/s10 --width 1920 --height 824 --fps 24 --duration 5.5 --out productions/tuong-gioi-binhngo/shots/s10/s10.mp4 --stills`

## The Shot — s10: Cây Đa Lớn Nơi Phong Ấn (5.5 s)
- **Visual Action:** Colossal ancient Banyan tree (Cây Đa Lớn) filling the frame with cascading ink aerial roots and gnarled trunk; tiny silhouette of Linh steps through foreground roots and raises the tortoise shell — a blinding teal (#10B090) seal burst erupts from the root-gate; final 0.8s delivers a rapid Bình Ngô finale sting (sharp teal/crimson ink slashes & swirling black leaves/feathers like ref #16) slamming to pitch black.
- **Camera / Transition:** Fly-through past dark foreground aerial roots -> dramatic surge on seal burst -> sting cut to black.
- **Color & Accent Discipline:** Monochrome ink banyan + explosive Teal (#10B090) seal burst + final brief Crimson (#8B1212) sting into black.

## Mandatory Visual Rules (lessons from Pilot s01!)
1. **HIGH-KEY PALE SILVER-MIST SKY + PITCH-BLACK SUMI-E SILHOUETTES** (except s11 title card which is pitch black): keep the backdrop misty pale grey-silver (`#B8BCBE`–`#E6E7E4`) with dark ink wash clouds so foreground figures pop as razor-sharp `#0B0C0D` sumi-e silhouettes with thin white rim-lights!
2. **NO cartoon oval faces, NO big white cartoon eyes, NO tube arms!** Render characters as sweeping, heroic angular ink silhouettes (tattered cloaks, windswept bob hair, dramatic profiles, dry-brush rim highlights).
3. **Strict 2-accent palette:** >=93% monochrome greyscale/ink/paper; ONLY Hero Teal (`#10B090`) and/or Danger Crimson (`#8B1212`/`#C21E1E`) as specified above.
4. **Vietnamese text:** Always use NFC precomposed UTF-8 strings (never split combining diacritics with char-by-char spacing!).
5. **Deterministic `window.renderAt(t)`:** No `Math.random()` inside `renderAt(t)`; seed everything at init with `mulberry32`.

## Task
1. Glance at `teardown/binh-ngo/contact.jpg`, `productions/tuong-gioi-binhngo/shots/s01/sheet.jpg`, and `productions/tuong-gioi-binhngo/shared/ink-engine.js`.
2. Build `productions/tuong-gioi-binhngo/shots/s10/index.html` and `scene.js` (<= 900 lines).
3. Run `--only-stills` first, **LOOK at `sheet.jpg` with your own eyes**, fix any readability/diacritic/contrast issues (1-2 fast rounds), then render the full `s10.mp4` with `--stills`.
4. Write `productions/tuong-gioi-binhngo/shots/s10/NOTES.md` with ffprobe output and honest visual self-check.

## Done when
`s10.mp4` exists (ffprobe confirms 5.5 s, 1920×824, 24 fps, audio stream), `sheet.jpg` exists and was visually checked, `NOTES.md` exists.

## Last action (mandatory)
hc send t18k "bn-s10 finished: s10.mp4 5.5s, sheet productions/tuong-gioi-binhngo/shots/s10/sheet.jpg"
