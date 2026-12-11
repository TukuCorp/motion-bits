# motion-bits

Short animated videos, small games and visual designs, made by agents with free/local tools. One folder per production: script, shots, renders and QA evidence together, so any agent can pick a film up cold.

[![Tưởng Giới v8 teaser — watch on YouTube](https://img.youtube.com/vi/1oqUfLw-eis/maxresdefault.jpg)](https://youtu.be/1oqUfLw-eis)

**▶ [Tưởng Giới – Đứa Con Trở Về · teaser v8 (fan-made)](https://youtu.be/1oqUfLw-eis)** — Public, 60.0 s, 1440p, channel Tung Ho (@TH-jy9fj). Non-commercial fan film inspired by Nhất Quang's novel *Tưởng Giới* (2022); not affiliated with the author or publisher.

## Flagship: Tưởng Giới v8

A 60-second ink-wash (*thủy mặc*) teaser in 10 beats: Linh follows a single jade-bead → turtle-shell thread from a childhood promise, through Thanh Giang and the Mỏ Kim Tiền ambush, to opening the Thần Kim Quy seal. Final master: `productions/tuong-gioi-storyboard/v8/prod/final/tuong-gioi-v8-final-1440p.mp4` (2560×1440, 24 fps, AAC 320k, −14.0 LUFS). Run book: [`plans/2026-12-10-tg-v8-workflow.md`](plans/2026-12-10-tg-v8-workflow.md); storyboard page: [`v8/index.html`](productions/tuong-gioi-storyboard/v8/index.html).

| Cut | Status |
|---|---|
| **Final — subtitles A (lục bát verse), music B→C→B** | [Public · `youtu.be/1oqUfLw-eis`](https://youtu.be/1oqUfLw-eis) |
| Silent assembly; music A (Ru) / B (Hành trình) / C (Sử thi) | Unlisted review cuts uploaded 2026-12-10, removed by uploader after the final — local masters in `v8/prod/` |

Storyboard sketches (tracked SVGs, `v8/sketches/`):

| b01 · Lời hứa trong màn | b03 · Tộc Rùa Thanh Giang |
|---|---|
| ![b01](productions/tuong-gioi-storyboard/v8/sketches/b01.svg) | ![b03](productions/tuong-gioi-storyboard/v8/sketches/b03.svg) |

| b09 · Mở ấn Cây Đa Lớn | b10 · Áp-phích 想界 |
|---|---|
| ![b09](productions/tuong-gioi-storyboard/v8/sketches/b09.svg) | ![b10](productions/tuong-gioi-storyboard/v8/sketches/b10.svg) |

## Pipeline

```mermaid
flowchart LR
    Ref["Reference video<br/>teardown/ + transcripts"] --> Beats["Beat sheet<br/>10–12 beats, 1 set piece each"]
    Beats --> Sketch["SVG sketches / keyframes<br/>identity lock, one visual token"]
    Sketch --> Motion["Motion takes<br/>Veo F2V · HyperFrames · papercraft"]
    Motion --> Assembly["Assembly<br/>ffmpeg concat, subs, music/SFX mix"]
    Assembly --> QA["QA gate<br/>ffprobe + keyframes + loudness"]
    QA --> Publish["Upload<br/>credits + licence lines"]
    Games["games/studio/<br/>Claude-Code-Game-Studios"] -.-> Beats
```

Gates, in order: beat sheet approved → shot 1 passes a look check → full cut checked with ffprobe duration, loudness (−14 LUFS target) and keyframe screenshots actually opened. "Done" means a rendered file you have watched, not a script that ran.

## What's here

| Path | Contents |
|---|---|
| `productions/tuong-gioi-storyboard/` | *Tưởng Giới* ink teaser, v5→v11 iterations; v8 is the released cut |
| `productions/tuong-gioi/`, `…-binhngo/`, `…-haibatrung/` | Papercraft folklore shorts (shots, audio, check) |
| `teardown/` | Frame-by-frame analysis of reference videos |
| `games/studio/` | Claude-Code-Game-Studios template — open the agent in that folder; its own `CLAUDE.md` applies |
| `scripts/` | Assembly, brief generators, skill installer |
| `plans/` | Workflow run books (start with the v8 plan above) |
| `source/` | Downloaded inputs + transcript library — **git-ignored, local only** |
| `.claude/skills/`, `.opencode/skills/`, `.agents/skills/` | Skill copies per harness; re-sync with `scripts/install_skills.py`, edit the source list there, not the copies |

Rendered media (`*.mp4`, `*.png`, `*.wav`, …) is git-ignored by design: **code, docs and SVG sketches are in Git; renders stay local.** `AGENTS.md` is the authoritative rule set for agents working here.

## Stack

| Layer | Tools |
|---|---|
| Scenes | `papercraft` (three.js pop-up diorama, `capture.py` → stills/MP4), `pixelcore` (pixel-art film/games) |
| Video | HyperFrames (`npx hyperframes`, local render), ffmpeg 8 |
| Style | `huashu-art-motion` (ink + 36 styles), `anidoodle` (32 hand-drawn styles), `line-art-animation` (SVG ink figures), `reverse-any-video`, `style-sampling`, `media-use` |
| Design/motion | `impeccable`, `animate`, `choreograph`, `review-animations` |
| Reference | `yt-dlp` transcripts (see the table in `AGENTS.md`), `hex` meeting search, `browse` (Helium) for uploads |

## Rebuild the v8 final

```powershell
python -X utf8 productions/tuong-gioi-storyboard/v8/prod/tools/render_s10.py
python -X utf8 productions/tuong-gioi-storyboard/v8/prod/tools/assemble_v8.py
python -X utf8 productions/tuong-gioi-storyboard/v8/prod/tools/v8_check.py
python -X utf8 productions/tuong-gioi-storyboard/v8/prod/subs/build_subs.py
python -X utf8 productions/tuong-gioi-storyboard/v8/prod/final/mux_final.py <master.wav> --skip-loudnorm
ffprobe -v error -show_entries format=duration,size productions/tuong-gioi-storyboard/v8/prod/final/tuong-gioi-v8-final-1440p.mp4
```

## Credits

- Motion/images: Google Flow (Nano Banana, Veo 3.1 Lite); music: Google Flow Music, mixed B→C→B.
- Fonts: Ma Shan Zheng, Noto Sans/Serif (SIL OFL). Lục bát subtitles: original.
- SFX from Freesound under CC BY 4.0 / CC0 — exact attribution and modification notes in [`v8/prod/final/YT-DESCRIPTION.txt`](productions/tuong-gioi-storyboard/v8/prod/final/YT-DESCRIPTION.txt), which is also the video description.

## Rules

- Free/local first; ask before any paid API or account spend.
- Labor to free OpenCode lanes; the planning session verifies and publishes.
- Keep code files ≤ 1000 lines.
