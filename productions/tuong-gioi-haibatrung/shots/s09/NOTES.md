# hbt-s09 NOTES — Cuội & Cây Đa Lớn (Cyan Sky Heroic Tableau)

Date: 2026-12-07 (+07). Work folder: `productions/tuong-gioi-haibatrung/shots/s09/`.
Files: `index.html`, `scene.js` (660 lines), `s09.mp4`, `sheet.jpg`, `frames/start.png|mid.png|end.png`.

## Render

Full render (144 frames, stills included):

```
python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-haibatrung/shots/s09 --width 1920 --height 1080 --fps 24 --duration 6.0 --out productions/tuong-gioi-haibatrung/shots/s09/s09.mp4 --stills
```

Iteration loop: `--only-stills` first, inspected `sheet.jpg` plus `frames/start.png`,
`frames/mid.png`, `frames/end.png` at full size against `teardown/hai-ba-trung/contact.jpg`
#14 (profile shout CU, geometric armor) and #19 (memorial pale-cyan sun tableau), refined
over 4 still rounds. Round notes: (1) profile nose/lips plane, collar bib and sausage arm
rebuilt; solid hair-lock petals and sash removed (read as blobs). (2) fingers regrouped at
the gripping hand curling onto the shell face; cone trunk, pole-like prop roots, hidden sun
and the rectangular haze edge fixed (sun moved clear of canopy, scalloped puff canopy,
ellipse-clipped seal glow). (3) wind-strand strokes removed (read as chopsticks), arrow-tip
aerial roots and seal pebbles removed, bark highlight seam removed. (4) Post-render MP4
grabs: chin/neck sky wedge found and filled; final re-render.

## ffprobe (verified on the delivered file)

- Format: mov,mp4 — duration **6.000000 s**, size 1,730,806 bytes, overall bitrate ~2.31 Mb/s
- Video: h264 High, **1920×1080**, yuv420p, **r_frame_rate 24/1**, duration 6.000000 s, **nb_frames=144**
- Audio: aac LC, 48000 Hz, stereo, duration 6.000000 s, 283 frames (silent bed from the render contract)

MP4 frame grabs checked after rendering: t≈2.1 s is still the profile CU (pushed in),
t≈2.4 s is already the tableau — the hard cut at 2.2 s lands in the delivered file.
That grab round also caught a sky wedge under the CU chin (neck not filled to the jaw);
fixed (neck top tucked under the jaw), stills re-checked, full MP4 re-rendered and
re-verified above (same 6.000000 s / 1920×1080 / 24-1 / 144 frames / AAC stereo).

## Shot structure (deterministic `window.renderAt(t)`, no Math.random; seeded init only)

- **0.0–2.2 s Profile CU** (ref #14): pale cyan sky `#CAEBE4` with warm shell-light glow
  upper-left, blurred distant ridge (`drawBlurredLayer`). Linh in true left-facing profile,
  chin lifted, fierce brow low at the nose, almond eye gazing up-left toward the shell;
  crimson headband on the crown, black hair mass + topknot bun with gold band, bold cream
  rim-light `#FFF9EA` on the profile edge (forehead→nose→chin), hair back edge, raised
  forearm outer edge and pauldron. Bent two-segment raised arm (white cuff + gold wrist
  band) holds the segmented glowing gold Tortoise Shell high; four fingers grouped at the
  hand curl over its lower-right rim onto the face. Crimson robe, white inner V, gold
  geometric breastplate with meander band; short neck. Slow push-in 1.01→1.10 about her
  face; shell glow pulses, gold motes drift (pure functions of t, seeded arrays).
  Blurred foreground root/foliage mass along the bottom edge (5-9 px Gaussian planes).
- **HARD CUT at t = 2.2 s** (no transition, per brief).
- **2.2–6.0 s Heroic tableau** (ref #19): wide shot held at low angle on a root mound.
  Pale cyan sky, luminous white sun disc clear of the canopy at upper-right with halo and
  gentle diagonal god-rays, wispy clouds, drifting birds. Monumental Banyan (Cây Đa Lớn)
  centre-back: flared trunk with wavy bark grooves, knot and root toes, branch fork into a
  scalloped three-tone puff canopy with sunlit crowns, nine swaying hanging aerial roots.
  Linh (crimson/white, gold breastplate + meander belt, dark trousers in a resolute stance,
  shell raised at her left) and Chú Cuội (sage-green tunic, bronze meander belt, staff with
  gold spearhead) stand either side of the trunk, bodies leaned slightly toward centre,
  faces 3/4 with compressed far eyes. Golden light radiates from the root seal at the trunk
  base: concentric perspective rings + spiral glyph set into the ground, soft elliptical
  glow pool, five faint ray wedges spilling around the trunk, gold sparks rising in a
  deterministic loop. Blurred foreground foliage frames the bottom corners. Slow push-in
  1.00→1.045. `drawCornerBadge` on every frame.

## Honest visual self-check vs ref #14 / #19

Matches the brief:
- Palette is dead-on: pale cyan release sky `#CAEBE4`, white sun disc, crimson + sage +
  gold-bronze contrast, olive contours `#484A31`, bright cream rim-lights.
- The homage reads instantly: profile CU with raised glowing object against cyan (ref #14),
  then two heroes before a tree under a white sun in cyan sky (ref #19), with the hard cut
  at exactly 2.2 s.
- Shell (segmented scutes, glowing crack-seal line, spiral glyph), meander bands and the
  teal corner badge carry the s01/pilot visual language; depth is present in both phases
  (blurred ridge in the CU; blurred foreground corners in the tableau).

Falls short (honest):
- Faces are cleaner/flatter than the reference's semi-realistic rendering. The profile nose
  is still a touch long and the mouth small; wide-shot faces are simple 3/4 vector faces
  (compressed far eye helps, but they remain stylized rather than painterly).
- Hands are simplified: fingers are stylized capsules grouped at the grip, not anatomy.
- The banyan canopy is graphic scalloped puffs rather than painted leaf masses, and the
  trunk is smoother than a real banyan's buttressed bark; the tableau figures are
  deliberately simple full-body vector figures at wide-shot scale.
- The root seal reads slightly like a ground set into the earth rather than light bursting
  from the roots themselves; rays are kept faint so they spill around the trunk instead of
  washing over it.

Recommendation for remaining shots: keep this palette/cut grammar; budget extra drawing
time on any further profile CUs (nose/lips plane is the hardest geometry here).
