# Brief v11re: re-time v11 so the extra 30 s goes to the action scenes

Project root: `C:/Users/tukum/Downloads/motion-bits`

## Goal
Restructure `productions/tuong-gioi-storyboard/v11/beats-v11.json`, `STORY.md`, the sketches and the page to the new beat map in `plans/2026-12-11-tg-v11-workflow.md` section 4 (read it first; it is FIXED), until `python -X utf8 productions/tuong-gioi-storyboard/v11/tools/lint_beats.py` prints `OK 14 beats 90.0 s`.

## Why
User rule: the 30 s added over v8 goes only to the action scenes, Sơn Tinh – Thủy Tinh first (animation, visuals, time). Non-action beats return to their v8 lengths; Thạch Sanh = 14 s over 2 beats; Sơn – Thủy = 26 s over 4 beats. The current file spreads the time over every beat.

## Tasks
1. **beats-v11.json** (keep everything that is still right; all v11 rules R1-R11 and the lint fields still apply):
   - Drop the old b03 "Rơi xuống hồ". Old b02 absorbs the pull into the dark at its end (7 s, `end_frame_delta_en` = Linh drawn down into black water by the glowing beads).
   - Renumber: old b04 → b03 (7 s), old b05 → b04 (4 s), old b06 → b05 (5 s), old b07 → b06 (6 s), old b08 → b07 "Thạch Sanh: nhát rìu" (8 s: wind-up, axe strike into Chằn Tinh's fire, recoil), NEW b08 "Thạch Sanh: Chằn Tinh gục" (6 s: the monster collapses in fire and smoke, the cave mouth caves in, Linh runs through with the shell lighting the way), b09 "Sơn Tinh dựng núi" becomes a **Veo** beat (6 s: the ground lifts, mountains rise, Linh thrown off balance; delete `painting_prompt_en`), b10 8 s (`chain_from`: b09 last frame), b11 8 s (`chain_from`: b10 last frame, full 8 s clash), b11r 4 s, old b12 + old b13 merged into b12 "Mở ấn Cây Đa + Thần Kim Quy thức tỉnh" (8 s, one take; `music_note` says the score cuts out at the eye opening, SFX carry it), old b14 → b13 card (7 s).
   - Sơn – Thủy beats (b09, b10, b11, b11r) get the richest motion: every phase names at least two moving elements (rock, water, lightning, debris, rain) plus Linh, and `use_range_s` keeps the full action. Linh height ≥ 15 % in b09-b11.
   - Update `start` values, `credit_summary` (13 Veo = 130 cr + 20 reserve, reserve to Sơn – Thủy retakes first; pilot = b07 + b11), `lullaby.states` keys (b01-b13 + b11r), `sfx`, `music_note` per the workflow table. Move the act-3 downbeat to b07.
2. **Run the lint** and fix until OK.
3. **STORY.md**: rewrite the table to 14 rows and add one line under it: "30 s thêm so với v8 dành cho cảnh hành động: Thạch Sanh 5 → 14 s, Sơn Tinh – Thủy Tinh 5 → 26 s (ưu tiên)". ≤ 80 lines.
4. **Sketches** in `v11/sketches/` (style: `v11/sketch-style.md`): rename files to the new ids (old b04.svg → b03.svg, … old b14.svg → b13.svg) and delete the dropped ones so exactly these 14 exist: b01-b13 + b11r. Draw NEW b08.svg; redraw b09.svg as a Veo beat (add `end-inset`); redraw b12.svg for the merged beat (seal + opening eye in the inset). Re-check every renamed sketch still matches its beat's staging; fix if not. Validate XML and required groups (`linh`, `action` except b13, `end-inset` on Veo beats).
5. **Page**: update `v11/build_page.py` (acts: Act 1 b01-b03, Act 2 b04-b06, Act 3 Thạch Sanh b07-b08, Act 4 Sơn – Thủy b09-b11r, Act 5 b12-b13; PILOT tags on b07 and b11; stat tiles 14 nhịp / 90 s / 13 take Veo / 150 cr / 80 BPM; add a stat tile "Hành động 40 s" with sub-label "Thạch Sanh 14 · Sơn–Thủy 26") and keep the `<meta name="claude:search"...>` tag right after `<title>` (copy it from the current index.html). Run it, then `python -X utf8 C:/Users/tukum/.claude/skills/verify/scripts/shot.py productions/tuong-gioi-storyboard/v11/index.html` and fix any flag.

## Constraints
Write only inside `productions/tuong-gioi-storyboard/v11/` (not `tools/lint_beats.py`, not `briefs/`). No browser, no Flow, no images other than SVG.

## Done when
1. Lint prints `OK 14 beats 90.0 s`.
2. Exactly 14 SVGs, all parse, required groups present.
3. index.html has 14 `<article` cards, every `<img` file exists, the claude:search meta is present, shot.py clean.

## Report-back (mandatory last action)
`hc send t1m0 "v11re finished: lint OK 14 beats 90.0 s; 14 SVGs; page rebuilt; shot.py PNGs at <paths>"`
