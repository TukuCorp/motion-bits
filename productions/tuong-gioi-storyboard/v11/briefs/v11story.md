# Brief v11story: beats-v11.json + STORY.md (v11 action recipe)

Project root: `C:/Users/tukum/Downloads/motion-bits`

## Goal
Write `productions/tuong-gioi-storyboard/v11/beats-v11.json` and `productions/tuong-gioi-storyboard/v11/STORY.md`: the same 90 s story as v10 (v8 narrative), rewritten so every beat follows the v11 action and music rules, until `python -X utf8 productions/tuong-gioi-storyboard/v11/tools/lint_beats.py` prints `OK 15 beats 90.0 s`.

## Why
The v10 pilot looked weaker than v9: Linh was passive or a tiny back-view dot, gods stood still, end frames barely differed from start frames, and each Veo prompt was one sentence. Read first:
1. `plans/2026-12-11-tg-v11-workflow.md`, sections 0-4 (rules R1-R11, M1-M6, the beat map in section 4: FIXED, follow it)
2. `productions/tuong-gioi-storyboard/v10/beats-v10.json` (story content, captions, links, name tags, palette, linh_spec, token_arc: KEEP the story, rewrite staging and prompts)
3. `productions/tuong-gioi-storyboard/v10/STORY.md` (format of STORY.md)

## Tasks
1. Top-level keys: copy `version` (set "v11"), `title`, `han_nom`, `spine_name`, `palette`, `linh_spec`, `token_arc` from v10; add `total_dur_s`: 90.0, `bpm`: 80, `lullaby` (object: where the lullaby is clean / reverbed / muffled / silent / clear again, per M3-M5; lyrics are written later by agy, put "TBD by v11poem"), `credit_summary` (13 Veo Lite takes = 130 cr + 20 reserve = 150 cap; pilot b06 + b11 = 20 cr inside it).
2. 15 beats in this order and duration: b01 6, b02 6, b03 6, b04 7, b05 6, b06 6, b07 7, b08 7, b09 5, b10 7, b11 5, b11r 3, b12 7, b13 5, b14 7. `start` cumulative from 0.
3. Every beat has: `id`, `start`, `dur`, `v8_source`, `title_vi`, `caption_vi`, `link`, `linh`, `action_verb` (what Linh DOES, English verb phrase), `staging` {`linh_pos`: one of "left third"/"right third"/"left-center"/"right-center", `linh_height_pct`: number, `facing`: "3/4 left"/"3/4 right"/"profile left"/"profile right"/"front"}, `others_motion` (verb chain for every other body: wind-up, strike, recoil), `route` ("veo", or "painting" for b09, "card" for b14), `camera`, `elemental`, `name_tag`, `sfx` (list of {"t": seconds from beat start, "type": hit/suckback/whoosh/riser/drone/boom/stomp/clap/horn/thunder}), `music_note` (lullaby state + score state), `cut_density` (cuts inside the beat, 0-2; Act 3 may use 1-2 for action→reaction).
4. Veo beats (all except b09, b14) also have: `start_frame_prompt_en` (begins with the STYLE_LOCK sentence verbatim from the workflow section 3, then the scene with Linh at her staging position, size and facing, under the scene's own light: R1/R2), `end_frame_delta_en` (the AFTERMATH: what has changed after the action, R4; ≥ 2 sentences), `veo_prompt` {`lock`: STYLE_LOCK verbatim, `motion`: {`anticipation_0_2s`, `impact_2_4s`, `follow_through_4_8s`}} written per R3, R5, R6, R8 (screen directions, real physics, uneven rhythm, Linh acts or reacts in impact/follow-through, never the words smoothly/dynamic/epic/@Linh), `use_range_s` (e.g. [1.0, 7.0], what the edit keeps), and `chain_from` where R9 applies (b10 from b09 painting, b13 from b12 last frame; b11 from b10 last frame is allowed).
5. b09 has `painting_prompt_en` (STYLE_LOCK first) and a lightning-flicker note. b11 = 5 s wide clash with Linh ≥ 15 % height on a third line, raising the shell; b11r = 3 s close-up 3/4 of Linh reacting (hair whipped by spray, shell flares), 40-60 % height. b13 `music_note` says the score cuts out and SFX carry it.
6. Linh's height: ≥ 30 % in all beats except b09/b10/b11 (≥ 15 %), b14 free. b01 she is 5 years old with bà.
7. STORY.md (≤ 80 lines, Vietnamese): spine paragraph, 15-row table (id, time, dur, title, route, Linh action, elemental, music), a short "v11 thay đổi gì so với v10" list (5 bullets max).
8. Run the lint, fix every error, run again until it prints OK.

## Constraints
- Write only `v11/beats-v11.json` and `v11/STORY.md`. Do not edit the lint script, v7-v10 folders or plans.
- Keep v10 captions and name tags unless a staging change makes them wrong; then rewrite in natural Vietnamese.

## Out of scope
Images, video, audio, lyrics, browser, Flow, sketches.

## Done when
1. `python -X utf8 productions/tuong-gioi-storyboard/v11/tools/lint_beats.py` prints `OK 15 beats 90.0 s`.
2. STORY.md exists and is ≤ 80 lines.

## Report-back (mandatory last action)
`hc send t1m0 "v11story finished: lint OK 15 beats 90.0 s; STORY.md written"`
