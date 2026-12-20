# Brief 4: stfa resumes and finishes film A (anime)

Repo: C:/Users/tukum/Downloads/motion-bits. Today is 2026-12-20 (ICT). DeepSeek V4.1 Flash, high. You can see images: open every picture and strip you make. Your folder: `productions/son-thuy/a-anime/film/`.

**Goal:** `film/final.mp4` (H.264, at most 48 MB, 1920x1080, 24 fps, 60-70 s, music + sound) and `film/final-strip.jpg`: the whole fight is fluid animation from a moving 3D camera.
**Why:** the user picked film A (anime look) as the one to finish. Your camera test `t03` proved the method (start + end frame, camera move first in the prompt). The user also asked that the workflow follow three animation transcripts; their lessons for A are in `film/WORKFLOW.md` (read it fully first: rules R1-R12, the §3 prompt checklist and take table, §4 edit and sound order, §5 credit plan).
**Constraints:**
- GO is given for takes t05, t06, t07, t08, t09 and ONE retake (6 calls = 60 credits; your ledger count is 4 of 10 used, so the cap of 10 is not the limit, this brief is: never exceed 6 more paid video calls). Budget flag stays `--budget 330 --project son-thuy`. Stop and report if any price is not 10, or the balance shown is below 200.
- Follow WORKFLOW.md §3: one exchange per take, three ordered beats, camera move opens MOTION, depth staging, no camera-lock words, every take has start + end frame and passes `--dry-run` at price 10 before the paid call. Rewrite the t05-t09 prompts, the t08 LOCK and the edl.json framing text for R2/R4/R9 before any paid call; `lint_film.py` must pass.
- Image calls: the Nano Banana 3 daily image limit was hit at 21:25 ICT yesterday (resets about 17:40 ICT today). You need 5 end frames (t05-t09) and may need 2 spare. Do ALL free work first (steps 1-4 below). Then try an image call; on the limit message wait 60 minutes and retry, at most 8 times. Never use --fallback. While waiting, do not end your turn: work on score, SFX retiming and the rough cut.
- Make video calls one at a time, in the foreground, shell timeout 40 minutes, only after the previous take's strips are opened and logged. Never delete `~/.banana/tab.lock`. If a download fails use `banana.py fetch --chat <url>`, never a second paid run.
- Never run `review`, sign in, switch accounts, solve a captcha, or open any tab except through banana.py (and the music driver in step 8).
- No emails, balances or Flow links in files other than `film/_private/` and `takes.md` (existing practice). Do not commit. Write only inside `film/`. One ffmpeg render at a time. Code files under 1000 lines.
- Resume rule: keep good files and continue from them.
**Out of scope:** films B and C; new fight takes beyond the 6 calls; slow motion, freezes, warps, cross-dissolves in the fight, drawn pose sequences.

## Steps (this is WORKFLOW.md §4, in order)
1. Record the t03 verdict and real statuses of t01, t02b, t03, t04 in takes.json and takes.md (clean t03 windows about 0-4.6 s and 5.4-7.5 s; check on strips).
2. Put real usable windows into edl.json for the four takes you have; run lint.
3. Build a rough cut of those four with assemble.py; watch 6 fps strips; list the five weakest seconds.
4. Rewrite prompts t05-t09 from the §3 table (trimmed to one exchange each) and the edl text; `lint_film.py` passes.
5. Make the end frames t05-t09 (image calls, see Constraints). Open each, check on-model, same clothes, weather and light as its start frame, a clearly different camera. Rebuild and open `frames.jpg`.
6. For each take in order t05 to t09: `--dry-run` (price 10 with --end), paid call, open 3 fps and 6 fps strips, log usable windows and defects in takes.md, drop into edl.json, lint, preview with the neighbours. After t05 and t06, check whether the prompts need one change before t07-t09 (WORKFLOW.md R7).
7. Retake call: the weakest cut of the full rough cut on 6 fps strips; change one thing; keep the old window if the retake is not better.
8. Sound after picture lock: take audio muted; retime `audio/sfx_plan.json` to the real contact frames (licensed pack in `productions/tuong-gioi-storyboard/v11/audio/sfx/`, keep LICENSES.tsv credits in NOTES). Score: `banana.py music` is broken by the Flow Music redesign; lane C found a working local chat driver, see `productions/son-thuy/c-manhua/film/NOTES.md` item 6 and `music_choice.md` there, and reuse that method. Two candidates, instrumental, shaped to the film (tense opening, rising fight, biggest hit, release, uneasy end, Vietnamese colour: dan tranh, sao, trong, cong chieng); pick by measured loudness shape.
9. Colour pass across all takes, final assembly, then the check script: 60-70 s, 1920x1080, 24 fps, -14 LUFS within 1, true peak at most -1, no black over 0.3 s, no freeze over 0.3 s in the fight (freezedetect), every cut matching edl.json. Watch 6 fps strips, list the five weakest seconds, fix them, repeat at least twice. At most three Vietnamese captions set in code (My Nuong, Son Tinh, Thuy Tinh with correct diacritics).

## Done when
Step 9 checks pass and the strips are opened, and `film/NOTES.md` starts with at most 8 summary lines: length, takes made, credits used (lane total and this run), best and weakest seconds, what a retake would fix.
If you are blocked (image quota after 8 retries, a price other than 10, a login wall), send the report with what is done and what is blocked, and stop.
As your last action run: hc send t1z3 "stfa finished: film/final.mp4 (<length>, <size>), credits <n>, weakest seconds <list>, blocked: <none or what>"
Mid-run, after t06 only, run: hc send t1z3 "stfa t06 done: credits <n>, strips film/takes/t05.strip6.png t06.strip6.png, concerns: <...>" and keep going without waiting.
