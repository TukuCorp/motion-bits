# bn-s07 — "Mai Rùa Nghe Tiểu Quy" (ink map, 5.0s)

Shot: top-down aged parchment/tortoise-shell map homage to Bình Ngô refs #02/#03.
Crimson danger veins pulse around **MỎ KIM TIỀN** (NW); a glowing teal route arrow
draws itself southeast from **TIỂU QUY** (west village) to the ornate banyan emblem
labelled **CÂY ĐA LỚN** (SE). Slow pan + slight zoom follows the route.
Files: `index.html`, `scene.js` (729 lines), `s07.mp4`, `sheet.jpg`, `frames/`.

## Render

```
$ python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-binhngo/shots/s07 --width 1920 --height 824 --fps 24 --duration 5.0 --out productions/tuong-gioi-binhngo/shots/s07/s07.mp4 --stills
rendered: …/s07.mp4  5.000s  1920x824 @ 24/1  frames=120
```

(Ran via a retry wrapper in `_mb/bn-s07/` only because Playwright's 30s screenshot
timeout kept tripping under parallel-lane load — a probe showed `renderAt` itself
takes ~0.04s/frame; screenshots were taking up to ~69s under load. Succeeded on
attempt 6 once headless-shell count dropped to 8.)

## ffprobe (s07.mp4)

```
Stream #0:0 Video: h264 (High), yuv420p, 1920x824, 24 fps, 120 frames, duration 5.000000
Stream #0:1 Audio: aac (LC), 48000 Hz, stereo, duration 5.000000
format: duration=5.000000, size=2500670 bytes, bit_rate=4001072
```

## Visual self-check (sheet.jpg looked at with own eyes, start/mid/end + full-size frames)

Passes:
- High-key pale parchment map fills the ultrawide frame edge-to-edge (ref #03 crop),
  monochrome ink throughout; only accents are crimson `#8B1212` veins and teal `#10B090` route.
- Mountain ranges are flowing ridge contours with cun-style hatch strokes hanging SE,
  scattered at varied angles — no repeated triangle glyphs (that was fix round 1).
- Crimson veins are short jagged crack-walks radiating from the mine mound, pulsing
  (alpha/width oscillation), flaring mid-shot as the route passes south of the mine.
- Teal route draws itself SE over 0.55–3.9s with glow layers, direction chevrons and a
  growing arrowhead that lands at the banyan roots; teal halo rings + label underline
  sweep in on arrival (3.55–4.35s). Camera pans/zooms gently SE throughout.
- All Vietnamese labels read correctly at full size in mid/end stills — **MỎ KIM TIỀN**,
  **CÂY ĐA LỚN**, **TIỂU QUY**, **BẮC** — NFC precomposed strings, upright Segoe UI.
  (Georgia italic split stacked diacritics Ề/Ớ/Ắ into floating marks; switching font fixed it.)
- Extras for the homage: tortoise-shell plate cracks (sparse/faint), ink rivers with
  tributaries, compass rose, tortoise emblem SW, village huts at the route origin.

Honest weaknesses:
- Banyan canopy top edge is slightly flat/plateau-like at centre; canopy is a stylised
  emblem (scalloped ink puffs), not painted foliage.
- Prop roots are thin and a little spidery; the outer pair deliberately hang short.
- Mine mound reads somewhat dome-like (dark hill + shaft mouth), though its base edge is jagged.
- Mountain hatching can look slightly combed/strata-like at full size, though it reads
  as hatched ranges at sheet scale and in motion.
- At t=0.08 the mine/tree labels have not faded in yet (by design); mound, village and
  tree themselves are visible and the map reads clearly from the first frame.
