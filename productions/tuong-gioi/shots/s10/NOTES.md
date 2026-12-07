# Shot 10 NOTES — "Cây Đa Lớn Nơi Phong Ấn / The Great Banyan Seal" (film row 9)

Date: 2026-12-07. Papercraft spec is in the header comment of `scene.js`. Duration exactly 5 s,
1920x1080, 60 fps, no narration, no captions. Linh is alone per the row (the brief's context
line "arrival after meeting Cuội" is the narrative transition into this destination; Cuội
himself is row 10's character and is not staged here).

## What was built

A night pop-up diorama at the Great Banyan near Làng Đa. Centre-back: a giant banyan — crossed
trunk cards (12 wide x 12.5 high, buttress flare, bark streaks, knot whorls, moss), six
buttress root fins (widened in the reviewer fix pass, see below), great limbs, crossed
canopy leaf clusters, a curtain of aerial roots at the canopy rim, and — after the fix
pass — five aerial-root curtain groups whose thin strips drop from limbs around and in
front of the trunk, two per curtain rooted into the ground as pillars with flared feet, so
the fly-through threads between the foreground pair. Mid-right, in front of the trunk: a
standing root-slab "seal face" fin ringed at its base by buttress fins, with
a Đông Sơn seal ring (sun star + bird ring + studs) carved around a jagged crack; a molten
gold seam glows up the crack. At its foot: joss-paper offering bundles, an incense cup with
three sticks and pale smoke curls, and a Đông Sơn bronze drum. Linh (canonical s04 figure)
walks her last steps along a printed earth path with leg swing and bob, ending centre-frame
holding the glowing turtle shell (mai rùa: scute dome, gold seam rings, three gold coins and
a tiny banyan glyph printed in the top corners, sun-star map mark) up in both hands toward
the crack. The shell halo and crack halo breathe, grow as she closes in, and flare at ~3.3 s.
Vietnamese setting dressing: bamboo clumps, banana palms, a village fence at the far left,
paper lanterns on stakes and hanging from the south limbs, ferns, stepping stones, mushrooms,
leaf-litter ground print with a printed seal ring round the trunk base. Life: fireflies,
falling banyan leaves, gold dust motes at the crack, low mist.

Camera (the row's fly-through past foreground layers): one committed dolly from dist 48 to
15.5, azimuth -0.40 to +0.12 rad, pitch 44 to 38 degrees, passing between two foreground
canopy trees with hanging aerial roots at the frame edges; focus travels from the clearing
to Linh/shell + crack. Start (wide clearing, whole trunk base, slab right, Linh small on the
path) and end (Linh centre with readable face, shell raised, crack glowing at right, drum and
offerings behind) are clearly different framings. Opens already risen (`autoOpen:true` plus
the t=0 snap-pose cue from s02/s03); only the glows pulse. `checkContinuity` reported no jumps.

## Files

- `productions/tuong-gioi/shots/s10/index.html` — page; import map `papercraft/` points at the
  skill assets (serve from the motion-bits root).
- `productions/tuong-gioi/shots/s10/harness.js` — copied verbatim from s01 (fixed harness).
- `productions/tuong-gioi/shots/s10/scene.js` — this shot: ground print, banyan/slab build,
  Linh walk + shell pose, fly-through camera, beats, life.
- `productions/tuong-gioi/shots/s10/local-pieces.js` — new pieces (see list at the end).
- `productions/tuong-gioi/shots/s10/s10.mp4` — final clip (copy of `frames/clip.mp4`).
- Stills: `frames/start.png` (t=0.8), `frames/mid.png` (t=2.5), `frames/end.png` (t=4.9),
  `frames/test.png` (?test material check), `frames/key.png` (?diag=key shadow check),
  plus `frames/clip_verify/v_01..v_04` from `--verify-frames 4`.

## Commands used (run from the motion-bits root)

```
python -X utf8 .claude/skills/papercraft/scripts/capture.py . --page productions/tuong-gioi/shots/s10/index.html --out productions/tuong-gioi/shots/s10/frames --size 1920x1080 test start:time=0.8 mid:time=2.5 end:time=4.9 key
python -X utf8 .claude/skills/papercraft/scripts/capture.py . --page productions/tuong-gioi/shots/s10/index.html --out productions/tuong-gioi/shots/s10/frames --size 1920x1080 clip:timeline=5,60 --audio --verify-frames 4
Copy-Item productions/tuong-gioi/shots/s10/frames/clip.mp4 productions/tuong-gioi/shots/s10/s10.mp4 -Force
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,duration -show_entries format=duration -of default=noprint_wrappers=1 productions/tuong-gioi/shots/s10/s10.mp4
python -X utf8 .claude/skills/papercraft/scripts/measure.py productions/tuong-gioi/shots/s10/frames/start.png productions/tuong-gioi/shots/s10/frames/mid.png productions/tuong-gioi/shots/s10/frames/end.png --profile night --compact
python -X utf8 .claude/skills/papercraft/scripts/measure.py productions/tuong-gioi/shots/s10/frames/mid.png --profile night --target teardown/frames/shot_005.jpg --compact
python -X utf8 .claude/skills/papercraft/scripts/measure.py productions/tuong-gioi/shots/s10/frames/end.png --profile night --target teardown/frames/shot_003.jpg --compact
```

## Check results

- **Clip (ffprobe):** `s10.mp4` — H.264 video 1920x1080, 60/1 fps (r_frame_rate and avg),
  duration 5.000 s; AAC audio 48 kHz stereo, 5.000 s. PASS on every "Done when" item.
- **Audio warmth (capture.py --audio):** paper stem peak -26.3 dBFS, RMS -54.8 dBFS,
  **85.5 % of energy under 1.5 kHz** (gate >= ~80 %: PASS), 96.9 % under 2.5 kHz. No music
  (paper only, per the film brief; score is laid over at final assembly).
- **Build/capture:** build 9-17 s, 58 pieces, 391 prints (4.7 Mpx after print trims — see
  rounds below); 289 standing cards in frame at start, 193 at mid, 100 at end. No page errors.
  `?diag=key` frame looked at: every standing piece throws a sideways cast shadow; contact
  shadows at feet and slab base. Verify frames at 0.4/1.8/3.2/4.6 s show a continuous
  fly-through with no flat/rise-from-flat at the head.
- **measure.py --profile night (start/mid/end, after the reviewer fix pass):** WARN counts
  1 / 2 / 1. **barePct start 71.1, mid 67.8, end 71.1 — all under the 72 gate (PASS).**
  flatPct 68.4 / 62.3 / 64.7 PASS, focusHeight 0.934 / 0.668 / 0.918 PASS, printDetail
  0.037 / 0.046 / 0.040 PASS, localContrast 0.057 / 0.063 / 0.065 PASS, toothRms PASS,
  saturation 0.707 / 0.704 / 0.734 PASS, clipPct within gate.
  - Remaining WARN: `shadowWarmth` (end 0.617, gate <=0.1 — darkest pixels read warm brown
    from the lamp-lit bark/ground instead of indigo; honest remainder, unchanged by the fix).
  - Before the fix pass the same stills measured barePct 73.8 / 72.1 / 75.3; the added root
    curtains and widened buttress fins brought every still under the gate.
- **vs targets:** mid vs `teardown/frames/shot_005.jpg` (foreground wave layers, the closest
  fly-through frame): paletteDE 20.0, paletteWorst 32.6; the target itself measures
  barePct 78.8 / flatPct 71.8, so ours (72.1) is denser than the source frame it is compared
  against. End vs `shot_003.jpg` (cave interior, giant looming face): paletteDE 21.3,
  paletteWorst 34.3; target barePct 80.8 vs ours 75.3; focusHeight 0.719 target vs 0.945 ours
  (our end band is wider/sharper). Palette distance is expected: both targets are sea/cave
  palettes, ours is the row's banyan green/root brown/moon gold.
- **Fix rounds used: 3** (the brief's cap), plus one non-visual print-cost trim.
  Round 1 (first stills: near-black top, halos swallowing shell and crack, Linh ~25 % of
  frame height, a horizontal branch "clothesline" with floating lanterns): brighter custom
  night mood (leak deep green, exposure 1.14), lighter ground/leaf/bark values, canopy
  lowered into the wide frame, halos shrunk to rays peeking behind shell/crack, shell raised
  to hand height, arms uncrossed, end camera dist 21 -> 15.5, ferns rebuilt as wide fronds,
  aerial roots widened, back tree row added, limb removed (lanterns hang from the banyan's
  own limbs now), fireflies shrunk. This exposed a build-time problem: 329 prints at high
  pxPerUnit pushed page load past capture.py's 30 s goto timeout — trimmed background print
  resolution (cardIn 30 px/unit, cardMesh px option 36 default, hero pieces 48-62), cut leaf
  cluster layers 6 -> 4 and a few duplicate cards; build 17 s, loads reliably.
  Round 2 (shell face glow-washed to a yellow bar, aerial roots reading as bandaged planks in
  a row, smoke curls as grey hooks over the crack, pale fin triangles at the trunk base):
  shell paint darkened and glow overlay cut to the centre mark, shell tilted upright to the
  lens, south aerial curtain removed and side curtains tilted/shortened, smoke curls shrunk
  and moved to the incense foot, fin side-cards and ground "root toes" removed, two ferns and
  two stones added to the end frame's bare quadrant, glide easeIn quickened so mid reads.
  Round 3: recapture only — no further visual changes taken (cap reached); remaining issues
  below are reported, not hidden.
- **Reviewer fix pass (2026-12-07, after first report-back):** requested — the tree must
  read as the Great Banyan: many hanging aerial roots dropping from branches, some rooted
  into the ground as pillars, around and in front of the trunk so the fly-through passes
  between root curtains; trunk base widened into buttress roots around the glowing crack;
  everything else kept. What changed:
  - Five new `aerialCurtain` groups (scene builder): a limb card carrying five thin aerial
    root strips each; two strips per curtain reach the ground as rooted pillars with
    flared toe feet (`rootFinPiece` crosses at the base). Two curtains flank the camera
    path in the foreground (-7.6, 3.8 and 8.6, 1.8) so the dolly threads between them;
    three stand in front of the trunk face (-3.9,-7.4 / 0.1,-8.8 / 9.4,-8.0) as a pillar
    curtain. Foreground-tree roots lengthened as well. `aerialRootPiece` narrowed
    (w0 factor 0.03 -> 0.024 of length).
  - Buttress widening: five `rootFinPiece` fins now grip out from the seal slab's base in
    every direction around the glowing crack, and two great fins added at the trunk base
    (SE fin reaching past the slab, SW fin anchoring wide). In the end frame the crack now
    sits visibly framed by radiating root fins.
  - Re-rendered: stills start/mid/end/test/key recaptured (289/193/100 standing cards),
    clip re-rendered with `--audio --verify-frames 4` (audio unchanged: peak -26.3 dBFS,
    85.5 % under 1.5 kHz), copied to `s10.mp4` (ffprobe: 1920x1080, 60 fps, 5.000 s, AAC
    stereo — PASS). Verify frame at 1.8 s confirms the camera passing between the root
    curtains. Measure after the fix: barePct 71.1 / 67.8 / 71.1 (all PASS, see above).

## Honest comparison against the quality bar

1. **Story beat / heroes big / printed faces — PASS (end), PARTIAL (mid).** End frame: Linh
   fills ~40 % of frame height, face fully legible (wide eyes, brows, open O mouth, shoulder
   bob), both arms raised holding the shell dome toward the gold crack in the seal ring;
   drum, offerings and slab complete the beat. Mid frame: face still reads (eyes/mouth
   visible) but she is ~18 % of frame height at dist ~30 — below the closest-point bar,
   which the brief sets at the closest point. No blank faces anywhere (profile cards carry
   an eye + mouth from the s04 builder).
2. **Density — PASS (after the reviewer fix pass).** barePct start 71.1 / mid 67.8 /
   end 71.1, all under the 72 gate. The sharp band carries fins, the new root curtains,
   ferns, stones, drum, bundles, lanterns and litter; both teardown targets measure barer
   (78.8-80.8). (Pre-fix it was 73.8 / 72.1 / 75.3 — the shot's main metric miss, now fixed.)
3. **Real camera move — PASS.** Fly-through dolly 48 -> 15.5 with azimuth swing between two
   foreground canopy trees; start/mid/end and the 0.4-4.6 s verify frames are clearly
   different framings; `checkContinuity` clean.
4. **Vietnamese identity — PASS.** Đông Sơn sun-star/bird seal rings on the slab, the trunk
   face and printed into the ground; bronze drum; bamboo clumps; banana palms; joss bundles
   and incense; paper lanterns (no stone lanterns, no pines anywhere); village fence at the
   far left; Linh in her canonical modern outfit.
5. **Layered hero pieces — PASS.** Trunk/slab prints carry bark streaks, knots, moss and the
   seal ring over 3+ value steps; shell carries scute divisions, gold seams, coin row and
   banyan glyph; canopy clusters are 4-lobe layered prints with veins and new-leaf tips.
6. **Linh canonical — PASS.** Imported `{ makeModernFigure }` from `../s04/local-pieces.js`
   with seed 41, bob, white top `#f4efe2`, blue trousers `#4a5f8a`, skin `#f6dcb4`, mood
   `shock`. Same figure continues from shot 4 on.
7. **Opens risen / mood / palette — PASS.** `autoOpen:true` with the t=0 snap cue (s02/s03
   pattern); the 0.4 s verify frame is already fully risen and alive. Custom night mood
   (brighter than the harness night preset) with the row's palette: deep banyan green, root
   brown, moon gold, shade dark, joss white.

Remaining visual imperfections (reported): the canopy proper is still mostly cropped by
the top edge in the wide start (the trunk's mossy top band reads as a flat green board at
frame top-centre in `start.png`); the curtain limbs at the very top of the start frame read
as bare branches crossing the frame before their strips resolve; pale fin backs still show
as light triangles behind the trunk base and one pale fin face shows behind the drum in
mid/end; ferns read as stiff grass crowns more than arching fronds; lanterns read as tilted
red discs from this high pitch rather than round lanterns; the shell's printed scutes/coins
are small and foreshortened — the dome, gold centre mark and rim read, the glyph detail does
not at this size; one small grey smoke curl still shows as a "C" hook at the slab foot in
the end frame. The reviewer-requested banyan read is now carried by the root curtains,
grounded pillars and buttress fins rather than by the canopy, which stays cropped.

## New pieces in local-pieces.js worth sharing

- `banyanTrunkPiece` — buttress-flared trunk face with bark streaks, knot whorls, moss foot
  and a printed Đông Sơn seal ring (shot 11 reuses the banyan wide shot).
- `rootFinPiece` — triangular buttress fin plate with mossy top edge (radial roots anywhere).
- `rootSlabPiece` — standing seal-face slab with carved seal ring (the crack door).
- `crackSeamPiece` — jagged dark slit with molten gold seam + glow (pulses via halo card).
- `glowStarPiece` — thin 12-ray glow halo (shell and crack in this shot; any magic glow).
- `shellPiece` — the mai rùa: scute dome, gold seams, three gold coins + tiny banyan glyph.
- `aerialRootPiece` — banded hanging root strand.
- `branchPiece` — tapered limb with moss patches.
- `leafClusterPiece` — scalloped canopy cluster, 4 stepped lobe layers + veins.
- `bananaLeafPiece` — veined banana blade for palms.
- `fernPiece` — five wide arching frond blades (not spikes).
- `jossBundlePiece` — white/gold joss paper stack with red stamps (offerings anywhere).
- `lanternPiece` — round paper lantern with sun-star print (tilted up to camera in scene).
- `stoneSlabPiece`, `mushroomPiece`, `smokeCurlPiece` — ground dressing set.
- `sealRingDraw` — reusable Đông Sơn ring drawing (sun star + bird ring + studs) for any
  print surface.
