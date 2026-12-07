# bn-s05 NOTES — "Xứ Thanh Giang — Tộc Rùa" (Tưởng Giới Bình Ngô, Shot 5)

Date: 2026-12-07. Canvas 1920×824 (2.33:1 ultrawide), 24 fps, 6.0 s (144 frames).

## Files
- `index.html` — full-bleed `#stage` canvas 1920×824, loads `./scene.js` as ES module.
- `scene.js` — 697 lines (≤900). Deterministic `window.renderAt(t)`; all randomness seeded at init via `mulberry32` (no `Math.random`, no `requestAnimationFrame` — verified by scan). Imports shared helpers from `../../shared/ink-engine.js` (engine untouched).
- `s05.mp4`, `frames/start.png` (0.08s), `frames/mid.png` (3.00s), `frames/end.png` (5.88s), `sheet.jpg`.

## Render commands
Stills iterations (4 rounds, sheet inspected with own eyes each round; fixes: turtle head raised clear of the held shell, Linh enlarged/planted on the ledge with legs + bob hair + sleeves reaching the rim, dome plates re-carved from concentric web to profile dividers + marginal band, calligraphy moved clear of the shell, mist-stream dashes and glitchy reflections removed):
```
python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-binhngo/shots/s05 --width 1920 --height 824 --fps 24 --duration 6.0 --out productions/tuong-gioi-binhngo/shots/s05/s05.mp4 --stills --only-stills
```
Final full render (brief command, verbatim):
```
python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-binhngo/shots/s05 --width 1920 --height 824 --fps 24 --duration 6.0 --out productions/tuong-gioi-binhngo/shots/s05/s05.mp4 --stills
```
Renderer output: `rendered: ...s05.mp4  6.000s  1920x824 @ 24/1  frames=144`

## ffprobe (final `s05.mp4`)
```
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,duration,nb_frames -show_entries format=duration,size -of default=noprint_wrappers=1 productions/tuong-gioi-binhngo/shots/s05/s05.mp4
```
Output: video h264 1920×824, r_frame_rate 24/1, duration 6.000000, nb_frames 144; audio aac, duration 6.000000, nb_frames 283 (renderer silent bed); format duration 6.000000, size 2822062 bytes.

Done criteria: 6.0 s ✓, 1920×824 ✓, 24 fps ✓, audio stream ✓, `sheet.jpg` exists and was visually checked ✓.

## Scene construction
- **Camera:** epic slow pull-back (homage to ref #06/S043). Opens at 1.62× zoom focused on Linh + glowing shell (foreground factor 1.12), easing out to 1.0× wide on the Turtle Elder + card; per-layer factors (sky .35 → foreground rocks 1.35) give parallax during the reveal.
- **Sky/water:** high-key pale silver-mist gradient `#B8BCBE → #E7E8E3`, dark ink storm banks top-right, pale clearing upper-left for the card, huge pale moon upper-right, misty far ridges + tiny shore pavilion (scale cues), swirling pale lake with seeded current arcs, moon glitter path, expanding ripple rings around the turtle's legs/tail and the ledge base, drifting mist puffs.
- **Elder Turtle:** colossal mountain-like dome silhouette (`#0B0C0D` family) with marginal scute band, profile plate-divider grooves, scalloped lower rim, pillar legs with scale bands and half-submerged claw toes, short tail stub; head held high at the dome shoulder with swept crown horn, crest spines, neck folds, beard wisps, and a single pulsing teal eye slit. The head slowly bows down-left toward Linh across the shot (`drop = ss(0.8, 5.2, t)`).
- **Linh + shell:** tiny pitch-black silhouette on the foreground stone ledge (bottom-left), back/three-quarter view, jagged bob hair with rim-light, billowing torn sleeves raised overhead (hands gripping the shell rim underside), robe ending above planted legs so she reads against the pale water. The held tortoise shell is a dark dome with a thick glowing Hero Teal (`#10B090`) rim, concentric plate arcs, and seeded ancient rune glyphs (circles, zigzags, ticks, triangles, dot rows) pulsing teal; teal sparks rise from it and a faint reflection shimmers on the water right of the ledge.
- **Card:** `Xứ Thanh Giang` (NFC precomposed, dark ink on the pale clearing, teal seal) fading in at 3.2–4.4s as the pull-back completes.
- **Palette discipline:** measured with `_mb/bn-s05/check_palette.py` (saturated-teal share): start 0.72%, mid 0.64%, end 0.45% → **≥99% monochrome**, well above the ≥93% bar. Teal appears only as shell runes/rim, glow, reflection, sparks, turtle eye/cracks, and the seal.

## Honest visual self-check (vs contact.jpg #01/#03/#06, pilot s01)
Strengths:
- Pull-back storytelling reads at thumbnail size in all three stills: close on Linh + rune shell → turtle head/dome revealed → wide tableau with card and moon.
- Value key matches the pilot: pale silver-mist water/sky, razor-sharp black silhouettes, single teal accent family.
- Diacritics on "Xứ Thanh Giang" render cleanly (NFC, no split combining marks) and the card sits clear of the shell and turtle.
- Turtle now reads as a monumental beast (dome, pillar legs in rippling water, bowing profile head with teal eye) rather than a generic dome.

Known weaknesses (honest):
- Linh remains graphic/vector-silhouette: sleeves are broad triangles with one fold stroke, hands are small dark grips at the rim, and the bob head is a simple rim-lit mass — closer to s01's figure language than to painterly broken-brush faces (by pilot precedent, faces stay in shadow).
- Turtle plate dividers are regular curved grooves; at full size they can read slightly like barrel staves, though the marginal band + scalloped rim sells "carved shell" at shot scale.
- Water swirl arcs in the foreground are busy scribbles in places; the teal reflection dashes are subtle to the point of near-invisibility in the end frame.
- The short beard wisps under the turtle's chin are barely visible; the crown horn reads a little like an ear at thumbnail size.

Verdict: brief met — 6.0s pull-back reveal, high-key ink-wash discipline, teal-only accent, card + seal in clean negative space. Coordinator to judge figure interior painting against the pilot bar.
