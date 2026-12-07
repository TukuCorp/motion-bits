# hbt-s02 NOTES — Đêm Trăng & Lời Bà Kể (Spotlight Cradle)

Date: 2026-12-07 (+07). Work folder: `productions/tuong-gioi-haibatrung/shots/s02/`.
Files: `index.html`, `scene.js` (538 lines), `s02.mp4`, `sheet.jpg`, `frames/start.png|mid.png|end.png`.

## Render

Full render (brief's decided command, 144 frames, stills included):

```
python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-haibatrung/shots/s02 --width 1920 --height 1080 --fps 24 --duration 6.0 --out productions/tuong-gioi-haibatrung/shots/s02/s02.mp4 --stills
```

Renderer output: `rendered: .../s02.mp4  6.000s  1920x1080 @ 24/1  frames=144`

Iteration loop: `--only-stills` first, inspected `sheet.jpg` and full-res `frames/mid.png`
against `teardown/hai-ba-trung/contact.jpg` #04 and pilot `shots/s01/sheet.jpg`, refined over
3 still rounds, then rendered the full MP4 with `--stills` and verified a frame grab from the
delivered MP4 at t=4.5 s.

Fixes across rounds: grandmother's silver hair rebuilt (rev1 read as a grey hood/curtain over
her neck → back mass now tucks behind the chin, side locks end tapered at the jaw, natural neck
visible); crossbow motif shrunk and raised so it clears her bun (rev1 sat on her head like a
crown and its limb tangled with the old hairpin — hairpin removed, bun gets wrap bands);
gold cuffs drawn over the hands read as brown cards → replaced with sage forearm bands crossing
in front of the blanket to the hands, gold bands now behind the hands; Linh's severed neck block
and cheek-coin ear removed (sage neckline V + cream blanket fold tuck her in); moon crescent
occluding disc silhouetted against its halo → halo removed; ground-shadow hard ellipse → soft
radial pool shadow; sage blanket fold separated in tone from the darker sage forearm.

## ffprobe (verified on the delivered file)

- Format: mov,mp4 — duration **6.000000 s**, size 1,522,760 bytes, overall bitrate ~2.03 Mb/s
- Video: h264 High, **1920×1080**, yuv420p, **r_frame_rate 24/1**, duration 6.000000 s, **nb_frames=144**, ~2.02 Mb/s
- Audio: aac LC, 48000 Hz, stereo, duration 6.000000 s (silent bed from the render contract)

## Shot structure (deterministic `window.renderAt(t)`, no Math.random in code; seeded init only)

- **0.0–6.0 s Spotlight cradle** (ref #04 homage): deep navy-black surround `#0d131a`, faint
  stars and a small muted crescent top-left; single warm conical top-down spotlight
  (blurred outer cone via `drawBlurredLayer`, two crisper inner cones, breathing volumetric
  rays, warm floor pool) wedges down to Grandmother cradling 5-year-old Linh. Grandmother:
  silver hair in a wrapped bun, 3/4 tapered jaw turned down toward the child, almond eyes
  gazing down-right with gentle blink pulses at ~2.3 s and ~4.9 s, faint forehead/crow's-feet
  age lines, sage robe with crimson shawl band and cream collar V, sage forearms crossing in
  front of the bundle to hands supporting it from below-left and steadying its right edge.
  Linh: black bob (same read as s01's Linh, younger), closed listening eyes with lashes,
  cheek blush, small cream bow on the side lock, sage neckline, wrapped in a crimson blanket
  with cream diamond motifs, cream top fold and a light-sage fold band over her legs; one small
  hand peeking from the blanket. Breathing + a slow rocking cradle motion; her head nods
  tenderly toward Linh over the shot.
- **Beam motifs:** golden An Dương Vương crossbow (filled tapered stock, arcing limbs, drawn
  string, bolt, raised trigger claw) glows and drifts at the top of the beam; six white goose
  feathers (barbed vanes, pale shafts) drift down/sway inside the cone; seeded dust motes
  float in front of the figures. All motion is a pure function of `t`.
- **Camera:** slow tender push-in scale **1.00 → 1.12** (`easeInOutCubic`) about (960,560)
  under the spotlight cone, visible start→end in `sheet.jpg`.
- **Foreground DOF:** blurred layer (10 px Gaussian) of out-of-focus hanging leaves/vines at
  the top corners and reeds/mounds along the bottom corners.
- **Text:** whispered caption "Đêm trăng, lời bà kể…" fades in 2.2–3.4 s, bottom-left —
  NFC-normalized, `letterSpacing` forced to 0, Times serif stack (the s01 rev1 diacritic fix);
  verified precomposed and correct in `mid.png`/`end.png` and the t=4.5 s MP4 frame grab.
  `drawCornerBadge(ctx, W, H)` on every frame.

## Honest visual self-check vs ref #04

Matches the brief's bar:
- The homage reads instantly: single warm honey/parchment cone on a near-black indigo
  surround, elder centred, warm textiles against the dark — ref #04's colour code and staging.
- Palette/rim-light system matches pilot s01: olive contours, cream `#FFF9EA` rim-lights on
  hair/shoulders/arms, crimson & sage textiles, teal corner badge.
- Crossbow + goose feathers sit inside the beam above the pair and drift gently; push-in,
  breathing, rocking and blink give the still composition life without camera cuts.

Falls short (honest):
- Faces are cleaner/flatter than the reference's semi-realistic elder — grandmother's sideways
  down-gaze can read slightly stern at thumbnail size, and her cream collar V, partly covered
  by Linh's head, shows as a pale quadrilateral bib rather than a soft garment opening.
- The crossbow is a stylised side-profile motif; at sheet size its limbs/string can read
  bow-like — the filled stock, bolt and trigger claw carry the crossbow read at full res.
- Hands remain simplified (fingertip curls over the blanket edges); Linh's peeking hand is a
  small oval with finger lines. The blurred foreground DOF layer is very subtle against the
  near-black corners — present at the edges, deliberately not competing with the figures.
- Feathers read slightly leaf-like (wide vanes) despite barbs and shafts.

Recommendation for later shots: keep this cone/pool lighting for intimate night scenes;
budget extra face/hand time on any close-up sequel to this cradle setup.
