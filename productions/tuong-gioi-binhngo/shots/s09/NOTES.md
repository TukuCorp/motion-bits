# bn-s09 — Gặp Cuội Dưới Trăng (5.0 s)

Shot 9 of the Tưởng Giới (Bình Ngô ink-wash) teaser. Built in `productions/tuong-gioi-binhngo/shots/s09/`
(`index.html`, `scene.js` 530 lines, importing `../../shared/ink-engine.js` unchanged).

## Render

Command (as decided in the brief):

```
python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-binhngo/shots/s09 \
  --width 1920 --height 824 --fps 24 --duration 5.0 \
  --out productions/tuong-gioi-binhngo/shots/s09/s09.mp4 --stills
```

Output: `rendered: ...s09.mp4  5.000s  1920x824 @ 24/1  frames=120`

## ffprobe (`s09.mp4`, size 1,512,385 bytes)

```
[STREAM] video: codec_name=h264, width=1920, height=824, r_frame_rate=24/1,
         avg_frame_rate=24/1, pix_fmt=yuv420p, duration=5.000000, nb_frames=120
[STREAM] audio: codec_name=aac, sample_rate=48000, channels=2 (stereo), duration=5.000000
[FORMAT] format_name=mov,mp4,m4a,3gp,3g2,mj2, duration=5.000000, nb_streams=2
```

Spec confirms: exactly 5.0 s, 1920×824, 24 fps, 120 frames, silent AAC audio stream present.

## Visual self-check (sheet.jpg looked at with own eyes; 3 fix rounds)

- **Palette/value key ✓**: high-key pale silver-mist sky (`#B8BCBE`→`#E6E7E4`), huge luminous pale moon
  centre-right with ink-cloud band; pitch-black `#0B0C0D` angular silhouettes with thin white rim-light
  pop against it. Only accent is hero teal `#10B090` (Linh's ribbon, lantern core/glow/motes, calligraphy
  seal) — everything else monochrome ink/paper. No crimson in this shot (by design).
- **Figures ✓/honest caveats**: Linh (windswept bob, tattered cloak, teal ribbon streaming left) and
  Chú Cuội (bald dome, long pointed beard, hunched robe) read as profile silhouettes — no cartoon oval
  faces, no cartoon eyes, no tube arms. Linh's head reads a little hood-like because bob mass and face
  profile merge in pure silhouette. Cuội's pointing sleeve is still fairly straight (tapered and tilted
  down toward the village in round 3; index hand reads). Pointing arm aims right across the mist toward
  the distant Làng Đa roofs and the banyan at the moon's right limb.
- **Lantern ✓**: glowing teal-core paper lantern hangs from Cuội's front hand between the pair, ribs and
  caps ink-dark, glow blooms over his robe, teal motes rise from it.
- **Setting ✓**: dark rocky ink ridge (jagged crest, facets, faint cracks) in midground; distant misty
  Làng Đa thatched roofs and a banyan (main trunk, two aerial trunks, hanging roots, staggered jagged
  leaf clusters with dripping leaf points) on the far shore. Honest caveat: the banyan canopy is still
  somewhat slab-like/flat-topped at thumbnail size, though the aerial trunks sell it as a banyan.
- **Camera/motion ✓**: slow pull-back (start tighter, settle wider) across layered sky/distant/ridge/
  figure/mist planes; multi-plane mist drifts on sine paths; ribbon flutters; lantern glow flickers.
  Deterministic `window.renderAt(t)` — all randomness seeded at init (`mulberry32`), no `Math.random()`
  in `renderAt` (verified: NFC-normalized source, 530 lines ≤ 900).
- **Opening frame caveat**: at t=0.08 s the figures are washed pale-grey by the intentional 0.8 s
  mist-veil fade-in; they reach full pitch-black silhouette by ~1 s. Readable throughout, but the very
  first still is not at full contrast.
- **Text ✓**: calligraphy card "Chú / Cuội" (NFC precomposed, diacritics intact in every still) in the
  clean upper-left sky, dark ink on pale with the teal seal. The seal sits between the two lines and
  slightly overlaps the ascenders — engine placement, same as the pilot; legible.
- **Far mountains**: smooth pale rolling ridges (round-1 roofline triangles replaced) — subtle, slightly
  dune-like, unobtrusive behind the mist.

## Files

- `s09.mp4` — 5.0 s, 1920×824, 24 fps, audio stream (ffprobe above)
- `sheet.jpg` + `frames/start|mid|end.png` — visually checked (3 rounds of fixes: hair-lock combs,
  ridge wash-out, mushroom banyan, triangle mountains, plank arm, figure scale)
- `index.html`, `scene.js`, this `NOTES.md`

Note on process: during parallel lanes' peak load (CPU 100%, 17 Chrome processes) Playwright
screenshots repeatedly exceeded the renderer's 30 s screenshot timeout; the scene itself rendered in
~0.05 s/frame (diagnosed in `_mb/bn-s09/diag.py`). After baking the paper grain into the sky layer and
pre-rendering the vignette as a sprite, and once load dropped, the specified renderer completed cleanly.
