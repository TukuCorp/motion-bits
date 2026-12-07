# Shot 05 NOTES — "Xứ Thanh Giang Tộc Rùa / Thanh Giang, Land of the Turtle Clan"

Date: 2026-12-07. Papercraft spec is in the header comment of `scene.js`. Row 5 of the set-piece table in
`productions/tuong-gioi/research.md`: Linh tiny before a colossal elder turtle in the Turtle Clan hall of
Thanh Giang (underwater/near-water; exact form NOT FOUND in the sources, designed here), the mai rùa map
glowing on a stone table; push-in; jade/moss/bronze/foam palette; 6 s.

## What was built

A 6 s pop-up papercraft shot (three.js via the papercraft skill, no AI video, no image generation, free/local
only): a jade underwater hall — printed water ground with ripple rings around a nested stone dais carrying a
Đông Sơn sun-star/bird medallion, a triple-arched jade hall wall with drum medallions and four crossed pillars,
banners, pearl lamps, bronze drums, jars, clams with pearls, lotus/reed/bamboo/areca dressing. Centre-back: a
colossal elder turtle (layered shell domes with scute rings, moss tufts, folded neck, printed old face — droopy
white brows, heavy lids, gentle smile, chin beard) nodding over Linh. Two more elders flank it (the right-hand
matriarch holds a pearl under her chin) and a youngster sits stage-left. Linh is the **canonical teen Linh from
shot 4** — `makeModernFigure` from `../s04/local-pieces.js` (seed 41, shoulder-length black bob, white tee,
blue trousers, black doll shoes; `mood: 'shock'`, the same face s04 uses — 'calm' is not a named branch in that
function, it falls through to the worried face) — standing before the elder reaching toward the stone table at
her side, on which the mai rùa lies tilted with its map
glowing gold: three gold coins, a winding route, a sun-star seal and the banyan pictogram. Koi circle the dais;
bubbles rise. Camera: one push-in over the full 6 s on the fixed clock (dist 40 → 15.5, pitch 41° → 37°,
glideSchedule with checkContinuity — no jumps reported), focus travelling from the elder to Linh/the map.
`autoOpen: true` (already-risen wiring per the brief); the only pop/pulse is the map glow. Duration 6 s.

## Files

- `productions/tuong-gioi/shots/s05/index.html` — page; import map points `papercraft/` at the skill's `assets/`
  (serve from the motion-bits root).
- `productions/tuong-gioi/shots/s05/harness.js` — copied verbatim from s01 (byte-identical, verified by hash).
- `productions/tuong-gioi/shots/s05/scene.js` (373 lines) — this shot: ground print, hall, layout, poses,
  camera controller, beats, life.
- `productions/tuong-gioi/shots/s05/local-pieces.js` (317 lines) — **new pieces worth sharing** (see below).
  Linh is no longer built here: `scene.js` imports `makeModernFigure` from `../s04/local-pieces.js` (the local
  `makeLinh` builder was deleted in the canonical-Linh fix pass below).
- `productions/tuong-gioi/shots/s05/s05.mp4` — final clip (copy of `frames/clip.mp4`).
- Stills: `frames/start.png` (t=1.2), `frames/mid.png` (t=3.0), `frames/end.png` (t=5.8), plus
  `frames/test.png`, `frames/key.png`; clip verify frames in `frames/clip_verify/`.

Shared `pieces.js` was not edited (per brief). Imported from it: `C`, `ell/trap/rectPts`, `sunStar/bird`,
`drumMedallion`, `moonPiece`, `wallPiece`, `drumPiece`, `jarPiece`, `bannerPiece`.

## Commands used (run from the motion-bits root)

```
python -X utf8 .claude/skills/papercraft/scripts/capture.py . --page productions/tuong-gioi/shots/s05/index.html --out productions/tuong-gioi/shots/s05/frames --size 1920x1080 test start:time=1.2 mid:time=3 end:time=5.8 key
python -X utf8 .claude/skills/papercraft/scripts/capture.py . --page productions/tuong-gioi/shots/s05/index.html --out productions/tuong-gioi/shots/s05/frames --size 1920x1080 clip:timeline=6,60 --audio --verify-frames 4
Copy-Item productions/tuong-gioi/shots/s05/frames/clip.mp4 productions/tuong-gioi/shots/s05/s05.mp4 -Force
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,duration -show_entries format=duration -of default=noprint_wrappers=1 productions/tuong-gioi/shots/s05/s05.mp4
python -X utf8 .claude/skills/papercraft/scripts/measure.py productions/tuong-gioi/shots/s05/frames/start.png productions/tuong-gioi/shots/s05/frames/mid.png productions/tuong-gioi/shots/s05/frames/end.png --profile storybook --compact
python -X utf8 .claude/skills/papercraft/scripts/measure.py productions/tuong-gioi/shots/s05/frames/mid.png --profile storybook --target teardown/frames/shot_008.jpg --compact
```

## Check results

- **Clip (ffprobe):** `s05.mp4` — H.264 1920×1080, 60/1 fps (r_frame_rate and avg), duration 6.000 s; AAC
  48 kHz stereo, 6.000 s. PASS on every "Done when" item (the first clip capture attempt timed out on page
  load; the immediate retry succeeded).
- **Audio warmth (capture.py --audio):** paper stem peak −26.1 dBFS, RMS −54.3 dBFS, **77.4 % of energy under
  1.5 kHz** (gate ≥ ~80 %: borderline FAIL — capture.py applied its gentle low-pass), 94.2 % under 2.5 kHz.
  No music (paper only).
- **Build/capture:** build ≈4.2–12.5 s (433 prints with the canonical Linh), 59 pieces, ~153 standing cards
  at start, no page errors.
  `?diag=key` frame looked at: every standing piece throws a sideways cast shadow; contact shadows present.
  Clip verify frames looked at: v_01 (0.48 s) still shows part of the harness settle in progress (shells flat,
  heads/necks up) — with `autoOpen: true` the stills from t=1.2 s on are fully risen, but the first ~0.5 s of
  the clip is a partial rise, not a locked risen frame. Reported, not hidden.
- **measure.py --profile storybook** (the closest stock profile to this custom jade day mood; same numbers
  unprofiled), 16 PASS / 4 WARN on mid and end:
  - WARN `greenPct` 31.7 / 21.6 (gate ≤15) — the underwater jade world is uniformly green by design; the gate
    reads that as video-game grass. Mitigated only by warm gold/bronze accents (drums, map glow, medallions).
  - WARN `printDetail` 0.029 / 0.034 (gate ≥0.06) and `localContrast` 0.060 / 0.054 (gate ≥0.072) — prints read
    quiet through the water grade at distance.
  - WARN `barePct` start 74.4 / mid **79.3** / end **79.0** (brief gate <72; measure's own gate ≤58) — the
    printed jade ground dominates the sharp band between the turtles despite dense printed detail; the biggest
    remaining gap, same lesson as s01. flatPct passes (49–55).
  - PASS: luma range, clipPct 0.15–0.38 % (≤1), saturation, shadow colour is a deep green-teal (#2D4319 /
    #3D4D1E, never grey/black), focusHeight 0.70 / 0.80 / 0.58, toothRms passes.
- **vs target `teardown/frames/shot_008.jpg`** (the daylight circular-disc harbour diorama — closest in
  composition: a printed disc with spiral water, push-in): paletteDE 19.0, paletteWorst 26.3; target barePct
  52.8 vs ours 78.5, its printDetail 0.082 vs ours 0.029. (Also measured vs shot_001: paletteDE 27.4 — a night
  citadel, not a palette match for this day-jade row.)
- **Fix rounds used: 3 design rounds + 1 targeted bugfix.** Round 1: first build (heads tiny/hidden, table
  disc dominant, Linh small). Round 2: closer camera, bigger heads, removed rim-layer plank suspect pieces.
  Round 3: removed shell/neck/foot side cards (fin/spike artifacts), longer necks, Linh scale/head fixes.
  Bugfix after round 3 capture: the persistent white "plank" under every shell was a self-intersecting polygon
  in `domePts` (bottom-right → arc-start diagonal cut across the dome; earcut folded a flap across the base).
  Rewrote the outline as a simple left-base → crown → right-base loop, pulled front feet against the shell,
  and re-aimed the end framing/focus onto Linh. No further visual rounds taken after that capture, per the cap.
- **Fix pass — canonical Linh (reviewer request), 2026-12-07:** Linh replaced with shot 4's
  `makeModernFigure` (`../s04/local-pieces.js`, seed 41, `hair:'bob'`, `top:'#f4efe2'`, `bottom:'#4a5f8a'`,
  `skin:'#f6dcb4'`, `mood:'shock'` — the mood s04 itself uses for Linh; `'calm'` has no branch in that function),
  scaleF 1.45 to keep the framing. Her `armL/armR/headG/body` pivots accepted the existing reach/gaze animation
  unchanged (the tote sway line was dropped with the old builder). The local `makeLinh`/`linhFace` builders were
  deleted from `local-pieces.js` (435 → 317 lines) so only one Linh exists. Everything else (turtles, hall,
  table/map, camera, life) untouched. Stills re-captured and looked at: bob-framed shocked face, white tee,
  blue trousers — the same teen as shot 4; reach still lands on the table. Clip re-rendered:
  ffprobe 1920×1080, 60/1 fps, 6.000 s + AAC stereo; audio peak −26.1 dBFS, 77.4 % <1.5 kHz (unchanged).
  measure.py storybook after the swap: barePct start 74.4 / mid 79.3 / end 79.0 (same 4 WARNs as before —
  greenPct, printDetail, localContrast, barePct); the swap neither fixed nor worsened the density gap.

## Honest comparison against the quality bar

1. **Story beat / heroes big / faces:** PASS-ish. Mid and end frames read instantly: three huge turtles with
   printed elder faces (white brows, heavy lids, smiling mouths, chin beards — no blank faces, profile cards
   carry eye/brow/mouth too), Linh small before them in modern clothes with a clear reaching pose, glowing map
   beside her. Linh fills ~⅓ of the end frame height; the elder shell+head fills the middle band at mid. Start
   frame heroes are smaller (wide establishing push-in start) but the hall/turtles/Linh/table all read.
2. **Density:** FAIL on the number — barePct mid/end 78.5/77.4 (gate <72). The sharp band still has large
   printed-ground areas between the turtles; more mid-ground groups (reed/lotus rings closer in, a second clam,
   stone stools) would be the fix, but the round cap was reached.
3. **Camera move:** PASS — one committed push-in (40 → 15.5) with a slight azimuth arc; start and end frames
   are clearly different framings (wide hall → close on Linh + glowing map).
4. **Vietnamese identity:** PASS — Đông Sơn sun-star/bird medallions on the dais, hall medallions, banners and
   bronze drums; bamboo and areca palms at the water edge; lotus/reeds; a modern Vietnamese schoolgirl for Linh;
   no pines, no stone lanterns (pearl lamps on stone pedestals instead).
5. **Layered printed heroes:** PASS-ish — shells have concentric scute rings, seams, spiral curls, gold rim
   studs and a drawn belly band over two offset dome layers; faces/costumes are multi-value prints. Weakest
   prints: flipper cards read as small hinged flaps set a little proud of the shell, and the banyan pictogram
   on the map reads slightly hand-like at close range.
6. **Already risen / mood / palette:** PARTIAL — `autoOpen: true` per the brief and the custom jade mood fits
   the row palette, but clip verify frame v_01 (0.48 s) shows the harness settle still finishing (see above);
   from t=1.2 s every still is fully risen.

## New pieces in local-pieces.js worth sharing

- `makeElderTurtle(H, {seed, scaleF, variant})` — T-cross elder-turtle model (layered shell domes, printed old
  face + profile, neck/head pivots, flippers; `variant: 1` adds a chin pearl). Reusable for any Thanh Giang /
  Kim Quy beats. NOTE the `domePts` lesson: outlines must be simple loops — left-base → crown → right-base.
- Linh: **canonical, not local** — `makeModernFigure` imported from `../s04/local-pieces.js` (seed 41, bob,
  white tee `#f4efe2`, blue trousers `#4a5f8a`, skin `#f6dcb4`, mood `'shock'` as in s04; scaleF 1.45 here).
  Her arm/head/body pivots take the same pose animation s04's builder uses, so she reads identical across
  shots. (The first-pass local `makeLinh` — tote, bronze pocket print — was deleted in the fix pass.)
- `shellMapPiece(r)` — the mai rùa: ancient grain rings, engraved glyph rim, glowing gold route (three coins →
  winding path → banyan), sun-star seal; glows via `P.glow` (needs `H.glowing` on its group). Reuse for shots
  7 (ear map) and 9 (shell before the banyan door).
- `lotusLeafPiece`, `lotusFlowerPiece`, `clamPiece` (with pearl), `reedTuftPiece`, `fishPiece` (koi),
  `makeBambooClump`, `makeArecaPalm` (lifted/adapted from s01's scene-local builders), palette `LC`.
