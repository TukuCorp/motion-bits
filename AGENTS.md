# motion-bits

Short animated videos and visual designs, made by agents with free/local tools.

## Stack
- **Scenes:** `papercraft` skill (pop-up paper diorama, three.js; `capture.py` renders stills/MP4) and `pixelcore` (pixel-art films).
- **Video:** HyperFrames (`npx hyperframes`, local render). Skills: `hyperframes`, `hyperframes-cli`, `reverse-any-video`, `style-sampling`, `media-use`, and `reav` (measured, timecoded teardowns of a source video: cuts, pace, finish, sound; writes `teardown/` evidence and a recipe; run its `scripts/doctor.py` first).
- **Style skills (added 2026-12-09):** `huashu-art-motion` (ink and 36 art styles, film gate), `anidoodle` (32 hand-drawn code styles), `line-art-animation` (SVG ink figures).
- **Design:** `impeccable` and the emilkowalski skills (`animate`, `choreograph`, `review-animations`, ...).
- **Generated assets:** `/banana` (global skill): Nano Banana 3 stills, Veo clips and Flow Music through Flow, with a credit budget and ledger. Use it instead of the per-production Flow scripts.
- **One Omni shot:** `python -X utf8 scripts/omni_shot.py <shot>.txt` paints the free still; look at it, then `--pay 30` buys one 10 s 720p take and checks its motion. Paid, so ask first. `scripts/motion_check.py` checks any clip. Tests: `python -X utf8 -m pytest -p no:cacheprovider tests`.
- **CLIs already on PATH:** ffmpeg 8, yt-dlp, Node 24, browse (Helium), hex.

Skills are copies in `.claude/skills`, `.opencode/skills` and `.agents/skills` (Claude Code, OpenCode, agy). Re-sync from `_mb/src` clones with `python -X utf8 scripts/install_skills.py`; edit the list there, not the copies.

## Transcript library (`source/<id>-transcript/`)

Raw EN transcripts of reference/workflow videos live here, one `.txt` per video: 3‑line header (`# title` / `# watch URL` / `# duration=… · source=manual|auto … built from JSON3 caption events`), then `[MM:SS]` lines rebuilt from caption events (no rolling‑caption duplication). **Check on disk before fetching:** `source/` is git‑ignored, so grep/glob skip it and falsely report a transcript missing — use `Get-ChildItem source -Directory` or `rg --no-ignore <id> .`. Reuse an existing file as‑is (raw is the default; make `-plain`/`-cleaned` variants only when asked). When fetching a new one, add a row below. Builder: `python -X utf8 scripts/fetch_transcript.py <id> ...`.

| Video | Duration | Captions | File (`source/…`) |
|---|---|---|---|
| `_m7oNOKvm_w` — The Only Industry‑Level Pipeline for AI Animated Characters (Higgsfield Animation; now titled “AI Animation for Beginners (Full Guide)”) | 1424s | manual en | `_m7oNOKvm_w-transcript/_m7oNOKvm_w-the-only-industry-level-pipeline-for-ai-animated-characters.txt` (428 lines, ~4,402 words) |
| `zakFNEOPq0M` — Making AI Animation with a Traditional Animator's Mindset (Flick) | 577s | auto en‑orig | `zakFNEOPq0M-transcript/zakFNEOPq0M-making-ai-animation-with-a-traditional-animators-mindset.txt` (71 lines, ~1,494 words) |
| `qqX2U9uk4Pg` — Master AI Animation in 3 Steps: Full Beginner Workflow | 2813s | manual en | `qqX2U9uk4Pg-transcript/qqX2U9uk4Pg-master-ai-animation-in-3-steps-full-beginner-workflow.txt` (875 lines, ~10,438 words) |
| `Lu8XtPFV2gw` — I Tested the Craziest Use Cases for Nano Banana 3 (Insane Results!) | 636s | manual en | `Lu8XtPFV2gw-transcript/Lu8XtPFV2gw-i-tested-the-craziest-use-cases-for-nano-banana-3-insane-results.txt` (+ `-plain.txt`, `-cleaned.txt`) |
| `867vfqu3Z5Q` — How to Reverse Engineer Any Video (Tonbi's AI Garage) | 1004s | auto en‑orig | `PLDdUVGwLJW7I-transcripts/01-867vfqu3Z5Q-how-to-reverse-engineer-any-video.txt` |
| `jTc7a5_NPuw` — I Tested the First "Design Taste" Model (It Actually Gets UX) | 810s | manual en | `PLDdUVGwLJW7I-transcripts/02-jTc7a5_NPuw-i-tested-the-first-design-taste-model-it-actually-gets-ux.txt` |
| `JOYoetswdQY` — How to Make 2D AI Animation with Seedance (Without Wasting Credits) | 811s | auto en‑orig | `PLDdUVGwLJW7I-transcripts/03-JOYoetswdQY-how-to-make-2d-ai-animation-with-seedance-without-wasting-cr.txt` |
| `rtTasuhY1qg` — How to Edit Music in Trailers Like HBO (Story Slice) | 1324s | auto en‑orig | `rtTasuhY1qg-transcript/rtTasuhY1qg-how-to-edit-music-in-trailers-like-hbo.txt` (134 lines, ~2,318 words; + `-cleaned.txt`) |
| `rRql8l-XNBI` — How To Save Credits Making AI Animation (Full Scene Breakdown) (Higgsfield Animation) | 1746s | manual en | `rRql8l-XNBI-transcript/rRql8l-XNBI-how-to-save-credits-making-ai-animation-full-scene-breakdown.txt` (554 lines, ~5,275 words) |
| `Bp54xQIiUFY` — The Only Al Animation Tutorial You Need for Action Scenes | 1276s | manual en | `Bp54xQIiUFY-transcript/Bp54xQIiUFY-the-only-al-animation-tutorial-you-need-for-action-scenes.txt` (407 lines, ~4,032 words) |
| `s-eeHOkkLss` — Hell Grind: Rebuilding Our Biggest Fight Scene from Scratch (Higgsfield AI) | 1119s | manual en | `s-eeHOkkLss-transcript/s-eeHOkkLss-hell-grind-rebuilding-our-biggest-fight-scene-from-scratch.txt` (296 lines, ~2,942 words) |
| `_pCSCiFnKPg` — ITOKIRI Breakdown: How To Make Insane AI Anime Using Kling 4.5 (Higgsfield) | 1845s | manual en | `_pCSCiFnKPg-transcript/_pCSCiFnKPg-itokiri-breakdown-how-to-make-insane-ai-anime-using-kling-4-5.txt` (581 lines, ~5,244 words) |
| `reFzEtCG_m8` — How To Animate a Short Film with Blender + Higgsfield (Breakdown) | 1685s | manual en | `reFzEtCG_m8-transcript/reFzEtCG_m8-how-to-animate-a-short-film-with-blender-higgsfield-breakdown.txt` (481 lines, ~5,154 words) |
| `CfXDb4IO4FY` — Is Kling 4.5 The Best Model For AI Animation? (Higgsfield Animation) | 1433s | manual en | `CfXDb4IO4FY-transcript/CfXDb4IO4FY-is-kling-4-5-the-best-model-for-ai-animation.txt` (389 lines, ~3,635 words) |
| `LFxKd0FbuQ4` — How To Make Epic Anime Using AI (Full Tutorial) (Higgsfield Animation) | 1403s | manual en | `LFxKd0FbuQ4-transcript/LFxKd0FbuQ4-how-to-make-epic-anime-using-ai-full-tutorial.txt` (413 lines, ~4,138 words) |
| `JiNEHqDYla4` — Omni Flash + Nano Banana = CRAZY Animations (Joseph Martin) | 482s | auto en‑orig | `JiNEHqDYla4-transcript/JiNEHqDYla4-omni-flash-nano-banana-crazy-animations.txt` (165 lines, ~1,110 words) |
| `-M_xe0qRhhA` — How to Make a Horror Anime with Claude Opus 5.6 (Full Workflow) (Higgsfield Animation) | 1508s | manual en | `-M_xe0qRhhA-transcript/-M_xe0qRhhA-how-to-make-a-horror-anime-with-claude-opus-5-6-full-workflow.txt` (399 lines, ~3,658 words) |

Playlist `PLDdUVGwLJW7I` has its own index: `source/PLDdUVGwLJW7I-transcripts/INDEX.md`.

## Rules
- Free/local first. Ask before any paid API or account spend.
- Labor goes to OpenCode `opencode/tinsel-alpha-free` lanes; the Claude session plans, verifies and publishes. Keep Claude weekly quota burn at or under 3% per task.
- Layout: `source/` downloaded inputs (git-ignored), `teardown/` analysis of a source video, `productions/<slug>/` one folder per video (script, shots, renders), `_mb/` scratch (git-ignored).
- Done means a rendered file you have opened: ffprobe duration plus keyframe screenshots you looked at.
- Keep code files at 1000 lines or fewer.
