# hbt-s08 NOTES — Giải Cứu Trên Xe Tiền (Heroic Low-Angle Rally Wide)

Date: 2026-12-07 (+07). Work folder: `productions/tuong-gioi-haibatrung/shots/s08/`.
Files: `index.html`, `scene.js` (740 lines), `s08.mp4`, `sheet.jpg`, `frames/start.png|mid.png|end.png` (+ verification grabs `mp4_t12.png`, `mp4_t46.png` from the delivered MP4).

## Render

Full render (144 frames, stills included):

```
python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-haibatrung/shots/s08 --width 1920 --height 1080 --fps 24 --duration 6.0 --out productions/tuong-gioi-haibatrung/shots/s08/s08.mp4 --stills
```

Renderer output: `rendered: .../s08.mp4  6.000s  1920x1080 @ 24/1  frames=144`

Iteration loop: `--only-stills` first, inspected `sheet.jpg` plus full-size `frames/*.png`
against `teardown/hai-ba-trung/contact.jpg` #13/#16 and the s01 pilot, refined over 4 still
rounds (heroic framing scale-up, a midground-crowd property bug that hid the whole group,
foreground weapons crossing the heroes, sack/collar/chain placement, beard and eye fixes),
then rendered the full MP4 with `--stills` and re-checked frames grabbed from the MP4 itself
(t=1.2 s unlock, t=4.6 s chains raised).

## ffprobe (verified on the delivered file)

- Format: mov,mp4 — duration **6.000000 s**, size 2,745,783 bytes, overall bitrate ~3.66 Mb/s
- Video: h264 High@L4.0, **1920×1080**, yuv420p, **r_frame_rate 24/1**, avg 24/1, duration
  6.000000 s, **nb_frames=144**
- Audio: aac LC, 48000 Hz, stereo, duration 6.000000 s, 283 frames (silent bed from the
  render contract)

## Shot structure (deterministic `window.renderAt(t)`, no Math.random; seeded init only)

- **0.0–2.2 s Unlock**: Linh stands on the elevated money cart (painted sign `XE TIỀN`,
  NFC-verified precomposed; gold sacks at the bed's left end), reaching to the iron cage's
  padlock with a turning key (lock shake settles as `unlock` progresses; sparkle ring at
  t≈2.0–2.9). The bearded prisoner crouches chained inside the cage, hands on his knees.
- **2.2–3.45 s Burst free**: padlock springs open, the barred door swings out on its right
  hinges, and the prisoner rises from his crouch, steps out onto the cart bed in front of
  the cage (layer order flips as he crosses the doorway), arms lifting.
- **3.45–6.0 s Rally**: prisoner stands triumphant with both broken chains (link-by-link
  chains with splayed broken ends) dangling from his raised cuffs; Linh steps back, both
  fists raised, gaze turning from the lock to the crowd. Crisp midground crowd at both
  sides cheers with spears/swords; the dark blurred foreground crowd (bottom third,
  `drawBlurredLayer` blur=7px) raises spears, swords and an axe with a cheer-amplitude bob.
- **Camera**: low-angle heroic slow push-in with parallax — background 1.07→1.12, cart and
  heroes 1.30→1.47 about (960,610), blurred foreground 1.00→1.20 about (960,780) pushed
  down 26 px, so we travel past the foreground weapon silhouettes framing the shot.
- **Setting/palette** (ref #13/#16): warm ochre-gold → soft pink battle-haze sky gradient,
  sun glow, thin cloud streaks, slow smoke plumes, pink hills, four thatched mine
  watchtowers (ladder, cross-braces, tiny guard in the doorway, red pennant), dusty ground
  with cart ruts and spilled gold nuggets. Crimson (Linh) and sage (prisoner, crowd) accents;
  cream `#FFF9EA` rim-lights on hair/robe/tower edges; olive contours `#484A31` throughout;
  `drawCornerBadge` on every frame. Linh's gold breastplate carries the shared
  `drawMeanderBand` Đông Sơn motif, matching s01.

## Honest visual self-check vs ref #13 / #16

Matches the brief:
- The three beats read in one glance at every still: key in padlock → door swings → prisoner
  free with broken chains raised, Linh cheering, both crowds reacting.
- Depth of field is as specified: crisp midground cart/heroes, bottom third dark blurred
  foreground crowd with raised weapon silhouettes at the frame edges (center weapons kept
  short/low so they never cross the heroes).
- Palette and flat cel language track #13 (rally wide on a platform, crowd below) and #16
  (warm pink haze, spear wall): ochre/pink sky, dark olive-brown silhouettes, crimson/sage
  accents, cream rim-light.

Falls short (honest):
- Faces are flatter than the reference's semi-painterly rendering. Linh's long straight hair
  panels make her face read narrow, and both heroes keep a determined/stern expression —
  the prisoner's "triumph" is carried by pose and chains more than by his face.
- The prisoner's beard is a fairly flat grey shield shape; his shout mouth is small.
- The cart is drawn in near-side profile (wheels partly hidden behind the foreground crowd),
  so it reads more "wagon side" than the brief's implied three-quarter elevated cart.
- Foreground headwrap bands read as colored arcs over the cropped heads, and at t≈4.6 the
  prisoner's left dangling chain visually touches Linh's raised fist.
- Midground crowd figures are simpler than the heroes (two-eye faces at small scale can read
  slightly spectacle-like); watchtowers are stylized icons rather than drawn landmarks.
- Arms are tapered-limb constructions with visible elbow joints — clean at wide scale, stiff
  if paused and zoomed.

Recommendation for the remaining shots: reuse this parallax push-in + blurred-foreground
recipe for other rally beats; budget face work on any shot that pushes closer than this wide.
