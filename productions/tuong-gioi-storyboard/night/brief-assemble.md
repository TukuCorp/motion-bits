# Brief tg-assemble: P4 assembly of the 60 s ink teaser

Folder: C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard (SB). Write only inside SB/runs/ and SB/night/tg-assemble.md. Throwaway files in SB/runs/_tmp/assemble/. Today is 2026-12-09, ICT (UTC+7).
Context: overnight build of a 60 s ink-wash teaser for the Vietnamese novel Tưởng Giới. The HyperFrames spine is SB/runs/ink/ (index.html built by runs/ink/build_spine.py); read SB/night/tg-spine.md first (it documents the spine, score and commands), then SB/runs/SHOT-TEMPLATE.md (the intact-panel rule at its top is binding). Shots in SB/runs/ink/shots/<beat>.mp4. Score SB/runs/score/score-ink.wav (done, -14 LUFS). Subtitles SB/subtitles/subs.json (done). Another lane (tgink-s03c) is still building b09a and b09b; do not touch those two.
Out of scope: re-doing any shot other than b12; editing beats.json, panels, the score's content, subs.json; uploading; paid APIs.

## Task
1. Fix b12 (55-60 s, title beat). The judge failed it: its in-shot brush title write-on is an unreadable grey smudge (b12_k2/k3) that vanishes by k4/k5. Re-render b12.mp4 as a clean background plate (intact panel SB/panels/ink/b12.png, slow camera, mist; NO text in the shot) + 5 keyframes + b12.md. The title comes from the spine instead: make the spine's 55-60 s title card overlay crisp, high-contrast text (TƯỞNG GIỚI, then ĐỨA CON TRỞ VỀ, diacritics intact) over the b12 shot rather than over black, written on in the first ~1.5 s and held to 60 s. Check its legibility in a 58 s snapshot.
2. Wait until SB/runs/ink/shots/b09a.mp4 and b09b.mp4 both exist and SB/tgink-s03.tsv has rows ink-b09a and ink-b09b written after 2026-12-09T00:41 ICT (an earlier lane may have left partial files; check every 5 min with a sleep loop in a script, not by re-reading files by hand). If they are not there by 04:30 ICT, build each missing beat from existing ink panels per NIGHT-RUN.md Fallback (crop a detail, push in, re-grade, matching FX) and name it in your report.
3. Rerun build_spine.py, then render the full film: SB/runs/ink/tuong-gioi-ink-v4.mp4, 1920×1080, 30 fps, H.264 yuv420p, AAC 48 kHz stereo, score-ink.wav as the audio, VI subtitles burned in (ink style per tg-spine.md; none during 33-45 s or 55-60 s).
4. Checks: ffprobe duration 60.0 ± 0.1 s; ffmpeg ebur128 on the final MP4: -14 ± 1 LUFS integrated, true peak ≤ -1 dBTP (re-run loudnorm on the mux if the encode moved it); SB/runs/ink/contact.png = one frame per beat (14 tiles, beat id labels) — open it and look; blackdetect (d=0.1, pix_th=0.10) lists only the intended 4.0-4.3 s cut-to-black.

## Hard rules
UTF-8 everywhere; code files ≤ 1000 lines; avoid the dollar sign in shell text; never print image data; one render at a time; look at frames before claiming they are fine.

## Output
SB/night/tg-assemble.md: b12 fix (renders, self-score art/cam/fx/style/story), the render command, ffprobe output, ebur128 summary, blackdetect output, contact sheet path, fallback beats if any, known issues.

## Done when
tuong-gioi-ink-v4.mp4 and contact.png exist and every check in Task 4 passes by command. Re-check before the last action.

## Last action (mandatory)
hc send t1ck "tg-assemble finished: <ok|partial>, file night/tg-assemble.md"
Send it even if you could not finish, with the true state.
