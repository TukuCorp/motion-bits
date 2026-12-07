# Brief td-haibatrung: download and reverse-engineer Hai Bà Trưng animation

Folder: `C:/Users/tukum/Downloads/motion-bits`.
Outputs:
- `source/hai-ba-trung/source.mp4`
- `source/hai-ba-trung/post.md` (video metadata, creator/studio notes, description, any tool/workflow clues)
- `teardown/hai-ba-trung/shots.md` (full technical + visual style + shot breakdown + free/local pipeline hypothesis)
- `teardown/hai-ba-trung/frames/` (representative high-res keyframes, with dedicated focus around `t=106s` / `1:46`)
- `teardown/hai-ba-trung/contact.jpg` (labelled grid contact sheet of 16-20 key frames so the coordinator can inspect the visual DNA at a glance)
Throwaway files go in `_mb/hai-ba-trung/`. Today is 2026-12-07 (+07).

Context: We are producing a new version of our 60-second *Tưởng Giới* animated teaser (`productions/tuong-gioi/`) in the exact visual style, motion language, pacing, and cinematic grammar of this YouTube reference video (`https://www.youtube.com/watch?v=vqvXYvF4Yes&t=106s`). Notice the user specifically linked `&t=106s` (`1:46`) — pay special attention to the sequence around `1:46` (`1:20–2:50`) as the focal style/energy reference! Another lane (`td-binhngo`) is tearing down a second reference video (`sMeWmUlzz74`); do not touch `source/binh-ngo/`, `teardown/binh-ngo/`, or `productions/tuong-gioi/`.

Out of scope: generating any new video; editing `productions/tuong-gioi/`; installing global software; logging in to anything.

## Task
1. **Download video & metadata** using `yt-dlp` (write helper scripts in `_mb/hai-ba-trung/*.py` and run with `python -X utf8`):
   - Fetch info JSON (`--write-info-json --skip-download`) and Vietnamese subtitles if available (`--write-sub --write-auto-sub --sub-lang vi`).
   - Download the video to `source/hai-ba-trung/source.mp4` (cap at 1080p MP4: `-f "bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/best[height<=1080][ext=mp4]/best"`).
   - Extract title, channel, upload date, duration, description, tags, and any creator/studio/tool mentions from the description into `source/hai-ba-trung/post.md` under "Process clues". If no tools/workflow are named, write `NOT FOUND`.
2. **Media & audio facts** with `ffprobe` and `ffmpeg`:
   - Duration, resolution, fps, aspect ratio, codec, audio streams.
   - Loudness (`ebur128`) and silence/beat profile on the audio (especially around `1:20–2:50`).
   - Note whether audio has VO/narration, dialogue, music style (orchestral, traditional Vietnamese instruments, drums, flute, etc.), and SFX.
3. **Scene detection & keyframe extraction**:
   - Run `ffmpeg` scene detection (`select='gt(scene,0.3)'`, tune threshold if needed) across the video to measure overall cut count and average shot length.
   - If the video is <= 3 minutes: break down all shots.
   - If the video is > 3 minutes: summarize the full video's act structure, AND do a detailed shot-by-shot breakdown of the **60-90 second focal window around `t=106s` (e.g. `1:20–2:50`)** plus the opening title card and ending credits/title if distinct.
   - Extract 16-20 crisp mid-shot keyframes (PNG or high-quality JPG) to `teardown/hai-ba-trung/frames/shot_NNN.jpg` (heavily covering the `t=106s` sequence plus opening, character close-up, wide scene, action/motion peak, typography/title card, and transition moments).
   - Build a single labelled contact sheet `teardown/hai-ba-trung/contact.jpg` (4x4 or 5x4 grid, each tile labelled with timestamp & shot #, legible at 1920px wide) using Python Pillow or ffmpeg `tile` + `drawtext`.
4. **Visual craft & animation teardown** (LOOK at the extracted keyframes using your image-reading capability!):
   - Art style & rendering: 2D flat vector, cel-shaded 2D, painted/ink-wash, traditional Vietnamese folk print (Đông Hồ / Hàng Trống?), 2.5D layered parallax, bone-rigged cutout, frame-by-frame traditional, 3D-to-2D toon? Describe linework, shading, and texture/grain.
   - Color palette: extract 6-8 dominant hex swatches from the keyframes with a Python script (especially around `t=106s`).
   - Character design & silhouettes: proportions, facial detail, costume/armor style, how characters move.
   - Camera & transitions: pan, zoom, parallax depth, whip pan, impact shake, hard cuts vs wipes/dissolves/flashes.
   - Typography & framing: aspect ratio / letterbox bars, title card fonts/style, subtitles/captions if any.
   - Explicitly explain **what happens at `t=106s`** and why it stands out visually/stylistically!
5. **Shot table & Pipeline hypothesis** in `teardown/hai-ba-trung/shots.md`:
   - Media facts + Audio profile + Visual Craft Bible (art style, hex palette, camera grammar, transitions, typography, `t=106s` spotlight).
   - Shot-by-shot table (for the full video if <=3 min, or the `t=106s` showcase window + opening/ending if >3 min): shot #, start-end, duration, on-screen action, camera move, lighting/palette, transition, likely animation technique.
   - **Free/local pipeline hypothesis for rebuilding this style for our 60s *Tưởng Giới* teaser**: specifically recommend the best local rendering engine in this repo (e.g., HyperFrames HTML/CSS/SVG/Canvas2D, Three.js 2.5D layered planes, Canvas2D procedural illustration/rig, etc.) and free/local audio route. Explain *why* that stack matches this video's visual DNA and how it contrasts with both papercraft and a typical action animation.

## Evidence rules
Label every claim: VERIFIED (observed in downloaded file/frames/metadata), CLAIMED (creator's description/comments), UNVERIFIED (your inference/hypothesis). NOT FOUND is acceptable.

## Hard rules
1. No raw HTML/JSON dumps to terminal or files; extract fields by Python script in `_mb/hai-ba-trung/`.
2. UTF-8 everywhere; in Python use `encoding="utf-8"` and `sys.stdout.reconfigure(encoding="utf-8")`. Avoid the dollar sign in shell strings.
3. Windows: pass `C:/...` paths to native tools. `ffmpeg`, `ffprobe`, `yt-dlp`, `python` are on PATH.
4. Keep every script cleanly under 1000 lines.

## Done when
- `source/hai-ba-trung/source.mp4` exists and `ffprobe` confirms duration/resolution.
- `source/hai-ba-trung/post.md` exists with metadata and Process clues.
- `teardown/hai-ba-trung/frames/` has 16-20 keyframes and `teardown/hai-ba-trung/contact.jpg` exists.
- `teardown/hai-ba-trung/shots.md` has Media facts, Audio profile, Visual Craft Bible (with hex palette and `t=106s` spotlight), Shot table, and Free/local pipeline hypothesis. Re-read to verify before reporting.

## Last action (mandatory)
hc send t18k "td-haibatrung finished: N shots, file teardown/hai-ba-trung/shots.md, contact teardown/hai-ba-trung/contact.jpg"
(replace N with real shot count). If blocked or partial, still send with true state.
