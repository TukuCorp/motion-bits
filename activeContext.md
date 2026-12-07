# motion-bits — activeContext

## 2026-12-07 — Project setup + folklore video remake (demo 1)

**Goal:** Reverse-engineer how the video at x.com/xikhar/status/2129317488941048166 was made, then make a full video in the same style that retells a different local folklore.
**Constraints:** Claude weekly quota burn ≤3%. All labor goes to `opencode/tinsel-alpha-free` lanes via /necro. Claude only plans, verifies and publishes. Install skills project-local for Claude, agy and OpenCode.
**Out of scope:** global installs; tools unrelated to video, game or design.
**Check:** final mp4 plays end to end; teardown doc matches the source shot by shot; installed skills load in each harness.

### Phase 1 — Setup (necro, tinsel)
- [x] Lane A: read the star list github.com/stars/tukumalu/lists/skills-plugins → shortlist video/game/design skills with install commands (`mb-skills.md`, 12 of 39 kept; top pick xikhar/papercraft, by the same author as the source post)
- [x] Lane B: read the star list github.com/stars/tukumalu/lists/tool → shortlist video/game/design tools (`mb-tools.md`, 8 of 40 kept; top pick heygen-com/hyperframes, which ships a `reverse-any-video` skill)
- [x] Claude: approve shortlist; install into `.claude/skills`, `.agents/skills` (agy) and `.opencode/skills`; write project `CLAUDE.md` + `AGENTS.md` (29 skills via `scripts/install_skills.py`; game template whole in `games/studio/`)
- [x] Check: each harness lists the skills (headless prompt to OpenCode/tinsel, agy and Claude haiku all named papercraft, pixelcore, hyperframes, reverse-any-video, impeccable, animate)

### Phase 2 — Teardown (necro, tinsel + browse in Helium)
- [x] Lane C: open the tweet in Helium, save the thread text, the replies (creator often names tools) and the mp4 → `source/`
- [x] Lane D: ffmpeg scene split + keyframes + audio/VO transcript → `teardown/shots.md` (11 shots, 59.7 s, no narration)
- [x] Claude: verify the teardown against the keyframes; write `pipeline.md` (post text checked against yt-dlp metadata; shots 3 and 11 checked by eye)

### Phase 3 — Full video: "Tưởng Giới" (Nhất Quang, 2022), adapted with the author's permission (user, 2026-12-07); credit the novel
Decisions: free/local tools; tinsel builds, gated on shot 1 passing a look check against the source frames.
- [x] Pick the tale
- [x] Lane `tuonggioi`: plot, characters, places, 10-12 set pieces → `productions/tuong-gioi/research.md` (11 set pieces, 60 s; sources include the author's blog sample chapters 1, 2, 7; chapter 7 claims checked by Claude)
- [x] User approves the beat sheet: as-is, a "teaser" ending at the banyan seal (2026-12-07)
- [x] Lane `shot01` (tinsel, goal mode): build + render shot 1 → `productions/tuong-gioi/shots/s01/`; Claude look-checks against `teardown/frames/`
  - Round 1 (2026-12-07): passes the technical checks (5.0 s, 1080p60, audio); look fails: tiny unreadable characters, 85% bare floor, weak push-in, generic props. Fix round sent (user chose tinsel fix over Claude polish). If round 2 still fails, escalate: Claude polishes shot 1 (~1-2% weekly).
  - Round 2: real push-in, readable beat, Vietnamese props, barePct 71/73/79 (start/mid/end). User accepted shot 1 as the template.
- [x] Shots 2-11 on tinsel from `shot-brief-template.md` (`scripts/make_shot_briefs.py`); lanes never edit `shared/pieces.js`
  - All 11 accepted after at most one look-check fix each (s11 took three for the sign spelling and capitals). Fixes: s02 costume, s03 push-in, s05-s07 canonical Linh, s07 money heaps, s08 key/cage action, s09 Cuội readable, s10 banyan aerial roots, s11 sign "TƯỞNG GIỚI".
  - Standard: the beat must read in mid/end frames; density over 72 accepted (s01 79, s04 79 end)
- [x] Score: tinsel lane `mb-score` → `productions/tuong-gioi/audio/score.wav` (paper-music.js felt piano, 60.0 s, 48 kHz, -23.1 LUFS, beat gap 21.5-22.1 s)
- [x] Assembly: `scripts/assemble.py` (hard-cut concat + score, foley -6 dB, loudnorm -21 LUFS) → `productions/tuong-gioi/tuong-gioi.mp4`; check ffprobe + keyframes

### Results (2026-12-07)
- `productions/tuong-gioi/tuong-gioi.mp4`: 60.15 s, 1920x1080 @ 60 fps, -20.8 LUFS (source -21.2), LRA 5.1, 147 MB master
- `productions/tuong-gioi/tuong-gioi-share.mp4`: 46 MB (6 Mbps, under the browse 50 MB upload cap), novel credit in title/comment metadata
- Proof: `productions/tuong-gioi/check/contact.jpg` (one frame per shot, all 11 in order, ending on the "TƯỞNG GIỚI" sign)
- Not checked by ear: the score and foley mix (no audio judgment possible here)
- Published (public) on YouTube, tukumalu91 / @TH-jy9fj, 2026-12-07: https://youtu.be/zcWBAGtPGHE (1080p60 share copy, 46 MB; credit to Nhất Quang in the description; not made for kids)
- [ ] Deferred: merge `local-pieces.js` into `shared/` (only matters for future shots); optional density polish

### Human checkpoints
Shortlist approval · Helium login/handoff if X blocks · folklore choice · paid gen-API spend

## 2026-12-07 — s04 Fallen Offering by the Lake
- [ ] Build shots/s04 (index, scene, local-pieces, harness copy)
- [ ] Capture start/mid/end/test/key + clip 6s60 --audio --verify-frames 4
- [ ] measure dusk + target, fix <=3 rounds
- [ ] NOTES.md + hc send t17j
- [x] Build shots/s04
- [x] Capture stills + clip 6s60 (ffprobe 6.000s 1080p60 AAC; barePct 75.6/75.7/79.3)
- [x] measure dusk + target, 3 fix rounds
- [x] NOTES.md written; hc report next


## 2026-12-07 — Tưởng Giới teaser v2 (Bình Ngô style) & v3 (Hai Bà Trưng style)

**Goal:** Produce two new versions of the existing *Tưởng Giới* 60s teaser (`productions/tuong-gioi/`), each reverse-engineered from a Vietnamese animated reference video:
- **v2 (`tuong-gioi-binhngo`):** style/workflow reverse-engineered from `https://www.youtube.com/watch?v=sMeWmUlzz74` (Bình Ngô Đại Chiến hoạt hình)
- **v3 (`tuong-gioi-haibatrung`):** style/workflow reverse-engineered from `https://www.youtube.com/watch?v=vqvXYvF4Yes&t=106s` (Hai Bà Trưng hoạt hình, note `t=106s` focal moment)

**Constraints:**
- Same workflow/process: `/necro` OpenCode `opencode/tinsel-alpha-free` lanes for all heavy labor (teardown, shot builds, audio/score).
- Higher-intellect work (planning, visual look-checks, pipeline design, verification, assembly) by agy.
- **Hard quota cap:** agy weekly quota burn <= 8% (baseline at start: `gemini_weekly` 88% remaining -> hard floor **80%** remaining; re-check with `quota-axi --provider agy --full --max-age 5m` after each phase).
- Free/local tools only; ask before any paid API spend.
- Done means rendered MP4s opened and verified (ffprobe duration/loudness + keyframe contact sheets inspected by eye).

### Phase 1 — Teardown (necro, tinsel)
- [x] Lane `td-binhngo`: download + teardown `sMeWmUlzz74` -> `source/binh-ngo/` + `teardown/binh-ngo/shots.md`, frames, `contact.jpg`
- [x] Lane `td-haibatrung`: download + teardown `vqvXYvF4Yes` (extra focus around `t=106s`) -> `source/hai-ba-trung/` + `teardown/hai-ba-trung/shots.md`, frames, `contact.jpg`

### Phase 2 — Verify teardowns & design pipelines (agy)
- [x] Inspect both `contact.jpg` + key frames and `shots.md`; check quota
- [x] Write `productions/tuong-gioi-binhngo/pipeline.md` + `shared/ink-engine.js` and `productions/tuong-gioi-haibatrung/pipeline.md` + `shared/comic-engine.js` (reusing `productions/tuong-gioi/research.md`)
- [x] User instructed to proceed directly with Bình Ngô while waiting, then upload both to YouTube

### Phase 3 — Pilot shot 1 for v2 & v3 (necro, tinsel + agy look-check)
- [x] Build & render shot 1 for v2 (`bn-s01`, passed Round 2 after high-key silver-mist silhouette fix) and v3 (`hbt-s01`, passed Round 2 after diacritic + poster crop fix)

### Phase 4 — Remaining shots + audio/scores (necro, tinsel + agy look-check)
- [x] Build & render all remaining shots for v2 (`bn-s02`..`bn-s11`) and v3 (`hbt-s02`..`hbt-s10`), every shot visually look-checked via `sheet.jpg`
- [x] Synthesize procedural scores: `bn-score` (−13.4 LUFS, D minor/ngũ cung epic trailer) and `hbt-score` (−14.3 LUFS, LRA 11.8 LU, silence dip + `t=106s` quiet pivot + war horns)

### Phase 5 — Assembly, verification & YouTube publish (agy + necro `yt-upload`)
- [x] Assemble `productions/tuong-gioi-binhngo/tuong-gioi-binhngo.mp4` (60.00s, 1920×824 @ 24fps, 32.9 MB, −12.9 LUFS, LRA 4.4 LU) and `productions/tuong-gioi-haibatrung/tuong-gioi-haibatrung.mp4` (60.00s, 1920×1080 @ 24fps, 21.1 MB, −13.7 LUFS, LRA 9.5 LU)
- [x] Inspect both contact sheets (`check/contact.jpg`); publish both Public on YouTube (`tukumalu91 / @TH-jy9fj`, not made for kids, credit to Nhất Quang) via `yt-upload` lane
- **Results (2026-12-07):**
  - v2 (*Thủy Mặc Bình Ngô*): https://youtu.be/ZjFBFOIvhHg (`productions/tuong-gioi-binhngo/tuong-gioi-binhngo.mp4`, proof `check/contact.jpg`)
  - v3 (*Motion Comic Hai Bà Trưng*): https://youtu.be/cfYVfHCsSa0 (`productions/tuong-gioi-haibatrung/tuong-gioi-haibatrung.mp4`, proof `check/contact.jpg`)
  - Quota (`agy`): `gemini_weekly` 88% → **80%** remaining (**8% burn**, on cap). All necro lanes cleaned up.

## 2026-12-07 — GitHub repo tukucorp/motion-bits
- [x] Create public repo `tukucorp/motion-bits` (same name as local folder)
- [x] Code/docs only: ignore rendered media (`*.mp4/wav/mp3/png/jpg/gif/...`); renders stay local
- [x] `git init -b main`, add, commit, push `main`
- [x] Verify: remote `main` matches local HEAD; no tracked file >100 MB

## 2026-12-08 — Local cleanup: productions intermediates (medium scope)
**Goal:** Remove >100 MB / intermediate bulk from local folder, leaving key docs, code, and final videos.
**Decisions (user, 2026-12-08):** medium scope (productions/ only; `source/` and `_mb/` untouched); keep `tuong-gioi.mp4` master (140 MiB) as exception; masters only (delete `-share`/`-720p` derivatives).
- [x] Dry-run manifest: 216 files, 885.1 MiB in `productions/` — 4 derivative finals (126.2 MiB), 43 shot MP4s (412.7 MiB), 166 `frames/` stills (313.2 MiB), 3 `score.wav` (33.0 MiB); no tracked files, no masters in list
- [x] Delete manifest files; prune now-empty `frames/` dirs
- [x] Verify: 3 masters intact; `check/` proof stills + code/docs kept; `source/` (234.3 MiB) and `_mb/` (1487.0 MiB) untouched; git tree shows no tracked deletions
- **Results (2026-12-08):** deleted 216 files / 885.1 MiB, pruned 43 empty `frames/` dirs. `productions/` now 198 files / 219.7 MiB; only files >10 MiB left are the 3 masters (`tuong-gioi.mp4` 140.1 MiB 60.15 s, `tuong-gioi-binhngo.mp4` 31.4 MiB 60.0 s, `tuong-gioi-haibatrung.mp4` 20.2 MiB 60.0 s — ffprobe-checked). Deleted intermediates are regenerable from kept code (`scene.js`/`index.html`/`make_score.py`); `-share`/`-720p` encodes remain published on YouTube.

## 2026-12-08 — Local cleanup: full clean source/ + _mb/
**Goal:** Empty the two remaining bulk dirs (`source/` downloads, `_mb/` scratch/clones/venv); keep empty top-level dirs, all tracked code/docs, and final masters.
**Decisions (user, 2026-12-08):** full clean of both. Note: installed skill copies (`.agents/`, `.claude/`, `.opencode/`) are tracked and unaffected; `_mb/src` clones can be re-cloned for future `install_skills.py` re-syncs, `_mb/venv` recreated.
- [x] Inventory: `source/` 6 files / 234.3 MiB (3 MP4s + 3 `post.md`); `_mb/` clones (hyperframes/impeccable/papercraft/pixelcore/game-studios, incl. `.git`) + venv + lane scratch
- [x] Delete all contents of `source/` and `_mb/`
- [x] Verify: both empty; masters ffprobe-intact; git shows no tracked deletions
- **Results (2026-12-08):** deleted `source/` 6 files / 234.3 MiB and `_mb/` 23,533 files / 2,165.8 MiB (incl. clone `.git` histories), zero errors; both dirs left empty in place. Masters re-checked by ffprobe (60.15 s / 60.0 s / 60.0 s, sizes unchanged). To regrow if needed: re-download source videos (URLs in `teardown/*.md` briefs), re-clone skill sources into `_mb/src/` for `install_skills.py`, recreate `_mb/venv`.
