# Brief v9story: 90 s animation-first beat sheet (Tưởng Giới, "painterly torchlight" look)

Project root: `C:/Users/tukum/Downloads/motion-bits`

## Goal
Write `productions/tuong-gioi-storyboard/v9/beats-v9.json` and `productions/tuong-gioi-storyboard/v9/STORY.md`: a 90.0 s beat sheet (12 beats, durations sum to exactly 90.0) for an original continuation of the Tưởng Giới world, built in the visual grammar of the reference clip in `teardown/quang-trung/LOOK.md` (read it first).

## Why
The user wants a new 90 s storyboard that copies the reference's LOOK and MOTION grammar, not its script. The previous 60 s teaser is `productions/tuong-gioi-storyboard/v8/STORY.md` (read it for world, Linh and the jade `#2fbfa5` thread). This new piece is Part 2: Linh has just woken Thần Kim Quy (v8 b09).

## Story spine (fixed, do not change; fill in the detail)
Title: *Tưởng Giới: Hỏa Chiến Sông Thanh*. Thủy Tinh's tide-host rises up the river against Làng Đa to take the awakened Kim Quy. Linh, Chú Cuội and the village elders hold a torchlit council, then fight a fire-lantern boat battle on the river, and the verse card closes on 想界.
- **Act 1 Council (0-28 s), 4 beats:** torch-lit hall of Làng Đa; the gold-ochre turtle-shell map is the one bright rectangle; Linh, Chú Cuội, one elder (Cụ Rùa), Kim Quy's jade glow. Dialogue-tableau rhythm: long holds, push-ins.
- **Act 2 Omen (28-52 s), 3 beats:** fog river valley, Thủy Tinh's host under teal banners rising from the water, Sơn Tinh's mountain camp, a lone figure on the shore (Linh), lightning.
- **Act 3 Fire (52-80 s), 4 beats:** Linh's idea: paper-lantern boats lit from the village; the fire-boat charge; burning-arrow volley, explosion, bodies thrown; Kim Quy surfaces; palette flips cold to hot orange. Cuts speed up (a beat every 5-6 s is the fastest we need).
- **Act 4 Verse (80-90 s), 1 beat:** 4-line lục bát verse card on black, then 想界 title. (1 beat of 10 s; the verse itself is a separate later job: leave `verse` as "TBD".)

## Hard rules
- Linh is visible in all 12 beats (can be small or in silhouette); one returning token: the `#2fbfa5` jade turtle-shell.
- Each beat is ONE painted frame the camera can move on, or one FX shot. No beats that need character acting (talking, walking cycles): the reference holds painted tableaus.
- Honor the reference's rhythm: Act 1 beats 5-9 s each; Act 2 beats 7-9 s; Act 3 beats 4-8 s; Act 4 10 s.
- Don't reuse any dialogue, name, or scene from the reference clip (no Nguyễn Huệ, Tôn Sĩ Nghị, etc.).

## Fields per beat (JSON, one object each)
`id` (b01..b12), `start`, `dur`, `title_vi`, `caption_vi` (one natural Vietnamese line), `link` (how it follows from the previous beat), `linh` (how Linh appears), `image_prompt_en` (painterly, dark chiaroscuro, torchlit, say light direction, palette; no text in image), `route` (one of: `parallax` = 2.5D move on layered still, 0 cr; `veo` = Veo 3.1 Lite frames-to-video, 10 cr per 8 s take; `fx_overlay` = still + overlay FX, 0 cr), `camera` (move, distance as a percent, direction, duration), `layers` (for parallax: list the separable layers, front to back), `motion_notes` (what moves in the frame: banners, fog, embers, flicker), `name_tag` (calligraphy name tag text if a hero appears for the first time, else null), `veo_motion_prompt` (only if route=veo, one 8 s sentence).

## Route rule (user's credit rule: more Veo for fluidity but credit-optimized)
- Veo only where real motion is the point: at most 6 beats, all in Act 3 plus at most one in Act 2. Everything else is parallax or fx_overlay.
- Sum of Veo beats × 10 cr must be ≤ 60 cr (one take per beat, plus a retake reserve of 20 cr that you state separately).

## Out of scope
Images, video, audio, subtitles text, publishing, editing other folders. No Flow, no browser.

## Done when (self-check, then fix)
1. `beats-v9.json` parses; 12 beats; durations sum to 90.0; starts are cumulative.
2. All fields present on every beat; Linh present in 12/12.
3. Veo beats ≤ 6, ×10 cr ≤ 60.
4. `STORY.md` (≤ 60 lines, Vietnamese for story text) shows the 12-beat table and a "why this chain makes sense" paragraph.
5. Run: `python -X utf8 -c "import json;b=json.load(open('productions/tuong-gioi-storyboard/v9/beats-v9.json',encoding='utf-8'));print(len(b['beats']),sum(x['dur'] for x in b['beats']))"` and show it prints `12 90.0` (top-level key `beats`).

## Report-back (mandatory last action)
`hc send t1m0 "v9story finished: beats-v9.json + STORY.md written; check printed 12 90.0"`
