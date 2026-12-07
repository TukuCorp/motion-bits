# Shot 07 NOTES — "Mai Rùa Nghe Tiểu Quy / The Shell that Speaks"

Date: 2026-12-07. Row 7 of the set-piece list in `productions/tuong-gioi/research.md` (place:
pile of offering money at the edge of the Kim Tien mine; Linh listens to Tiểu Quy through the
turtle shell, flips it, and reads the map — three gold coins beside the old banyan; camera
top-down descending to the shell map, then tilting south-east along Linh's pointing arm;
palette shell brown-grey, engraved gold, moss grooves, ivory, distant fire-red; 5 s).

## What was built

A 5 s pop-up papercraft film shot (three.js via the papercraft skill, no AI video, no image
generation): full-moon night at the edge of the Kim Tien mine. Linh — shoulder bob, white
t-shirt, blue jeans, black doll shoes, cloth bag at her hip, per ch.7's "still in her giỗ
clothes" — sits on the money pile between two coin-spilling sacks, presses the hollow turtle
shell to her right ear (0–1.9 s), flips it down to her lap (1.9–2.9 s, staged yaw-then-tilt)
so the engraved outer map faces the lens — three square-holed gold coins and a banyan icon at
the top corner, dotted gold route to a south-east arrow, moss-grooved scutes, gold hieroglyph
rim ticks, sun-star centre — then turns and points along the printed gold coin trail in the
yard to a sapling banyan (3.3–5 s). Around her: stepped vàng mã money mountains, bound money
bundles, sacks with spilling coins, coin pillars stepping east along the trail, mine fence
lines, the bronze drum at the gate, five red-flame torches, bamboo clumps and areca palms, a
big moon disc behind the piles. Camera: steep top-down descend (pitch 56° dist 24 → pitch 50°
dist 12 on the shell map) then tilt (pitch 42°, target travelling east along her arm, dist 19)
— start, mid and end frames are clearly different framings. Opens already risen (autoOpen +
t=0 handle snap, s03 pattern); only the shell and arms move on the clock. Life: fireflies,
gold embers, moths at the torches, low mist, flame flicker, leaf sway. Paper flaps recorded on
the flip (2.3 s) and the point (3.7 s).

## Files

- `productions/tuong-gioi/shots/s07/index.html` — page; import map `papercraft/` →
  `../../../../.claude/skills/papercraft/assets/` (serve from the motion-bits root).
- `productions/tuong-gioi/shots/s07/harness.js` — copied verbatim from s01 (hash-identical:
  `BC5973F8…C0CFDD` for both files).
- `productions/tuong-gioi/shots/s07/scene.js` (334 lines) — ground print, layout, shell/arm/head
  envelopes, top-down camera controller, cues, life.
- `productions/tuong-gioi/shots/s07/local-pieces.js` (653 lines) — new pieces (below). Shared
  `productions/tuong-gioi/shared/pieces.js` untouched (imported `C`, `moonPiece`, `drumPiece`,
  `sunStar`, `bird`, `flamePiece`, `ell`/`trap`/`rectPts`).
- `productions/tuong-gioi/shots/s07/s07.mp4` — final clip (copy of `frames/clip.mp4`).
- Stills: `frames/start.png` (t=1.2), `frames/mid.png` (t=2.5), `frames/end.png` (t=4.9), plus
  `frames/test.png` (?test) and `frames/key.png` (?diag=key); `frames/clip_verify/` from
  `--verify-frames 4`.

## Commands used (run from the motion-bits root)

```
python -X utf8 .claude/skills/papercraft/scripts/capture.py . --page productions/tuong-gioi/shots/s07/index.html --out productions/tuong-gioi/shots/s07/frames --size 1920x1080 test start:time=1.2 mid:time=2.5 end:time=4.9 key
python -X utf8 .claude/skills/papercraft/scripts/capture.py . --page productions/tuong-gioi/shots/s07/index.html --out productions/tuong-gioi/shots/s07/frames --size 1920x1080 clip:timeline=5,60 --audio --verify-frames 4
Copy-Item productions/tuong-gioi/shots/s07/frames/clip.mp4 productions/tuong-gioi/shots/s07/s07.mp4 -Force
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,duration -show_entries format=duration -of default=noprint_wrappers=1 productions/tuong-gioi/shots/s07/s07.mp4
python -X utf8 .claude/skills/papercraft/scripts/measure.py productions/tuong-gioi/shots/s07/frames/start.png productions/tuong-gioi/shots/s07/frames/mid.png productions/tuong-gioi/shots/s07/frames/end.png --profile night --compact
python -X utf8 .claude/skills/papercraft/scripts/measure.py productions/tuong-gioi/shots/s07/frames/mid.png --profile night --target teardown/frames/shot_007.jpg --compact
```

## Check results

- **Clip (ffprobe):** `s07.mp4` — H.264 video 1920×1080, r_frame_rate and avg_frame_rate 60/1,
  duration 5.000000 s; AAC audio 48 kHz stereo 5.000 s; container format duration 5.000000 s.
  PASS on every "Done when" item (5 s, 1920×1080, 60 fps, audio stream; start/mid/end stills
  exist; this NOTES.md).
- **Audio warmth (capture.py --audio):** paper stem peak −23.2 dBFS, RMS −54.3 dBFS,
  **83.8 % of energy under 1.5 kHz** (gate ≥ ~80 %: PASS), 96.5 % under 2.5 kHz. No music
  (paper only, per brief).
- **Build/capture:** build ≈5–15 s (269 prints at 1920×1080, print ×2.50), 56 pieces;
  standing cards in frame 58 (start) / 26 (mid, close) / 54 (end); no page errors; camera
  `checkContinuity` reported no jumps. `?diag=key` looked at: standing pieces throw sideways
  cast shadows; contact shadows present.
- **measure.py --profile night:** start 5 WARN, **barePct 92.8**; mid 5 WARN, **barePct 92.1**;
  end 4 WARN, **barePct 86.9** — all FAIL the bar-2 gate (< 72). Other metrics: shadow colour
  navy (#0C0A31 / #0E0A27 / #080622, never grey), clipPct not flagged, focusHeight 0.47–0.53,
  dofSpread 4.8–5.5, toothRms 0.013–0.015 (pass), satMean 0.61–0.64. The WARNs are driven by
  barePct/flatPct (70.6–78.7) and low printDetail (0.011–0.017) / localContrast (0.038–0.047):
  at this steep night angle the printed bill-scatter ground reads low-contrast against the
  indigo yard, so the metric counts it bare even though stacks, sacks, coin pillars, fences,
  hills, bamboo and palms fill the band visually (see comparison below).
- **vs target `teardown/frames/shot_007.jpg`** (the top-down disc frame, closest-looking):
  paletteDE 10.3, paletteWorst 21.6; target satMean 0.30 vs ours 0.62 (ours much more
  saturated), target barePct 65.1 vs ours 92.1, target printDetail 0.050 vs ours 0.013.
- **Fix rounds used: 3** (the brief's cap; round 1 = first build capture). Fix 1: staged the
  shell flip (yaw swing, then tilt — the single-euler flip left the shell edge-on), lowered
  pitches (71°→56° start: a standing figure from near-vertical reads as a head blob), moved
  the destination banyan into the end frame at frame-right (it was behind/below the end
  camera at (11.5, 12.5)), enlarged Linh (scaleF 1.62) and the shell (r 1.02). Fix 2: seated
  pose on the pile (hips forward, body lowered/reclined, jeans legs readable from above),
  lightened the yard washes, bolder face-up head tilts. Fix 3: removed the seat-stack plank
  that framed her head (flanking sacks instead), raised the pointing arm clear of the shell,
  lightened shell inner/rim prints. Remaining misses are reported below, not hidden; no 4th
  round was taken per the brief.

## Honest comparison against the quality bar

1. **Story beat / hero size / faces — mostly PASS, one miss.** Mid frame: Linh's printed face
   (raised brows, wide eyes, small "o" mouth) is centre-frame above the shell, and the shell
   map reads (three gold coins with square holes, green banyan blob, sun-star, dotted route).
   Face + shell fill the middle band at the closest point. Misses: her torso and legs are
   largely hidden behind the shell (and, in the end frame, the flanking sacks), so the
   "sitting on the pile" pose reads weakly; the pointing arm in the end frame ends up behind
   the shell/sack silhouette and does not clearly read as pointing — the eastward read there
   is carried by the coin trail, pillars and banyan, not her arm. In the start frame the
   shell at her ear is a dark disc covering half her face (intended at the ear, but the
   inner spiral print is too dark in the key to read).
2. **Density — FAIL by metric.** barePct 92.8 / 92.1 / 86.9 vs gate < 72 on mid/end. The
   sharp band is dressed (stacks, sacks, pillars, fences, hills, planting ring the clearing),
   but from this steep night angle most of the frame is printed ground whose bill scatter is
   low-contrast at distance, and the metric counts it bare. A 4th round (bigger, higher-
   contrast ground bills / more mid-ground groups inside the close band) was not taken (cap).
3. **Camera move — PASS.** Real top-down descend onto the shell map, then a tilt travelling
   east along the trail to the banyan; start (wide yard, hills, listening pose) vs end
   (closer, lower, banyan + trail right) are clearly different framings; continuity check clean.
4. **Vietnamese identity — PASS.** Đông Sơn sun-star/bird medallions (ground print + sack
   patches), bamboo and areca planting, bronze mine-gate drum, vàng mã hills/bundles/sacks,
   square-holed old coins, shell-map banyan-and-coins motif from ch.7. No pines, no stone
   lanterns. Linh wears her ch.7 giỗ-day clothes (white tee, jeans, doll shoes, bob, cloth bag).
5. **Layered printed heroes — PASS with a caveat.** Shell map has moss scute arcs, plate
   layers, gold engraving (coins, route, arrow, rim glyphs) and an inner spiral face; Linh
   has front + profile printed faces, bob-hair cards, bag strap/bag, printed shoes. Caveat:
   the banyan icon on the shell is a green blob at this size, and the inner spiral is dark.
6. **Opens risen / mood — PASS.** `autoOpen:true` with the t=0 handle snap (s03 pattern): no
   rise-from-flat at t=0 (verify frame v_01 at 0.40 s is fully risen); only the shell/arms
   animate. Night mood with the row's palette (shell browns, engraved gold, moss, ivory
   money, far torch reds); shared palette constants reused where they fit.

Also off vs the teardown target: our night saturation is ~2× shot_007's (deep royal-blue yard
vs its muted navy), and the money-hill backdrop cards read as pale planks edge-on at the
steepest pitch in the start frame. Both noted, not fixed within the round cap.

## New pieces in local-pieces.js worth sharing

- `makeShell` — two-face turtle-shell phone/map: moss-grooved scutes, gold-engraved map
  (three square-holed coins + banyan + dotted SE route + rim glyphs), ivory inner spiral,
  dark rim disc for the flip's edge-on moment. (Shot 9's seal-door beat can reuse it.)
- `makeLinh` — modern schoolgirl T-cross model (white tee, jeans, doll shoes, bob, cloth
  bag) with printed front + profile faces; the seated variant is posed in scene.js.
- `moneyHillPiece` (stepped vàng mã mountain), `moneyStackPiece` (bound bundle with red
  band/stamp), `moneySackPiece` (coin spill + Đông Sơn patch), `coinStackPiece` (stacked
  old coins with square-holed top coin) — the mine's money dressing for shots 6/8.
- `fencePiece` (mine barrier rails/posts/rope), `makeTorch` (crossed flame cards on a pole
  basket), `makeBanyan` (layered canopy + arching roots + aerial roots), `makeBambooClump`,
  `makeAreca`, `addCard` helper.

## Review fix pass — 2026-12-07 (t17j: map-close end + money-mine floor)

Requested: (1) end top-down, close over the shell's back in Linh's hands with the printed map
filling the middle (three gold coins beside a banyan icon, dotted path + south-east arrow,
carved plates), keeping the ear-to-shell beat at start/mid; (2) replace the flat blue floor
with vàng mã heaps/drifts, square-holed copper coins, gold ingot cards, a mine cart and timber
props so barePct < 72 on mid/end; night palette kept.

What changed:

- **Camera/pose:** the flip now starts at 2.6 s (ear beat holds through the mid still at
  2.5 s and the 1.8 s verify frame), lays the shell flat by 3.6 s, and the camera ends at
  pitch 70° / dist 9.0 directly over the shell in her lap — the map fills the middle of the
  end frame (three square-holed gold coins top-left, green banyan top-right, dotted gold
  route curving to the SE arrowhead at the right rim, moss scute seams, rim glyphs, sun-star
  centre), with Linh's printed face peeking over the top edge. Shell enlarged (r 1.3) and
  printed at 150 px/unit so the close map stays sharp. The old SE-tilt-to-banyan ending is
  gone (the banyan + coin trail remain as world dressing in the wide frames).
- **Money-mine floor:** ground bill scatter made bigger/denser/higher-contrast with dark
  bill edges and 900 printed square-holed copper coins; ~28 flat-lying `makeMoneyHeap` drifts
  (3 stepped bill/coin-print layers each, read from above) packed around the clearing
  including a tight inner ring at her seat; `ingotPiece` sycee cards clustered by the stacks;
  a loaded `makeMineCart` (spoked wheels, bundle/ingot/sack load, rails trailing north-east);
  two `makeTimberStack` log piles with leaning planks. Lens band widened
  (`lens:{focusBand:0.55, ramp:0.65, maxBlur:10}`) — at the old band the top-down close-up's
  heaps blurred into metric-bare ground (end barePct was 82–98 in the fix iterations).
- **Re-rendered:** stills `test/start/mid/end/key` recaptured; clip re-rendered with
  `--audio --verify-frames 4` and copied to `s07.mp4`. ffprobe: H.264 1920×1080, 60/1 fps,
  5.000000 s; AAC stereo 5.000 s. Audio: peak −23.2 dBFS, RMS −54.2 dBFS, **86.6 % under
  1.5 kHz** (PASS).
- **Measure after fix (--profile night):** start **barePct 55.5**, mid **61.3**, end **70.7**
  — all under the 72 gate (was 92.8 / 92.1 / 86.9). flatPct 39–51, printDetail 0.051–0.084,
  toothRms 0.019–0.020. Vs `shot_007.jpg` on the end frame: paletteDE 10.6, paletteWorst 22.4;
  target barePct 65.1 vs ours 70.7 (close), satMean 0.30 vs 0.52 (still warmer/more saturated).
- **Honest remainders:** in the end frame her hands are hidden behind/under the shell (arms
  pose to its edges from the top-down lens); the SE arrowhead is small at the rim (the dotted
  route reads, the arrow is a small gold triangle); the banyan icon reads as a green canopy
  blob with trunk/roots only at full size; the shell's inner spiral side at the ear is still
  a dark disc (silhouette reads "shell at ear", print does not); heap drifts are stylised
  scallop layers — clearly money-print, more patterned than the source's loose piles. The
  mine cart sits east out of the end close-up (visible in wide frames); timber stacks read
  as stacked log cards from above.

### New pieces from the fix pass

- `heapTopPiece` / `makeMoneyHeap` — flat-lying stepped vàng mã drifts (bill + square-holed
  coin print) for top-down shots 6/8.
- `ingotPiece` — gold sycee ingot card with coin-seal stamp.
- `makeMineCart` — wooden mine cart (spoked wheels, money load, trailing rails).
- `makeTimberStack` — sawn log pile with end-grain discs and leaning planks.

## Review fix 2 — 2026-12-07 (t17j: canonical Linh from shot 4)

Requested: replace Linh with the canonical teen Linh from shot 4 —
`makeModernFigure(H, { seed: 41, hair: 'bob', top: '#f4efe2', bottom: '#4a5f8a',
skin: '#f6dcb4', mood: ... })` imported from `../s04/local-pieces.js`, holding the shell
as now; everything else kept.

What changed:

- `scene.js` now imports `makeModernFigure` from `../s04/local-pieces.js` and builds Linh
  with `{ seed: 41, scaleF: 1.52, hair: 'bob', top: '#f4efe2', bottom: '#4a5f8a',
  skin: '#f6dcb4', mood: 'shock' }` (s04's canonical Linh params at line 310 of its scene;
  'shock' = raised brows, wide eyes, O mouth — fits hearing Tiểu Quy). Her parts pivots
  (`body/headG/armL/armR/legs`) match the existing pose code unchanged; shell pivot still
  rides `parts.body`. The s07-local `makeLinh` is no longer used by scene.js (left in
  local-pieces.js, superseded; the cloth-bag detail went with it — canonical s04 Linh
  carries none).
- Shell ear position adjusted for her head height (headG y 2.52 vs 2.32): ear centre now
  local (0.95, 3.02, 0.42) so the disc sits at her right ear with half the shock face
  visible beside it (first try at (0.55, 2.9) hid the whole face behind the disc).
- Re-rendered stills (`test/start/mid/end/key`) and clip (`--audio --verify-frames 4`,
  copied to `s07.mp4`): ffprobe H.264 1920×1080, 60/1 fps, 5.000000 s + AAC stereo
  5.000 s; audio peak −23.2 dBFS, RMS −54.2 dBFS, **86.6 % under 1.5 kHz** (PASS).
  Measure (--profile night): start barePct **55.5**, mid **63.2**, end **70.7** — all
  under 72. End frame: canonical Linh's shock face peeks over the shell map (coins,
  banyan, dotted SE route, carved plates) exactly as before, now with her crossed
  white-sleeve arms over the shell's top edge.
- Note on capture: the machine was saturated by parallel agents during this pass and the
  stock capture.py's 30 s `page.goto` timed out repeatedly (s01 timed out too — not a
  scene fault). Stills/clip were rendered with a throwaway copy of capture.py in
  `_mb/s07/capture.py` with the goto timeout raised to 300 s; the skill copy was not
  edited. Build warning on the clip render: 41.7 s build (524 prints) under load.
