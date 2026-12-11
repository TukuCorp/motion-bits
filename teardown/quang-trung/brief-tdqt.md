# Brief tdqt: proper shot-by-shot teardown of "Quang Trung Đại Phá Mãn Thanh – Phần 1"

Project root: `C:/Users/tukum/Downloads/motion-bits`
Source (already downloaded, git-ignored): `source/quang-trung/source.mp4` (550.7 s), subtitles `source/quang-trung/source.vi.vtt`, metadata `source.info.json`, `source.description`. URL: https://youtu.be/oW6MrlwbT_o
Format to copy exactly: `teardown/binh-ngo/shots.md` (+ its `frames/shot_NNN.jpg` and `contact.jpg`). Existing shallow notes: `teardown/quang-trung/LOOK.md` (keep; your file goes deeper). Method: the analysis steps of the `reverse-any-video` skill in `.claude/skills/reverse-any-video/` (read its SKILL.md), WITHOUT rebuilding a HyperFrames project.

## Goal
`teardown/quang-trung/shots.md` + `teardown/quang-trung/frames/shot_NNN.jpg` (one keyframe per shot; cut detection at a lower threshold than LOOK.md's 0.3, e.g. 0.12, plus manual splits where a held painting changes) + `contact.jpg`, so the v11 team can copy HOW this channel stages and animates heroes, deities and battles.

## Why
v11 Sơn Tinh / Thủy Tinh frames came out looking like game-style AI deities. The user wants the reference video's way of drawing and moving characters applied. LOOK.md only has 12 cuts and contact strips; frames/ is empty.

## Tasks
1. Act structure of the whole 551 s with timestamps (VERIFIED from frames + subtitles).
2. Shot table for every shot in 0-90 s, 300-380 s and 440-551 s (the climax): id, in/out, duration, framing (wide/medium/close), subject, character scale in frame (% height), camera move (push/drift/static, est. %), what moves (parallax layer, FX, character body part), light source, palette, transition, audio event at the cut (music hit, SFX, VO) from listening via `ffmpeg -af ebur128`/silencedetect + subtitles. Label every claim VERIFIED / UNVERIFIED (inferred).
3. **Character design section** (the main deliverable): for every hero/general/army shot: proportions (human scale, never colossal monsters?), costume pieces, armor material, headgear, face treatment, how power/importance is shown (low angle, light, banner, name tag, crowd), how supernatural or large-scale force is shown (environment, fire, weather, crowd size) instead of giant bodies. Crop 6-10 character close-ups into `frames/char_NN.jpg`.
4. **Battle/FX section**: the climax shot by shot: what is animated vs held, cut rhythm (s per shot), explosion/fire/arrow treatment, anticipation → impact → aftermath if present, how the score and SFX rise.
5. **Transfer to v11** (≤ 20 bullets): concrete rules for drawing Sơn Tinh and Thủy Tinh and staging b09-b11r in this style, each tied to a shot id.

## Constraints
Write only in `teardown/quang-trung/`. No downloads (the file is on disk), no browser. Copy no frames into productions; this is look reference only. ≤ 600 lines in shots.md.

## Done when
1. shots.md has the 5 sections; every shot row has a matching frames/shot_NNN.jpg; char crops exist.
2. contact.jpg exists and you opened it.

## Report-back (mandatory last action)
`hc send t1m0 "tdqt finished: <N> shots, <M> char crops, shots.md written"`
