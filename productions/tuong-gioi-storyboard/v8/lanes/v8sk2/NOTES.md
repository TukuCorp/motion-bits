# v8sk2 — Ink SVG Sketches b04, b05, b06 — NOTES

Date: 2026-12-10
Lane brief: `productions/tuong-gioi-storyboard/v8/briefs/v8sk2.md`

## Deliverables

| File | Lines (SVG) | PNG | PNG dimensions |
|---|---|---|---|
| `v8/sketches/b04.svg` | 101 | `v8/lanes/v8sk2/b04.png` | 1600×900 |
| `v8/sketches/b05.svg` | 203 | `v8/lanes/v8sk2/b05.png` | 1600×900 |
| `v8/sketches/b06.svg` | 172 | `v8/lanes/v8sk2/b06.png` | 1600×900 |

All SVGs ≤ 600 lines (target) and ≤ 1000 (hard cap), valid XML (parsed with
`xml.etree.ElementTree`), viewBox `0 0 1600 900`, zero `<text>` tags.
Palette scan of all hex values in the three SVGs: exactly
`#f3efe6`, `#1a1a1a`, `#bdb6a8`, `#2fbfa5` — no other hues.
PNGs rendered only via
`python -X utf8 .../v8/tools/svg2png.py <in.svg> <out.png>` (1600×900).

## Visual check (every PNG opened and inspected)

- **b04 — Thác vàng mã Tam Giới:** Linh visible tumbling along the diagonal
  coin/joss-paper stream, bob streaming upward, white T-shirt, dark jeans,
  crossbody bag with the `#2fbfa5` turtle shell glinting at her hip (teal
  appears only on the shell + its glow gradient). Swirling vortex upper-left
  pours the stream to lower-right. Phượng Hoàng silhouette (long tail
  plumes, raised wing, crest) soars across the pale full moon upper-right.
- **b05 — Phục kích Mỏ Kim Tiền:** Linh (`mid`, face/bob crisp) crouches
  coiled beside the huge spoked cart wheel, foreground left, teal shell
  glowing in her crossbody bag, ready to sprint right. Iron chain whips in
  a bold arc from the barred cage (prisoner gripping it) to two masked
  bandits knocked back at right. Background: mine watchtowers, heaped
  money sacks, trống đồng drum on its stand at the mine gate (star
  tympanum, zigzag bands, side handles), forest edge far right.
- **b06 — Đèn lồng Chú Cuội:** Chú Cuội walks center-left (nón lá slung on
  his back, axe over his shoulder, raised hand holding the paper lantern
  up to greet Linh) beside Linh (`mid`, hand on her crossbody bag strap,
  teal shell glinting in her bag). Hanging aerial
  roots of the giant banyan frame the top; enormous pale moon at right
  cradles Chị Hằng with flowing silk ribbons and wide sleeves.

Teal rule: `#2fbfa5` used only for the turtle shell (and the shared
`tealGlow` gradient) in b04–b06, per `sketch-style.md` §2. Linh matches
`linh_sheet.png` in all three (chin-length bob parted left, white
short-sleeve T-shirt, dark jeans, black flats, left-shoulder-to-right-hip
crossbody bag). Mythical figures do not overlap Linh's face in any frame.

## Self-fixes made after inspecting renders (4 rounds)

1. **Round 1 → 2:** b04 Linh enlarged and re-posed (was a small rotated
   blob); vortex redrawn as a true spiral, then as broken concentric arcs;
   Phượng Hoàng tail plumes separated into tapered ribbons. b05 watchtower
   roof math bug fixed (floating chevron), sacks grounded at the horizon,
   cart cover made solid so background lines no longer show through, drum
   given a stand and grounded between gate posts, bandit heads/necks
   connected, chain links oriented by arc tangent. b06 banyan roots given
   irregular lengths/sway, Cuội legs/hat/axe and Linh's raised lantern
   rebuilt, Chị Hằng ribbons thinned.
2. **Round 2 → 3:** b04 Linh re-posed at 48° so her tilted face stays
   readable while tumbling; b05 Linh rebuilt as a true low crouch (low
   hips, wide bent knees, leaning torso) instead of standing; drum
   reshaped to a waisted profile with handles; b06 branch thinned from a
   solid black bar, trunk slab removed, bush ovals replaced.
3. **Round 3 → 4:** removed b04's bookmark-like gate pillars and innermost
   vortex ring, replaced long hair whisker lines with a streaming hair
   tuft; removed b05's UFO-like cloud discs (kept stars/smoke/birds),
   added watchtower cross-braces, shifted trees/bandits out of the drum;
   b06 leaf clusters moved to the top corners, roots irregularised with
   gaps and shortened over the moon, bush "ponds" replaced with half-dome
   mounds on the horizon, firefly dots replaced with falling leaves,
   Cuội's axe blade made a solid ink fan and his hat reshaped as a cone
   profile slung on his back.

4. **Round 5 (caption fix from t1j6):** the lantern moved from Linh's raised
   hand to Chú Cuội's raised (pointing) hand, hanging between the two
   figures at head height; Linh's right hand now grips her crossbody bag
   strap just above the teal shell. `b06.svg`/`b06.png` re-rendered and
   re-inspected.

## Verification command

```
python -X utf8 C:/Users/tukum/AppData/Local/Temp/opencode/check_v8sk2.py
b04: svg_lines=101 valid_xml=yes text_tags=0 palette_ok=True
b05: svg_lines=203 valid_xml=yes text_tags=0 palette_ok=True
b06: svg_lines=172 valid_xml=yes text_tags=0 palette_ok=True
all PNGs (1600, 900)
```
