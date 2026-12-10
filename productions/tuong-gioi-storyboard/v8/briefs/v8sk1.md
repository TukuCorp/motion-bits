# Lane Brief: v8sk1 — Ink SVG Sketches b01, b02, b03

Project root: `C:/Users/tukum/Downloads/motion-bits`

## Goal
Draw 3 clean Vietnamese ink-line storyboard SVG sketches (`b01.svg`, `b02.svg`, `b03.svg`) covering Act I (childhood promise → death-anniversary heartbreak → Thanh Giang Turtle Clan), render each to PNG with `svg2png.py`, inspect every PNG, and log your checks in `NOTES.md`.

## Why
These three beats establish Linh, her grandmother's bedtime promise about Mỵ Châu, the jade-beads token ignition, and the exact moment the Turtle Clan hands her the carved turtle shell (fixing v4–v7's broken order).

## Read first
- `productions/tuong-gioi-storyboard/v8/beats-v8.json` (entries `b01`, `b02`, `b03`)
- `productions/tuong-gioi-storyboard/v8/sketch-style.md` (mandatory palette, `<defs>`, canonical Linh + shell `<g>` snippets, teal rule, `svg2png.py` command)
- `productions/tuong-gioi-storyboard/v7/lanes/v7bible/linh_sheet.png` (Linh's visual reference)

## Deliverables (your disjoint write paths ONLY)
- `productions/tuong-gioi-storyboard/v8/sketches/b01.svg`
- `productions/tuong-gioi-storyboard/v8/sketches/b02.svg`
- `productions/tuong-gioi-storyboard/v8/sketches/b03.svg`
- `productions/tuong-gioi-storyboard/v8/lanes/v8sk1/b01.png`
- `productions/tuong-gioi-storyboard/v8/lanes/v8sk1/b02.png`
- `productions/tuong-gioi-storyboard/v8/lanes/v8sk1/b03.png`
- `productions/tuong-gioi-storyboard/v8/lanes/v8sk1/NOTES.md`

## Shot specifics
- **`b01.svg` — Lời hứa trong màn:** Inside mosquito net (`#bdb6a8` translucent cloth drapes + oil lamp). Foreground left: elderly thin grandmother (grey bun) + 5-year-old Linh (`mid` scale, bob haircut, no bag, no shell) raising a small hand in promise. Right net wall: crisp ink shadow-play of **Mỵ Châu** dropping white goose feathers and **An Dương Vương** aiming the crossbow. **ZERO `#2fbfa5` teal in `b01`.**
- **`b02.svg` — Đêm giỗ vỡ lễ:** Close-medium frame. Foreground right: 15-year-old Linh (`large` scale: chin-length bob parted left, white T-shirt, dark jeans, **NO bag / NO turtle shell yet**) kneeling beside a cracked ceramic offering plate, holding **Bà's jade bead necklace** glowing `#2fbfa5` teal near her chest as she looks resolutely toward the open doorway. Background left: wooden ancestor altar, framed portrait of Bà, incense smoke curling into two faint drifting goose feathers toward the dark night lake outside.
- **`b03.svg` — Tộc Rùa xứ Thanh Giang:** Low-angle epic scale contrast. Foreground left: Linh (`small` scale, bob, white T-shirt, dark jeans, empty crossbody bag on hip) on a misty riverbank reaching both hands up. Center & right: colossal mossy ancient **Turtle Elder** towering like a hill, lowering its massive head to place the glowing `#2fbfa5` **carved turtle shell** into Linh's hands (subtle `#2fbfa5` glint in the elder's eye), with two more giant turtle silhouettes looming behind in `#bdb6a8` mist.

## Constraints
- ViewBox `0 0 1600 900`, paper rect `#f3efe6`, ink `#1a1a1a` (stroke widths `4.5 / 2.5 / 1.2`), grey wash `#bdb6a8`, single `#2fbfa5` teal per `sketch-style.md`.
- Zero `<text>` tags inside `b01`–`b03`.
- Keep every SVG file `≤ 600` lines (hard limit `≤ 1000`).
- Render PNGs ONLY via:
  `python -X utf8 C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/v8/tools/svg2png.py <in.svg> <out.png>`
- Do not edit any file outside your Deliverables list. Do not use a browser or paid tools. Do not commit.

## Out of scope
Beats `b04`–`b10`, HTML pages, `beats-v8.json`, video/audio.

## Done when
All 3 SVGs and 3 PNGs exist, every SVG is `≤ 1000` lines and valid XML, you have visually checked all 3 PNGs (confirming Linh visible + readable, mythical figure(s) clear, teal rule exact), and `v8/lanes/v8sk1/NOTES.md` records line counts, PNG dimensions, and any self-fix made.

## Last action
Run without `--wait`:
```powershell
hc send t1j6 'v8sk1 finished: ok, b01-b03 svg+png ready, productions/tuong-gioi-storyboard/v8/lanes/v8sk1/NOTES.md'
```
