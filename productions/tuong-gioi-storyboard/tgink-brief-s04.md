# Brief tgink-s04: build ink shots (panel animation) on one shard

Folder: C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard (SB, your working folder). Input: `_tgink/shard-04.tsv` (2 items, tab-separated, header row, first column `id`). Output log: `tgink-s04.tsv`. Throwaway files go in `runs/_tmp/tgink-s04/`. Today is 2026-12-08, ICT (UTC+7).
Context: overnight build of a 60 s ink-wash (thủy mặc) teaser for the Vietnamese novel Tưởng Giới. The pilot shot b06 is done and approved; you repeat its method for your shard. Other lanes build the other shards at the same time; stay on yours.
Out of scope: every other shard and every other `tgink-sNN.tsv`; editing runs/ink/tools/build_shot.py, runs/ink/index.html, build_spine.py, the score, beats.json, panels, or anything outside SB/runs/ink/shots/ and runs/_tmp/tgink-s04/ (if build_shot.py lacks a feature you need, write a small helper in runs/_tmp/tgink-s04/ instead and say so in the log); uploading anything; paid APIs.
Decided (do not re-open): the method in SB/runs/SHOT-TEMPLATE.md (read it fully first, then SB/runs/ink/shots/b06.md and b06.config.json as the worked example). Output 1920×1080, 30 fps, H.264 yuv420p, no audio, duration = the beat length in beats.json. Every frame is the panel pixels plus overlays; never redraw a character or scene in code.

## Task
For each row of your input (columns id, style, beat, time, name, panel, cam, fx, ref):
1. Follow SHOT-TEMPLATE.md: grid-inspect SB/panels/ink/<beat>.png, write runs/ink/shots/<beat>.config.json, render runs/ink/shots/<beat>.mp4 and 5 keyframes runs/ink/shots/<beat>_k1.png .. _k5.png.
2. Some panels are wider than 16:9 and carry black letterbox bars (b09a, b11, b12): crop-cover to fill 1920×1080, no black bars may show in any frame.
3. Camera = the cam column; FX = the fx column (ink, mist, smoke, particles, light/colour moves; it must read as ink-wash, not digital glitter).
4. Open your 5 keyframes next to the panel and SB/site/img/ref-<ref>.jpg and score yourself strictly on the rubric: art fidelity (panel pixels and faces survive, no smearing/warping), camera, FX, style match, story read (< 2 s, sound off). Each 1-5. If any score < 4, fix and re-render (at most 8 renders per shot), keep the best.
5. Write runs/ink/shots/<beat>.md (what was done, renders, minutes, final self-scores), then append the row to the output log.
Render one shot at a time (RAM is tight: 5 lanes share ~7 GB).

## Output format
`tgink-s04.tsv` is a UTF-8 TSV: header row `id	label	url	date	minutes	renders	scores	notes`, one row per item, no tabs or newlines inside a field. label = VERIFIED when the mp4 exists with the right duration (checked by ffprobe) and all 5 keyframes exist; PARTIAL if rendered but any self-score < 4 after 8 renders; NOT FOUND if it could not be built. url = the mp4 path relative to SB; date = ISO time finished. scores = art/cam/fx/style/story like 4/5/4/4/5.

## Resume rule
Append one row per item as soon as it is done. If `tgink-s04.tsv` already exists, read its ids first and skip them; never rewrite finished rows.

## Hard rules
1. UTF-8 (Python encoding="utf-8"); code files ≤ 1000 lines; avoid the dollar sign in shell text.
2. Never print raw image data, base64 or long JSON to the terminal.
3. Look at your keyframes before you score them.

## Done when
Every id in the input has exactly one row, each VERIFIED row's mp4 passes ffprobe (1920×1080, 30/1, beat duration ±0.05 s) and has 5 keyframes. Check with a script before the last action.

## Last action (mandatory)
hc send t1ck "tgink-s04 finished: N rows, file tgink-s04.tsv"
