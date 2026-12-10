# Sketch Style Guide — Tưởng Giới v8 (SVG Ink Line)

All 10 beat sketches (`b01.svg`–`b10.svg`) share one clean Vietnamese ink-line-on-paper storyboard look so the four parallel lanes read as one artist's hand.

## 1. Canvas, Palette & Line Hierarchy

- **Canvas:** `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900">`
- **File size:** keep every `.svg` clean and **≤ 600 lines** (hard cap `≤ 1000` lines).
- **Exact 4-color palette (no other hues):**
  - Paper ground: `#f3efe6` (always `<rect width="1600" height="900" fill="#f3efe6"/>` as the first element)
  - Ink black: `#1a1a1a` (all linework, silhouettes, hair fills, shadows)
  - Wash grey: `#bdb6a8` (at `opacity="0.22"` to `0.55"` for mist layers, distant silhouettes, oil-lamp glow, jeans shading, moon wash)
  - Token teal: `#2fbfa5` (ONE accent color only; see Teal Rule below)
- **3 ink stroke widths (`stroke-linecap="round" stroke-linejoin="round"`):**
  - `4.5` px — primary character silhouettes, foreground hero contours, framing banyan/rock outlines
  - `2.5` px — clothing folds, facial features, props, mid-ground figures
  - `1.2` px — fine hair strands, shell hexagonal carvings, incense wisps, speed lines, background hatching
- **No text inside beat sketches `b01`–`b09`.** Only `b10.svg` (poster finale) contains the title lockup (`想界` + `Tưởng Giới – Đứa Con Trở Về` from `v8/sketches/_title_paths.svg`).

## 2. The `#2fbfa5` Teal Rule (Returning-Token Thread)

- **`b01`:** **NO teal at all** (warm monochrome ink + grey wash only).
- **`b02`:** Teal on **Bà's jade beads** in Linh's hands + faint glow on her chin (no turtle shell yet!).
- **`b03`–`b08`:** Teal on the **carved turtle shell** (handed to Linh in `b03`, peeking from her crossbody bag in `b04`–`b07`, held forward as a compass beam in `b08`; plus a soft eye glint on the Turtle Elders in `b03`).
- **`b09`:** Teal on the **raised turtle shell**, expanding **seal-breaking ring**, and **Thần Kim Quy's awakening eye**.
- **`b10` (Poster):** Teal on **Linh's raised shell**, vertical **aura thread** up toward `想界`, **Kim Quy's eye**, Cuội's tiny lantern glint, and the small **seal stamp**.

## 3. Shared `<defs>` Block (copy verbatim into every SVG)

```xml
<defs>
  <radialGradient id="tealGlow" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="#2fbfa5" stop-opacity="0.55"/>
    <stop offset="55%" stop-color="#2fbfa5" stop-opacity="0.18"/>
    <stop offset="100%" stop-color="#2fbfa5" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="mistGrad" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#bdb6a8" stop-opacity="0"/>
    <stop offset="100%" stop-color="#bdb6a8" stop-opacity="0.45"/>
  </linearGradient>
</defs>
```

## 4. Canonical Linh & Turtle Shell `<g>` Snippets (matching `linh_sheet.png`)

Linh must ALWAYS be visually recognizable: **chin-length straight black bob parted slightly left**, **white short-sleeve T-shirt** (`fill="#f3efe6"` with `#1a1a1a` outline), **dark jeans** (`fill="#2b2d30"` or ink-hatched dark grey with cuffed hems), **black flat shoes**, and (from `b03` onward) **plain cloth crossbody bag** worn left-shoulder to right-hip holding the **bowl-sized carved turtle shell** (`#2fbfa5`).

Translate/scale/pose these canonical `<g>` templates (flip horizontally with `scale(-1,1)` when needed, adjust arms/legs for the beat's action):

### A. Canonical Carved Turtle Shell (`shell-token`, origin centered ~80×60)
```xml
<g id="shell-token">
  <circle cx="0" cy="0" r="56" fill="url(#tealGlow)"/>
  <ellipse cx="0" cy="2" rx="34" ry="25" fill="#2fbfa5" fill-opacity="0.28" stroke="#1a1a1a" stroke-width="3.2"/>
  <path d="M-32 4 Q0 -26 32 4 Q0 16 -32 4 Z" fill="#f3efe6" fill-opacity="0.55" stroke="#1a1a1a" stroke-width="2.5"/>
  <!-- Carved hexagonal pattern in teal + ink -->
  <polygon points="-10,-8 10,-8 16,2 10,12 -10,12 -16,2" fill="none" stroke="#2fbfa5" stroke-width="2"/>
  <path d="M-10,-8 L-22,-14 M10,-8 L22,-14 M16,2 L31,3 M-16,2 L-31,3 M-10,12 L-18,20 M10,12 L18,20" stroke="#1a1a1a" stroke-width="1.3" stroke-linecap="round"/>
</g>
```

### B. Linh — `small` full-figure (~140 px tall, e.g. `b03`, `b04`, `b07`, `b08`)
```xml
<g id="linh-small" stroke="#1a1a1a" stroke-linecap="round" stroke-linejoin="round">
  <!-- Hair bob back + front parted slightly left -->
  <path d="M-18,-108 C-24,-130 22,-132 19,-106 L22,-84 Q12,-80 6,-86 L-10,-86 Q-18,-80 -22,-86 Z" fill="#1a1a1a" stroke-width="2.5"/>
  <ellipse cx="0" cy="-102" rx="12" ry="14" fill="#f3efe6" stroke-width="2.5"/>
  <path d="M-11,-112 Q-2,-104 11,-109" fill="none" stroke-width="2.2"/>
  <!-- White T-shirt -->
  <path d="M-14,-86 L14,-86 L20,-66 L12,-63 L11,-42 L-11,-42 L-12,-63 L-20,-66 Z" fill="#f3efe6" stroke-width="3"/>
  <!-- Dark jeans + black flats -->
  <path d="M-11,-42 L11,-42 L13,-4 L4,-4 L0,-26 L-4,-4 L-13,-4 Z" fill="#2f3134" stroke-width="3"/>
  <ellipse cx="-9" cy="0" rx="7" ry="3.5" fill="#1a1a1a"/>
  <ellipse cx="9" cy="0" rx="7" ry="3.5" fill="#1a1a1a"/>
  <!-- Crossbody strap + bag with teal shell peeking (b03+ only) -->
  <path d="M-10,-85 L14,-44" fill="none" stroke-width="3"/>
  <path d="M7,-46 Q20,-46 21,-32 Q20,-20 9,-22 Q3,-34 7,-46 Z" fill="#bdb6a8" stroke-width="2.2"/>
  <ellipse cx="14" cy="-42" rx="7" ry="5" fill="#2fbfa5" stroke-width="1.6"/>
</g>
```

### C. Linh — `mid` three-quarter/full figure (~290 px tall, e.g. `b01` scaled smaller for 5yo, `b05`, `b06`)
```xml
<g id="linh-mid" stroke="#1a1a1a" stroke-linecap="round" stroke-linejoin="round">
  <!-- Hair bob (chin-length, parted left) -->
  <path d="M-34,-226 C-42,-268 42,-270 38,-222 L42,-178 Q24,-172 16,-184 L-18,-184 Q-28,-172 -42,-180 Z" fill="#1a1a1a" stroke-width="4"/>
  <!-- Face -->
  <path d="M-22,-220 C-22,-196 -12,-182 0,-182 C12,-182 22,-196 22,-220 C22,-242 -22,-242 -22,-220 Z" fill="#f3efe6" stroke-width="3"/>
  <!-- Bangs + eyes + gentle brow -->
  <path d="M-23,-228 Q-8,-214 6,-222 Q16,-216 24,-226 L24,-242 Q0,-254 -23,-240 Z" fill="#1a1a1a"/>
  <circle cx="-8" cy="-208" r="2.6" fill="#1a1a1a"/><circle cx="9" cy="-208" r="2.6" fill="#1a1a1a"/>
  <path d="M-5,-193 Q0,-190 5,-193" fill="none" stroke-width="2"/>
  <!-- Neck + White T-shirt -->
  <rect x="-7" y="-184" width="14" height="16" fill="#f3efe6" stroke-width="2.5"/>
  <path d="M-28,-168 Q0,-176 28,-168 L44,-130 L26,-124 L22,-142 L20,-86 L-20,-86 L-22,-142 L-26,-124 L-44,-130 Z" fill="#f3efe6" stroke-width="4"/>
  <!-- Dark jeans + cuffed hems + black flats -->
  <path d="M-20,-86 L20,-86 L25,-8 L7,-8 L0,-56 L-7,-8 L-25,-8 Z" fill="#2f3134" stroke-width="4"/>
  <path d="M-24,-16 L-7,-16 M7,-16 L24,-16" stroke="#f3efe6" stroke-width="2"/>
  <ellipse cx="-16" cy="0" rx="12" ry="5.5" fill="#1a1a1a"/>
  <ellipse cx="16" cy="0" rx="12" ry="5.5" fill="#1a1a1a"/>
  <!-- Crossbody bag + glowing turtle shell (b03+ only) -->
  <path d="M-19,-168 L26,-88" fill="none" stroke="#bdb6a8" stroke-width="7"/>
  <path d="M-19,-168 L26,-88" fill="none" stroke="#1a1a1a" stroke-width="2.2"/>
  <circle cx="30" cy="-76" r="30" fill="url(#tealGlow)"/>
  <path d="M16,-90 Q38,-90 41,-64 Q38,-44 18,-48 Q8,-68 16,-90 Z" fill="#bdb6a8" stroke-width="3"/>
  <ellipse cx="29" cy="-84" rx="12" ry="8" fill="#2fbfa5" fill-opacity="0.7" stroke-width="2"/>
</g>
```

### D. Linh — `large` hero bust / three-quarter foreground (~340–420 px tall, e.g. `b02`, `b09`, `b10`)
Scale `linh-mid` by `1.4`–`1.6`, crop cleanly at hip/waist when framed close, add clear collarbones, T-shirt crease lines (`1.2` px), hair-strand highlight strokes (`#f3efe6` `1.2` px inside the black bob), expressive eyes/brows, and detailed hands holding the jade beads (`b02`) or raised carved turtle shell (`b09`, `b10`).

## 5. Mandatory PNG Render & Self-Check Command (all 4 lanes)

Do **not** call `resvg`, `inkscape`, `magick`, or bare `curl`. Render every SVG to PNG with the shared `cairosvg` helper:

```powershell
python -X utf8 C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/v8/tools/svg2png.py <in.svg> <out.png>
```

Open every generated PNG and verify:
1. Linh is clearly visible and matches `linh_sheet.png` (bob, white T-shirt, dark jeans, crossbody bag + shell from `b03+`).
2. Mythical figure(s) read cleanly without overlapping Linh's face.
3. Exact 4-color palette only (`#f3efe6`, `#1a1a1a`, `#bdb6a8`, `#2fbfa5` per the Teal Rule).
4. Zero `<text>` inside `b01`–`b09`; `b10` title `想界` + `Tưởng Giới – Đứa Con Trở Về` crisp and unobstructed.
5. Every `.svg` file is `≤ 1000` lines.
