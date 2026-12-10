# Lane Brief: v8post — Comic/Movie-Poster Finale SVG (b10)

Project root: `C:/Users/tukum/Downloads/motion-bits`

## Goal
Draw `b10.svg` — the theatrical comic/movie-poster finale of *Tưởng Giới – Đứa Con Trở Về* with pre-extracted Hán Nôm brush calligraphy **`想界`** + **"Tưởng Giới – Đứa Con Trở Về"** anchored dead-center, Linh surging forward at bottom-center, and the capped mythical cast arranged radially around the title (NOT a horizontal lineup). Render to PNG with `svg2png.py`, inspect the PNG at desktop and 390 px mental scale, and log checks in `NOTES.md`.

## Why
The user rejected the old board's final highlight (`site/img/ink-b09c.jpg`) because it read as a flat "Avengers assemble" horizontal lineup. This poster replaces it with a true layered theatrical key-art composition.

## Read first
- `productions/tuong-gioi-storyboard/v8/beats-v8.json` (entry `b10`)
- `productions/tuong-gioi-storyboard/v8/sketch-style.md` (mandatory palette, `<defs>`, canonical Linh + shell `<g>` snippets, teal rule, `svg2png.py` command)
- `productions/tuong-gioi-storyboard/v8/sketches/_title_paths.svg` (**pre-extracted `想界` brush paths + Vietnamese title + teal seal stamp — COPY `<g id="poster-title">...</g>` VERBATIM; do NOT download fonts or re-run fontTools!**)
- `productions/tuong-gioi-storyboard/v7/lanes/v7bible/linh_sheet.png` (Linh's visual reference)

## Deliverables (your disjoint write paths ONLY)
- `productions/tuong-gioi-storyboard/v8/sketches/b10.svg`
- `productions/tuong-gioi-storyboard/v8/lanes/v8post/b10.png`
- `productions/tuong-gioi-storyboard/v8/lanes/v8post/NOTES.md`

## Exact Radial Composition (NO horizontal shoulder-to-shoulder lineup!)
Keep a **clean pale `#f3efe6` paper negative-space halo** (`x: 520..1080`, `y: 230..570`) behind `<g id="poster-title">` so `想界` (`230 px` tall) and `Tưởng Giới – Đứa Con Trở Về` (`46 px`) read effortlessly even on a 390 px phone!

Arrange the **capped cast (Linh + 7 bold silhouettes + coin/feather sweep)** across 4 distinct depth/scale zones around the center:
1. **Center Title Lockup (`y: 245..555`, `x: 560..1095`):** Paste `<g id="poster-title">` verbatim from `_title_paths.svg` (`想界` brush paths, ink divider, `#2fbfa5` seal stamp, `Tưởng Giới – Đứa Con Trở Về` subtitle). Do NOT shrink `想界` below 200 px or subtitle below 42 px.
2. **Foreground Bottom-Center Hero (`x: 680..920`, `y: 565..900`):** **Linh** (`large` hero bust/three-quarter pose stepping forward out of ink mist: chin-length straight black bob fluttering in wind, crisp face, white T-shirt, dark jeans, crossbody strap) holding the carved **turtle shell** raised slightly in front of her chest. A radiant `#2fbfa5` teal aura threads straight upward from the shell toward the bottom of `想界`.
3. **Top Crown (`y: 10..240`):** Huge pale **Full Moon** (`#bdb6a8` subtle ring/wash) centered behind the upper title, with **Chị Hằng's** graceful silk-ribbon silhouette floating softly inside its upper-right crescent; arching dynamically across the very top edge (`y: 15..200`) is the outstretched **Phượng Hoàng** (Phoenix) with sweeping ink wings and curling tail feathers framing the upper corners.
4. **Upper Corners — Elemental Clash (colossal scale):**
   - **Upper-left (`x: 0..460`, `y: 20..360`):** **Sơn Tinh** towering amid jagged ink mountain crags, arms heaving stone peaks inward toward the title.
   - **Upper-right (`x: 1140..1600`, `y: 20..360`):** **Thủy Tinh** surging atop a curling ink-wash tidal wave and sea-dragon crest hooking inward around the right edge of the title.
5. **Mid Flanks — Guide vs. Ancient God (asymmetric mid-ground):**
   - **Mid-left (`x: 30..450`, `y: 330..610`):** Curving banyan aerial roots (**Cây Đa**) framing the left edge with **Chú Cuội** perched casually on a branch (conical hat on back, axe on shoulder), extending a small `#2fbfa5`-glinting paper lantern toward Linh.
   - **Mid-right (`x: 1120..1580`, `y: 330..630`):** Colossal mossy head and carved dome of **Thần Kim Quy** emerging from mist and trailing banyan roots/sparks, one calm `#2fbfa5` glowing eye angled down toward Linh.
6. **Lower Corners — Kinetic Action & Origin Memory:**
   - **Lower-left (`x: 20..520`, `y: 600..890`):** Tight dynamic corner clash of **Thạch Sanh** leaping diagonally inward with raised axe against the coiled fangs of **Chằn Tinh** erupting from dark ink smoke.
   - **Lower-right (`x: 1080..1580`, `y: 610..890`):** Sweeping diagonal ribbon of round **votive coins & joss paper** (`tín lực`) plus 4–5 drifting white **Mỵ Châu goose feathers** curving gracefully inward toward Linh's right shoulder.

## Constraints
- ViewBox `0 0 1600 900`, paper rect `#f3efe6`, ink `#1a1a1a` (stroke widths `4.5 / 2.5 / 1.2`), grey wash `#bdb6a8`, single `#2fbfa5` teal accent.
- Do NOT download fonts or edit `_title_paths.svg`; copy its `<g id="poster-title">` into `b10.svg` verbatim.
- Keep `b10.svg` **≤ 900 lines** (hard cap `≤ 1000` lines).
- Render PNG ONLY via:
  `python -X utf8 C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/v8/tools/svg2png.py C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/v8/sketches/b10.svg C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/v8/lanes/v8post/b10.png`
- Do not edit any file outside your Deliverables list. Do not use a browser or paid tools. Do not commit.

## Out of scope
Beats `b01`–`b09`, HTML pages, `beats-v8.json`, font downloads, video/audio.

## Done when
`b10.svg` and `b10.png` exist, `b10.svg` is `≤ 1000` lines and valid XML, you have visually inspected `b10.png` (confirming `想界` + `Tưởng Giới – Đứa Con Trở Về` completely unobstructed in center, Linh sharp at bottom-center, radial poster layout with zero horizontal lineup, all 7 mythical silhouettes readable), and `v8/lanes/v8post/NOTES.md` records line count, PNG dimensions, and any self-fix made.

## Last action
Run without `--wait`:
```powershell
hc send t1j6 'v8post finished: ok, b10 poster svg+png ready, productions/tuong-gioi-storyboard/v8/lanes/v8post/NOTES.md'
```
