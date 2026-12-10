# Lane Brief: v8sk3 — Ink SVG Sketches b07, b08, b09

Project root: `C:/Users/tukum/Downloads/motion-bits`

## Goal
Draw 3 clean Vietnamese ink-line storyboard SVG sketches (`b07.svg`, `b08.svg`, `b09.svg`) covering the Act II–III escalation and emotional climax (Hang Chằn Tinh → Sơn Tinh vs Thủy Tinh → Unsealing Thần Kim Quy at Cây Đa Lớn), render each to PNG with `svg2png.py`, inspect every PNG, and log your checks in `NOTES.md`.

## Why
In the old board, Thạch Sanh (`b09a`) and Sơn Tinh – Thủy Tinh (`b09b`) dropped Linh completely. Here Linh is unmistakably present in every beat—slipping past legends in `b07`–`b08`, then standing large and heroic at the seal in `b09` with her grandmother's memory reflecting in her moment of truth.

## Read first
- `productions/tuong-gioi-storyboard/v8/beats-v8.json` (entries `b07`, `b08`, `b09`)
- `productions/tuong-gioi-storyboard/v8/sketch-style.md` (mandatory palette, `<defs>`, canonical Linh + shell `<g>` snippets, teal rule, `svg2png.py` command)
- `productions/tuong-gioi-storyboard/v7/lanes/v7bible/linh_sheet.png` (Linh's visual reference)

## Deliverables (your disjoint write paths ONLY)
- `productions/tuong-gioi-storyboard/v8/sketches/b07.svg`
- `productions/tuong-gioi-storyboard/v8/sketches/b08.svg`
- `productions/tuong-gioi-storyboard/v8/sketches/b09.svg`
- `productions/tuong-gioi-storyboard/v8/lanes/v8sk3/b07.png`
- `productions/tuong-gioi-storyboard/v8/lanes/v8sk3/b08.png`
- `productions/tuong-gioi-storyboard/v8/lanes/v8sk3/b09.png`
- `productions/tuong-gioi-storyboard/v8/lanes/v8sk3/NOTES.md`

## Shot specifics
- **`b07.svg` — Ải hang Chằn Tinh:** Dramatic low-angle cave clash. Center-upper: bare-chested **Thạch Sanh** (loincloth, headband, raised axe) leaping diagonally into a giant coiled many-armed python demon (**Chằn Tinh**) occupying the right half of the cave. Lower-right behind a jagged stalagmite pillar: the sharp, calculating silhouette of **Lý Thông** peering out. Foreground lower-left (clearly separated from the clutter): **Linh** (`small` scale, bright white T-shirt, bob, dark jeans, crossbody bag glowing `#2fbfa5`) ducking low and sprinting along the rock ledge toward the exit.
- **`b08.svg` — Sơn – Thủy chia cõi:** Epic split-diagonal elemental clash. Left half: towering **Sơn Tinh** raising jagged ink mountain crags with lifted arms. Right half: **Thủy Tinh** surging atop a colossal curling tidal wave shaped with sea-dragon crests crashing inward. Lower-center gap on a narrow cracking stone ridge between peak and wave: tiny but crisp **Linh** (`small` scale, bob flying back, white T-shirt, dark jeans) sprinting forward holding the **turtle shell** outstretched ahead of her, casting a clear `#2fbfa5` guiding beam through the spray.
- **`b09.svg` — Mở ấn Cây Đa Lớn:** Sacred, emotional Act III climax. Framing both edges: thick cathedral-like aerial roots of the Great Banyan (**Cây Đa Lớn**). Foreground center-left: **Linh** (`large` scale, clear three-quarter face with bob, expressive eyes, **one delicate tear on her cheek**, white T-shirt, crossbody strap) raising the carved **turtle shell** high with both hands. A bold `#2fbfa5` luminous ring expands from the shell, igniting and burning away hanging paper talismans wrapped around the colossal sleeping head of **Thần Kim Quy** on the right—whose ancient eye opens wide with a `#2fbfa5` glow. Softly inside the upper curve of the glowing ring (in delicate `#bdb6a8` wash), a faint ghostly silhouette of **Bà** waving gently from home.

## Constraints
- ViewBox `0 0 1600 900`, paper rect `#f3efe6`, ink `#1a1a1a` (stroke widths `4.5 / 2.5 / 1.2`), grey wash `#bdb6a8`, single `#2fbfa5` teal per `sketch-style.md`.
- Zero `<text>` tags inside `b07`–`b09`.
- Keep every SVG file `≤ 600` lines (hard limit `≤ 1000`).
- Render PNGs ONLY via:
  `python -X utf8 C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/v8/tools/svg2png.py <in.svg> <out.png>`
- Do not edit any file outside your Deliverables list. Do not use a browser or paid tools. Do not commit.

## Out of scope
Beats `b01`–`b06`, `b10`, HTML pages, `beats-v8.json`, video/audio.

## Done when
All 3 SVGs and 3 PNGs exist, every SVG is `≤ 1000` lines and valid XML, you have visually checked all 3 PNGs (confirming Linh visible + readable in all three, mythical figures unmistakable, teal rule exact), and `v8/lanes/v8sk3/NOTES.md` records line counts, PNG dimensions, and any self-fix made.

## Last action
Run without `--wait`:
```powershell
hc send t1j6 'v8sk3 finished: ok, b07-b09 svg+png ready, productions/tuong-gioi-storyboard/v8/lanes/v8sk3/NOTES.md'
```
