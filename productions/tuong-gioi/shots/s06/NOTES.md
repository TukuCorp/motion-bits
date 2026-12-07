# Shot 06 NOTES — "Rơi Vào Mỏ Kim Tiền / Falling into the Gold-Money Mine"

Date: 2026-12-07. Papercraft spec is in the header comment of `scene.js`; row 6 of the set-piece table
in `productions/tuong-gioi/research.md` (place: Cổng Tam Giới above Mỏ Kim Tiền on a full-moon night;
characters: Linh, the stream of joss paper, the golden flying creature far off; action: Linh swept down
a giant slide of joss paper, spinning, falling onto the money pile; camera: fly-through past foreground
layers of flying bills; palette: joss gold, silver/bronze coins, night black-indigo, big moon white,
portal purple; 6 s). Shared palette/pieces reused from `productions/tuong-gioi/shared/pieces.js`
(read-only, as briefed); new pieces are in `shots/s06/local-pieces.js`.

## What was built

A 6 s pop-up papercraft shot, already risen (`autoOpen:true` — shots after shot 1 open risen). Backdrop:
a big soft moon disc (local `softMoonPiece`, no clipped glow core) with the Tam Giới portal ring in
front of it — a purple ring card with a cut hole, gold rims, a coin row and Đông Sơn sun-stars printed
round the band, slowly turning, standing on two medallion pillars, gate drums (Đông Sơn print) at its
feet, coin strings hanging from its upper sides. From the portal mouth a chute of shingled joss-bill
cards (46 bills + side rails along a Catmull-Rom curve) pours down to the money pile: three stepped
cross mounds printed with bill courses, a flat bill "nest" on top, leaning bills and gold ingots stuck
all over. Linh herself (local `makeLinh`: shoulder bob with fringe and side locks, white tee with pink
collar/heart, jeans, white socks, black doll shoes, grandma's gold ring pendant) rides the chute seated
with pedalling legs and flailing arms, twisting (yaw/roll rock) so her printed face stays readable,
then lands seated on the nest at ~4.9 s: left arm braces down on the pile, right stays up waving, legs
kicked forward, and nine burst bills on the pile flip up around her. Joss bills rain from the portal
nonstop (26 tumbling movers, pure functions of t); four large hanging bills hang at the frame edges for
the fly-through camera to pass; the golden square-tailed, long-beaked flying creature of chapter 7
crosses the moon behind the portal, flapping. Mine dressing packs the sharp band: two guard platforms
(open decks on posts with tiled roofs), fences, eight torches/braziers (warm lamps), sacks bulging with
bills, tied bill bundles, jars, more bronze drums, ingot stacks, bamboo clumps and areca palms (no
pines, no stone lanterns). Ground print: night-earth plaza with a swirling printed bill trail from the
portal to the pile, a Đông Sơn sun-star/bird medallion under the pile and at the gates, scattered
printed bills, coins, cracks and pebbles. Camera: one fly-through move on the fixed clock
(`glideSchedule` + `polarCameraPos`, `checkContinuity` clean) — dist 66 → 25 with an exponential close
so Linh is big by mid-shot, pitch 40° → 36°, target travelling from the portal wide shot to tracking
Linh down the chute onto the pile, focus locked on her. Life: torch embers, gold fireflies, low mist.

## Files

- `productions/tuong-gioi/shots/s06/index.html` — page (import map as s01).
- `productions/tuong-gioi/shots/s06/harness.js` — copied verbatim from s01 (fixed harness, exempt from
  the 1000-line rule).
- `productions/tuong-gioi/shots/s06/scene.js` (512 lines) — ground print, portal/pile/chute build,
  mine dressing, Linh's ride pose as a pure function of t, bill rain, burst, bird, fly-through camera.
- `productions/tuong-gioi/shots/s06/local-pieces.js` (396 lines) — new pieces (below).
- `productions/tuong-gioi/shots/s06/s06.mp4` — final clip (copy of `frames/clip.mp4`).
- Stills: `frames/start.png` (t=0.6), `frames/mid.png` (t=3.0), `frames/end.png` (t=5.8),
  `frames/test.png` (?test: Linh + pile pieces), `frames/key.png` (?diag=key shadow check),
  `frames/clip_verify/v_01..04` (0.48 / 2.16 / 3.84 / 5.52 s from the clip render).

## Commands used (run from the motion-bits root)

```
python -X utf8 .claude/skills/papercraft/scripts/capture.py . --page productions/tuong-gioi/shots/s06/index.html --out productions/tuong-gioi/shots/s06/frames --size 1920x1080 test start:time=0.6 mid:time=3.0 end:time=5.8 key
python -X utf8 .claude/skills/papercraft/scripts/capture.py . --page productions/tuong-gioi/shots/s06/index.html --out productions/tuong-gioi/shots/s06/frames --size 1920x1080 clip:timeline=6,60 --audio --verify-frames 4
Copy-Item productions/tuong-gioi/shots/s06/frames/clip.mp4 productions/tuong-gioi/shots/s06/s06.mp4 -Force
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,duration -show_entries format=duration -of default=noprint_wrappers=1 productions/tuong-gioi/shots/s06/s06.mp4
python -X utf8 .claude/skills/papercraft/scripts/measure.py productions/tuong-gioi/shots/s06/frames/start.png productions/tuong-gioi/shots/s06/frames/mid.png productions/tuong-gioi/shots/s06/frames/end.png --profile night --compact
python -X utf8 .claude/skills/papercraft/scripts/measure.py productions/tuong-gioi/shots/s06/frames/mid.png --profile night --target teardown/frames/shot_006.jpg --compact
```

## Check results

- **Clip (ffprobe):** `s06.mp4` — H.264 video 1920×1080, 60/1 fps (r_frame_rate and avg), duration
  6.000 s; AAC audio 48 kHz stereo, 6.000 s. PASS on every "Done when" item.
- **Audio warmth (capture.py --audio):** paper stem peak −23.3 dBFS, RMS −52.2 dBFS, **85.3 % of energy
  under 1.5 kHz** (gate ≥ ~80 %: PASS), 95.7 % under 2.5 kHz. Paper only (slide whoosh at 0.5 s, landing
  burst at 4.85 s, settle flap at 5.35 s), no music per brief.
- **Build/capture:** build ≈10–17 s, 59 pieces, 589 prints; 423 / 295 / 263 standing cards in frame at
  start/mid/end; no page errors; `checkContinuity` reported no camera jumps. `?diag=key` looked at:
  every standing piece throws a sideways cast shadow, contact shadows at the bases. (The `key` capture
  timed out on page load twice in combined runs — CDN fetch — and succeeded standalone.)
- **measure.py --profile night (start/mid/end):** WARN counts 4 / 0 / 0.
  - start: barePct **77.4** (above the 72 gate — the wide establishing frame keeps dark night ground in
    the corners; the gate in the brief is on mid/end), flatPct 74.3, toothRms 0.0077 marginal.
  - mid: **0 WARN**, barePct **63.5** (gate <72 PASS), flatPct 55.2, printDetail 0.067, focusHeight 0.80.
  - end: **0 WARN**, barePct **68.1** (PASS), flatPct 53.4, printDetail 0.060, focusHeight 0.70.
  - Shadow colour navy/purple in all three (never grey/black); clipped highlights small.
- **vs target `teardown/frames/shot_006.jpg`** (measure --target on mid): paletteDE 13.7, paletteWorst
  23.8 — ours is far more saturated (satMean 0.72 vs target 0.32) and darker (lumaP50 0.148 vs 0.215).
  The joss-gold bills carry the row's palette literally; the target frame is much more muted. Reported,
  not hidden.
- **Fix rounds used: 3 + 1 targeted camera change.** R1 (first build): Linh buried in the chute/pile,
  facing away at mid (full spins), giant foreground bills blocking her, moon glow reading as a lamp,
  rampart slabs reading as fallen planks, hair-strand cards reading as bunny ears. R2: ride raised,
  spin replaced by a face-readable twist, softer moon, smaller rain/hanging bills, paler bills and
  lighter ground, landing nest, ramparts removed. R3: bigger Linh (scaleF 1.42), legs kicked forward
  at the landing and burst bills pushed outward, hair tufts deleted (they read as horns), brows flipped
  from angry-V to startled, mouth enlarged, corner plazas added. R4 (one-parameter camera fix): the
  linear dist glide left Linh too small at t=3.0, so dist became an exponential close (66·(25/66)^u^0.62)
  — disclosed here rather than hidden; no other change.

## Honest comparison against the quality bar

1. **Hero size/face/pose — mostly PASS, one honest weakness.** End frame: Linh fills ~35 % of frame
   height at the landing, printed face clear (raised startled brows, wide eyes looking up, open O
   mouth, blush, sweat drop), bob + fringe, white tee/jeans/doll shoes, asymmetric landing pose
   (brace + wave). Mid frame (t=3.0): she reads centre-frame on the chute with arms flung out and face
   visible, but at ~18 % of frame height she is smaller than the "middle third" ideal — the first half
   of the ride is inherently far up the chute; by the clip's 3.84 s verify frame she is big and clear.
   A falling bill crosses her face in the exact t=3.0 still (in motion they pass in a fraction of a
   second). No blank faces anywhere, including her profile card.
2. **Density — PASS on the gated frames.** barePct mid 63.5 / end 68.1 (< 72); the sharp band is packed
   with chute bills, rain bills, sacks, bundles, drums, fences, platforms, bamboo and palms. Start
   frame barePct 77.4 is the known remainder (dark corners of the wide night establishing shot).
3. **Camera move — PASS.** Real fly-through: wide portal+moon → tracking Linh down the chute → close
   landing; start and end frames are clearly different framings; foreground bill layers pass the edges.
4. **Vietnamese identity — PASS.** Đông Sơn sun-star/bird motifs on the portal band, pillars, gate
   drums, ground medallions and lining the ring's coin row; vàng mã bills with gold ingots and
   square-holed coins; bamboo and areca palms; a guard platform and fences of the mine; modern Hanoi
   schoolgirl clothes for Linh (per research chapter 7). No pines, no Japanese/Chinese stone lanterns.
5. **Layered prints — PASS.** Bills carry border + ingot rows + coin discs + red seal + denomination
   scribbles in several value steps; pile mounds print bill courses; the ring prints coins and
   sun-stars; only the bundles flatten toward "crate" at distance (red ties thinned in round 2).
6. **Open already risen — PASS.** `autoOpen:true`, night mood; only Linh's landing burst bills move up
   as a new action. Shared night palette reused/extended locally (no edit to shared/pieces.js).

Remaining gaps vs `teardown/frames/shot_006.jpg` and the bar: saturation/darkness vs the muted target
(paletteDE 13.7 — see checks); mid-frame hero smaller than ideal at exactly t=3.0 (big by 3.84 s in the
clip); start-frame corners bare; her legs at the landing are mostly swallowed by the nest bills (only
jeans/shoes tips read — the seated read comes from torso, arms and the burst); bamboo leaf tufts are
stylised dark stars at close range; the chute bills at glancing angles stripe like planks in places;
the golden bird is cropped at the top-left corner in the start still (it crosses the moon properly
mid-clip); guard-platform roofs read as single slanted slabs from some angles.

## New pieces in local-pieces.js worth sharing (merge into shared/pieces.js)

- `makeLinh` — **superseded by the fix pass below**: the first render's local schoolgirl figure. It is
  kept unused in local-pieces.js for reference; do NOT merge it — the canonical teen Linh is s04's
  `makeModernFigure` (below), which this shot now imports.
- `jossBillPiece(w,h,variant)` — centred vàng mã bill with ingots, square-holed coins, red seal;
  used for the chute, rain, hanging layers, pile dressing. Variants 0–2.
- `pileMoundPiece(w,h)` — stepped bill-course mound (cross-card), the money-pile tiers.
- `portalRingPiece(R,band)` — ring with a true cut hole (returns holes), coin row + sun-stars round
  the band; `portalPillarPiece` with a drum medallion; `coinStringPiece` hanging coins.
- `bundlePiece`, `sackPiece` (bills poking out), `ingotPiece` — mine/cùng props for shots 7–8.
- `softMoonPiece` — moon disc without the shared piece's large glow core.
- `birdBodyPiece` / `birdWingPiece(side)` — chapter-7 golden creature (square tail, long beak, crest)
  with flapping wing pivots, for any later sky crossing.
- Scene-local builders in `scene.js` worth lifting: `fenceRun`, `guardPlatform`, the chute-curve
  shingling loop (basis from curve tangent), and the pure-function-of-t bill rain.

## Fix pass — canonical Linh from shot 4 (reviewer request), 2026-12-07

Requested: Linh must look the same in every shot — replace this shot's local Linh with the canonical
teen Linh from shot 4 (`import { makeModernFigure } from '../s04/local-pieces.js'`, built with
`{ seed: 41, hair: 'bob', top: '#f4efe2', bottom: '#4a5f8a', skin: '#f6dcb4', mood: 'shock' }`), keep
everything else, re-render clip and stills.

What changed (only this):
- `scene.js` now imports `makeModernFigure` from `../s04/local-pieces.js` and builds Linh with exactly
  the requested parameters plus `scaleF: 1.45` (s04's own Linh scale), in both the main scene and the
  `?test` branch. The s04 figure's `userData.parts` pivots (`body/headG/armL/armR/legs`) match this
  scene's ride pose code, so the slide/twist/landing animation is unchanged; the arms-up flail and
  asymmetric landing pose are kept, now over the canonical figure (she has no hair-strand pivots, so
  that one line is guarded and the old local `makeLinh` is simply unused).
- `local-pieces.js`: `makeLinh` header marked superseded (kept, unused); all other local pieces unchanged.
- Everything else (portal, chute, pile, dressing, camera, rain, bird, cues) untouched.

Re-rendered checks:
- **Clip (ffprobe):** `s06.mp4` — H.264 1920×1080, 60/1 fps, 6.000 s, AAC stereo 6.000 s. Audio warmth
  unchanged: peak −23.3 dBFS, **85.3 % under 1.5 kHz**.
- **measure.py --profile night:** start barePct 77.4 (4 WARN, as before), mid **63.9** (0 WARN),
  end **68.1** (0 WARN) — density gates still PASS; numbers essentially unchanged (same set/camera).
- **Looked at:** end still — canonical Linh seated on the nest, shock face (wide eyes, O mouth with
  teeth, raised brows), bob, white tee with red chest dot, jeans; arms flung up/out as before.
  Clip verify frame v_03 (3.84 s): big and readable mid-ride, face toward camera, jeans legs visible
  on the chute bills. Mid still (t=3.0): a falling bill crosses her face in that exact frame (passes
  in motion, as before). Test still uses the same canonical figure.
