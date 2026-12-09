# Brief v6final: put the judged music on v6, check it, upload unlisted

Folder: productions/tuong-gioi-storyboard (this folder). Plan: ../../plans/2026-12-09-tg-ink-v5-motion-plan.html (read DEC-004, DEC-008, DEC-009, PHASE-05 and every Gotcha/Routing rule). Shot rules: runs/SHOT-TEMPLATE-v5.md. Builder: runs/ink/tools/build_anim.py (clips config: see v5-v5splice.md section 2; --draft: see v5-v5popfix.md section 2). Clip pool: runs/tools/flow_queue.tsv and notes v5-v5flowday.md, v5-v5flow2.md (which clips are good, which have smears and where). End frames: panels/ink/poses/. Beat slot lengths: beats.json. Worked examples: runs/ink/shots/b03.v5.config.json (drawn in-between chain) and b07.v5.config.json (Flow clip splice). Today 2026-12-09.

## Goal
runs/ink/tuong-gioi-ink-v6-final.mp4 (v6 picture + the judge's winning track) uploaded Unlisted to the "Tung Ho" channel; URL in v5-v6final.md.

## Why
DEC-012 (plans/2026-12-09-tg-ink-v5-motion-plan.html): Flow-first v6 with a real composed track replacing the rejected sample score. The user delegated the track pick to the agy judge and the fit, check and upload to this lane.

## Wait first
Start only when BOTH exist (check every 2 min, up to 2 h): runs/ink/judge-v6-music.md (agy judge pick) and v5-v6flow.md (lane v6flow, picture). If either reports failure, write that in notes, report back and stop.

## Tasks
1. Read judge-v6-music.md: winner cand-<n> and any fit fix. Its fitted WAV is runs/score/cand-<n>-<slug>.wav; the original download is in _mb/v6audio/ and the licence line is in v5-v6audio.md. If the judge asks for a window shift, re-cut from the original: ONE continuous excerpt, no internal edits, 0.5 s fade-in, 2 s fade-out, two-pass loudnorm to -14 LUFS, TP <= -1 dBTP, 48 kHz stereo, exactly 60.000 s -> runs/score/score-v6.wav. Otherwise copy the fitted WAV to runs/score/score-v6.wav.
2. Mux: ffmpeg -i runs/ink/tuong-gioi-ink-v6.mp4 -i runs/score/score-v6.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest runs/ink/tuong-gioi-ink-v6-final.mp4
3. Check, and stop without uploading if any fails: ffprobe duration 60.0 +/- 0.1 with one video and one audio stream; ebur128 integrated -14 +/- 1 LUFS, true peak <= -1 dBTP; blackdetect finds nothing except an intended fade; a contact sheet runs/ink/tuong-gioi-ink-v6-final_sheet.png (one frame per 2 s) you looked at: all beats in order, no frozen run longer than 2 s, no melting/warping frames.
4. Upload copy under 50 MB (browse limit): ffmpeg -i <final> -c:v libx264 -preset slow -b:v 5.5M -maxrate 6M -bufsize 12M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart <TEMP>/tg-upload/tuong-gioi-ink-v6-yt.mp4.
5. Upload via browse in Helium, your own tab (tabs {action:"new", browser:"helium", url:"https://studio.youtube.com/"}). Confirm the channel is "Tung Ho" (@TH-jy9fj); otherwise stop. Never sign in, switch accounts or pass 2FA/captcha. Title "Tưởng Giới – Đứa Con Trở Về | Teaser thủy mặc v6". Description: copy the v5b video's description (open it in Studio Content), replace the audio credits with the new track's exact licence/attribution line, and change the motion credit to "motion: Google Flow (Omni)". Not made for kids. Visibility Unlisted. No playlist. Open the watch URL and confirm it plays 60 s; confirm Unlisted in Studio Content. Close your tab.
6. Notes v5-v6final.md: URL, track title/artist/licence, measurements, sheet path. Then run: python -X utf8 C:/Users/tukum/wiki/scripts/note.py --tool opencode "motion-bits: TG ink teaser v6 (Flow-first, new music) uploaded unlisted <url>".

## Constraints
Only this one upload; do not edit or delete existing videos. Do not edit edl files, shots or shared tools. No Flow, agy, packages or git commits.

## Done when
v6-final mp4 passes the checks and its unlisted URL plays, or notes say exactly which check failed.

## Last action (mandatory)
Run: hc send t1d6 "v6final finished: <uploaded url|stopped: reason>, notes v5-v6final.md"
