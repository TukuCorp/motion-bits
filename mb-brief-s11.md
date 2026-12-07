# Brief s11: build and render shot 11 of "Tưởng Giới" in papercraft

Folder: this folder (motion-bits). Work only in `productions/tuong-gioi/shots/s11/`. Throwaway files go in `_mb/s11/`. Today is 2026-12-07.
Context: a 60 s pop-up papercraft short of the Vietnamese novel *Tưởng Giới* (Nhất Quang), adapted with the author's permission, in the style of @xikhar's "Paper Odyssey" (`teardown/shots.md`, frames in `teardown/frames/`). Shot 1 is done and approved as the template: `productions/tuong-gioi/shots/s01/` (read its `NOTES.md` recipe and `scene.js` first). Other agents are building other shots at the same time.
Out of scope: other shot folders; **editing `productions/tuong-gioi/shared/pieces.js`** (import from it; put new pieces in `shots/s11/local-pieces.js`, which will be merged into shared later); skill copies under `.claude/`, `.opencode/`, `.agents/`; image generation; paid APIs; music.
Decided: free/local only; three.js via the papercraft skill; 1920x1080, 60 fps; no narration, no captions; keep `harness.js` copied verbatim from s01.

## The shot
Film shot 11 = row 11 of the "Set-piece list (60s film)" table in `productions/tuong-gioi/research.md`. Read that row (place, characters, the single visual action, camera, palette, duration) and the matching plot, character and place notes in the same file; keep to them. Final shot: end on the paper village gate sign reading "TƯỞNG GIỚI" (Vietnamese diacritics must render correctly), fully legible for the last 1.5 s.
Duration: exactly 5 s.

## Quality bar (lessons from shot 1; these are the review criteria)
1. The story beat reads in the middle and end frames: hero characters are big (fill about the middle third of the frame at the closest point), with printed faces (eyes, brows, mouth) and a clear pose for the action. No blank faces, including profile cards.
2. Density: `measure.py` barePct under 72 on mid and end stills: fill the sharp band with set dressing (props, plants, mid-ground groups), not empty floor.
3. A real camera move as the row says; start and end frames must look clearly different.
4. Vietnamese identity: Đông Sơn sun-star/bird motifs, bamboo, areca/banana palms, period-correct Vietnamese clothes and buildings for the place (a modern Hanoi classroom or home is modern Vietnamese, not ancient). No pines, no Japanese or Chinese stone lanterns.
5. Hero pieces are layered and printed with detail (several value steps, small patterns), not flat single-colour blocks.
6. Linh looks the same in every shot from shot 3 on: import `{ makeModernFigure }` from `../s04/local-pieces.js` and build her with `makeModernFigure(H, { seed: 41, hair: 'bob', top: '#f4efe2', bottom: '#4a5f8a', skin: '#f6dcb4', mood: <a mood it supports> })`: shoulder-length black bob, white top, blue trousers. Never redesign her.
7. Shots after shot 1 open already risen (`autoOpen:true`, no rise from flat); only a new piece may pop up. Pick the mood (night/day/interior) that fits the row; reuse the film palette from `shared/pieces.js` where it fits.

## Task
1. Read `.claude/skills/papercraft/SKILL.md` and the references it routes to; read `shots/s01/NOTES.md` and `shots/s01/scene.js`.
2. Build `shots/s11/index.html`, `scene.js`, `harness.js` (copied), `local-pieces.js` as needed.
3. Capture stills `start`, `mid`, `end` (+ `test`, `key`), then the clip with `--audio --verify-frames 4` at `clip:timeline=5,60`, using the s01 commands in its NOTES.md with `s01` swapped for `s11`. Copy the clip to `shots/s11/s11.mp4`.
4. Run `measure.py --profile <mood>` on start/mid/end, and `--target` against the closest-looking frame in `teardown/frames/`. Look at your own stills against the quality bar. Fix, at most 3 rounds.
5. Write `shots/s11/NOTES.md`: commands, files, check results, an honest comparison against the quality bar, and new pieces in local-pieces.js worth sharing.

## Hard rules
1. Windows: give python C:/ paths; write multi-line scripts to files. Avoid the dollar sign in shell text.
2. No raw HTML/JSON/base64 dumps to the terminal.
3. Each code file at or under 1000 lines (harness.js is the skill's fixed file and is exempt).
4. If the same error persists after 3 fix attempts, stop and report it in NOTES.md.

## Done when
`shots/s11/s11.mp4` exists; ffprobe shows 5 s, 1920x1080, 60 fps, with an audio stream; start/mid/end stills exist; NOTES.md lists check results and the quality-bar comparison.

## Last action (mandatory)
hc send t17j "s11 finished: s11.mp4 <duration>s, barePct mid/end <a>/<b>, file productions/tuong-gioi/shots/s11/NOTES.md"
If blocked or partial, still send it with the true state.
