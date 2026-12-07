# bn-s03 NOTES — "Lớp Văn Bênh Mỵ Châu" (Tưởng Giới Bình Ngô, Shot 3)

Date: 2026-12-07 (+07). Canvas 1920×824 (2.33:1 ultrawide), 24 fps, 5.0 s (120 frames).

## Files
- `index.html` — full-bleed `#stage` canvas 1920×824, loads `./scene.js` as ES module.
- `scene.js` — 612 lines (≤900). Deterministic `window.renderAt(t)`; all randomness seeded at init via
  `mulberry32` (0 occurrences of `Math.random` in the file); imports shared helpers from
  `../../shared/ink-engine.js` (engine untouched). Shot-local helpers (path tracing, classmate/Linh
  drawing) live in `scene.js` per brief.
- `s03.mp4`, `frames/start.png` (0.08 s), `frames/mid.png` (2.50 s), `frames/end.png` (4.88 s), `sheet.jpg`.

## Render commands
Stills iterations (2 fix rounds, sheet inspected each round):
```
python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-binhngo/shots/s03 --width 1920 --height 824 --fps 24 --duration 5.0 --out productions/tuong-gioi-binhngo/shots/s03/s03.mp4 --stills --only-stills
```
Final full render (brief command, verbatim):
```
python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-binhngo/shots/s03 --width 1920 --height 824 --fps 24 --duration 5.0 --out productions/tuong-gioi-binhngo/shots/s03/s03.mp4 --stills
```
Renderer output: `rendered: ...s03.mp4  5.000s  1920x824 @ 24/1  frames=120`

## ffprobe (final `s03.mp4`)
```
ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,duration,nb_frames -show_entries format=duration,size -of default=noprint_wrappers=1 productions/tuong-gioi-binhngo/shots/s03/s03.mp4
```
Output: video h264 1920×824, r_frame_rate 24/1, duration 5.000000, nb_frames 120; audio aac,
duration 5.000000, nb_frames 236 (renderer silent bed); format duration 5.000000, size 1953101 bytes.

Done criteria: 5.0 s ✓, 1920×824 ✓, 24 fps ✓, audio stream ✓, `sheet.jpg` exists and was visually checked ✓.

## Scene construction
- **Camera:** heroic slow push-in (scale 1.00→~1.16 at hero plane, focus on Linh (820,390)) with parallax
  layers: wall/chalkboard/windows 0.35, light shafts 0.55, floor 0.62, back-row classmates 0.78,
  front-row classmates 0.92, Linh 1.0, floor papers/low mist 1.06, foreground cropped heads 1.22–1.28.
  Start/mid/end are distinctly framed; chalkboard text stays inside the frame at the end (fixed after round 1).
- **Backdrop:** high-key pale silver-mist wall `#B8BCBE → #E6E7E4`, ink-wash ceiling shadow at top, two tall
  bright classroom windows behind Linh (halo separation), floorboards in perspective fanning to a vanishing
  point right of centre, bright mist eating the wall/floor junction.
- **Chalkboard:** dark ink board (right), framed with chalk tray; faint chalk writing **'Mỵ Châu'**
  (NFC precomposed, soft shadow double-draw) with underline flourish, lesson scribble lines, erased-ghost
  lines under smear washes, and a small chalk feather doodle top-left.
- **Linh (center-left, hero):** pitch-black `#0B0C0D` angular silhouette in profile facing right toward the
  class — jagged shoulder-length bob with flyaway strands, brow/nose/lips/chin profile rim-lit in thin white,
  ONE short pale lid line (no cartoon eyes), sailor collar flap, pleated wind-torn skirt, thick tapered legs
  with stepped-forward shoe. Near arm extends in a wide billowing sleeve, index accusing up-right toward the
  classmates, lifting with defiance; far arm hangs clenched. Two **Hero Teal `#10B090`** ribbons
  (`drawFlowingRibbon`) whip left behind her from a teal knot at the neck, with teal droplet splatter at the tip.
- **Classmates:** six shadowy seated silhouettes in two desk rows right (plus two cropped foreground heads
  framing the corners). Heads thrown back laughing with shoulder-shake bob, hair variants (ponytail, bun,
  tousled, long back-hair), wide sleeves, flat hands slapping desks, angular desks with modesty panels and
  pale papers fluttering on the tops. Laughter reads through posture + shake, faces stay featureless ink.
- **Card:** brush calligraphy **'Linh'** in dark ink in the clean top-left negative space with a teal seal
  (`TƯỞNG`, custom offset so the seal sits beside the word, not over the 'h'), fading in at 1.9–2.9 s
  (homage to ref #05/#12).
- **Finish:** window light shafts with drifting chalk-dust motes, opening ink-bleed 0–0.55 s, ink vignette
  (0.36), paper-grain overlay before the card.

## Palette discipline (measured)
`_mb/bn-s03/check_palette.py` (saturated-pixel share on sampled stills):
start 0.00% saturated, mid 1.25%, end 1.48% → **≥98.5% monochrome** at all stills (bar: ≥93%).
The only saturated colour is Hero Teal `#10B090` (ribbon ×2, knot, droplets, seal). No crimson in this shot.

## Honest visual self-check (vs contact.jpg #05/#06/#12 and pilot s01)
Inspected `sheet.jpg` + `frames/mid.png` + `frames/end.png` at full size over 2 fix rounds.
Fixes applied: (1) round 1 — push-in no longer crops 'Mỵ Châu' or the front desk row; Linh's legs/skirt/arms
thickened out of tube territory; head rebuilt as an angular polygon profile (first pass was a smooth oval);
classmates' hands landed on the desk tops; oversized floor papers shrunk; engine seal replaced with a
custom-offset seal so it clears the 'h'. (2) round 2 — pointing arm raised so the index accuses up-right
instead of reading level/gun-like; 'cat-ear' hair spikes flattened; stray ceiling streaks moved out of the
card's negative space.

Strengths:
- Value key matches the pilot: pale silver mist, razor-sharp black silhouettes, 'Mỵ Châu' chalk legible at
  thumbnail size in all three stills; the teal ribbon's whip is the single vivid accent and reads instantly.
- Linh's defiance reads: chin up, stepped-forward stance, pointing arm toward the laughing rows.
- Classroom reads without any cartoon furniture: windows, board, desk rows, floor papers, foreground heads.

Known weaknesses (honest):
- Linh's head is still fairly tall/heavy for the body and the profile nose is subtle at sheet size; the
  pointing hand at small size can read as a short dark dash despite the raised angle.
- Classmates are seen mostly from behind (by design — shadowy laughing rows); laughter must be read from
  head-back posture and shoulder shake in motion, which stills only imply. Hair variant shapes are simple.
- Interior painting inside the black masses is graphic-silhouette level (a few near-black dry strokes + rim),
  like s01 — closer to ref #06's graphic figures than #04's textured close combat.
- Window glass has faint circular wash blotches (reads as cloudy glass/mist, but slightly smoky in close-up).

Verdict: brief met — defiant Linh, laughing classmates, chalkboard 'Mỵ Châu', teal ribbon, push-in and
'Linh' card with teal seal all read clearly at thumbnail size against the pilot's visual bar.
