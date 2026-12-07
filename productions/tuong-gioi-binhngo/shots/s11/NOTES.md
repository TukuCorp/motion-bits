# bn-s11 — Biển Hiệu Tưởng Giới (Title Card), 4.5s

Homage to Bình Ngô ref #17 (pitch-black ground, silver-over-crimson stacked serif title).
Built in `productions/tuong-gioi-binhngo/shots/s11/` (`index.html`, `scene.js` ~380 lines),
deterministic `window.renderAt(t)`, all randomness seeded at init via `mulberry32`
(no `Math.random` anywhere). Shared `ink-engine.js` imported read-only.

## Shot design
- Ground: pitch black `#0A0A0C` vertical gradient + faint centre halo + static grey ink-wash pools.
- Slow drifting grey mist: 6 background + 4 foreground edge-masked puff sprites, pure `sin`/linear-drift function of t; two deep smoke puffs anchor the lower corners.
- Line 1 `TƯỞNG GIỚI` (198px): pre-rendered distressed metallic sprite — silver-white `#ECEBE6` vertical gradient, top sheen clipped inside glyphs, seeded destination-out chips/nicks, grime flecks, chisel emboss edge.
- Ink/sword drip below the final `I`: tapered silver blade (66px) grows 1.05–2.35s from the measured glyph centre, dark fuller line + bright edge; bead swells at the tip 2.1–3.0s, one droplet falls 3.05–4.05s into the interline gap.
- Line 2 `ĐỨA CON TRỞ VỀ` (154px): same sprite technique in blood-crimson `#9E1414` gradient (lighter distress).
- Line 3 `TIỂU THUYẾT · NHẤT QUANG` (32px): clean spaced small-caps via canvas `letterSpacing`, `#DCD9CF`.
- Embers: 48 seeded particles (silver + ~1/3 crimson), slow rise/flicker, glow sprites, no wrap pops within 4.5s.
- Camera: scale-in 1.00 → 1.045 (`easeInOutCubic` over the full duration) around frame centre; black fade-in 0–0.6s (`1 - smoothstep` overlay); staggered reveals line1 0.35–1.5s, line2 0.75–1.9s, line3 1.25–2.35s; clean hold with ember drift to 4.5s. Zero teal.
- Vietnamese strings are NFC precomposed single literals (verified `unicodedata.is_normalized('NFC')` over the whole file: True).
- Title face: Times New Roman first (see self-check #2), Georgia fallback.

## Render log
- Round 1 `--only-stills`: mist too streaky/bright (horizontal stroke lines in puff sprites, grey spotlight oval), embers over-dense/star-like, start frame too visible through the fade.
- Round 2: removed sprite streak strokes, halved mist/wash/halo alphas, embers 84→48 at lower alpha, fade curve tightened — sheet approved at thumbnail size.
- Round 3 (full-res `frames/end.png` check): Georgia displaced stacked marks (grave on `Ề` floated detached to the right); distress chips too rectangular/heavy; drip tip touched the `Ề` accents. Fixed: Times New Roman title face, sizes 176/138→198/154, centres Y 292/488/614→274/516/640, drip 78→66px, gentler distress, front mist α×0.34. Re-checked sheet + full-res end frame: marks sit on glyphs, drip hangs clear of line 2 with bead.
- Full render attempt 1: `MemoryError` in the renderer's screenshot pipe (parallel-lane memory pressure). Attempt 2 succeeded unchanged.
- Final frame extracted from the MP4 itself at 2.5s (`ffmpeg -ss 2.5`) matches the approved still.

## ffprobe (s11.mp4)
```
streams[0] video: h264 High, 1920x824, r_frame_rate 24/1, avg_frame_rate 24/1,
  duration 4.500000, nb_frames 108, pix_fmt yuv420p, bit_rate 1602689
streams[1] audio: aac LC, 48000 Hz stereo, duration 4.500000, nb_frames 212
format: duration 4.500000, size 907347 bytes
```
Renderer line: `rendered: ...s11.mp4  4.500s  1920x824 @ 24/1  frames=108`

## Visual self-check (sheet.jpg start/mid/end + full-res end frame + MP4 frame @2.5s)
- Start (0.08s): near-pure black — fade-in correct, no mist blobs leaking through.
- Mid/end: all three lines legible at thumbnail size; diacritics correct and attached
  (`ƯỞNG`, `GIỚI`, `ĐỨA`, `TRỞ`, `VỀ`, `TIỂU THUYẾT · NHẤT QUANG`); silver line 1 vs
  blood-crimson line 2 hierarchy matches ref #17; zero teal anywhere.
- Drip reads as a thin sword/ink drip below the final `I`, bead at tip, clear of the `Ề` marks below.
- Embers faint and sparse (silver + crimson), mist drifts behind/below the type without streak artefacts.
- Honest residuals: (1) a soft grey mist glow pool sits behind line 2 — intentional ground mist
  per the brief, slightly lifts the crimson but it remains fully readable; (2) Times New Roman is
  more classical-newspaper than the ref's Trajan-like caps, but its Vietnamese marks are correct,
  which Georgia's were not; (3) distress flecks are subtle rectangles at full res — visible only
  on close inspection, reads as chisel damage at video scale.

## Files
`s11.mp4` (4.5s, 1920×824, 24fps, audio), `sheet.jpg`, `frames/start|mid|end.png`, `index.html`, `scene.js`, `NOTES.md`.
