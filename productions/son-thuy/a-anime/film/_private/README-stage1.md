# stfa stage 1/2/3 working notes (2026-12-19, updated 12:45 ICT)

## Caller direction at 12:11 ICT (t1y2)
- Image failures are the shared NB3 24h quota (0 left, resets ~16:35-17:35 ICT). **Make NO image calls before 17:40 ICT.** Retry automation was deleted (`aut_28c966afb001iUpYe6DuhRzRcz` removed); a caller timer will message this lane at ~17:40.
- GO for two takes now: `t01` (opening) and `t02`; both frames approved. Done (see `takes.md`): t01 + t02 generated, 10 credits each; 3fps and 6fps strips opened.
- Non-image stage-3 work before 17:40: score candidates (banana.py music — **blocked by Flow Music UI change**, see below), SFX plan (`audio/sfx_plan.json`, 95 cues, validated), `assemble.py` tested on pilot take (`cache/preview-t04.mp4`, 6.375 s, 1920x1080) and on t01+t02+t04 with captions/audio (`cache/preview-multi.mp4`, 20.292 s, test tone + SFX cues; -13.7..-14.3 LUFS, true peak <= -1 check in progress).

## Start frames state
- ON DISK + OPENED: `frames/pilot-a.png` (extracted first frame of `../../pilot/A.mp4`), `frames/t01-opening.png`, `frames/t02-thrown-river.png` (both approved by caller).
- MISSING (6): `frames/t03-barrel-rises.png`, `frames/t05-raising.png`, `frames/t06-split-stone.png`, `frames/t07-open-palm.png`, `frames/t08-summit.png`, `frames/t09-waters-return.png`.
- `frames.jpg` (partial, 1600 px wide) shows 3 ready + 6 MISSING cells; rebuild with `python -X utf8 film/make_frames_sheet.py` once the 6 exist.
- `takes.json`, `edl.json`, `lint_film.py`, all 9 video prompts, frame prompts and `make_frames_sheet.py` exist. Lint with placeholder copies for the 6 pending frames passed (27 cuts, 62.167 s, 14 punch-in sizes); `--selftest` catches 11 planted faults. Real-plan lint currently fails only on the 6 missing frame files.

## Exact image commands after 17:40 (one at a time, foreground, timeout 600000; check `~/.banana/tab.lock` is not live first)
`F = C:/Users/tukum/Downloads/motion-bits/productions/son-thuy/a-anime/film`, `L = C:/Users/tukum/Downloads/motion-bits/productions/son-thuy/a-anime/look`.
Both-fighter frames t03, t05, t06, t07, t08:
```
python -X utf8 C:/Users/tukum/.claude/skills/banana/scripts/banana.py image --prompt "@F/prompts/frame-<id>.txt" --out "F/frames/<name>.png" --size 1920x1080 --ref "L/style.png" "L/son-tinh.png" "L/thuy-tinh.png" "L/location.png" --project son-thuy
```
t09 closing (no Sơn Tinh sheet):
```
python -X utf8 C:/Users/tukum/.claude/skills/banana/scripts/banana.py image --prompt "@F/prompts/frame-t09.txt" --out "F/frames/t09-waters-return.png" --size 1920x1080 --ref "L/style.png" "L/thuy-tinh.png" "L/location.png" --project son-thuy
```
| take | prompt file | output |
|---|---|---|
| t03 | `prompts/frame-t03.txt` | `frames/t03-barrel-rises.png` |
| t05 | `prompts/frame-t05.txt` | `frames/t05-raising.png` |
| t06 | `prompts/frame-t06.txt` | `frames/t06-split-stone.png` |
| t07 | `prompts/frame-t07.txt` | `frames/t07-open-palm.png` |
| t08 | `prompts/frame-t08.txt` | `frames/t08-summit.png` |
| t09 | `prompts/frame-t09.txt` | `frames/t09-waters-return.png` |
After each: open with read, check 1920x1080, on-model, axis, space to move, camera distinct. Image-call outputs so far: 2 new frames (+ 1 extracted pilot frame).

## Music tool issue (12:22 and 12:25 ICT)
`banana.py music --prompt @prompts/score-cand-a.txt --bpm 84 --length 64 --out audio/score-cand-a.wav --project son-thuy` fails twice with exit 1:
`{"stopped": "music_start: TimeoutError: No element matches selector \"internal:role=button[name=/(Open|Toggle) compose panel/] >> nth=0\" (waited 8000 ms)\n at <anonymous>:135:85\n\nPage: moved from https://www.flowmusic.app/session to https://www.flowmusic.app/session/326e9f6b-e905-4a11-8523-dda2c46a393e?t=true; 1 navigation"}`
Flow Music now shows a "Producer" chat UI (Message Producer box + Library panel), not the old compose panel; the skill's `music_start.js` is stale. No score candidates exist yet. Both prompts are ready: `prompts/score-cand-a.txt` (84 BPM, 63 s) and `prompts/score-cand-b.txt` (80 BPM, 64 s). Do not switch accounts/sign in/pay. Once a candidate WAV exists, pick by measured loudness shape and run `banana.py trim in.wav audio/score.wav --start S --length <film length>` (check `banana.py trim --help`).

## Takes budget
- Paid: pilot A 10, t01 10, t02 10 = 30 lane credits. New takes used 2 of 8; retake reserve 2 untouched. Next planned new takes: t03, t05, t06, t07, t08, t09 (60 credits). Stop at 10 new takes total; if price != 10 stop and report.
- `t01` usable windows: src 2-50 (all three + Mỵ Nương + dais, clean; use 2-50 max) and 112-190 (ST advances, TT rises in water swirl; Mỵ Nương not visible). Middle 50-112 has giant silk blob + duplicated Mỵ Nương; drop. Planned cuts: c01 2-26, c02 26-50, c03 112-190 (5.25 s total).
- `t02` usable range 7-156 (6.21 s); spear launch frame 103, impact frame 125 (offset 22 f into c06), droplet cloud 125-150; after 156 ST vanishes in spray. Planned cuts: c04 7-43, c05 43-103, c06 103-156. Full details in `takes.md`.

## Finish line after 17:40 timer / GO
1. Generate remaining 6 start frames; fix weak ones only if quota allows (14-call stage-1 cap).
2. Rebuild `frames.jpg`, open it, run `python -X utf8 film/lint_film.py --selftest`.
3. Report stage 1 to caller t1y2 (`hc send t1y2 "stfa frames ready: 9 frames, sheet productions/son-thuy/a-anime/film/frames.jpg, concerns: ..."`) unless caller says all 8 frames are approved when quota is back and to proceed; then take the remaining 6 takes (after quota + GO) with prompts t03, t05-t09, using `--start frame` and `--budget 330`.
4. Update EDL with actual usable ranges (t01/t02 known now; total may drop below 60 s, compensate with longer windows/2.5 s stills or trim decisions) and regenerate lint; SFX plan cut/offset references may need a pass.
5. Full assembly: `python -X utf8 film/assemble.py` (needs `audio/score.wav` and all takes); check final.mp4 <= 48 MB, 1920x1080, 24 fps, -14 LUFS +-1, TP <= -1, no black >0.3 s, no freeze >0.3 s in fight, review 6 fps strips twice, write NOTES.md summary <= 8 lines + credits.
