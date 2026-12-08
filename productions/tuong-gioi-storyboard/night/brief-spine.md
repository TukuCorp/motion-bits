# Brief tg-spine: P1 spine + score + pilot shot (ink)

Folder: C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard (call it SB). Write only inside SB/runs/ and SB/night/tg-spine.md. Throwaway files go in SB/runs/_tmp/. Today is 2026-12-08, ICT (UTC+7).
Context: overnight run of a 60 s teaser for the Vietnamese novel Tưởng Giới (thủy mặc / ink-wash style). The plan is SB/night/NIGHT-RUN.md (read P1 and the Constraints). Story and timing: SB/beats.json (beats[].t, cam, fx, scene; music = cue sheet). Shot list: SB/night/items-all.tsv (ink rows). Panels: SB/panels/ink/bXX.png (7 of 14 exist now: b01 b02 b04 b05 b06 b08 b09c; more may appear). Reference frames: SB/site/img/ref-bn-*.jpg. Later, 5 other lanes will build the other ink shots from the template you make here, so make it reusable.
Out of scope: redrawing characters or scenes in code (the panel pixels ARE the art); new beats or story; other productions (you may READ productions/tuong-gioi-binhngo/ for ideas, never edit it); uploading anything; paid APIs or any account.
Decided (do not re-open): HyperFrames (npx hyperframes, local render; read the hyperframes and hyperframes-cli skills first) at 1920×1080, 30 fps, 60.0 s; panels are animated, not redrawn; audio only from C:/Users/tukum/Downloads/motion-bits/_mb/sb-audio/{inst,voice}/ (see each LICENSES.tsv); synthesise only gaps.

## Task
1. Project SB/runs/ink/: a HyperFrames composition 60.0 s, 1920×1080, 30 fps, one slot per beat at the beats.json times, each slot plays the clip SB/runs/ink/shots/<beat>.mp4 (placeholder = the panel still with a slow push-in until the shot exists). A subtitle layer driven by SB/subtitles/subs.json when it exists (ink style: brush-script font, white, 40 px, bottom margin 7 %, no box; none during 33-45 s or 55-60 s). A 5 s title card at 55-60 s (TƯỞNG GIỚI / ĐỨA CON TRỞ VỀ, ink on black). A credits text file SB/runs/credits.txt built from both LICENSES.tsv (every CC-BY row verbatim: title, author, licence, URL).
2. Score SB/runs/score/score-ink.wav (48 kHz stereo, 60.0 s): follow beats.json music (curve = intensity, hits at their times, silences, motifs; ink arrangement), using the kept recordings; đàn bầu carries the lullaby motif. Hits land within ±1 frame (33 ms) of the cut times. Normalise to -14 LUFS integrated, true peak ≤ -1 dBTP (ffmpeg loudnorm two-pass). Write the build script so it can be re-run.
3. Shot template + pilot ink-b06 end to end: from SB/panels/ink/b06.png make 2-4 depth layers (local matte only: e.g. rembg if already installed, else luminance/colour masks or hand-drawn polygon masks in code; no downloads over 200 MB), then animate per the items-all.tsv row (cam: Crane up from Linh to elders; fx: Mist layers drift, eyes ignite): parallax, camera move, ink/mist/particle FX overlays, light/colour moves. Render SB/runs/ink/shots/b06.mp4 (exact beat duration, 1920×1080, 30 fps, H.264 yuv420p, no audio) and 5 evenly spaced keyframes SB/runs/ink/shots/b06_k1.png .. b06_k5.png. Write SB/runs/ink/shots/b06.md (what was done, minutes taken, self-score on the rubric below).
4. Write SB/runs/SHOT-TEMPLATE.md: the exact steps and commands to build one shot from one items-all.tsv row, so another agent can repeat it for b01, b02, ... with no other context.

## Rubric (pass = every score ≥ 4 of 5)
Art fidelity (the panel's pixels and faces survive, no smearing or warping) · Camera (the cam column, smooth, motivated) · FX (the fx column, reads as ink/mist, not as digital glitter) · Style match (side by side with the ref frame it reads as the same film) · Story read (the beat is clear in < 2 s with sound off).

## Hard rules
1. Never redraw a character or scene in code; every frame must be built from the panel pixels plus overlays.
2. UTF-8 everywhere (Python: encoding="utf-8"). Keep each code file ≤ 1000 lines. Avoid the dollar sign in shell text.
3. Do not print raw image data, base64 or long JSON to the terminal.
4. Free RAM is tight (~6 GB, 5 more lanes later): render with one browser at a time.
5. Look at your own keyframes (open the PNGs) before you score them; be strict.

## Output
SB/night/tg-spine.md: files made, the render and score commands, ffprobe of b06.mp4 and score-ink.wav, loudnorm measured values, pilot minutes, self-score per rubric item, what went wrong.

## Done when
b06.mp4 exists with the beat's duration (ffprobe), 5 keyframes exist, score-ink.wav is 60.0 s at -14 ± 1 LUFS, SHOT-TEMPLATE.md exists, tg-spine.md is complete. Check each by command before the last action.

## Last action (mandatory)
As your very last action run:
hc send t1ck "tg-spine finished: pilot b06 <ok|partial>, file night/tg-spine.md"
If you could not finish, still send it with the true state. If you get a fix request later, send it again when done.
