# motion-bits

Short animated videos, small games and visual designs, made by agents with free/local tools.

## Stack
- **Scenes:** `papercraft` skill (pop-up paper diorama, three.js; `capture.py` renders stills/MP4) and `pixelcore` (pixel-art films and games).
- **Video:** HyperFrames (`npx hyperframes`, local render). Skills: `hyperframes`, `hyperframes-cli`, `reverse-any-video`, `style-sampling`, `media-use`.
- **Style skills (added 2026-12-09):** `huashu-art-motion` (ink and 36 art styles, film gate), `anidoodle` (32 hand-drawn code styles), `line-art-animation` (SVG ink figures).
- **Design:** `impeccable` and the emilkowalski skills (`animate`, `choreograph`, `review-animations`, ...).
- **Games:** `games/studio/` is the Claude-Code-Game-Studios template. Open the agent in that folder; its own CLAUDE.md, hooks and skills apply there.
- **CLIs already on PATH:** ffmpeg 8, yt-dlp, Node 24, browse (Helium), hex.

Skills are copies in `.claude/skills`, `.opencode/skills` and `.agents/skills` (Claude Code, OpenCode, agy). Re-sync from `_mb/src` clones with `python -X utf8 scripts/install_skills.py`; edit the list there, not the copies.

## Rules
- Free/local first. Ask before any paid API or account spend.
- Labor goes to OpenCode `opencode/tinsel-alpha-free` lanes; the Claude session plans, verifies and publishes. Keep Claude weekly quota burn at or under 3% per task.
- Layout: `source/` downloaded inputs (git-ignored), `teardown/` analysis of a source video, `productions/<slug>/` one folder per video (script, shots, renders), `_mb/` scratch (git-ignored).
- Done means a rendered file you have opened: ffprobe duration plus keyframe screenshots you looked at.
- Keep code files at 1000 lines or fewer.
