# Shot 04 NOTES — "Mâm Lễ Rơi Xuống Hồ / The Fallen Offering by the Lake"

Date: 2026-12-07. Row 4 of the set-piece list in `productions/tuong-gioi/research.md` (place:
kitchen/altar on the giỗ day then the lake behind the house; characters Linh, parents far, the
offering tray; single action: tray falls in the foreground, Linh retreats to the lake and falls
into the water; camera: fly-through past foreground layers; palette incense red / offering gold /
broken porcelain white / lake teal / night-dark shore). Duration exactly 6 s. Papercraft spec is
in the header comment of `scene.js`. `shared/pieces.js` untouched; harness copied verbatim from s01.

## What was built

A 6 s pop-up papercraft shot (three.js via the papercraft skill, free/local, no image generation):
an open-front dollhouse modern Hanoi home at dusk — ancestral altar cabinet (back-left, photo
frames, incense, flame), kitchen table with rice cooker (right), plastic stools, jars, shelf,
broom — opening through a wide back door (Đông Sơn sun-star lintel) to a dirt yard, stepping-stone
path, banana/areca palms, reeds and a lotus lake. Foreground: a woven chiếu mat with a golden
offering tray (bowls, oranges, incense) on a low table. Beats on the fixed clock: ~1.35 s the tray
tips off the table, porcelain shards and oranges scatter on the mat, rice heaps land as spills;
Linh (white tee, jeans, black doll shoes, shoulder bob — per research appearance notes) recoils
with arms flung up, backs through the door to the shore, tips backward into the lake at ~5.2 s
(annulus splash rings grow, droplets arc, mother throws a hand to her mouth). Parents stay far by
the altar (father pointing/shouting, mother worried). Camera: one fly-through glide (glideSchedule +
checkContinuity, no jumps) from the tray table past the mat/vases/door pillars to Linh in the lake,
dist 27→14.5, pitch 42°→36°, focus locked on Linh. Opens already risen (`autoOpen:true`); only the
rice spills and splash rings are new pieces. Life at dusk: fireflies over the lake, moths at the
altar/flames, warm dust motes inside, lake mist, incense smoke curls.

## Files

- `productions/tuong-gioi/shots/s04/index.html` — page; import map `papercraft/` → skill assets.
- `productions/tuong-gioi/shots/s04/harness.js` — copied verbatim from s01 (fixed harness).
- `productions/tuong-gioi/shots/s04/scene.js` (541 lines) — ground print, house/lake layout,
  figures' poses, tray-crash + retreat + splash beats, fly-through camera, life.
- `productions/tuong-gioi/shots/s04/local-pieces.js` (426 lines) — shot-local pieces (see below).
- `productions/tuong-gioi/shots/s04/s04.mp4` — final clip (copy of `frames/clip.mp4`).
- Stills: `frames/start.png` (t=0.8), `frames/mid.png` (t=3.0), `frames/end.png` (t=5.8), plus
  `frames/test.png` and `frames/key.png`; clip verify frames in `frames/clip_verify/`.

## Commands used (from the motion-bits root)

```
python -X utf8 .claude/skills/papercraft/scripts/capture.py . --page productions/tuong-gioi/shots/s04/index.html --out productions/tuong-gioi/shots/s04/frames --size 1920x1080 test start:time=0.8 mid:time=3.0 end:time=5.8 key
python -X utf8 .claude/skills/papercraft/scripts/capture.py . --page productions/tuong-gioi/shots/s04/index.html --out productions/tuong-gioi/shots/s04/frames --size 1920x1080 clip:timeline=6,60 --audio --verify-frames 4
Copy-Item productions/tuong-gioi/shots/s04/frames/clip.mp4 productions/tuong-gioi/shots/s04/s04.mp4 -Force
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,duration -show_entries format=duration -of default=noprint_wrappers=1 productions/tuong-gioi/shots/s04/s04.mp4
python -X utf8 .claude/skills/papercraft/scripts/measure.py productions/tuong-gioi/shots/s04/frames/start.png productions/tuong-gioi/shots/s04/frames/mid.png productions/tuong-gioi/shots/s04/frames/end.png --profile dusk --compact
python -X utf8 .claude/skills/papercraft/scripts/measure.py productions/tuong-gioi/shots/s04/frames/mid.png --profile dusk --target teardown/frames/shot_002.jpg --compact
```

One capture attempt timed out on the three.js CDN goto (30 s); an immediate retry ran clean.

## Check results

- **Clip (ffprobe):** `s04.mp4` — H.264 1920×1080, 60/1 fps, 6.000 s; AAC 48 kHz stereo, 6.000 s. PASS.
- **Audio (capture.py --audio):** paper peak −25.4 dBFS, RMS −51.0 dBFS, **79.7 % of paper-stem
  energy under 1.5 kHz** (gate ≥ ~80 %: borderline, 0.3 pt under), 94.6 % under 2.5 kHz. Paper only.
- **Build/capture:** build ≈3–4 s, 61 pieces, 295 prints, 102/72/48 standing cards in
  start/mid/end frames; no page errors after the retry; camera continuity check clean.
- **measure.py --profile dusk (start/mid/end):** start 2 WARN, **barePct 75.6**; mid 2 WARN,
  **barePct 75.7**; end 6 WARN, **barePct 79.3** — all still above the ≤72 gate (start/mid only
  +3.6 over). PASS highlights: luma range, saturation 0.63–0.67, focusHeight 0.62–0.71 (sharp
  band present), toothRms passes, printDetail 0.038–0.039 on start/mid. End-frame WARNs are the
  dark lake (flatPct 75.9, lumaP5 0.058) — the printed lake reads much darker than its authored
  teal under the warm dusk key.
- **vs targets:** mid vs `teardown/frames/shot_002.jpg` paletteDE 17.9 (ours warmer/brighter);
  end vs `shot_003.jpg` paletteDE 20.6. Both targets are themselves dark night frames with high
  barePct (81.8 / 80.8).
- **Fix rounds used: 3** (the brief's cap). Round 1: faces were clipped (features drawn below the
  head card) and torsos floated (no waist card) — rebuilt face coordinates inside the head ellipse,
  added waist/hips cards and bigger shoes; removed the front beam and roof cap that sliced frames
  as red bars; lanterns moved off posts (they read as flat glowing discs); reeds cleared from the
  splash point; custom cooler dusk mood. Round 2: camera closer/lower and following Linh
  (dist 27→14.5, pitch 42°→36°); arms re-posed from a horizontal T to an up-and-out diagonal;
  rice piles now start on the tray instead of lying as pre-spilled scraps; flat shards lie flat on
  the tray before scattering; solid-body stools; bench replaced by a side table; splash disc plate
  replaced by thin annulus rings; brighter lake print. Round 3: verified in stills — shock face
  (wide eyes, O mouth, teeth) reads in mid/end, tray crash reads in the clip at 2.16 s (tray,
  oranges and shards on the mat, Linh stepping back), splash rings/droplets read at 5.5 s.

## Honest comparison against the quality bar

1. **Beat reads, heroes big:** Linh fills ~35–40 % of frame height in mid/end with a printed shock
   face (brows, wide eyes, O mouth) and arms flung up; she is waist-deep in the lake at the end
   with ripple rings around her. Parents far by the altar have printed faces (father shouting,
   mother worried). Weakness: her arms are stiff straight cards — readable as flailing, not natural.
2. **Density:** barePct 75.6 / 75.7 / 79.3 vs gate ≤72 — CLOSE but still over on all three stills.
   The mat, tiles and lake carry printed detail (mat diamonds, terrazzo speckle, lotus prints,
   ripples, moon glints), but wide tile/lake areas in the sharp band still measure bare. The end
   frame is the worst (dark lake).
3. **Camera move:** real fly-through — start (tray table on the mat) and end (Linh in the lake)
   are unmistakably different framings; foreground layers (mat, vases, door pillars) sweep past.
4. **Vietnamese identity:** chiếu woven mat, ancestral altar with incense/photos/flame, golden
   mâm, blue-white porcelain, plastic stools, rice cooker, Đông Sơn sun-star/bird motifs (door
   lintel, altar rail, ground medallion), bamboo-free but banana/areca palms and reeds at the
   shore, lotus lake. No pines, no stone lanterns. Modern clothes/buildings per the row.
5. **Layered prints:** figures, altar, tables, tray and lake pieces carry 3+ value steps and
   motifs; weakest prints are the stools and the shard cards at distance.
6. **Opens risen:** `autoOpen:true`, no rise-from-flat; only rice spills pop up and splash rings
   grow. Dusk mood fits the row's night-dark shore with warm interior practicals.

Known remaining defects (reported, not fixed — 3-round cap reached):
- A cream-white triangle (card back-face) shows in the leg notch of every offering table.
- The tray crash is at the blurred bottom edge of the mid still (clear in the clip at 2.16 s).
- The lake prints darker olive-brown than authored teal; far-shore palms are cropped at the top
  of the end frame; a blurred door-pillar wedge sits at the end frame's bottom-left corner.
- Audio warmth 79.7 % vs the ~80 % gate (borderline).

## New pieces in local-pieces.js worth sharing

- `makeModernFigure` — modern-dress figure builder (bob/short/bun hair, tee/polo/blouse tops,
  jeans/trousers + doll shoes, shock/scold/worried printed faces, profile cards with eye+mouth so
  no profile is blank). Directly reusable for shots 3 (classroom) and any Dương Gian scenes.
- `altarCabinetPiece`, `offeringTablePiece`, `photoFramePiece` — ancestors'-altar set.
- `trayPiece` + `bowlPiece` + `fruitPiece` — golden mâm with blue-white bowls and oranges.
- `incensePiece` + `smokeCurlPiece`, `lanternPiece`, `stoolPiece` (plastic stool).
- `lotusLeafPiece` / `lotusFlowerPiece` / `reedPiece` — lake/shore set for shots 5–6.
- `splashRingPiece` (thin annulus) + `dropPiece` — water splash movers.
- `ricePilePiece`, `shardPiece` — crash debris.
- `palmPiece` + `frondPiece` — areca palm (scene-local crossed crown in `scene.js`).
Note the face-coordinate lesson: in this kit the head card is `ell(0,0.42,…)` in shape space, so
features must be drawn at y ≈ 0.15–0.65, not around 0.
