# Brief bn-s01: build and render pilot Shot 1 of "Tưởng Giới" in Bình Ngô ink-wash style

Folder: `C:/Users/tukum/Downloads/motion-bits`.
Work only in `productions/tuong-gioi-binhngo/shots/s01/`. Throwaway files go in `_mb/bn-s01/`. Today is 2026-12-07 (+07).

Context: We are producing a 60-second *Tưởng Giới* teaser (`productions/tuong-gioi-binhngo/`) reverse-engineered from *Bình Ngô Đại Chiến | Tiền Truyện* (`teardown/binh-ngo/shots.md`, `teardown/binh-ngo/contact.jpg`). This is **Pilot Shot 1 (`s01`)**: once approved by the coordinator, it sets the visual bar for shots 2–11.

Out of scope: editing `productions/tuong-gioi/`, editing `productions/tuong-gioi-binhngo/shared/ink-engine.js` (import from it; put shot-specific painting helpers in `shots/s01/scene.js`), paid APIs, external image downloads.

Decided:
- Canvas: **1920×824 (ultrawide 2.33:1), 24 fps**, duration **exactly 5.0 s** (120 frames).
- Renderer: `python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-binhngo/shots/s01 --width 1920 --height 824 --fps 24 --duration 5.0 --out productions/tuong-gioi-binhngo/shots/s01/s01.mp4 --stills`
- Palette: **strictly monochrome digital ink-wash (thủy mặc)** + **crimson accent (`#8B1212` / `#C21E1E`) ONLY** for danger/interrogation energy, blood-ink splatter, and the red calligraphy seal! Keep >=93% of pixels monochrome greyscale/ink/paper; NO cartoon bright colors, NO rainbows, NO flat geometric stick figures!

## The Shot (Shot 1 — Đêm Trăng Truy Vấn Sử Tướng, 5.0 s)
Source story beat (`productions/tuong-gioi/research.md`, Set-piece row 1):
- **Place:** Thành cổ đêm trăng (ancient moonlit citadel battlements in smoky ink mist).
- **Characters:** Chàng trai Sử Tướng (young man clutching his head in agony, dark ink silhouette with detailed face/brow/eyes and swirling crimson-black distortion energy around him) and Đạo Sĩ (towering cloaked mystic interrogator pointing/looming over him with gaunt fierce profile and glowing crimson eyes), ringed by foreground silhouettes of ancient Vietnamese guards holding spears/halberds.
- **Single visual action:** Under a huge pale moon and drifting ink mist, the đạo sĩ looms and interrogates the kneeling Sử Tướng; crimson ink-veins and splatter erupt around the young man's head as his shadow begins to warp/distort; camera performs a **dramatic slow push-in** past foreground spear-soldier silhouettes toward the intense confrontation, while the brush calligraphy card **"Sử Tướng"** + tiny crimson seal fades in (exact homage to `teardown/binh-ngo/contact.jpg` frames #05 & #12!).
- **Opening ink-bleed:** First 0.5 s emerges from dark ink wash / mist into full clarity.

## Visual Quality Bar (LOOK at `teardown/binh-ngo/contact.jpg` before coding!)
1. **Must look like a real *thủy mặc* digital ink painting**, NOT vector shapes or clip art:
   - Rich multi-layer depth: xuan paper ground -> huge pale moon with feathered ink clouds -> ancient citadel silhouette wall & towers -> drifting mid-ground ink mist -> detailed painterly hero figures (Sử Tướng + Đạo Sĩ built with layered brush fills, dry-brush rim highlights, drapery folds, facial structure/eyes, and ink splatter) -> dark foreground spear silhouettes moving faster in parallax!
2. **Hero readability:** By the mid/end frames, the Sử Tướng and Đạo Sĩ fill the dramatic center/rule-of-thirds cleanly with unmistakable silhouettes, expressive faces/eyes, and intense crimson ink-vein energy cracking outward.
3. **Real camera motion:** Clear, smooth, cinematic push-in (scale ~1.00 -> 1.24 with multi-plane parallax shift so foreground spears sweep past the edges and the moon/citadel drift slower than the characters). Start, mid, and end stills must look distinctly framed!
4. **Calligraphy card:** Elegant brush-style Vietnamese text **"Sử Tướng"** with tiny crimson seal box (using `drawCalligraphyCard` from `../../shared/ink-engine.js`, positioned in clean negative space — never overlapping a face!).
5. **Deterministic `window.renderAt(t)`:** Every particle, mist drift, splatter, and energy vein must be a pure function of `t` (no `Math.random()` inside `renderAt(t)`, no `requestAnimationFrame` dependency).

## Task
1. Read `teardown/binh-ngo/contact.jpg` (look at frames #01, #04, #05, #06, #12) and `productions/tuong-gioi-binhngo/shared/ink-engine.js`.
2. Build `productions/tuong-gioi-binhngo/shots/s01/index.html` and `scene.js` (keep `scene.js` <= 900 lines).
   - `index.html` loads `<canvas id="stage" width="1920" height="824">` full-bleed (`margin:0; overflow:hidden; background:#0c0d0e`) and imports `./scene.js` as ES module.
   - `scene.js` initializes offscreen paper/ink layers, sets `window.renderAt = (t) => ...`, renders frame `0`, and sets `window.SHOT_READY = true`.
3. Run `--only-stills` first with `scripts/render_html_shot.py` to generate `frames/start.png`, `frames/mid.png`, `frames/end.png`, and `sheet.jpg`.
4. **LOOK at `sheet.jpg` and `frames/mid.png` with your own eyes!** Critique against `teardown/binh-ngo/contact.jpg`:
   - Does it look like atmospheric ink-wash painting (not flat polygons)?
   - Are the silhouettes, faces, citadel, moon, spears, crimson veins, and "Sử Tướng" calligraphy crisp and legible?
   - Is the monochrome + crimson accent discipline respected?
   - Refine up to 2–3 iterations until it looks genuinely cinematic!
5. Once stills look strong, render the full MP4:
   `python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-binhngo/shots/s01 --width 1920 --height 824 --fps 24 --duration 5.0 --out productions/tuong-gioi-binhngo/shots/s01/s01.mp4 --stills`
6. Write `productions/tuong-gioi-binhngo/shots/s01/NOTES.md` with render command, ffprobe output, and honest visual self-check.

## Hard rules
1. Windows: pass `C:/...` paths to native tools. Avoid the dollar sign in shell strings.
2. No raw HTML/JSON/base64 dumps to terminal.
3. Keep every code file <= 1000 lines.

## Done when
- `productions/tuong-gioi-binhngo/shots/s01/s01.mp4` exists; ffprobe confirms 5.0 s, 1920×824, 24 fps, with audio stream.
- `frames/start.png`, `frames/mid.png`, `frames/end.png`, and `sheet.jpg` exist and you inspected them.
- `NOTES.md` exists.

## Last action (mandatory)
hc send t18k "bn-s01 finished: s01.mp4 5.0s, sheet productions/tuong-gioi-binhngo/shots/s01/sheet.jpg, notes productions/tuong-gioi-binhngo/shots/s01/NOTES.md"
If blocked or partial, still send with true state.
