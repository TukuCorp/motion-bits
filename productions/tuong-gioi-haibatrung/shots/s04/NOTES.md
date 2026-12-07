# hbt-s04 NOTES — Biến Cố Mâm Lễ — Khoảng Lặng (Black Break + Grief Wide)

Date: 2026-12-07 (+07). Work folder: `productions/tuong-gioi-haibatrung/shots/s04/`.
Files: `index.html`, `scene.js` (445 lines), `s04.mp4`, `sheet.jpg`, `frames/start.png|mid.png|end.png`.

## Render

Full render (144 frames, stills included):

```
python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-haibatrung/shots/s04 --width 1920 --height 1080 --fps 24 --duration 6.0 --out productions/tuong-gioi-haibatrung/shots/s04/s04.mp4 --stills
```

Renderer output: `rendered: .../s04.mp4  6.000s  1920x1080 @ 24/1  frames=144`

Iteration loop: `--only-stills` first, inspected `sheet.jpg` and `frames/mid.png` at full size
against `teardown/hai-ba-trung/contact.jpg` #07 and pilot `shots/s01/sheet.jpg`, refined over
2 patch rounds (Linh's neck/torso proportions and asymmetric bowed face, chest hand and cuff,
flat-foreshortened porcelain shards, overturned-bowl redraw, attendant mist softening, doorway
light-spill edge, dust density, stray rim-strokes), then rendered the full MP4 and re-checked
the delivered file (sheet + ffmpeg frame grabs at t=0.8s fade and t=5.0s).

## ffprobe (verified on the delivered file)

- Format: mov,mp4 — duration **6.000000 s**, size 1,506,623 bytes, overall bitrate ~2.01 Mb/s
- Video: h264 High, **1920×1080**, yuv420p, **r_frame_rate 24/1**, duration 6.000000 s, **nb_frames=144**, bit_rate 1999069
- Audio: aac LC, 48000 Hz, stereo, duration 6.000000 s (silent bed from the render contract)

## Shot structure (deterministic `window.renderAt(t)`, no Math.random in renderAt; seeded init only)

- **0.0–1.2 s Pitch-black act-break** (ref #07 homage): pure black hold to ~0.35 s, then a gentle
  fade-in completing at 1.2 s. Verified in the delivered MP4 at t=0.8 s (scene emerging dimly,
  corner badge not yet drawn — badge is omitted while the frame is still the black act-break and
  drawn on every drama frame from 1.2 s on).
- **1.2–6.0 s High-angle diagonal grief wide**: crimson hall floor (`#4F1D15` planks converging on
  a vanishing point near the door) with a bright crimson carpet (`#841A1C`, gold trim, centreline
  diamond motifs shrinking in perspective) running from lower-left to the doorway. Slow somber
  push-in scale **1.00 → 1.08** about frame centre across 1.2–6.0 s.
- **Lower-left:** tiny teen Linh kneels on the carpet beside the shattered porcelain offering —
  flat-foreshortened shards, an overturned offering bowl with spilt grain and crushed incense.
  Eyes shut (downcast lash curves, compressed far eye), hand pressed flat to her chest, other hand
  planted on the pooled robe; a tear track from the near eye. Subtle grief breath only.
- **Upper-right:** blown-out hazy parchment doorway (`#FBF5D9` radial glare, dark open door leaves,
  lintel with gold trim, stone steps) where the sage-green Thanh Giang spirit attendant stands
  waiting, hands clasped below her sash, in golden mist pooling at her hem and the threshold;
  dust motes drift deterministically in the light spill down the carpet.
- **Depth of field:** blurred foreground silhouettes via `drawBlurredLayer` — near pillar far-left,
  pillar sliver far-right, and an offering-table mass bottom-right — framing the sharp hall.
- Flat cel tones (2–3 per form), olive contours `#484A31`, cream rim-lights `#FFF9EA` from the
  doorway side. No Vietnamese text in this shot (drama frame), so no diacritic risk; the shared
  `drawCornerBadge` carries the `TƯỞNG GIỚI` seal.

## Honest visual self-check vs ref #07 / pilot s01

Matches the brief:
- The diagonal carpet-to-glowing-doorway composition, tiny red figure lower-left and small green
  attendant in the glare upper-right reproduce ref #07's geometry and colour code at a glance.
- The black act-break + fade, somber push-in, and near-stillness of both figures match the
  "Khoảng Lặng" beat; verified frame-by-frame in the delivered MP4 (0.08s black, 0.8s emerging,
  3.0s/5.88s revealed with badge).

Falls short (honest):
- Linh is still fairly frontal and symmetric for a wide shot — the compressed far eye, shifted
  nose/mouth and tear help, but her head could bow/turn more like the reference's 3/4 grief
  profile. Her chest-pressed hand reads a little prayer-like at this scale.
- The attendant is a simple, stiff silhouette (narrow robe column, small clasped-hands ball);
  at her distance this reads, but she has less life than ref #11's bowing attendant.
- Door leaves read slightly curtain-like (bright vertical panels at the opening edges), and one
  cream rim stroke on Linh's right sleeve still reads as a short detached highlight.
- Back-hall columns are cropped stumps at the frame top rather than a fully modelled colonnade;
  acceptable as distant hall depth, but plainer than the reference's hall.

Recommendation for s02–s10: reuse this black-break/fade structure and foreground-blur framing;
budget extra pose work on any shot where a kneeling/standing figure must carry emotion at wide
scale (head angle and hand gesture do the acting, faces stay small).
