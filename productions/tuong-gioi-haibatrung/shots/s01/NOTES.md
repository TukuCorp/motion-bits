# hbt-s01 NOTES — Khai Màn & Bản Đồ Tưởng Giới (pilot Shot 1)

Date: 2026-12-07 (+07). Work folder: `productions/tuong-gioi-haibatrung/shots/s01/`.
Files: `index.html`, `scene.js` (575 lines), `s01.mp4`, `sheet.jpg`, `frames/start.png|mid.png|end.png`.

## Render

Full render (144 frames, stills included):

```
python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-haibatrung/shots/s01 --width 1920 --height 1080 --fps 24 --duration 6.0 --out productions/tuong-gioi-haibatrung/shots/s01/s01.mp4 --stills
```

Renderer output: `rendered: .../s01.mp4  6.000s  1920x1080 @ 24/1  frames=144`

Iteration loop: `--only-stills` first, inspected `sheet.jpg`, `frames/start.png`, `frames/mid.png`,
`frames/end.png` against `teardown/hai-ba-trung/contact.jpg` #02/#03, refined over 5 still rounds
(face proportions, collar/neck, pauldrons, shell scutes + gripping fingers, crowd silhouettes,
island shape, river path, label collisions, an open-path smoothing bug in the river stroke).

## ffprobe (verified on the delivered file)

- Format: mov,mp4 — duration **6.000000 s**, size 2,650,706 bytes, overall bitrate ~3.53 Mb/s
- Video: h264 High, **1920×1080**, yuv420p, **r_frame_rate 24/1**, duration 6.000000 s, **nb_frames=144**
- Audio: aac LC, 48000 Hz, stereo, duration 6.000000 s (silent bed from the render contract)

## Shot structure (deterministic `window.renderAt(t)`, no Math.random; seeded init only)

- **0.0–2.8 s Hero poster** (ref #02): warm gold/crimson sky, sun glow, banyan mass + aerial roots
  at right, swaying banners, crowd silhouettes with spears in haze. Linh left-center (black bob,
  crimson robe/cloak, angular gold breastplate with `drawMeanderBand` Đông Sơn motif, layered
  plate pauldrons, cream rim-light) holding the glowing segmented tortoise shell aloft; Chú Cuội
  right-midground (sage tunic, bronze meander belt, headband, staff) looking toward her over the
  realm. Slow push-in scale 1.00 → 1.07 about (760,520); shell glow pulses.
- **2.8–3.8 s Pattern-wipe** (ref #02→#03): diagonal strips (crimson solid, red herringbone,
  navy wave, yellow dot-field) with a gold sawtooth leading edge sweep top-left → bottom-right,
  poster clipped by the same front; map underneath is uncovered geometrically.
- **3.8–6.0 s Infographic map** (ref #03): crimson herringbone land, yellow dotted island
  `XỨ THANH GIANG` with red/gold star-sun burst (`LÀNG ĐA`), winding river through the lake
  (`HỒ`), navy scallop-wave sea `BIỂN ĐÔNG` at right, `MỎ KIM TIỀN` mine in the NW highland
  ridge, `CÂY ĐA LỚN` banyan on the NE coast, `CỔ LOA` spiral citadel in the south, compass rose,
  colon `TƯỞNG GIỚI` title. Serif labels fade in staggered 3.95–5.15 s; golden dotted journey
  path reveals 4.15–5.6 s (lake → Xứ Thanh Giang → Mỏ Kim Tiền → Cây Đa Lớn) with a travelling
  lantern dot and pulsing node rings. `drawCornerBadge` throughout.

## Honest visual self-check vs ref #02 / #03

Matches the brief's bar:
- Palette and pattern language are dead-on ref #03: herringbone crimson, dot-field yellow polity,
  navy wave sea, hatched serif labels, teal corner badge.
- The pattern-wipe is genuinely graphic (verified in the delivered MP4 at t≈3.3 s) and the
  poster→map transition reads in one motion, as in the reference.
- Poster composition (hero left with raised gold object, green counterpart right, banners,
  crowd haze) follows ref #02's colour code; breastplate meander and rim-lights are present.

Falls short (honest):
- Faces are cleaner/flatter than the reference's semi-realistic rendering — expressive brows/eyes
  carry the emotion, but Linh and Cuội still read as stylized vector figures rather than the
  reference's near-painterly poster faces. Hands are simplified (fingertips gripping the shell rim,
  open palm) and Cuội's hands are simple forms.
- The island is a simplified rounded continent, not the reference's angular Giao Chỉ silhouette;
  the mine and banyan are flat infographic icons rather than drawn landmarks.
- Poster background crowd/hills are deliberately minimal silhouettes; the reference packs more
  battle smoke and crowd density behind the heroes.

Recommendation for s02–s10: reuse this palette/pattern/shading system and the wipe; budget extra
face/hand drawing time on close-up shots (s05/s06 ECUs) where the simplification will show most.

## Revision 2 (coordinator fix round, 2026-12-07)

Requested: (1) fix diacritic splits on map labels + move `CÂY ĐA LỚN` closer to the banyan;
(2) tighter heroic waist-up 3/4 poster framing (ref #02), natural necks, tapered jawlines,
confident brows, clean almond eyes, asymmetric poses, shell at shoulder height, bold cream rim.

Diagnosis for (1): the label strings in `scene.js` were already NFC precomposed (verified
byte-level with `unicodedata`), and removing canvas `letterSpacing` alone did **not** repair the
glyphs — the splits on `MỎ KIM TIỀN` / `BẮC` / `HỒ` persisted. Root cause is the headless
Chromium's Georgia lacking the Ề (U+1EC0), Ắ (U+1EAE) and Ồ (U+1EC9) glyphs, so fallback shaping
detached the tone marks. Fix applied on three layers: `label()` now NFC-normalizes every string at
runtime and forces `letterSpacing` to `0px` (the three flagged labels also pass `spacing: '0px'`
explicitly), and the serif stack is now `"Times New Roman","Georgia","Times",serif`, which carries
those glyphs. Verified in the new `end.png`: `MỎ KIM TIỀN`, `BẮC`, `HỒ` render precomposed and
correct, as do all other labels. `CÂY ĐA LỚN` moved from (1428,330) to (1322,348), beside the
banyan trunk on the coast.

Poster work for (2):
- Framing tightened to waist-up heroic: push-in now scales 1.10 → 1.17 about (760,540)
  (was 1.00 → 1.07), cutting most empty sky above the heads.
- Necks shortened to a natural shadow sliver: Linh's sloped collar band raised to y≈492 under the
  chin; Cuội's collar raised to y≈538. No long neck columns remain.
- Sleek 3/4 tapered jawlines: both faces redrawn asymmetric (Linh turned to her left, chin right of
  centre, far eye compressed; Cuội turned toward Linh, chin left of centre), plus a whole-figure
  lean (Linh +1.4° into frame, Cuội −2° toward her) for dynamic asymmetry.
- Eyes rebuilt leaner: almond height reduced (Linh 15→11/12.5, far eye narrower), gaze near-front,
  brows re-angled confident down-inward.
- Linh's arm re-posed bent: forearm upright with gold cuff, glowing tortoise shell now held at
  shoulder height beside her head (centre 415,378), fingertips curled tangentially over its lower rim.
- Bold cream rim-light `#FFF9EA` strengthened along hair outer edge, pauldron top/outer edges,
  cloak shoulder, raised forearm, and Cuội's hair/shoulder/arm (widths 5–7, alpha 0.65–0.95).
- Mouths flattened (no lip blob/tongue read): firm near-straight lip line, thin lower-lip shadow.

Re-render: same full command with `--stills`; renderer reported
`6.000s 1920x1080 @ 24/1 frames=144`. ffprobe on the new file: h264 1920×1080, r_frame_rate 24/1,
video duration 6.000000 s, nb_frames=144; AAC stereo 48 kHz, 6.000000 s; file size 2,608,084 bytes.
Inspected the new `sheet.jpg`, `frames/start.png`, `frames/end.png`, and an MP4 frame grab at
t=1.2 s (poster) — all three phases correct; `scene.js` now 583 lines.
