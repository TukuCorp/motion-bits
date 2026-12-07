# Shot 11 NOTES — "Kéo Ra Lộ Biển Hiệu Tưởng Giới / Pull-Back to the Tưởng Giới Sign"

Date: 2026-12-07. Final shot of the film (research.md set-piece row 11). Papercraft spec is in the header
comment of `scene.js`; shared palette/pieces are in `productions/tuong-gioi/shared/pieces.js` (imported, not edited).

## What was built

A 5 s pop-up papercraft film shot (three.js via the papercraft skill, no AI video, no image generation):
moonlit Làng Đa at night. **Start (0.8 s):** Linh big at the roots of the Great Banyan — canonical s04
`makeModernFigure` (seed 41, bob, white top, blue trousers, `worried` mood), printed face (raised brows,
wide eyes, small o mouth), both hands raising the glowing turtle shell (mai rùa with scute arcs, three gold
coins and a banyan glyph). Behind her: the banyan's crossed gnarled trunk, arching roots, limbs, hanging
aerial roots on the far side, and the one red accent of the row's palette — a red offering lantern standing
on a stone slab at the roots. **Camera:** one continuous pull-back and rise on the fixed clock
(dist 13.5 → 58, pitch 39° → 44°, target travelling Linh/roots → whole village, focus travelling
Linh → the gate sign itself; `glideSchedule` holdStart 0.3 s, **holdEnd 1.5 s** so the sign is held fully
legible for the last 1.5 s; `checkContinuity` reported no jumps). **Mid/end:** the village opens up —
seven rammed-earth houses with lit lattice windows (thatch and tile gable roofs, `boxFold`), a stone well
with rope bucket, a hay cart, haystacks, woodpiles, baskets, jars, bamboo fences, bamboo clumps, areca
palms, shrubs, vegetable plots, a lotus pond, a bronze drum by the gate — and the paper village gate in the
south foreground (prismfold posts, tiled gable roof) carrying the cream sign board at its front eave,
tilted up toward the high camera: **"TƯỞNG GIỚI"** in dark-brown letters (Vietnamese diacritics verified
correct in the `?test` still and in the clip's 4.6 s verify frame), flanked by Đông Sơn sun-stars.
Đông Sơn sun-star/bird medallions are also printed into the ground at the gate plaza and around the well.
Idle life: canopy/limb/aerial-root sway, lantern and well-bucket sway, sign micro-sway (±0.014 rad,
text stays readable in the hold), Linh breathing with the shell held up, fireflies, falling banyan leaves,
gold dust motes, low mist. The world opens already risen (`autoOpen:true` + t=0 snap, per the post-s01 rule);
only the sign is "revealed" by the camera move itself. Sparse paper flaps at 1.1 s (shell) and 2.9 s (sign reveal).

## Files

- `productions/tuong-gioi/shots/s11/index.html` — page; import map `papercraft/` → the skill's `assets/`
  (same relative wiring as s01/s10).
- `productions/tuong-gioi/shots/s11/harness.js` — copied verbatim from s01 (SHA-256 checked equal).
- `productions/tuong-gioi/shots/s11/scene.js` (395 lines) — ground print, layout, gate assembly, Linh pose,
  camera controller, cues, beats, life.
- `productions/tuong-gioi/shots/s11/local-pieces.js` (403 lines) — new pieces (see "Worth sharing" below).
  Nothing in `shared/pieces.js` was edited.
- `productions/tuong-gioi/shots/s11/s11.mp4` — final clip (copy of `frames/clip.mp4`).
- Stills: `frames/start.png` (t=0.8), `frames/mid.png` (t=2.5), `frames/end.png` (t=4.9), plus
  `frames/test.png` (?test material + sign-text check) and `frames/key.png` (?diag=key shadow check).
  Clip verify frames in `frames/clip_verify/` (v_04 at 4.6 s shows the held sign).

## Commands used (run from the motion-bits root)

```
python -X utf8 .claude/skills/papercraft/scripts/capture.py . --page productions/tuong-gioi/shots/s11/index.html --out productions/tuong-gioi/shots/s11/frames --size 1920x1080 test start:time=0.8 mid:time=2.5 end:time=4.9 key
python -X utf8 .claude/skills/papercraft/scripts/capture.py . --page productions/tuong-gioi/shots/s11/index.html --out productions/tuong-gioi/shots/s11/frames --size 1920x1080 clip:timeline=5,60 --audio --verify-frames 4
Copy-Item productions/tuong-gioi/shots/s11/frames/clip.mp4 productions/tuong-gioi/shots/s11/s11.mp4 -Force
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,duration -show_entries format=duration -of default=noprint_wrappers=1 productions/tuong-gioi/shots/s11/s11.mp4
python -X utf8 .claude/skills/papercraft/scripts/measure.py productions/tuong-gioi/shots/s11/frames/start.png productions/tuong-gioi/shots/s11/frames/mid.png productions/tuong-gioi/shots/s11/frames/end.png --profile night --compact
python -X utf8 .claude/skills/papercraft/scripts/measure.py productions/tuong-gioi/shots/s11/frames/end.png --profile night --target teardown/frames/shot_011.jpg --compact
```

One build-speed lesson worth recording: `P.layer` appliqué passes on large canopy canvases cost ~1.4 s per
card at build (the first banyan build took 26 s and blew capture.py's 30 s load timeout). The canopy now
prints flat lobes with `P.draw` and the banyan prints skip `innerShade` at 44 px/unit; full-scene build is
~7–12 s. (`cardMesh` in local-pieces.js takes a `ppu` option for this.)

## Check results

- **Clip (ffprobe):** `s11.mp4` — H.264 video 1920×1080, 60/1 fps (r_frame_rate and avg_frame_rate),
  duration 5.000 s; AAC audio 48 kHz stereo, 5.000 s. PASS on every "Done when" item.
- **Audio warmth (capture.py --audio):** paper stem peak −25.0 dBFS, RMS −54.0 dBFS, **87.1 % of energy
  under 1.5 kHz** (gate ≥ ~80 %: PASS), 96.9 % under 2.5 kHz. No music (paper only, per brief).
- **Build/capture:** 63 pieces, 684 prints; no page errors; `checkContinuity` clean. Two capture attempts
  timed out at navigation while the machine was saturated by parallel agents; retry succeeded (build
  9–24 s depending on contention).
- **measure.py --profile night (final stills):**
  - start: barePct **93.7** (gate ≤72: FAIL — the close-up at the roots is mostly printed ground; see below),
    printDetail 0.010 (gate ≥0.035: WARN), focusHeight 0.47.
  - mid: **2 WARN**, barePct **62.2** (PASS <72), flatPct 54.8, printDetail 0.053, toothRms passes.
    (After the reviewer fix below: barePct 55.0.)
  - end: **3 WARN**, barePct **62.0** (PASS <72), flatPct 60.7, printDetail 0.053, focusHeight 0.35
    (WARN — the sharp band is thin because focus sits on the foreground sign and the village behind falls off).
    (After the reviewer fix: 2 WARN, barePct 49.1.)
  - lumaP50 0.29–0.36 (target frame 0.34: close), saturation 0.48–0.54, shadow colour green-tinted night
    (#1B2415/#1E2417, never grey/black).
- **vs target `teardown/frames/shot_011.jpg`** (measure --target on end): paletteDE 17.8, paletteWorst 29.5 —
  much weaker than s01's match (7.3/9.8). The target frame is a dark, warm, densely packed night interior;
  ours is a brighter moonlit-green village vista. Palette distance is reported honestly, not hidden.
- **Sign legibility:** `?test` still shows "TƯỞNG GIỚI" correctly oriented with Ư/Ở/IỚ diacritics; the
  clip's verify frame at 4.6 s and `end.png` (4.9 s) show the board sharp and readable (foreshortened by
  the 44° pitch, hence the 0.44 rad upward tilt). Held by `holdEnd: 1.5` from 3.5 s to 5.0 s.
  **Superseded by the reviewer fix below** (spelling/size/tilt).

## Reviewer fix — sign spelling, size, facing (after first report-back)

Reviewer (t17j) zoomed the end still: the name read "TƯƠNG GIỚI" — the hỏi hook above the Ơ was lost at
final size — and asked for the board larger (~40 % of frame width) and flat to the lens. Root cause: the
source string was already correct precomposed (`T` U+01AF U+1EDE `NG GI` U+1EDA `I`, verified by codepoint
dump), but the old board (12×2.3) at the old tilt rendered its Ơ hook at a few pixels. Changes, all else kept:

- **Board enlarged to 14×3.3** (roof slopes widened to match, eave beam/straps moved out); in the held end
  framing the board now spans ≈37 % of frame width (measured on `end.png`: x≈680–1385 of 1920).
- **Tilt corrected to face the lens:** `rotation.x = −0.62` (top toward the south camera, face normal
  raised 35° toward the 44°-elevation lens — within ~9° of flat). Note: the first attempt used +0.62,
  which turns the face *down/north under the roof* (edge-on sliver in the capture — caught and reversed).
- **Font:** explicit-escaped precomposed string `'T\u01AF\u1EDENG GI\u1EDAI'` in a full-Vietnamese stack
  (`"Be Vietnam Pro", "Noto Sans", "Segoe UI", Arial`), larger base size (1.65 units, auto-fit).
- **Manual hook attempts (both reverted, kept out of the shipped sign):** a direct canvas stroke for a
  bold hỏi hook rendered correctly on top but ghosted mirrored on the bottom border (the print pass
  replays strokes under a flipped transform — bisected: removing the stroke removed the ghost, keeping
  it via `Path2D` did not help); a `P.layer` appliqué version blew up into a blob over the Ư/Ơ. The shipped
  sign therefore relies on the font's precomposed Ở hook, now unambiguous at the enlarged size/tilt.
- **Zoom verification (every diacritic checked):** crops of `test.png` and `end.png` inspected at 2× —
  Ư breve ✓, Ở hỏi hook ✓ (visible even at full-frame scale in `end.png`), Ớ acute ✓, no ghost marks.
- **Re-rendered:** stills (test/start/mid/end/key) + clip with `--audio --verify-frames 4`, copied to
  `s11.mp4`. ffprobe unchanged: 5.000 s, 1920×1080, 60 fps, AAC stereo; audio 87.1 % <1.5 kHz.
- **Measure after fix (--profile night):** mid **2 WARN, barePct 55.0**; end **2 WARN, barePct 49.1**
  (both improved — the larger sign fills the foreground sharp band); start unchanged (93.7, see above).

## Reviewer fix 2 — all-caps horn letters (after second report-back)

Reviewer (t17j): spelling was right, but Ư/Ở rendered at lowercase height next to full capitals
("Tưở NG" mixed case). The resolved font's horn capitals (U+01AF, U+1EDE) are drawn shorter than T/N/G.
Fix in `gateSignPiece`: the name is now laid out segment by segment (`T` | `Ư` | `Ở` | `NG GI` | `Ớ` | `I`)
on one alphabetic baseline, and each horn/accented capital is font-sized up by the live-measured ratio
(T ascent ÷ its ascent, via `measureText().actualBoundingBoxAscent`, clamped 1–1.5) — so Ư/Ở/Ớ cap
heights match T exactly in whatever font the stack resolves to (stack reordered to
`"Segoe UI", Arial, Tahoma, "Be Vietnam Pro", "Noto Sans"` — all carry U+01AF/U+1EDE bold on this machine).
One iteration needed: the first pass put the baseline on the wrong side in the counter-flipped space
(text clipped at the top border); flipping the baseline offset centred it (ascenders run toward −y in
the flipped space — recorded in the code comment). **Zoom verification:** crops of `test.png`, `end.png`
and the clip's `v_04_4.60s.png` inspected — Ư and Ở glyph bodies now match T/N/G cap height, breve ✓,
hỏi hook ✓, acute on Ớ ✓, baselines aligned, no ghost marks. Everything else unchanged.
Re-rendered stills + clip; ffprobe 5.000 s / 1920×1080 / 60 fps / AAC; audio 87.1 % <1.5 kHz.
**Measure after fix 2:** mid **2 WARN, barePct 55.4**; end **2 WARN, barePct 50.0**; start 93.7 (unchanged).
- **Fix rounds used: 3** (the brief's cap). Round 1: scene far too dark (lumaP50 0.06) and the gate roof
  occluded the sign from above — custom brighter night mood, sign moved to the front eave tilted up,
  closer start on Linh, standing (not hanging) shrine lantern, toned-down ground coins/stones, banyan
  limbs added, moon repositioned. Round 2: sign still lost in foreground blur — gate moved north
  (z 10→8) and focus locked onto the sign itself, hay cart + extra shrubs/fences for density
  (barePct mid/end 83/81 → 62/62), smoke curls shrunk, aerial roots shortened and kept off the camera side.
  Round 3: smoke curls removed entirely (pale opaque curls read as floating hooks from the high start
  camera), sign tilt 0.38→0.44 rad.

## Honest comparison against the quality bar

1. **Story beat / heroes big / printed faces:** Start frame — Linh fills ~45 % of the frame height with a
   clear worried face (brows, round eyes, o mouth all print-read) and a clear action (both hands raising
   the shell). PASS at the closest point. Caveat: the shell dome reads partly as a woven fan/hat in her
   hands; its scute arcs, gold coins and banyan glyph print correctly but are small at this size.
   The row asks for Linh "nhỏ bé" (small) in the wide — she is, by the end frame (a small warm figure by
   the banyan, still holding the shell, not home — the open ending is preserved).
2. **Density (barePct < 72 mid/end):** PASS both (62.2 / 62.0) after round 2 dressing. Start still fails
   (93.7): at the closest framing the sharp band is mostly the printed root-ground with leaf litter; the
   banyan trunk/roots occupy the left edge but the centre-right ground is open. Not fixed further — rounds
   were spent on the sign, which the brief makes the hard requirement.
3. **Real camera move, start ≠ end:** PASS — close roots portrait (0.8 s) vs high village vista with gate
   foreground (4.9 s) are unmistakably different framings; continuity checked.
4. **Vietnamese identity:** Đông Sơn sun-stars/birds on the sign, the gate-plaza and well ground
   medallions, and the bronze drum; bamboo clumps, areca palms, thatch/tile rammed-earth houses, bamboo
   fences, lotus pond, vegetable plots; the single red note is the shrine offering lantern. No pines, no
   stone lanterns. The moon disc (big, at (−1,−33)) unfortunately never enters the frame at these pitches —
   moonlight is carried by the grade and window light instead.
5. **Layered printed heroes:** houses have 4–5 value steps in their prints (plinth, door studs, lattice
   windows with lit panes, thatch/tile rows); the banyan trunk/canopy prints are multi-step (moss patches,
   bark grooves, lobe shading). Weakest: the gate roof's front slope is one large tile card that reads
   fairly flat from above, and the well's bucket is a plain brown square at distance.
6. **Linh continuity:** PASS — imported `makeModernFigure` from `../s04/local-pieces.js` with seed 41,
   bob, `#f4efe2` top, `#4a5f8a` trousers, `#f6dcb4` skin; mood `worried` (the builder's default branch).
   Not redesigned.
7. **Already risen / mood:** PASS — `autoOpen:true` with the s10-style t=0 snap; night mood (customised
   brighter night preset, green-tinted shadows) fits the row's moon-gold palette.

Remaining known weaknesses (reported, not hidden): houses at the end sit in tilt-shift blur because focus
must sit on the sign for legibility; the start frame's barePct and the shrine slab reading as a plain grey
tablet; the lantern seen from above is a red oval rather than a lantern silhouette; overall palette is
greener/brighter than `shot_011.jpg` (paletteDE 17.8).

## New pieces in local-pieces.js worth sharing

- `gateSignPiece(w, h)` — the "TƯỞNG GIỚI" board: counter-flipped canvas text (`scale(1,-1)` under the
  print transform) so Vietnamese diacritics render correct-side-up on the card face, auto-fit to the
  board, double border, bronze studs, Đông Sơn sun-stars flanking the words. **This is the piece to lift
  into shared if a title card is ever needed again.** Caution recorded in its header comment: do not add
  hand-stroked diacritics to the print — direct strokes ghost mirrored (print-pass replay) and appliqué
  layers blow up at this scale; rely on the precomposed glyphs + full-Vietnamese font stack + board size.
- `makeHouse(H, {...})` — `boxFold` Vietnamese house: rammed-earth front with plank door, studs, ring
  boss, two lit lattice windows; thatch or tile gable roof paints.
- `makeBanyan(H, seed)` — crossed gnarled trunk, arching root crosses, radiating limbs, scalloped canopy
  clusters (×9 + crown) with sway pivots, hanging aerial roots.
- `makeWell(H, seed)`, `makeFence(H, seed, len)`, `makeHaystack(H, seed)`, `makeShrub(H, seed, r)`,
  `makeBamboo(H, seed)`, `makePalm(H, seed)` — village dressing, all node groups for `nodePopup`.
- `basketPiece`, `woodpilePiece`, `shellPiece` (mai rùa: scute arcs + three gold coins + banyan glyph),
  `offeringSlabPiece`.
- `cardMesh(..., { ppu })` — per-card print resolution override (build-time control).
