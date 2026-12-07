# Brief td-binhngo: download and reverse-engineer Bình Ngô Đại Chiến animation

Folder: `C:/Users/tukum/Downloads/motion-bits`.
Outputs:
- `source/binh-ngo/source.mp4`
- `source/binh-ngo/post.md` (video metadata, creator/studio notes, description, any tool/workflow clues)
- `teardown/binh-ngo/shots.md` (full technical + visual style + shot breakdown + free/local pipeline hypothesis)
- `teardown/binh-ngo/frames/` (representative high-res keyframes)
- `teardown/binh-ngo/contact.jpg` (labelled grid contact sheet of 16-20 key frames so the coordinator can inspect the visual DNA at a glance)
Throwaway files go in `_mb/binh-ngo/`. Today is 2026-12-07 (+07).

Context: We are producing a new version of our 60-second *Tưởng Giới* animated teaser (`productions/tuong-gioi/`) in the exact visual style, motion language, pacing, and cinematic grammar of this YouTube reference video (`https://www.youtube.com/watch?v=sMeWmUlzz74`). Another lane (`td-haibatrung`) is tearing down a second reference video (`vqvXYvF4Yes`); do not touch `source/hai-ba-trung/`, `teardown/hai-ba-trung/`, or `productions/tuong-gioi/`.

Out of scope: generating any new video; editing `productions/tuong-gioi/`; installing global software; logging in to anything.

## Task
1. **Download video & metadata** using `yt-dlp` (write helper scripts in `_mb/binh-ngo/*.py` and run with `python -X utf8`):
   - Fetch info JSON (`--write-info-json --skip-download`) and Vietnamese subtitles if available (`--write-sub --write-auto-sub --sub-lang vi`).
   - Download the video to `source/binh-ngo/source.mp4` (cap at 1080p MP4: `-f "bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/best[height<=1080][ext=mp4]/best"`).
   - Extract title, channel, upload date, duration, description, tags, and any creator/studio/tool mentions from the description (and top comments if quick, optional) into `source/binh-ngo/post.md` under "Process clues". If no tools/workflow are named, write `NOT FOUND`.
2. **Media & audio facts** with `ffprobe` and `ffmpeg`:
   - Duration, resolution, fps, aspect ratio, codec, audio streams.
   - Loudness (`ebur128`) and silence/beat profile on the audio (or on the showcase window if the video is long).
   - Note whether audio has VO/narration, dialogue, music style (orchestral, traditional Vietnamese instruments, drums, epic trailer, etc.), and SFX.
3. **Scene detection & keyframe extraction**:
   - Run `ffmpeg` scene detection (`select='gt(scene,0.3)'`, tune threshold if needed) across the video to measure overall cut count and average shot length.
   - If the video is <= 3 minutes: break down all shots.
   - If the video is > 3 minutes: summarize the full video's act structure, AND pick the strongest **60-90 second visual/action showcase window** (plus opening title card and ending credits/title if distinct) for detailed shot-by-shot breakdown.
   - Extract 16-20 crisp mid-shot keyframes (PNG or high-quality JPG) to `teardown/binh-ngo/frames/shot_NNN.jpg` (include opening, character close-up, wide battle/environment, action/motion peak, typography/title card, and transition moments).
   - Build a single labelled contact sheet `teardown/binh-ngo/contact.jpg` (4x4 or 5x4 grid, each tile labelled with timestamp & shot #, legible at 1920px wide) using Python Pillow or ffmpeg `tile` + `drawtext`.
4. **Visual craft & animation teardown** (LOOK at the extracted keyframes using your image-reading capability!):
   - Art style & rendering: 2D flat vector, cel-shaded 2D, painted/ink-wash, 2.5D layered parallax, bone-rigged cutout (Spine/After Effects/Moho), frame-by-frame traditional, 3D-to-2D toon? Describe linework (thick/thin/brush/none), shading (flat/cel/gradient/textured paper), and texture/grain.
   - Color palette: extract 6-8 dominant hex swatches from the keyframes with a Python script (describe warm/cool contrasts, highlight/shadow colors, mood shifts).
   - Character design & silhouettes: proportions, facial detail, costume/armor style, how characters move (rigid cutout limbs, smear frames, squash/stretch, parallax slides, camera shake).
   - Camera & transitions: pan, zoom, parallax depth, whip pan, Dutch angle, impact shake, hard cuts vs wipes/ink bleeds/flashes/fades.
   - Typography & framing: aspect ratio / letterbox bars, title card fonts/style, subtitles/captions if any.
5. **Shot table & Pipeline hypothesis** in `teardown/binh-ngo/shots.md`:
   - Media facts + Audio profile + Visual Craft Bible (art style, hex palette, camera grammar, transitions, typography).
   - Shot-by-shot table (for the full video if <=3 min, or the 60-90s showcase window + opening/ending if >3 min): shot #, start-end, duration, on-screen action, camera move, lighting/palette, transition, likely animation technique.
   - **Free/local pipeline hypothesis for rebuilding this style for our 60s *Tưởng Giới* teaser**: specifically recommend the best local rendering engine in this repo (e.g., HyperFrames HTML/CSS/SVG/Canvas2D + GSAP/Web Animations, Three.js 2.5D layered planes with custom ink/cel shaders, Canvas2D procedural brushwork, etc.) and free/local audio route (procedural Web Audio / Python synthesis / SFX). Explain *why* that stack matches this video's visual DNA better than papercraft.

## Evidence rules
Label every claim: VERIFIED (observed in downloaded file/frames/metadata), CLAIMED (creator's description/comments), UNVERIFIED (your inference/hypothesis). NOT FOUND is acceptable.

## Hard rules
1. No raw HTML/JSON dumps to terminal or files; extract fields by Python script in `_mb/binh-ngo/`.
2. UTF-8 everywhere; in Python use `encoding="utf-8"` and `sys.stdout.reconfigure(encoding="utf-8")`. Avoid the dollar sign in shell strings.
3. Windows: pass `C:/...` paths to native tools. `ffmpeg`, `ffprobe`, `yt-dlp`, `python` are on PATH.
4. Keep every script cleanly under 1000 lines.

## Done when
- `source/binh-ngo/source.mp4` exists and `ffprobe` confirms duration/resolution.
- `source/binh-ngo/post.md` exists with metadata and Process clues.
- `teardown/binh-ngo/frames/` has 16-20 keyframes and `teardown/binh-ngo/contact.jpg` exists.
- `teardown/binh-ngo/shots.md` has Media facts, Audio profile, Visual Craft Bible (with hex palette), Shot table, and Free/local pipeline hypothesis. Re-read to verify before reporting.

## Last action (mandatory)
hc send t18k "td-binhngo finished: N shots, file teardown/binh-ngo/shots.md, contact teardown/binh-ngo/contact.jpg"
(replace N with real shot count). If blocked or partial, still send with true state.
