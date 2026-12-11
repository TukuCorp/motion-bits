# Brief v10story: v8 narrative extended to 90 s, painterly-torchlight look

Project root: `C:/Users/tukum/Downloads/motion-bits`

## Goal
Write `productions/tuong-gioi-storyboard/v10/beats-v10.json` and `productions/tuong-gioi-storyboard/v10/STORY.md`: a 90.0 s, 13-beat beat sheet that is **the same story as v8** (Spine A: Chiếc Mai Rùa Dẫn Lối), extended from 60 s to 90 s, with the VISUAL LOOK of the reference teardown instead of v8's thủy mặc ink-wash.

## Why
The user rejected the earlier v9 draft (an invented "Part 2"). They want v8's narrative, same chain of events, just longer, restyled. Read first, in this order:
1. `productions/tuong-gioi-storyboard/v8/STORY.md` and `v8/beats-v8.json` (the story, Linh spec, `#2fbfa5` token arc, scale ladder, order of props; KEEP all of it)
2. `teardown/quang-trung/LOOK.md` (the new look and motion grammar)
3. `productions/tuong-gioi-storyboard/v9/beats-v9.json` (ONLY for the JSON field format and how `image_prompt_en`, `camera`, `layers`, `veo_motion_prompt` were written; do NOT reuse its story)

## Beat map (FIXED; fill in the detail, keep the v8 content of each beat)
| v10 | dur | from v8 | route |
|---|---:|---|---|
| b01 Lời hứa trong màn | 7 | b01 | parallax |
| b02 Đêm giỗ vỡ lễ | 7 | b02 | parallax (incense smoke, lamp flicker) |
| b03 Rơi xuống hồ | 6 | NEW bridge: jade beads pull Linh to the lake, she falls in | veo (splash, ripples, beads glow) |
| b04 Tộc Rùa xứ Thanh Giang | 8 | b03 | parallax (fog banks; name tag Cụ Rùa) |
| b05 Thác vàng mã Tam Giới | 6 | b04 | veo (paper-money waterfall, smoke) |
| b06 Phục kích Mỏ Kim Tiền | 7 | b05 | veo (iron chains whip, coin sacks burst) |
| b07 Đèn lồng Chú Cuội | 8 | b06 | parallax (lantern tableau; name tag Chú Cuội) |
| b08 Ải hang Chằn Tinh | 7 | b07 | veo (axe strike, fire and smoke) |
| b09 Núi Sơn Tinh | 6 | first half of v8 b08 | parallax + lightning flicker (name tag Sơn Tinh) |
| b10 Sóng Thủy Tinh | 7 | second half of v8 b08 | veo (huge water wave, storm; name tag Thủy Tinh) |
| b11 Mở ấn Cây Đa Lớn | 8 | b09 first half | veo (talisman burns, embers, jade light) |
| b12 Thần Kim Quy thức tỉnh | 5 | b09 second half | veo (eye opens, jade shockwave "explosion") |
| b13 Thẻ thơ + 想界 | 8 | b10 | fx_overlay (verse card on near-black; the poster is now a black card with the 4-line verse area and the 想界 title area; no ink-wash) |

Veo beats = 7 (b03 b05 b06 b08 b10 b11 b12): 70 cr first takes + 20 cr retake reserve, state it in STORY.md.

## Look rules (from the reference teardown)
- Painterly semi-realistic matte painting, visible brush texture. NOT ink wash, no paper-white `#f3efe6` background, no black ink outlines.
- Interiors: near-black room, ONE warm torch/lamp pool, rim-lit faces, heavy vignette. Exteriors: cold fog teal/grey. Climax (b06, b08, b11, b12): salmon/orange fire palette. b13: pure black with white serif verse card.
- Keep the `#2fbfa5` jade token arc exactly as in v8 (absent in b01, beads in b02, shell b03 to b10, ring/eye b11-b12, axis to 想界 in b13).
- Linh visible in 13/13 (small or silhouette is fine). Linh is 5 years old in b01 only.
- First appearance of Cụ Rùa, Chú Cuội, Thạch Sanh, Sơn Tinh, Thủy Tinh, Thần Kim Quy: a glowing calligraphic name tag (`name_tag` field).
- Elemental FX are the showpieces (fire, water, smoke, explosion, lightning): give each Veo beat a concrete elemental action.

## Fields per beat (JSON, same as v9 format)
`id`, `start` (cumulative), `dur`, `v8_source`, `title_vi`, `caption_vi` (one natural Vietnamese line, may reuse v8 text), `link`, `linh`, `image_prompt_en` (painterly, say light direction and palette, no text in image), `route`, `camera`, `layers`, `motion_notes`, `name_tag`, `veo_motion_prompt` (only if route=veo; one 8 s sentence; frames-only, never mention @Linh), `elemental` (list, e.g. ["water","smoke"]). Top-level keys: `version`, `title` (keep v8 title), `total_dur_s`, `palette` (painterly hex list incl. `#2fbfa5`), `linh_spec` (copy v8), `beats`.

## Out of scope
Images, video, audio, subtitle text, publishing, editing v7/v8/v9 folders. No Flow, no browser.

## Done when
1. `python -X utf8 -c "import json;b=json.load(open('productions/tuong-gioi-storyboard/v10/beats-v10.json',encoding='utf-8'));print(len(b['beats']),sum(x['dur'] for x in b['beats']))"` prints `13 90.0`.
2. Every field present on every beat; 7 beats with `route: "veo"`; Linh in 13/13.
3. `STORY.md` (<= 70 lines, Vietnamese story text): spine paragraph, 13-beat table (id, time, dur, title, v8 source, route, elemental), one short paragraph "why the chain still makes sense".

## Report-back (mandatory last action)
`hc send t1m0 "v10story finished: beats-v10.json + STORY.md written; check printed 13 90.0"`
