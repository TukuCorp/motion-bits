# hbt-s06 NOTES — Bàn Tay Nắm Mai Rùa (Rack-Focus Pivot)

Date: 2026-12-07 (+07). Work folder: `productions/tuong-gioi-haibatrung/shots/s06/`.
Files: `index.html`, `scene.js` (475 lines), `s06.mp4`, `sheet.jpg`, `frames/start.png|mid.png|end.png`.

## Render

Full render (180 frames, stills included):

```
python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-haibatrung/shots/s06 --width 1920 --height 1080 --fps 24 --duration 7.5 --out productions/tuong-gioi-haibatrung/shots/s06/s06.mp4 --stills
```

Renderer output: `rendered: .../s06.mp4  7.500s  1920x1080 @ 24/1  frames=180`

Iteration loop: `--only-stills` first, inspected `sheet.jpg` + `frames/*.png` against
`teardown/hai-ba-trung/contact.jpg` #010/#011 and pilot s01, over 4 still rounds:
(1) shell read as a soccer ball → rebuilt as a tortoise carapace (marginal rim ring with segment
seams, spinal column of vertebral scutes, costal rows); fingers dangling outside the rim as
sausages and the gold cuff hidden behind the shell → fingers rebuilt as thick outlined capsules
rooted in a palm crescent behind the rim, tips on the shell face; cuff moved onto the visible
forearm above the rim. (2) Attendant's neck was a detached tan rectangle → neck drawn first,
torso/collar raised under the chin until only a sliver shows (s01 lesson); forearms added so
sleeve → clasped hands visibly connect; floating grey "glass door" panels removed. (3) Bow too
mild → deeper waist-pivot compression + head pitch-foreshorten + stronger lean. (4) DOF
calibration (see below).

## ffprobe (verified on the delivered file)

- Format: mov,mp4 — duration **7.500000 s**, size 2,908,911 bytes
- Video: h264 High, **1920×1080**, yuv420p, **r_frame_rate 24/1**, duration 7.500000 s, **nb_frames=180**
- Audio: aac LC, 48000 Hz, stereo, duration 7.500000 s (silent bed from the render contract)

Also verified in the delivered MP4 itself (ffmpeg frame grabs at t=2.0 / 4.5 / 6.5, kept in
`_mb/hbt-s06/`): attendant mid-step at the right edge (t=2.0), bow beginning (t=4.5), deep bow
held with caption (t=6.5) — the rack-focus progression is present in the file, not only in stills.

## Shot structure (deterministic `window.renderAt(t)`, no Math.random)

- **Foreground plane (left, huge):** Linh's crimson sleeve (`#841A1C`) masses fill the left edge
  with a tapered forearm reaching to a gold meander cuff; the hand grips the gold-bronze
  tortoise shell (spinal/costal/marginal scutes, glowing crack-seam, carved spirals) — four
  fingers + thumb curl over the right rim onto the shell face. A diagonal golden light-beam
  cuts from the shell's right rim toward lower-right (the ref's blade diagonal, softened to a
  light shaft). Focus: **14px → 6px** softness over 0.9–5.2 s.
- **Background plane (right):** blown-out parchment doorway light (`#FBF5D9`) between timber
  pillars/lintel (Đông Sơn meander frieze), light shafts, drifting dust motes, board floor +
  crimson carpet. The sage-green Thanh Giang Turtle Attendant (grey-streaked bun, gold pin,
  shell brooch, meander hem/belt) **steps in from the right** (0.55–3.35 s, alternating feet
  under the hem), stops centre-right, then **bows deeply with hands clasped in oath**
  (3.55–5.35 s: waist-pivot torso compression, head tucks/pitch-foreshortens, downcast eyes),
  held to the end with the faintest lift. Focus: **0px → 4px** softness over 1.4–6.2 s.
- **Camera:** slow rightward pan (−175 px bg parallax, −28 px fg) + slight push-in (1.00→1.035),
  revealing the attendant in the doorway haze.
- Caption fades in as the bow is held: “Người gác Mai Rùa cúi đầu thề nguyện” (NFC precomposed,
  Times serif stack, no letter-spacing — diacritics verified intact in `frames/end.png`).
  `drawCornerBadge` on every frame.

## DOF implementation deviation (honest, measured)

The brief specifies `drawBlurredLayer` (live `ctx.filter` Gaussian blur on the page canvas).
That literal implementation **cannot finish rendering on this machine**: a timing diagnostic
(`_mb/hbt-s06/diag.py`, same Playwright/Chromium flags as the renderer) measured `renderAt`
itself at 0.02–0.1 s/frame but screenshot compositing at **3–12 s/frame** (29.4 s spike at
frame 64), which trips the official renderer's 30 s screenshot timeout (hit twice).
The planes are therefore rendered to offscreen bitmaps at a blur-dependent scale and upscaled
with smoothing (`drawScaledLayer` in `scene.js`, with an explanatory comment): fg scale
0.62/blur (14px→0.044 … 6px→0.10), bg scale 1.0→0.16 (0px razor-sharp at s=1 → 4px-equivalent
haze). Visually this was calibrated against the literal-Gaussian stills from round 1–2 and
matches the intended 14→6 / 0→4 rack. The cost: the softness falloff is a smooth tent kernel
rather than a true Gaussian, and the bg is fractionally softer than pure Gaussian at equal
radius mid-rack. If a future lane has GPU raster available, swapping back to
`drawBlurredLayer` is a drop-in (the blur amounts `fgBlur`/`bgBlur` are already computed).

## Honest visual self-check vs ref #010/#011

Matches the brief:
- Split-frame colour code is right: crimson-vs-sage, blown parchment doorway, cream rim-light
  on sleeve/hair/shoulder edges, diagonal beam to lower-right (ref's repeated blade diagonal).
- Rack-focus story reads across the sheet: start = melted hand/shell over a sharp empty
  doorway; end = softened shell grip + hazed, bowing attendant. Attendant steps in before
  bowing, hands clasped throughout the bow (ref #011 pose).
- Shell now reads as a tortoise shell (rim ring + spinal/costal scutes), not a ball.

Falls short (honest):
- Fingers are thick-stroke capsules — they grip legibly in soft focus but are simplified
  (“sausage” outlines with nail dots), and the gold cuff reads as a small gold bar peeking
  above the palm rather than a full cuff band.
- The bow is a frontal compression/tuck fake, not a true forward pitch: at full depth she
  reads as a respectful nod-bow rather than the deep profile bow a side view would give.
- The shell's scute grid is a touch regular/basket-like at small sizes; the reference shell is
  a smoother dome. The doorway is emptier than any ref interior (deliberately blown-out haze,
  but the lintel/pillars are simple timber bands).
- Faces are flat-vector clean (s01 bar), well short of the reference's painterly faces; the
  attendant's downcast eyes read slightly “sunglasses” at thumbnail size.
