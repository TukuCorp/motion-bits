# Brief teardown: get the source video and break it down shot by shot

Folder: this folder. Outputs: `source/` (video + thread text) and `teardown/shots.md`. Throwaway files go in `_mb/`. Today is 2026-12-07.
Context: the user wants to reverse-engineer how an animated folklore-style video posted on X was made, so they can make their own with a different local folklore using free/local tools. Other lanes (`skills`, `tools`) shortlist skills and tools; do not touch `mb-skills.md` or `mb-tools.md`.
Out of scope: generating any new video; installing global software other than the pip venv below; logging in to anything (if a login is needed, stop and report it).

## Task
1. Download the video of https://x.com/xikhar/status/2129317488941048166 to `source/source.mp4`:
   a. First try yt-dlp with output template `source/source.%(ext)s` on the post URL (rename to source.mp4 if needed). Also run yt-dlp with `--write-info-json --skip-download` into `_mb/` and copy post text, author, date, duration into `source/post.md`. Write the command into a `.py` or `.sh` file under `_mb/` if the percent/quote characters cause trouble.
   b. If yt-dlp fails, use the user's Helium browser via the `browse` CLI (installed, paired as browser `helium`): run `browse --help` and `browse tabs --help`, open your own tab with `browse tabs --action new --browser helium --url <post url>`, read the post text, find the video URL (video.twimg.com mp4) and download it with curl. Close the tab you opened. Never touch other tabs.
2. Read the thread and replies (browse in Helium, or the info json): collect every sentence where the author or a reply names tools, models, prompts, workflow, time or cost. Save to `source/post.md` under "Process clues", quoted exactly, with the reply URL. If none, write NOT FOUND.
3. Media facts with ffprobe: duration, resolution, fps, aspect, audio streams. Put them at the top of `teardown/shots.md`.
4. Scene split with ffmpeg (`select='gt(scene,0.3)'` + showinfo; tune the threshold to about one frame per cut). Save one mid-shot frame per shot to `teardown/frames/shot_NNN.jpg` and record each cut timestamp.
5. Audio: extract `_mb/audio.wav` (16 kHz mono). Transcribe locally: create venv `_mb/venv`, `pip install faster-whisper`, run model `small` on CPU int8 with timestamps; save `teardown/transcript.srt` and `teardown/transcript.txt`, note the language. Use `ebur128`/`silencedetect` to say where music or silence likely is (label UNVERIFIED).
6. Look at each keyframe image (you can read images) and write one row per shot in `teardown/shots.md`: shot #, start-end, duration, what is on screen, camera move (static/pan/zoom/parallax), art style (paper-cut, ink wash, 2.5D parallax, 3D, pixel, ...), on-screen text, narration in that span, likely creation method (AI still + image-to-video, AI video direct, parallax compositing, hand animation) with confidence (low/med/high) and the visual reason.
7. End with "Pipeline hypothesis": the most likely end-to-end process (script, stills, motion, VO, music, edit), with a free/local equivalent for each step (e.g. ComfyUI with Flux/SDXL for stills; Wan or LTX-Video local, or ffmpeg/Remotion parallax for motion; Kokoro/Piper TTS for VO). Mark which parts the process clues support and which are your inference.

## Evidence rules
Label: VERIFIED (seen in the file or post), CLAIMED (author's words), UNVERIFIED (your inference). NOT FOUND is acceptable. Never present a tool as the author's unless they said it.

## Hard rules
1. No raw HTML/JSON dumps to terminal or files; extract fields by script.
2. UTF-8; avoid the dollar sign in shell text (write scripts to `_mb/*.py` and run them).
3. Windows: give native programs C:/ paths. ffmpeg, ffprobe, yt-dlp, curl and browse are on PATH.
4. If X needs a login or blocks every route, write what you have and report "blocked: <reason>".

## Done when
`source/source.mp4` exists and ffprobe shows a duration; `teardown/shots.md` has one row per detected shot with every column filled or labelled; the transcript exists (or a stated reason); the pipeline hypothesis section exists. Re-read before the last action.

## Last action (mandatory)
hc send t17j "teardown finished: N shots, file teardown/shots.md"
(real N). If blocked or partial, still send it with the true state.
