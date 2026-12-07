# Brief shot01: build and render shot 1 of "Tưởng Giới" in papercraft

Folder: this folder (motion-bits). Work in `productions/tuong-gioi/shots/s01/`. Throwaway files go in `_mb/`. Today is 2026-12-07.
Context: we are making a 60 s pop-up papercraft short of the Vietnamese novel *Tưởng Giới* (Nhất Quang), adapted with the author's permission, in the style of @xikhar's "Paper Odyssey" (`teardown/shots.md`; its frames are in `teardown/frames/`). This is the pilot: shot 1 only. If it passes a look check, the other 10 shots will be built the same way, so leave a recipe.
Out of scope: shots 2-11; editing `.claude/`, `.opencode/`, `.agents/` skill copies; any paid API or image generation; music for the whole film.
Decided: free/local only; three.js via the papercraft skill (no AI video); 1920x1080, 60 fps; no narration, no captions.

## The shot (from `productions/tuong-gioi/research.md`, set piece 1)
"Đêm Trăng Truy Vấn Sử Tướng / Moonlit Interrogation": an ancient Vietnamese citadel courtyard at night under a big moon. A Taoist priest (đạo sĩ) interrogates a young man called the Sử Tướng; the young man clutches his head in pain inside a ring of soldiers with spears and swords; purple darkness gathers around him. Camera: slow push-in. Duration 5 s. Palette: night purple, moon silver, black, stone grey, a touch of gold. Read the chapter 1 opening in research.md (plot row 1) for details; keep to it.
Vietnamese look: Đông Sơn bronze-drum motifs on printed card (sun star, birds), ancient citadel walls and gate (Cổ Loa style spiral ramparts), conical helmets and long spears; not Chinese or Japanese styling.

## Task
1. Read `.claude/skills/papercraft/SKILL.md` fully and the references it routes you to for a 3D three.js film shot (structures, look, palettes, motion, worlds, three-js, formats, sound, process). Follow its workflow and checks; use its `assets/templates` and `assets/lib` as it says.
2. Look at 3-4 frames in `teardown/frames/` (e.g. shot_001, shot_003, shot_011) as the look target: tilt-shift macro lens, dense chunky pieces, soft tinted shadows, cut edges with pale highlights, small sparkles/embers.
3. Build the scene in `productions/tuong-gioi/shots/s01/` and animate a 5 s push-in on the skill's fixed clock, with small life (embers or moths, cloak sway, the young man's flinch, purple haze pulsing).
4. Render with the skill's `scripts/capture.py` (run it as `python -X utf8 .claude/skills/papercraft/scripts/capture.py ...`): a clip of 5 s at 1080p 60 fps with the paper sounds (`--audio`), and 3 stills (start, middle, end). If Playwright needs a browser, run `python -m playwright install chromium` once.
5. Run the skill's own checks (measure, continuity, hero clipping, audio warmth) and fix what fails, at most 3 rounds.
6. Write `productions/tuong-gioi/shots/s01/NOTES.md`: commands used, files, check results, what still looks off versus the source frames, and the recipe for the next shots (what to reuse: palettes, shared pieces, camera helper).

## Hard rules
1. Windows: give python C:/ paths; write multi-line scripts to files. Avoid the dollar sign in shell text.
2. Do not paste raw HTML/JSON or base64 into the terminal.
3. Keep each code file at or under 1000 lines; put shared pieces (citadel wall, soldier, moon, palette) in `productions/tuong-gioi/shared/` so later shots reuse them.
4. If the same error persists after 3 fix attempts, stop and report it in NOTES.md.

## Done when
`productions/tuong-gioi/shots/s01/s01.mp4` exists; ffprobe shows about 5 s, 1920x1080, 60 fps and an audio stream; 3 stills exist; NOTES.md lists the check results. You have looked at your own stills next to `teardown/frames/shot_001.jpg` and written an honest comparison.

## Last action (mandatory)
hc send t17j "shot01 finished: s01.mp4 <duration>s, file productions/tuong-gioi/shots/s01/NOTES.md"
If blocked or partial, still send it with the true state.
