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

## 2026-12-08 — Tưởng Giới storyboard v4 (two styles, legends-assembly highlight)

**Goal:** One HTML artifact, mostly pictures and few words: (1) a diagnosis of the 3 existing teasers, (2) a 60 s / ~12-beat teaser storyboard for the full Tưởng Giới story, drawn twice (Bình Ngô ink + Vinamation flat comic), with a **legends assembly** highlight (Kim Quy, Cuội, Hằng, Thạch Sanh, Sơn Tinh/Thủy Tinh, Phượng Hoàng), (3) a hill-climb brief for tonight's necro/tinsel run.
**Decisions (user, 2026-12-08):** two parallel boards; 60 s ~12 beats; panels from local CPU diffusion plus agy-native Nano Banana (or Higgsfield, free tier only).
- [x] Beat sheet (12 beats, story order, durations, shot/camera, which style motifs to borrow from which teardown frame)
- [x] Style bibles: ink (BN) + flat (HBT), with palettes, line, type and motion grammar taken from the teardown frames
- [x] Image route: check agy image generation + local CPU diffusion; pilot 3 panels per style; look-check
- [ ] (10/28 done; agy image cap hit, resets ~20:30 ICT) Generate 2×12 panels (+ highlight inserts); look-check every panel
- [x] Build the HTML artifact (diagnosis → beat strip → two boards → highlight → hill-climb brief); shot.py phone check; publish
- [x] Hill-climb brief for the tinsel overnight run: Goal/Why/Constraints/Out of scope/Check, score rubric, turn/spend cap, output location
- **Results (2026-12-08):** artifact https://claude.ai/artifact/19MG717BexvW5DvPb6Lk31 (source `productions/tuong-gioi-storyboard/site/`, prompts `beats.json`). agy image gen: 10 panels cost ~4% Gemini weekly (77→73%), then 429 cap on the image model (resets ~13:30 UTC). Phone screenshot checked.
- [x] (2026-12-08) Score cue sheet added to artifact: intensity curve with 12 sync hits and 3 silences, 3 leitmotifs (À ơi lullaby / Thiên mệnh / Tín lực), instrument×beat grid (13 Vietnamese instruments + voice), ink vs flat arrangement per beat. Data in `beats.json` → `music`. Missing panels now auto-appear when dropped into `site/img/` (republish only).
- [ ] (2026-12-08) Missing 18 panels: `gen_panels.py` waits until 13:35 UTC then generates via agy (user approved agy quota tonight); then prep.py + republish.
- [ ] (2026-12-08) Necro tinsel lanes `sb-inst` (Vietnamese instruments) + `sb-voice` (hát ru, chant, SFX): free-licence audio (CC0/PD/CC-BY/Pixabay; no NC/ND) → `audio/sb-*.md`, files in `_mb/sb-audio/`. Verify licences, then hand to overnight score lane.
- [x] (2026-12-08) sb-voice done: 20 files (CC0/CC-BY/PD; 4 licences spot-checked OK). Authentic hát ru NOT FOUND → đàn bầu carries lullaby; chants generic. Files are Freesound HQ previews (MP3).
- [ ] (2026-12-08) Subtitles: trailer narrator, VI burned-in + EN .srt, 8 slots; `subtitles/run_subs.py` waits for panels DONE then agy writes `subs.json` + SRTs; page reads `subtitles/subs.json` on republish.
- [x] (2026-12-08) sb-inst done: 18 files, 7 authentic VN instruments + substitutes; licences spot-checked. Lanes + watcher removed.
- [x] (2026-12-08) Papercraft added as 3rd style (page + beats.json style.paper).
- [ ] (2026-12-08) Panels one style at a time: ink → flat → paper (gen_panels.py, writes DONE-<style>.txt); subs wait for DONE-ink.txt. Overnight: finish thủy mặc teaser first, then comic, then paper.
- [x] (2026-12-08) Night run book: `productions/tuong-gioi-storyboard/night/NIGHT-RUN.md` + `night/items-all.tsv` (42 shot items) + page section #runbook. Decisions: unlisted upload to @TH-jy9fj (tukumalu91) via browse/Helium; Sonnet cap 10% weekly, wake 20 min; fallback reuse & ship. User launches Sonnet.
- [x] (2026-12-09) Night run (coop tg-night): ink teaser v4 uploaded unlisted https://youtu.be/GAbqeWOX4Ow — 60.000 s, -14.0 LUFS, 14/14 shots passed agy P3; details night/RESULT.md. tinsel-alpha-free deprecated mid-run → muse-ember-1.1-free. Comic (7/14 panels) and paper (0) left for morning.

## 2026-12-09 — Ink teaser v5 motion overhaul (plan only)
Plan: plans/2026-12-09-tg-ink-v5-motion-plan.html. Finding: Bình Ngô ref non-camera motion median 24.9% vs v4 3.5% (v4 = frozen panels + camera). Awaiting user go before PHASE-01.
- [x] PHASE-01 motion gate — v5gate done 2026-12-09: tests ALL PASS (re-run by Claude), v4 0/14 shots pass, ref 25.4% passes; runs/ink/MOTION-v4.md
- [~] PHASE-02 pilots (v5anim done 2026-12-09): b03 gate 0.269, b07 gate 0.273 (v4: 0.038 / 0.000); tests pass. agy judge FAILED them (2.0 / 1.8: pose-snapping with holds, chain continuity, girl/guards frozen in b07) → runs/ink/shots/JUDGE-pilots-v5.md. b06 plate trial not run (no plate yet).
- [ ] agy image schedule (user runs it): every 5 h at 07:30 / 12:30 / 17:30 / 22:30 ICT → `cd productions/tuong-gioi-storyboard && python -X utf8 runs/tools/gen_poses.py`. Queue runs/tools/pose-queue.tsv (22 images; window 1 = b07_p4, b06/b10 plates, b01 ×3, b05 ×2). Stops on 429; rerun next window.
- [ ] Next: fix pose-snapping before PHASE-03 (in-betweens + softer holds), then re-judge pilots
- [ ] PHASE-02 build_anim.py (poses + local warps + ink-bleed) + pilots b03, b07; user approves strips
- [ ] PHASE-03 horde 12 shots (4 muse-ember lanes, agy poses ≤45 images)
- [ ] PHASE-04 assemble v5, final gate, user approves before upload

## 2026-12-10 — Transcript + redundancy-cleaned version: Lu8XtPFV2gw (Nano Banana 3)
- [x] Extract manual EN subtitles (yt-dlp, JSON3) → `source/Lu8XtPFV2gw-transcript/Lu8XtPFV2gw-i-tested-the-craziest-use-cases-for-nano-banana-3-insane-results.txt` (205 lines, plain body 1,965 words) + `Lu8XtPFV2gw-plain.txt`
- [x] Clean redundancy → `...-cleaned.txt` (1,129 words incl. header): filler/false starts/repeats removed, promo [01:49–02:07] and outro [10:28–10:33] dropped with notes, all numbers/model names kept once, timestamps per section
- [x] Verify (`_mb/verify_Lu8XtPFV2gw.py`): key figures present (<0.1%, 27.6%/25.8%/20.8%, 32×, 26 groups, 727 sheep, 8K); "check this out" 11→0 in body

## 2026-12-10 tg-v7 workflow overhaul + pilot (coop, agy build, necro labor)
- [x] Research lanes (transcripts, NB3/Flow, audio, skills)
- [x] Workflow doc plans/2026-12-10-tg-v7-workflow.md + v7 storyboard
- [x] Linh bible + keyframes (0 cr), 3 Veo Lite takes (30 cr)
- [x] Audio mix + blind A/B (Flow Music login-gated, fallback bed)
- [x] Pilot assembled, verified, Unlisted https://youtu.be/fSdDHFBlkeU
### Results
Verify PASS 8/10 (.coop/tg-v7/07-verify-r2.md). Next: user Flow Music sign-in; full 60 s v7.

## 2026-12-10 — v8bcb new B→C→B Flow Music track
Goal: ONE new instrumental Flow Music track whose composition opens in B "Hành journey" world, grows into C "Sử thi" world through the middle, settles back into B theme; trim to 60.000 s -> prod/final/music-new/music-BCB.wav (dips -18dB 49.55-50.00, -24dB 52.50-53.00; hits 20.0/35.0/45.0/53.4; loudnorm -14 LUFS TP<=-2.5). Brief: prod/briefs/v8bcb.md (override wins).
- [x] Read B/C prompts (prod/audio/NOTES.md), shots-v8.json timing; Helium signed-in, no login/cost shown
- [x] Generate 4 candidates same arc prompt; download WAVs -> final/music-new/raw/cand1..4-*.wav; close Helium tab
- [x] Score by ebur128 short-term + RMS per 5s sliding 60s windows: pick cand2 f3bf1688 @65-125s (ebur composite 0.707 / RMS 0.771, best of 4)
- [x] Mix (mix_bcb.py in lanes/v8bcb, helpers from copied mix_v8.py) + measure (measure_bcb.py): 60.000s, loudnorm -14.03 LUFS TP -2.72 dBTP, dips -40.7/-32.8 dBFS centres
- [x] NOTES.md in lanes/v8bcb (prompts, track ids, per-5s loudness, pick reason)
- [ ] hc send t1j6 report-back LAST
