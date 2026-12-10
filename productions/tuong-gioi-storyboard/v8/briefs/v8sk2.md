# Lane Brief: v8sk2 — Ink SVG Sketches b04, b05, b06

Project root: `C:/Users/tukum/Downloads/motion-bits`

## Goal
Draw 3 clean Vietnamese ink-line storyboard SVG sketches (`b04.svg`, `b05.svg`, `b06.svg`) covering Act II's entry into Tưởng Giới (Cổng Tam Giới fall → Mỏ Kim Tiền ambush → Chú Cuội & Chị Hằng under the moon), render each to PNG with `svg2png.py`, inspect every PNG, and log your checks in `NOTES.md`.

## Why
These beats show Linh actively carrying the carved turtle shell from Thanh Giang (`b03`) through the votive-money world of Tưởng Giới and finding her first true folk-tale companion (Chú Cuội).

## Read first
- `productions/tuong-gioi-storyboard/v8/beats-v8.json` (entries `b04`, `b05`, `b06`)
- `productions/tuong-gioi-storyboard/v8/sketch-style.md` (mandatory palette, `<defs>`, canonical Linh + shell `<g>` snippets, teal rule, `svg2png.py` command)
- `productions/tuong-gioi-storyboard/v7/lanes/v7bible/linh_sheet.png` (Linh's visual reference)

## Deliverables (your disjoint write paths ONLY)
- `productions/tuong-gioi-storyboard/v8/sketches/b04.svg`
- `productions/tuong-gioi-storyboard/v8/sketches/b05.svg`
- `productions/tuong-gioi-storyboard/v8/sketches/b06.svg`
- `productions/tuong-gioi-storyboard/v8/lanes/v8sk2/b04.png`
- `productions/tuong-gioi-storyboard/v8/lanes/v8sk2/b05.png`
- `productions/tuong-gioi-storyboard/v8/lanes/v8sk2/b06.png`
- `productions/tuong-gioi-storyboard/v8/lanes/v8sk2/NOTES.md`

## Shot specifics
- **`b04.svg` — Thác vàng mã Tam Giới:** High-angle vertigo shot. Swirling black-ink sky vortex opens upper-left, pouring a diagonal river of round gold-money coins and rectangular votive joss papers down to lower-right. Linh (`small` scale, bob streaming upward, white T-shirt, dark jeans, crossbody bag with `#2fbfa5` turtle shell clearly glinting) tumbles along the stream clutching her bag. Upper-right: huge pale full moon with a sweeping ink silhouette of **Phượng Hoàng** (Phoenix, long flowing tail plumes) soaring across it.
- **`b05.svg` — Phục kích Mỏ Kim Tiền:** Eye-level dynamic road action. Foreground left: Linh (`mid` scale, crisp face/bob, white T-shirt, dark jeans, crossbody bag glowing `#2fbfa5`) crouching beside a huge spoked wooden wheel of a royal money cart, coiled to sprint toward the forest edge. Center: covered iron-barred cage on the cart with a heavy **iron chain** whipping violently outward in a bold ink arc to the right, knocking back two masked bandits (băng Vàng Đen). Background (`#bdb6a8` wash): mine watchtowers, heaped money sacks, and a Dong Son bronze drum (`trống đồng`) silhouette at the mine gate.
- **`b06.svg` — Đèn lồng Chú Cuội:** Warm, atmospheric side-traveling frame beneath hanging black aerial roots of a giant banyan tree. Center-left: **Chú Cuội** (rustic folk-tale man, conical hat `nón lá` slung on back, woodcutter's axe over shoulder, pointing ahead) walking level beside **Linh** (`mid` scale, bob, white T-shirt, dark jeans, crossbody bag with `#2fbfa5` shell glinting, holding up a small paper lantern). Background right: an enormous pale full moon cradling the graceful, mist-soft silhouette of **Chị Hằng** with flowing silk ribbons.

## Constraints
- ViewBox `0 0 1600 900`, paper rect `#f3efe6`, ink `#1a1a1a` (stroke widths `4.5 / 2.5 / 1.2`), grey wash `#bdb6a8`, single `#2fbfa5` teal per `sketch-style.md`.
- Zero `<text>` tags inside `b04`–`b06`.
- Keep every SVG file `≤ 600` lines (hard limit `≤ 1000`).
- Render PNGs ONLY via:
  `python -X utf8 C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/v8/tools/svg2png.py <in.svg> <out.png>`
- Do not edit any file outside your Deliverables list. Do not use a browser or paid tools. Do not commit.

## Out of scope
Beats `b01`–`b03`, `b07`–`b10`, HTML pages, `beats-v8.json`, video/audio.

## Done when
All 3 SVGs and 3 PNGs exist, every SVG is `≤ 1000` lines and valid XML, you have visually checked all 3 PNGs (confirming Linh visible + readable with her crossbody turtle shell, mythical figure(s) clear, teal rule exact), and `v8/lanes/v8sk2/NOTES.md` records line counts, PNG dimensions, and any self-fix made.

## Last action
Run without `--wait`:
```powershell
hc send t1j6 'v8sk2 finished: ok, b04-b06 svg+png ready, productions/tuong-gioi-storyboard/v8/lanes/v8sk2/NOTES.md'
```
