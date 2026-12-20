# Phase 2 brief: make the three films in real animation (lanes stfa, stfb, stfc)

Repo: C:/Users/tukum/Downloads/motion-bits. Today is 2026-12-19 (ICT). DeepSeek V4.1 Flash, high. You can see images: open every picture and strip you make.

**Goal:** one finished film per lane: 60-70 s, 1920x1080, 24 fps, with music and sound, whose fight is fluid animation from start to end.
**Why:** the user likes the looks but rejected the phase 1 motion tests: "glorified slideshow, not even stop-motion level, I asked for fluid animation". The one Veo take per film in `productions/son-thuy/pilot/` (A.mp4, B.mp4, C.mp4) shows the motion level wanted.

## Decided (do not re-open)
- **Every fight shot is cut from Veo takes.** No drawn pose sequences, no moving stills, no freeze over 4 frames, no slow motion below 0.85x. Outside the fight, a painted still may appear only under a title or caption, 2.5 s at most, two at most in the film.
- The looks, sheets and locations in your phase 1 folder are approved. Keep faces and clothes on model.
- Hard cuts. No heat-haze, ripple or displacement warps, no cross-dissolves in the fight. Instrumental score. At most three Vietnamese captions, set in code with correct diacritics (Mỵ Nương, Sơn Tinh, Thủy Tinh).
- Credits: your lane may make **at most 10 new takes (100 credits)**: 8 planned, 2 for retakes. Your pilot take is already paid and goes in the film. Never use another lane's share.

## Read first
`C:/Users/tukum/.claude/skills/banana/SKILL.md` and its `references/video.md`, `images.md`, `music.md`; your own phase 1 STORY.md, shots.json and NOTES.md; your pilot prompt and strip in `productions/son-thuy/pilot/`.

## Stage 1: plan and start frames (free), then stop for the caller
1. `film/takes.json`: 8 new takes + the pilot. One take opens the film (the suitors and Mỵ Nương, moving), one closes it (the waters return), six plus the pilot are the fight, escalating. Per take: id, exchange, start frame, prompt file, planned usable seconds, the cuts it feeds, screen direction, energy 1-5.
2. `film/edl.json`: 60-70 s. Fight cuts run 0.8-3.5 s, and each take feeds 2-3 cuts; vary size with punch-in crops up to 1.35x. Follow each action with its reaction. Write `film/lint_film.py` for these rules and pass it.
3. One 1920x1080 start frame per take, in `film/frames/`, with banana.py image. Attach style.png, the sheets of those in the shot and location.png, and name each image's role. Generate each frame fresh from these references: at most 2 chat edits in a row, because longer chains changed the background and costume. Choose poses already in mid-action, off balance, with clear space to move into. Vary camera: low angle, high angle, over the shoulder, close, wide. No two alike.
4. `film/frames.jpg`: labelled contact sheet, 1600 px wide. Fix weak frames first (at most 14 image calls in this stage).
5. Report: hc send t1y2 "<lane> frames ready: N frames, sheet <path>, concerns: ...". **Then stop and wait. Do not make a video before the caller sends GO.**

## Stage 2: takes (only after GO)
1. Prompts have a LOCK sentence (style, faces, clothes, the same background and weather for the whole shot) and a MOTION part. Lessons from the pilots: too many actions in 8 s made backgrounds, clothes and bodies change, so write **one main exchange per take: an attack, its counter and the consequence**, with constant movement of hips, feet, cloth, hair, water and rock. Say "full-speed real-time action, never slow motion, no pause, no freeze, no warping". Name the exact clothes ("sleeved teal tunic stays on"). Describe hits by what bodies and matter do, not by "explosion" or "ink spray": those gave black smoke and star-burst flashes.
2. Run: python -X utf8 C:/Users/tukum/.claude/skills/banana/scripts/banana.py video --prompt @<file> --start <frame> --out film/takes/<id>.mp4 --budget 330 --project son-thuy. Before each call, run `banana.py ledger` or read `~/.banana/ledger.jsonl`, count your own lane's takes, and stop at 10. If the result shows a price other than 10, stop and report.
3. Make 2 takes, open their strips (make one at 6 fps too), improve the prompts, then make the rest. Log each take's usable range and defects in `film/takes.md`. Use the 2 retakes on the worst fight takes only. If a download fails, use `fetch` with the chat URL, never a second paid run.

## Stage 3: sound and edit
1. Score: 2 candidates with banana.py music, instrumental, 60-75 s, shaped to your film: tense opening, rising fight, biggest hit, release, uneasy ending. Vietnamese colour (đàn tranh, sáo, trống, cồng chiêng) in an arrangement that suits your style. Pick by measured loudness shape.
2. Sound effects: the takes' own audio where it fits, plus the licensed pack `productions/tuong-gioi-storyboard/v11/audio/sfx/` (keep LICENSES.tsv credits in NOTES). Put hits on the exact contact frame. Remove any speech or music in the takes' audio.
3. `film/assemble.py` builds from edl.json, so a retake needs only a rerun. Cut on movement; match screen direction; drop every frame where a background, body or costume changes visibly. Lanczos upscale with light sharpening; one colour pass so takes match. Veo's own mark stays.
4. Output `film/final.mp4` (H.264, at most 48 MB) and `film/final-strip.jpg` (2 fps, 1600 px wide).
5. Check with a script: 60-70 s, 1920x1080, 24 fps, -14 LUFS within 1, true peak at most -1, no black over 0.3 s, no freeze over 0.3 s in the fight (freezedetect), and every cut's content matching edl.json. Watch it as 6 fps strips, list the five weakest seconds, fix them, and repeat at least twice.

## Hard rules
1. One banana.py call at a time, in the foreground, with a 40 minute shell timeout. Other lanes share the browser; the tool queues. Never delete its lock. While you wait, do not end your turn: work on prompts, the edit and code.
2. Never run `review`, sign in, switch accounts, solve a captcha or use `--fallback`. If the image quota ends, wait 60 minutes and try again, up to 6 times, then report.
3. Any other exit 2 is a decision: report its exact message.
4. Write only in your own folder. Do not commit. Keep code files under 1000 lines, one ffmpeg render at a time. No emails, balances or Flow links in files other than `film/_private/`.
5. Resume rule: keep good files and continue from them.

## Done when
The stage 3 checks pass, you have opened the strips, and `film/NOTES.md` starts with at most 8 summary lines: length, takes made, credits used, best and weakest seconds, what a retake would fix.
