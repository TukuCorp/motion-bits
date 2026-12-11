# Brief v11page: v11 storyboard page

Project root: `C:/Users/tukum/Downloads/motion-bits`

## Goal
Write `productions/tuong-gioi-storyboard/v11/build_page.py` (adapted from `v10/build_page.py`) and run it to produce `productions/tuong-gioi-storyboard/v11/index.html` from `v11/beats-v11.json` + `v11/sketches/*.svg`.

## Why
The user approves the v11 storyboard on this page (often on a phone) before any credits are spent. v11 changes what a card must show: Linh's action and staging, the three Veo phases, the aftermath, and the music/SFX cue.

## Tasks
1. Copy v10 build_page.py's look (dark palette, mobile-first grid, stat tiles). Title "Storyboard v11". Acts: Act 1 b01-b04, Act 2 b05-b08, Act 3 b09-b11r, Act 4 b12-b13, Act 5 b14.
2. Routes: veo → "Veo 3.1 Lite · 10 cr" (orange), painting → "Tranh tĩnh + chớp sét · 0 cr", card → "Thẻ thơ · 0 cr". Mark b06 and b11 with a "PILOT" tag.
3. Each card: sketch, id, time range, tags, title, caption; then rows: Linh làm gì (`action_verb` + staging pos/height/facing), Những người khác (`others_motion`), Máy quay, Veo 0-2 s / 2-4 s / 4-8 s (the three motion phases), Kết cục (`end_frame_delta_en`), Âm nhạc (`music_note` + `sfx` as "t s type" list), Nối từ cảnh trước (`link`), name tag and elemental if present.
4. Stat tiles: 15 nhịp, 90 s, 13 take Veo, 150 cr trần (130 + 20 dự phòng), 80 BPM.
5. Above the cards, a short "Vì sao v11 khác v10" block with the five rows of the table in `plans/2026-12-11-tg-v11-workflow.md` section 0 (Vietnamese, one line each).
6. Run: `python -X utf8 productions/tuong-gioi-storyboard/v11/build_page.py`, then `python -X utf8 C:/Users/tukum/.claude/skills/verify/scripts/shot.py productions/tuong-gioi-storyboard/v11/index.html` and fix any overflow or off-screen flag it reports.

## Constraints
Write only `v11/build_page.py`, `v11/index.html` and the shot.py outputs. Keep build_page.py ≤ 150 lines. Escape all text with html.escape.

## Done when
1. index.html exists, has 15 `<article` cards, each `<img` points to an existing sketch file (check by script).
2. shot.py reports no overflow or off-screen control; list the PNG paths it wrote in your final message.

## Report-back (mandatory last action)
`hc send t1m0 "v11page finished: index.html 15 cards; shot.py clean; PNGs at <paths>"`
