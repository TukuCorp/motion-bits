# Brief v6audio: shortlist a real music track for the teaser

Folder: productions/tuong-gioi-storyboard (this folder). Plan: ../../plans/2026-12-09-tg-ink-v5-motion-plan.html (read DEC-004, DEC-008, DEC-009, PHASE-05 and every Gotcha/Routing rule). Shot rules: runs/SHOT-TEMPLATE-v5.md. Builder: runs/ink/tools/build_anim.py (clips config: see v5-v5splice.md section 2; --draft: see v5-v5popfix.md section 2). Clip pool: runs/tools/flow_queue.tsv and notes v5-v5flowday.md, v5-v5flow2.md (which clips are good, which have smears and where). End frames: panels/ink/poses/. Beat slot lengths: beats.json. Worked examples: runs/ink/shots/b03.v5.config.json (drawn in-between chain) and b07.v5.config.json (Flow clip splice). Today 2026-12-09.

## Goal
Five 60 s music candidates, each fitted to the teaser and previewed over the picture, for the user to choose by ear.

## Why
DEC-012: the user calls the current score (runs/score/score-ink.wav, a collage of CC samples) terrible. Replace it with one composed, licence-clean track. Free only.

## Tasks
1. Source: YouTube Studio > Audio library (channel "Tung Ho", via browse in Helium, your own tab). Filters: duration >= 1:00; genre Cinematic (also try World / Ambient); mood Dramatic, Dark, Inspirational or Sad. Prefer tracks with Asian / Vietnamese-sounding instruments (flute, zither, đàn bầu-like bends, taiko-style drums) and a clear build to a climax. Prefer licence "no attribution required"; record the exact licence/attribution line either way. Download 5 different tracks (different moods: one restrained/mournful, one epic action, one emotional build, two wildcards) to _mb/v6audio/ (git-ignored scratch).
2. Fit each to 60.000 s: pick the 60 s window with the strongest arc (quiet start, build, peak around 45-55 s, resolve under the title card 55-60 s), 0.5 s fade in, 2 s fade out, loudnorm two-pass to -14 LUFS integrated, true peak <= -1 dBTP, 48 kHz stereo WAV: runs/score/cand-<n>-<slug>.wav.
3. Preview each over the picture: mux onto runs/ink/tuong-gioi-ink-v5ab.mp4 video (ffmpeg -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest) to runs/ink/audio-previews/v6-cand-<n>-<slug>.mp4. Measure LUFS of each preview.
4. Notes v5-v6audio.md: table n | title | artist | mood/genre | source window used | licence line | LUFS | preview path, plus one line on what each sounds like and where its peak lands vs the beats (beats.json times).

## Constraints
YouTube Audio Library only (no other sites, no AI music services, nothing paid). Do not change any existing video or setting on the channel; download only. Do not overwrite runs/score/score-ink.wav. No Flow, agy, packages or git commits.

## Done when
Five previews exist and measured; notes written.

## Last action (mandatory)
Run: hc send t1d6 "v6audio finished: <n> candidates, previews runs/ink/audio-previews/, notes v5-v6audio.md"
