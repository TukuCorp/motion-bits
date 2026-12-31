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
- Published (public) on YouTube, <personal-account> / @TH-jy9fj, 2026-12-07: https://youtu.be/zcWBAGtPGHE (1080p60 share copy, 46 MB; credit to Nhất Quang in the description; not made for kids)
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
- [x] Inspect both contact sheets (`check/contact.jpg`); publish both Public on YouTube (`<personal-account> / @TH-jy9fj`, not made for kids, credit to Nhất Quang) via `yt-upload` lane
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
- [x] (2026-12-08) Night run book: `productions/tuong-gioi-storyboard/night/NIGHT-RUN.md` + `night/items-all.tsv` (42 shot items) + page section #runbook. Decisions: unlisted upload to @TH-jy9fj (<personal-account>) via browse/Helium; Sonnet cap 10% weekly, wake 20 min; fallback reuse & ship. User launches Sonnet.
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

## 2026-12-11 — tg-v9: 90 s animation-first storyboard in the "Quang Trung" clip's look (pilot first)
Reference: https://youtu.be/oW6MrlwbT_o (Việt Sử Kiêu Hùng, 551 s). Look teardown: `teardown/quang-trung/LOOK.md`. Workflow: `plans/2026-12-10-tg-v8-workflow.md` (8 stages, Ember lanes, credit guard).
User decisions: original script continuing Tưởng Giới/Linh (not the clip's story); movement = hybrid with more Veo for fluidity but credit-optimized; sound = music bed + lục bát subs, no voice.
Assumption (single inline note): look changes from v8 ink-wash to dark painterly torchlight; Linh and the `#2fbfa5` jade token carry over.
- [x] Download + teardown (cuts, loudness, strips viewed) → LOOK.md
- [x] Ember lane `v9story` (opencode-go/muse-ember-1.1-free): beats-v9.json + STORY.md, 12 beats = 90.0 s, Veo ≤ 6 beats / ≤ 60 cr
- [ ] Claude verifies beats (coherence, Linh 12/12, credit math)
- [ ] Ember lanes `v9sk1/v9sk2`: SVG sketches per beat; one fix round
- [ ] agy builds `v9/index.html` storyboard page (beat, sketch, camera/layer/FX spec, route, cr); shot.py check on 390 px
- [ ] User approves storyboard + pilot credit cap (proposed ≤ 20 cr)
- [ ] PILOT ~18 s: 1 interior parallax push-in + name tag (0 cr), 1 fog-wide parallax (0 cr), 1 Veo FX take (10-20 cr) → judge motion before the full run
- [ ] Full 90 s run only after pilot approval
### Results (v9story, 2026-12-11)
- [x] Wrote `productions/tuong-gioi-storyboard/v9/beats-v9.json` + `STORY.md` (45 lines): Act 1 Council 4×7 s, Act 2 Omen 3×8 s, Act 3 Fire 6+7+8+7 s, Act 4 Verse 10 s; Linh 12/12 with `#2fbfa5` shell token; `verse: TBD`.
- [x] Credit rule: Veo only b08–b11 (Act 3) = 4 × 10 cr = 40 cr, retake reserve 20 cr stated separately (ceiling 60 cr); b07 lightning + b12 verse card are fx_overlay, rest parallax (0 cr).
- [x] Verify: brief check prints `12 90.0`; extended validator (fields on all beats, cumulative starts, act duration ranges, routes, name tags, STORY length/table) = ALL CHECKS PASS.

### tg-v9 status 2026-12-11 05:45 (supersedes the checklist above)
- [x] LOOK.md teardown · [x] `v9story` lane → beats-v9.json (12 / 90.0, Linh 12/12, Veo b08-b11 = 40 cr + 20 reserve; `_mb/check_v9.py`) · [x] `v9sk1/v9sk2` SVG thumbnails viewed, no fix round · [x] `v9/index.html` via `v9/build_page.py` (shot.py phone/landscape/desktop OK) · [x] lanes cleaned up
- [ ] WAIT: user approves storyboard + pilot cap (proposed ≤ 20 cr)
- [ ] Pilot ~21 s = b01 (interior push-in + name tag, 0 cr) + b05 (fog wide parallax, 0 cr) + b10 (Veo fire/arrow FX, ≤ 2 takes = ≤ 20 cr). NB3 keyframes first (0 cr, Flow /u/1), Veo on /u/0 first. One Helium lane at a time.
- [ ] Judge pilot motion vs reference strips; then full run

### tg-v9 update 2026-12-11 ~05:55 (user decisions)
- User approved storyboard with **Act 2 (b05-b07) on Veo too**: 7 Veo beats = 70 cr first takes + 20 cr reserve ≈ 90 cr full version (beats-v9.json + page updated). User said **Ember lanes run Flow** (Helium, one tab at a time).
- Pilot = b01 (parallax from 2 NB3 layers, 0 cr) + b05 (Veo) + b10 (Veo). Pilot Veo cap **30 cr** (my choice, inside the approved ~90): say if you want otherwise.
- [~] `v9pnb3` (Ember, Helium NB3 /u/1, 0 cr) → `v9/pilot/frames/` (brief `v9/briefs/v9pnb3.md`)
- [ ] Claude checks frames (pose_check, contact sheet, alpha edge of b01_linh) → then launch `v9pveo` (brief ready: `v9/briefs/v9pveo.md`, cap 30 cr)
- [ ] Assemble pilot (ffmpeg: b01 parallax + name tag + embers/flicker; b05/b10 Veo trims) → silent ~23 s mp4, view strips vs reference
- [ ] User judges pilot → full run

## 2026-12-11 — v9pnb3 pilot keyframes (NB3, 0 credits)
Goal: 5 verified keyframes 1920x1080 in `v9/pilot/frames/` (b05 pair, b10 pair, b01_bg, b01_linh RGBA if native transparent feature exists) + edge200 crop; pose_check OK both pairs; balance before=after; NOTES.md in lane. Brief `v9/briefs/v9pnb3.md`.
- [x] Read brief, beats-v9.json (b01/b05/b10 image_prompt_en), v8nb3 proven driver + pose_check.py
- [x] Lane setup: copy driver to `v9/pilot/lanes/v9pnb3/`, prompts, linh_sheet to Temp, RGBA-capable runner
- [x] Open ONE Helium tab (/u/1, tab 1960418348), balance before = 910; probe Flow editor transparent/layer UI (record offers)
- [x] Generate b05_start → b05_end (edit), b10_start → b10_end (edit), b01_bg (no Linh); ≤16 NB3 calls, ≤1 retry/frame, superseded kept as *_v1.png
- [x] b01_linh via native transparent feature only (no manual cutout); else stop-note in NOTES.md
- [x] pose_check both pairs, contact sheet + edge200, visual inspection, balance after, NOTES.md
- [ ] hc send t1m0 report-back LAST
### Results (v9pnb3, 2026-12-11)
- [x] 11 NB3 generations (≤16 cap), 910→910 credits (0 spent) on Personal Pro /u/1; Helium tab closed. Frames in `v9/pilot/frames/`: b05 pair, b10 pair, b01_bg, b01_linh (RGBA, NB3 native transparency — editor also offers Person→Extract→Remove background NB3 / Extract NB3, probed read-only, not invoked), b01_linh_edge200.
- [x] pose_check: b05 OK ssim_bg=0.985 changed=0.117; b10 OK ssim_bg=0.996 changed=0.078 (just under the 0.08 aim after its one retry; v1 was 0.002 REJECT). Edge200 clean (no halo). NOTES.md in lane with defects (b10 turtle-effigy shell, b01_linh oversized/flat vs bg + sparkle alpha component at x1704 y864, b01_bg dome shell, b05 torch lean weak).
- 2026-12-11 05:56 user: **upload the pilot to YouTube for review.** Plan: after assembly, launch Ember lane `v9ytpilot` (brief `v9/briefs/v9ytpilot.md`, Unlisted, channel Tung Ho @TH-jy9fj, route proven in v8yt3). Pilot is silent (no music bed) unless the user asks for one.
- 2026-12-11 07:11: [x] `v9pnb3` finished (0 cr, 910→910, 11/16 calls); `sheet.png` + `b01_linh_edge200.png` visually verified (clean alpha edge, good painterly look; assembly will scale `b01_linh` ~60%, warm-grade, and mask bottom-right sparkle); `v9pnb3` cleaned up. [~] `v9pveo` launched (Ember, cap 30 cr, `/u/0` first).
- 2026-12-11 07:21: [x] `v9pveo` finished (20 cr spent: `/u/1` 910→890, 1 take each for `b05`/`b10`), cleaned up. [x] `tuong-gioi-v9-pilot.mp4` assembled (`22.917 s`, 1080p24, 22.2 MB) + `pilot_strip.png` viewed. [~] `v9ytpilot` launched to upload Unlisted to Tung Ho (@TH-jy9fj).
- 2026-12-11 07:26: [x] `v9ytpilot` finished and cleaned up — **Unlisted YouTube pilot:** https://youtu.be/K5fi2JjBsgo (`22.92 s`, 1080p24, 21.7 MB, silent). Total pilot spend: **20 Flow credits** (`b05` + `b10` Veo takes; NB3 frames 0 cr). Waiting on user review before full 90 s run.

## 2026-12-11 v10: v8 narrative extended to 90 s in the Quang Trung painterly look

User feedback on v9 pilot: elemental FX (fire, water, smoke, explosion) great; v9 STORY WRONG (invented Part 2). Wanted: v8 narrative extended to 1.5 min, restyled in the teardown look (not thuy mac). v9 is superseded (kept as archive; pilot https://youtu.be/K5fi2JjBsgo).

- [ ] v10story lane: beats-v10.json + STORY.md (13 beats, 90.0 s, 7 Veo)
- [ ] v10tx lane: transcript insights -> plans/2026-12-11-tg-v10-transcript-insights.md
- [ ] Merge insights into plans/2026-12-11-tg-v10-workflow.md
- [ ] 13 sketch SVGs (2 Ember lanes), build v10/index.html, shot.py
- [ ] STOP: user reviews storyboard before any credits are spent; then pilot (new story) 


### v10 status 2026-12-11 10:37
- [x] v10story, v10tx lanes done and removed; epic beat b11 (Son Tinh vs Thuy Tinh clash) added by me; 14 beats = 90.0 s; 8 Veo (3 Fast epic b08 b10 b11); cap 130 cr approved.
- [x] 14 sketches, index.html (shot.py OK phone/landscape/desktop), STORY.md, plans/2026-12-11-tg-v10-workflow.md, plans/2026-12-11-tg-v10-transcript-insights.md
- [ ] USER REVIEW of storyboard page, then 30 cr pilot (b04 + b06 + b11), no credits spent yet
- [ ] Clarify: which YouTube animation-guide transcripts did the user mean (7 on disk used)?


### v10 pilot 2026-12-11 10:54 (storyboard approved by user)
- [ ] v10pnb3 lane: b04 layers + b06 pair + b11 pair (0 cr)
- [ ] v10pveo lane: b06 Lite (10 cr) + b11 Fast (20 cr), cap 30; probe Flow caps -> v10/pilot/FLOW-CAPS.md
- [ ] assemble pilot (b04 parallax + b06 + b11), strip view, v10ytpilot upload Unlisted

## 2026-12-11 — v10pnb3 pilot keyframes (NB3, 0 cr)
- [x] Read brief v10/briefs/v10pnb3.md, beats b04/b06/b11, v9pnb3 driver+NOTES, pose_check.py
- [x] Setup lane v10/pilot/lanes/v10pnb3 (v9 driver copy), prompts with STYLE_LOCK verbatim, linh_sheet copied to Temp
- [x] Open ONE Helium tab (/u/1, tab 1960418418), balance before = 940
- [x] b04_bg, b04_turtles (RGBA), b04_fog (RGBA), b04_linh (RGBA) + edge200 crop
- [x] b06_start, b06_end (edit); pose_check OK
- [x] b11_start, b11_end (edit); pose_check OK
- [x] Contact sheet inspection, final_check 1920x1080, NOTES.md, balance after = before (940)
- [x] Close tab in finally (tab list empty after); hc send t1m0 report-back as last action

### Results (v10pnb3)
- [x] 11 NB3 generations (≤22 cap) + 1 no-generation prepare_error; 940→940 credits (0 spent) on Personal Pro /u/1; Helium tab closed. Frames in `v10/pilot/frames/`: b04_bg, b04_turtles/b04_fog/b04_linh (RGBA native alpha), b04_linh_edge200, b06 pair, b11 pair — all 1920x1080, verified by `post.py` final check.
- [x] pose_check: b06 OK ssim_bg=0.994 changed=0.086 (v2 final, airborne chain arc; v1 0.098 kept in lane); b11 OK ssim_bg=0.997 changed=0.096 (v1 final; v2 retry 0.066 not adopted, kept in lane). Edge200 clean (no halo); fog/turtle alpha borders ≤2 on all edges. NOTES.md in lane with defects (b04_linh tiptoe weak + flat vs bg, turtles standing not waterline-cut, fog centre near-opaque over Linh in composite, b11 burst short of wave crest, sparkle separate alpha component on RGBA layers).

- [x] v10 pilot assembled (23.0 s, 24.1 MB, b04 parallax + b06 Lite + b11 Lite), 20 cr total (Work /u/0 50->30, Pro /u/1 940->940), uploaded Unlisted: https://youtu.be/nsmIhdLETfc
- [ ] USER REVIEW of v10 pilot -> approve full 90 s run (6 remaining Veo Lite beats = 60 cr + 20 cr reserve; b04, b06, b11 reusable)



## 2026-12-11 v11: master workflow + storyboard (action recipe, trailer music, lullaby)

User: v10 pilot weaker than v9 (animation, character look, positioning). Decisions: 90 s / 14 beats + b11r insert, 13 Veo Lite, **150 cr cap**; **20 cr mini-pilot** (b06 + b11); music = trailer score + SFX **+ hát ru lullaby**. Claude ≤ 10 % weekly (38 % left at start, stop line 29 %); agy only for subtitles/poem/lyrics; labour on Ember lanes.

- [x] Diagnose v9 vs v10 pilot strips; write `plans/2026-12-11-tg-v11-workflow.md` (master run book, R1-R11, M1-M6, lane plan, quota budget)
- [x] `v11/tools/lint_beats.py` (red on v10 beats: confirmed), briefs v11story, v11sk1, v11sk2, v11page, `v11/sketch-style.md`
- [x] v11story lane → lint OK 15 beats 90.0 s (re-run by Claude; b06/b11/b11r spot-checked)
- [x] v11sk1 + v11sk2 sketches (15 SVG, XML + groups checked) → [x] v11page index.html (15 cards) + shot.py clean (phone/desktop viewed)
- [x] Storyboard artifact (private): https://claude.ai/artifact/BKmR5qTs3TVdzzgF4MNvAj
- [ ] USER approves storyboard
- 2026-12-11 07:20 user: the extra 30 s over v8 goes only to action (Sơn Tinh–Thủy Tinh first in animation/visuals/time), then proceed to the pilot. Workflow §4 + lint updated (non-action = v8 lengths 50 s; Thạch Sanh 14 s; Sơn–Thủy 26 s; pilot = b07 + b11). [x] v11re done (lint OK 14 beats 90.0 s, 14 SVG, page republished same link)
- [x] v11pnb3: b07 + b11 pairs, changed b07=0.298 b11=0.193, 940→940 (0 cr), 8 NB3 calls; sheet viewed by Claude: gods mid-action, Linh left third 26 % in b11 (accepted); b07 Linh ~50 % (over staging, accepted, v9-like)
- [x] v11pveo STOPPED by Claude before any Approve (user: Sơn Tinh/Thủy Tinh look like game-AI deities); ledger 0 cr, tab closed
- 2026-12-11 07:58 user also flagged: no proper teardown of oW6MrlwbT_o (true: teardown/quang-trung has LOOK.md + strips only, frames/ empty, no shots.md)
- [~] tdqt lane: full shot-by-shot teardown (binh-ngo format, char crops, battle/FX, transfer rules)
- [~] v11gods lane: Sơn Tinh/Thủy Tinh legend + visual-tradition bible → new NB3 prompt blocks
- [x] v11gods: son-thuy-bible.md (15 sources; human Văn Lang gods, power via land/flood, rock wall replaces boulder), reviewed by Claude
- [x] tdqt: teardown/quang-trung/shots.md (63 shots, 73 frames, 10 char crops, contact viewed); rules T1-T6 merged into workflow §1b
- [x] v11sheets: god sheets + b11 pair (0 cr, 10 NB3 calls, changed 0.221, Flow takes 12 refs, no free 4K). Claude review: designs fixed; still too bright/saturated (T2), serpent not huge enough, Linh seen from behind
- [x] gphotosfix: upload race fixed (selector batch + retries), album 7 items, re-run safe
- [x] v11b11fix done (dark, big serpent, Linh 3/4); user: "mediocre, not epic; the thủy mặc v8 s08 was better"
- Claude hard stop moved to 25% left (user, 2026-12-11)
- [x] v11epic: A/B/C variants in TG review (11 NB3, 0 cr). Claude: wider and livelier, A strongest, but range and wave still undersized; waiting for user pick
- USER DECISION 2026-12-11: look B (ink + limited colour) for the whole teaser
- [x] v11lookB (lane v11lookb; lint OK, b11 0.168, b07 0.242, 9 NB3, 0 cr, uploaded; awaiting user review before Veo pilot): docs/beats/lint to look B; b11 epic fixes + end; Thạch Sanh sheet; b07 pair → TG review
- [x] (was) v11epic: epic extreme-wide recomposition × 3 looks (A ink, B ink+colour, C painterly) → TG review, user picks
- [x] (was) v11b11fix: darker grade, huge serpent, Linh 3/4 → TG review
- [x] gphotos: works (personal /u/1, image + 24 MB video, album "TG review"); review/gphotos_upload.py is the review method from now on
- [ ] then redo b11 frames (and b09/b10/b11r prompts) with the new designs; re-run v11pveo
- [ ] Pilot: v11pnb3 → v11pveo (≤ 20 cr) → v11pasm → v11ytpilot; USER approves recipe
- [ ] Full run stages 7-12 per workflow section 5

## 2026-12-11 — v11pnb3 pilot keyframes (NB3, 0 cr)
- [x] Read brief v11pnb3, beats b07+b11, workflow sections 0/1/3, v10pnb3 driver+NOTES, pose_check.py
- [x] Setup lane v11/pilot/lanes/v11pnb3 (copied v10 driver), prompts, linh_sheet copied to Temp
- [x] Open ONE Helium tab (/u/1), balance before (940)
- [x] b11_start (FIRST, 3 tries), b11_end edit (2 tries); pose_check OK changed=0.193
- [x] b07_start (2 tries), b07_end edit (1 try); pose_check OK changed=0.298
- [x] sheet.png inspection (Linh height/position/face measured), NOTES.md, balance after = before (940, home page)
- [x] Close tab in finally; hc send t1m0 report-back as last action

### Results (v11pnb3)
- 4 PNGs 1920x1080 in v11/pilot/frames/ (b11 v3/v2, b07 v2/v1 finals); sheet.png in lane; 8 NB3 calls, 0 cr (940→940).
- Linh measured: b11 ~26-27% left-third→centre (staging 18%, within +8pts; profile face); b07 ~50%/~43% left-center (staging 32% — oversized defect noted in NOTES.md).
- Details + exact pose_check output in v11/pilot/lanes/v11pnb3/NOTES.md.

## 2026-12-11 — v11pveo pilot Veo takes (b11 then b07, cap 20 cr)
Goal: two Veo 3.1 Lite frames-to-video takes (8 s, 720p, 10 cr each) from approved v11 keyframes; prompts built by script from beats-v11.json; strips judged; CREDITS reconciled ≤20. Brief `v11/briefs/v11pveo.md`.
- [x] Setup lane v11/pilot/lanes/v11pveo (copy proven v10pveo2 driver, adapt cap 20 / v11 paths), prompts/b11.txt + b07.txt from JSON
- [ ] b11 take (/u/0 first; /u/1 only if <10 or peak-blocked): confirm_probe Lite 10 cr → running+10≤20 → plain Approve → download 720p → balance after
- [ ] b07 take: confirm_probe Lite 10 cr → running+10≤20 → plain Approve → download 720p → balance after
- [ ] Strips strip_b11.png + strip_b07.png (3 fps), opened; NOTES.md verdicts (3 phases, gods/creature move, Linh acts, snap-back y/n, usable range)
- [ ] CREDITS.md reconciled ≤20; close Helium tab; hc send t1m0 report-back LAST

### Change (t1m0, 2026-12-11): b11 ONLY, cap 10 cr
- b07 SKIPPED (frames being redone) — do not generate b07. Lane CAP set 10; prompts rebuilt by `build_prompts.py` from current look-B `beats-v11.json` (prior on-disk prompts were stale painterly text).
- [x] b11 take: Work /u/0 30→20 (10 cr); probe Lite 10 cr ok → plain Approve (never Always) → 720p download → balance after; ingredients=2, no @Linh
- [x] Strip strip_b11.png (3 fps) opened + spot frames; NOTES verdict; CREDITS reconciled 10<=10; take+strip uploaded to TG review (2 items added, verified); hc send t1m0 LAST with b07=skipped

### Results (v11pveo, b11 only)
- `v11/pilot/takes/b11.mp4`: h264 1280x720, 24 fps, 192 frames, 8.000 s, 7,346,054 B (+aac). Flow project 47b42139-223e-45a4-bd37-9d1cdf4f95b9, edit e3aba672-860a-4796-b46c-a9c77e7d5488.
- Verdict: three phases read (boulder lift/throw → burst ~1.8 s → rock wall + debris + Linh steps right); gods move (Sơn clearly, Thủy arms; serpent near-static); Linh acts (raises shell overhead, steps right); **snap-back to start pose: no** (ends on end-frame pose); usable ~0.0–3.0 s and 6.5–8.0 s, exclude ~3.8–6.2 s (framing excursion loses gods/serpent; shell morphs to green egg-flame ~1–4.5 s).
- b07: skipped, 0 cr (frames being redone). Total spent 10 cr = cap. Details: `v11/pilot/lanes/v11pveo/NOTES.md`, ledger `v11/pilot/CREDITS.md`.

## 2026-12-11 — v11chan: redesign Chằn Tinh in b07 (land python, NB3, 0 cr)
Goal: brief `v11/briefs/v11chan.md` — same b07 pair, Chằn Tinh as thick earthy land-python demon (no teal/water/S-neck/fins), axe bites neck/jaw in end frame; cap 8 NB3 calls, 0 cr.
- [x] Read brief, v11lookB NOTES/driver (nb3_drive.js, run_nb3.py, phase.py, make_sheet.py, compare.py copied to lanes/v11chan/), current b07 frames
- [x] Balance before/after 940 -> 940 (Personal Pro /u/1, ONE Helium tab per phase.py, closed in finally)
- [x] sheet_chan_tinh.png in look B (side low sprawl, 3/4 head, scale bar + man silhouette; 2 calls, try2 final) → v11/design/
- [x] b07_start fresh gen with refs (anchor, chan sheet, thach sheet, linh sheet, current b07_start layout; 1 call, v1 final)
- [x] b07_end follow-up edits (3 calls; v2 final, v1 changed=0.126 rejected, v3 near no-op); pose_check OK changed=0.228
- [x] Old frames moved to lanes/v11chan/b07_*_serpent.png; new frames 1920x1080 to v11/pilot/frames/; lanes/v11chan/sheet.png labelled, opened
- [x] Upload new start/end/chan sheet/sheet.png to album "TG review" (4 added, verified 26, 0 cr); NOTES.md summary first; hc send t1m0 LAST

### Results (v11chan)
- Chằn Tinh is now a thick earthy ochre/umber blotched LAND python, short-necked and coiled low among bones/broken offerings (no teal/water/fins/S-neck), horned blunt demon head with tusks, amber eyes and dark mane; end frame axe tip meets neck at spark burst (crop-verified), creature recoiling.
- 6 NB3 calls / 8 cap, 0 cr (940→940). Details + defects (bite reads at contact point not deep burial; carried turtle-shell read, Ly Thông sparkle) in `v11/pilot/lanes/v11chan/NOTES.md`.
- [x] v11pveo b11 take (10 cr, work 30→20). USER 2026-12-11: "works as epic". Cut plan: 0–4.5 s + hard cut to 6.5–8 s hold. b07 Veo waits for v11chan (land-python Chằn Tinh) + user OK.
- [~] v11chan (lane running, 0 cr)
- USER 2026-12-11: "once chan tinh is ok go straight to full clip" (skip v11pasm). Chain (browser lanes serial): v11chan → v11keys → v11veo (≤150 total) → v11music → v11asm → v11yt; v11poem (agy) running in parallel. Briefs in v11/briefs/.

## 2026-12-11 — v11poem: lục bát subs + À ơi lullaby via agy (0 cr)
- [x] Read brief `v11/briefs/v11poem.md`, beats-v11.json (14 beats, 0-90 s), v8 POEMS Phương án A tone reference, run_subs.py agy invocation
- [x] agy headless (`agy -p --dangerously-skip-permissions --print-timeout 900s`, cwd v11/subs) wrote 14 couplets + 4-line lullaby to `agy_raw.json`; no 429/cap
- [x] Lane prosody check (6/8 syllables, vần lưng syll6↔syll6, ≤42 chars/row): 0/14 fails; v8-A tone rule also 0 exceptions; liên hoàn breaks (informational) into b02,b03,b08,b09,b10,b11,b11r,b12,b13
- [x] Built `v11/subs/{POEMS.md, subs.json, subs-vi.srt, subs-en.srt, NOTES.md}` (builder `build_subs_v11.py`); b13 slot = verse-card text under 想界; lullaby for b01+b13
- [x] Verified: subs.json parses, 14 slots times = beats start/dur verbatim, both SRTs 14 cues 00:00:00,000→00:01:30,000, all VI lines in POEMS.md, EN ≤79 chars
- [x] hc send t1m0 LAST: "v11poem finished: 14 couplets + lullaby, prosody fails 0"

### Results (v11poem)
- Files: productions/tuong-gioi-storyboard/v11/subs/{POEMS.md, subs.json, subs-vi.srt, subs-en.srt, NOTES.md}; inputs kept {agy_prompt.txt, run_agy.py, agy_raw.json, agy_run.log, build_subs_v11.py}. Credits 0→0 cr.

## 2026-12-11 - v11keys: all remaining v11 keyframes in look B (NB3, 0 cr)
Goal: start/end pairs 1920x1080 in V/pilot/frames/ for b09,b10,b11r first (up to 3 tries/frame), then b01-b06,b08,b12 (up to 2 tries), plus b13 verse-card plate; b07/b11 done untouched. Cap 50 NB3 calls, Personal Pro /u/1, any quote >0 Reject+stop. Driver copied from v11chan to lanes/v11keys. b10_start follows b09_end; b10_end matches approved b11_start. pose_check changed in [0.15,0.35] per pair (retry once). Contact sheet all pairs incl b07/b11 opened; upload TG review; NOTES.md top 10 lines max; hc send t1m0 LAST.
- [x] Read brief v11keys, workflow, beats-v11.json, son-thuy-bible, v11chan+v11lookB NOTES/driver, FLOW-CAPS-NB3
- [x] Setup lane v11keys (driver copy), Temp/v11keys inputs (style anchor, sheets, linh_sheet, b07/b11 frames)
- [x] Balance before/after 940 -> 940 (/u/1, one Helium tab per phase, closed in finally)
- [x] b09, b10, b11r pairs + b13 plate first (NB3 quota ran out mid-lane; rest NB2.1 free, verified 0 cr)
- [x] b01-b06, b08, b12 pairs
- [x] pose_check table (6 pass / 7 fail by brief band), contact.png opened
- [x] upload TG review (28 files in album), NOTES.md complete
- [ ] hc send LAST
- Results: 13 pairs + b13 plate 1920x1080 in frames/; 13 NB3 + 23 NB2.1 generations (NB3 daily quota ran out mid-lane, switch verified free), 0 cr (940->940); pose 6 pass / 7 fail by brief band. Details in lanes/v11keys/NOTES.md.

## 2026-12-11 - v11veo: all remaining Veo 3.1 Lite takes (project cap 150 cr)
Goal: 12 first takes b09,b10,b11r,b07,b08,b01-b06,b12 (b11 exists, b13 card) at 10 cr each = 120 cr on top of 10 spent (=130), then ≤2 retakes (≤20 cr, total ≤150) only for snap-back / frozen Linh / broken creature-god, priority b09/b10/b11r then b07/b08. b02+b08 start-frame only (ingredients=1); b04/b06/b11r low-change keep pairs but MOTION demands clear body/cloth/FX motion. Driver copied from lanes/v11pveo/. Work /u/0 first (20 cr left per CREDITS.md), then Personal /u/1. Probe each quote (Lite, 10 cr), plain Approve only. Per take 3 fps strip viewed + NOTES table; upload takes+strips to TG review; CREDITS.md reconciled ≤150; hc send t1m0 LAST.
- [x] Read brief v11veo, workflow rules, beats-v11.json, v11pveo driver/NOTES, v11keys pose table, CREDITS.md (10 spent)
- [x] Setup lane v11veo (driver copy, CAP=150 seeded running=10, frame-mode logic, prompt builder)
- [x] First takes b09,b10,b11r,b07,b08,b01,b02,b03,b04,b05,b06,b12 (Work b09/b10 20cr, then Personal 100cr; probe-guard 8s-phrasing bug cost 0cr on b11r/b08/b01 first pass, fixed + re-shot) — project total 130 cr
- [x] Strips viewed per take; NOTES table (3 phases / characters move / snap-back / usable s)
- [x] Retakes ≤2 where defects warrant (max 1/beat, priority Sơn–Thủy) — chosen b09 + b10 (snap-back + god lost/tiny), running as take 2
- [x] CREDITS.md reconciled ≤150; takes+strips uploaded TG review
- [x] hc send t1m0 LAST (after extension below)
- USER 2026-12-12: Veo cap raised 150 → 200 total (b02 portrait = bà fix + retakes).
- [x] Extension (t1m0 hc, user-approved): b02 bà portrait NB edit 0 cr (Personal 820→820; NB3 quota 0 → free NB2.1 switch in-project; old frame kept lanes/v11veo/b02_start_oldportrait.png) + b02 retake t2 WINNER (160); epic retakes only: b09 t3 rejected (170), b10 t3 rejected (180), b11 t2 rejected vs pilot (190), b11r t2 rejected (200) — prior winners restored each time; b07/b08 skipped (budget spent tier-1, neither clearly qualified). Project total 200/200 (Personal 940→770, Work 0). New b02 take/strip/frame uploaded TG review (25/25 verified). Details + CREDITS addendum in lanes/v11veo/NOTES.md.

## 2026-12-12 — v11music: 90 s trailer score + lullaby + SFX (Flow Music, 0 cr)
Goal: brief `v11/briefs/v11music.md` — `V/audio/music-90.wav` (90.000 s, −14 LUFS, TP ≤ −2.5), `grid.json` (80 BPM, downbeats, hit times), `sfx/` pack with licences, `cues.md` per beat from beats-v11.json music_note/sfx, `NOTES.md` (ffprobe + LUFS); upload music-90 as mp4 with style anchor still to TG review. Recipe M1–M6: Act 1 lullaby-warm, Act 2 drive, Act 3 Sơn–Thủy biggest hit (suckback before b11), cut at eye b12, lullaby alone b13. Probe VI lyrics from subs/POEMS.md else hum/instrumental fallback, say so.
- [x] Read brief, workflow §1/§1b/§2/§5, beats-v11.json (14 beats, sfx/music_note), POEMS.md À ơi lines, v8bcb/v8audio briefs + NOTES, mix_v8/mix_bcb helpers, LICENSES.tsv, gphotos_upload.py
- [x] Probe Flow Music in ONE Helium tab (signed-in `<music-account>` PLUS, no wall; “No credits used” on preference screen, 0 cr); generated cand1, cand2a/b, cand3, cand4 (Length=90 applied at 92.5 s) + VI lullaby probe (lyrics verbatim) + HUM spare; WAVs to `V/audio/raw/`; tab closed
- [x] Measured candidates (BPM autocorr, chroma key, RMS windows, voiced-frac): bed = cand3 @0 s (raw 80.4 BPM → conform ×0.99502 to 80.0 grid; key D minor prompted, chroma-unconfirmed); vocal = VI (voiced female line present; pronunciation unverified)
- [x] Built SFX pack `V/audio/sfx/` (14 wav + LICENSES.tsv; thunder/horn/whoosh/clap documented pool substitutes, drone synthesised in-lane)
- [x] Mixed `music-90.wav` (lullaby states per beat, suckback→biggest hit @65.25 s, bed+voice cut @79.5 s eye, lullaby reprise alone b13; 33 file placements) → loudnorm −14.04 LUFS TP −2.75 dBTP; wrote `grid.json` (80.0 BPM, 30 downbeats, 29 hit times) + `cues.md` (41 placements); stems for v11asm
- [x] Verified ffprobe 90.000000 s + loudnorm numbers (`measure_v11.py`/`measurements.json`); review MP4 (style anchor still, 10.2 MB) uploaded TG review — verified last of 36 items by direct album scroll (script label-check false-negative on virtualization)
- [x] NOTES.md complete (≤10 summary lines first); hc send t1m0 LAST

### Results (v11music)
- `V/audio/music-90.wav`: 90.000 s, −14.04 LUFS, TP −2.75 dBTP (LRA 3.1); bed cand3 (`0b170945…`) + VI vocal (`59086447…`, vocal=vi, hum spare `f8a1afd0…` kept); 14-file SFX pack, 33 placements. Caveats: VI tone accuracy + D-minor key not ear/chroma-verified; b11 peak ties limiter ceiling (density carries it); review-MP4 AAC TP −1.22 (asm re-check). Details: `V/audio/NOTES.md`.

## 2026-12-12 - v11asm: assemble 90 s v11 teaser (0 cr, goal mode)
Goal: brief `v11/briefs/v11asm.md` - `V/final/tuong-gioi-v11.mp4` (1920x1080) + `tuong-gioi-v11-1440p.mp4`, 14 beats on beats-v11.json timeline (90.000 s), takes trimmed to usable ranges from v11veo/v11pveo NOTES (b11: 0-4.5 s then hard cut to 6.5-8 s hold), b13 verse card on plate, music+SFX mixed, VI subs burned (EN srt beside), hard cuts only, vertical name tags per name_tag (T5), QA json in V/final/qa/ (ffprobe 90.000s +-0.05; 0 black >0.3 s; 0 freeze >1 s except planned holds; -14 LUFS +-1, TP <= -1; 3 fps strip opened), final 1080p uploaded TG review (<=50 MB), NOTES.md in V/final, hc send t1m0 LAST.
- [x] Read brief, workflow R/T/M rules, beats-v11.json, v11veo + v11pveo NOTES usable ranges, audio NOTES/music-90.wav, subs (POEMS/subs.json/srt), v10 assemble_pilot + v8 assemble_v8/mux_final/build_1440p/render_s10 patterns
- [x] Spot-check boundary frames (b05 snap start, b06 smoke blob, b10 reform, b11 excursion, b12 eye) and decide exact trims + planned holds; name-tag fonts tested (brush fonts tofu on Vietnamese stacked glyphs -> NotoSerif-BoldItalic on ink blots)
- [x] Build V/final/assemble_v11.py: segment trims (lanczos 1080p24), vertical ink-blot name tags, PIL hold clips (b10/b11/b12 tails), b13 plate card render (masked sparkle, push, verse reveal), nosubs concat (2160 fr exact)
- [x] ASS from subs.json (b01-b12; b13 text on card); CHANGE (t1m0/user): rejected V/audio/music-90.wav + lullaby NOT used — final mix = V/audio2/music-90.wav (clean instrumental) + V/audio2/stem-sfx-90.wav summed, loudnorm two-pass; VI burned 1080p (crf26, 45,881,814 B <=50MB; crf20/22/24 were 91/72/57.6MB) + sharp-subs 1440p (crf16); EN srt beside
- [x] QA pass both masters (qa/qa.json): ffprobe 90.000 s, blackdetect d=0.3 none, freezedetect d=1.0 none (planned holds pushed stills, none flagged), 1080p -14.13 LUFS TP -2.25, 1440p -14.09 LUFS TP -2.30; strip.png (3fps) + strip_3s.png opened/viewed
- [x] Upload final 1080p TG review (personal /u/1, toast "One item added"; scroll verification FOUND '12 Dec 2026, 03:18:09', tabs closed); V/final/NOTES.md written; hc send t1m0 LAST
### Results (v11asm)
- [x] `V/final/tuong-gioi-v11.mp4`: 90.000 s 1920x1080 crf26 -14.13 LUFS TP -2.25; `tuong-gioi-v11-1440p.mp4`: 90.000 s 2560x1440 crf16 -14.09 LUFS TP -2.30; `tuong-gioi-v11-en.srt` beside. Trims per veo usable ranges (b11 brief 0-4.5 + cut 6.5-8 + hold; b06 internal cut avoids smoke blob; b10/b12 pushed holds exclude reform/eye-close tails). Server restarts hit twice; finished stages not redone. Details: `V/final/NOTES.md`.

## 2026-12-12 — v11music2: v8-style B→C→B instrumental score, NO sung vocal (Flow Music, 0 cr)
Goal: brief `v11/briefs/v11music2.md` — `V/audio2/music-90.wav` (exactly 90.000 s, −14 LUFS two-pass, TP ≤ −2.5, clean instrumental, no hits/lullaby vocal inside), `V/audio2/grid.json`, `V/audio2/NOTES.md` (≤10 summary lines first), separate SFX stem `V/audio2/stem-sfx-90.wav` from licensed `V/audio/sfx/` pack, `music-90-review.mp4` (still `V/design/style_anchor_B.png`) uploaded to TG review. Arc on beats-v11.json: 0–13 B tender, 13–35 B rising, 35–49 C enters, 49–79 C full/biggest (dip ~0.5 s before 63.0, biggest hit 63.0), 79.5 music cut (b12 eye = 75+4.5 suckback) leaving SFX 79.5–83, 83–90 B returns warm (opening-phrase reprise if source outro is not already B). Up to 4 Flow candidates (BPM 80, ≥92 s), pick by ebur128 short-term/5 s vs arc target; base scripts copied from v8 lanes/v8audio (`mix_v8.py`, `measure_final.py` in `V/audio2/`). ONE Helium tab, closed in finally; free only, stop on any cost; no sign-in/switch/2FA/captcha.
- [x] Read briefs v11music2 + v8bcb + v8audio, lane NOTES (v8bcb, v8audio, v11music), beats-v11.json timing, SFX LICENSES.tsv, workflow constraints; lane setup (copied base scripts)
- [x] Flow Music: open ONE Helium tab, verify signed-in/no wall, Instrumental ON, BPM 80, arc prompt; generate up to 4 candidates, download WAVs to `V/audio2/raw/`, close tab
- [x] Analyze candidates (ebur128 S median/5 s + RMS + BPM autocorr), pick best 90 s window by arc score; tempo-conform to 80 BPM if within a few %
- [x] Mix `music-90.wav` (gain ride, −24 dB dip 62.50–63.00, cut to silence 79.5–83, B return 83–90), loudnorm two-pass −14 LUFS TP≤−2.5; build `stem-sfx-90.wav` (major-cut hits) + `grid.json`
- [x] Verify (ffprobe/loudnorm/ebur128 per-5 s/dip+cut proofs via `measure_final.py` base adapted), review MP4 (still+audio) uploaded TG review, NOTES.md, hc send t1m0 LAST
### Results (v11music2)
- [x] `V/audio2/music-90.wav`: 90.000000 s clean instrumental (no vocal/SFX inside), −13.96 LUFS TP −2.75 dBTP LRA 9.2; bed cand4b (`1a3931c1…`) @0 s ebur16 0.787 picked, conform ×0.99502; cand3 test mixes rejected (inaudible opening / broken arc shape). Dip 62.50–63.00 centre −34.5 dBFS, gap 79.7–82.9 −240 dBFS, reprise corr 0.985. `stem-sfx-90.wav` 29 placements (biggest stack @63.0 stem). Review MP4 8.6 MB uploaded TG review (verified last item 12 Dec 02:43:27; script label-check false-negative). 0 cr, tabs closed. Details: `V/audio2/NOTES.md`.
- [x] v11 FULL RUN DONE 2026-12-12: v11music2 (v8-style instrumental), v11asm QA pass (90.000 s, −14.1 LUFS), v11yt Unlisted https://youtu.be/FIrWKs8Srvg. Veo 200 cr total. Awaiting user review.

## 2026-12-18 reav pilot (from reflect --social)

Why: teardowns are hand-rolled (scene-threshold trials in `teardown/shots.md`), and the judge scored contact sheets at one frame per 2 s, so pacing and audio fit were guesses.

- [x] Vendor reav (MIT, kunchenguid/reav @ 47d1145) via `scripts/install_skills.py reav`; `uv run .claude/skills/reav/scripts/doctor.py` reports nothing missing
- [ ] Run reav on `source/source.mp4` (Paper Odyssey) into a fresh evidence dir under `_mb/`
- [ ] Compare its shot count and cut times with `teardown/shots.md` (11 shots at scene 0.3); note where each is right
- [ ] Keep reav for teardowns if it matches or beats the hand teardown; else remove it from `install_skills.py` and log why in `lessons.md`

## 2026-12-19 son-thuy: three 75-90 s films, Son Tinh vs Thuy Tinh (necro, DeepSeek V4.1 Flash high)

Why: the user wants three style options (anime, elemental adventure, Hong Kong manhua) to review in Google Photos. Claude weekly quota: 29% left at start, stop line 26%.

- [x] Phase 1, 0 credits (done 2026-12-19, reported by the lanes; not all checked by Claude): lanes sta / stb / stc make story, shot list, look, sheets, hero frames, free motion test (`productions/son-thuy/brief-*.md`)
- [x] Boards and tests checked and uploaded to album "son-thuy review". User 2026-12-19: visuals good, but the drawn pose tests look like a slideshow; wants fluid animation
- [x] Pilot: one Veo take per film from a hero frame (`productions/son-thuy/pilot/`), 30 of 330 credits; real body motion, usable about 7 s each
- [ ] Rule for phase 2: no drawn pose sequences or moving stills in the fight; every fight shot is cut from Veo takes. Rewrite the three shots.json to match
- [x] USER set the Veo budget 2026-12-19: 330 credits total (about 10 takes per film + 3 shared retakes), `--budget 330 --project son-thuy`
- [x] Commit and push phase 1 text and code; user said push before the boards were reviewed (user request 2026-12-19; plain git, no PR; stage by name, scan for emails/balances first)
- [ ] USER gate: approve the three looks in the album before any paid take
- [x] USER 2026-12-19: go for phase 2 by necro, 5% more Claude quota (stop line 20%); all three films, at most 10 new takes per lane
- [ ] Phase 2: lanes stfa / stfb / stfc (`brief2-common.md`): start frames, Claude GO, Veo takes
- [ ] Phase 3: instrumental score, SFX, assembly, QA (ffprobe, strips, loudness)
- [ ] Upload three finals to the album; log results here
- [ ] 18:45 user rejected the fixed side-on camera. Cause: our own prompts locked it. All lanes redirected to `brief3-camera.md` (depth staging, moving camera, start + end frame). Gate: one camera test take per lane, caller views camtest.jpg, then GO. 70 of 330 credits logged.

## 2026-12-20 son-thuy: finish film A only (anime), workflow from the transcripts

Why: user 2026-12-20 picked the first, recommended clip option (film A, anime; its camtest rides the wave and turns over 90 degrees) as the basis and asked that the workflow follow the animation transcripts. Flow screenshot 09:27: 740 credits, 0 daily. B and C are paused, not deleted; their unspent take caps are not used for A without a new OK. NB3 image quota is out until about 17:40 ICT, so A uses only its existing frames.
- [x] Read A, B, C camtests: A moved and turned over 90 degrees (flaw: 0.5 s white spray at impact), B good, C stepped with a star-burst
- [ ] Lane `wfdist` (necro, DeepSeek V4.1 Flash high): `a-anime/film/WORKFLOW.md` from rRql8l-XNBI, qqX2U9uk4Pg, _m7oNOKvm_w; brief `wfdist-brief.md`
- [ ] Claude: check WORKFLOW.md rules against the transcripts (3 spot checks), then write the stfa resume brief
- [ ] Lane `stfa`: takes t05-t09 + 1-2 retakes (cap 10 new takes, 4 used; lane credits 50), 10 cr each, stop on any other price
- [ ] Sound, assembly, QA (ffprobe, 6 fps strips, loudness), upload to album "son-thuy review"
### Results (2026-12-20, film A)
- [x] wfdist lane wrote `a-anime/film/WORKFLOW.md` (12 rules; 7 timecodes spot-checked); stfa lane (brief `stfa-brief4.md`) made t05-t09 + retake: 60 credits this run, 110 lane total
- [x] `a-anime/film/final.mp4`: 60.208 s, 1920x1080 @ 24 fps, 48.4 MB, -14.35 LUFS, TP -1.51 dBTP, blackdetect none, freezedetect none (ffprobe/ffmpeg run by Claude); 6 fps strip `final-strip.jpg` opened
- [x] Uploaded final.mp4 + final-strip.jpg to album "son-thuy review" (personal account, album verified at 20 items); fixed `gphotos_upload.py` line 10 (a scrub left MAX_BYTES and PHOTOS inside a comment)
- Weakest seconds (lane, matches the strip): 3.3-4.3 s amber silk cloud (t01); 16.9-17.9 and 20.0-21.0 s water hoop (t04); 33.0-34.0 s splash legs (t06); 50.8-52.8 s white-out flash (t08). Camera travel is weak in t06. Not checked by ear: score and SFX mix.
- [x] USER 2026-12-20: REJECTED film A ("disjointed scene, lack of fluidity, still lots of slop movement"). Lessons saved in `lessons.md`; B and C stay paused; no more paid takes. Committed and pushed as is.
- Next time: animatic/previs before paid takes, chained takes, early play-through gate (see `lessons.md`).

## 2026-12-23 son-thuy: fight scene rebuilt as film D (graphic), unattended

Why: user called film A's fight "funky movement, slop motion, ai inconsistencies" and asked for the quality of the Higgsfield Animation tutorials, made with the Google image and video access, no questions while asleep.

- [x] Design sheets and one location still (Nano Banana 3, free): `productions/son-thuy/d-graphic/look/`
- [x] Own three.js previs: keyed mannequins, designed camera and cuts (`d-graphic/previs/`)
- [x] Omni 1.2 Flash video-to-video over the previs with the sheets as references: 8 takes, 54 credits (project total 214 of 330)
- [x] Score (Flow Music, free), effects on the contact frames, edit, mix (`d-graphic/src/edit.py`, `mix.py`)
- [x] USER 2026-12-23 on film D: "better than previous attempts in terms of consistency and motion", but "very bland, boring and barren for such an epic elemental fight", and the wrong look: wanted a mix of ink wash manhua and Vietnamese comic. Credit limit lifted
### Results (2026-12-23)
- `final.mp4`: 41.54 s, 1920x1080 @ 24 fps (takes are 720p, upscaled), -14.0 LUFS, peak -1.3 dBFS. 2 fps strip of the whole film and the frames around all 11 cuts opened: no ghost frames at the cuts, faces and costumes hold.
- Known weak spots: small white impact flashes on contacts; the sun changes size and place between shots; Flow's sparkle mark is visible; the last splash is slowed three times. Sound was measured, not heard.
- `banana` skill (global) changed because Flow's page moved: `lib.js` (new project click, video references), `balance.js` and `photos_upload.js`; its 13 tests pass.
- [ ] Not in the Google Photos album: `banana.py review` failed four times (the add dialog now opens, but the file never shows up; album still 20 items). Review copy: `film/son-thuy-D-review.mp4` (29.5 MB).

## 2026-12-23 son-thuy: film E, the epic version in ink and comic

Why: film D's method (own 3D previs, then Omni video-to-video) works, but the staging was an empty lagoon and the look was flat graphic. The user wants an epic elemental war in a mix of ink-wash manhua and Vietnamese comic. No credit limit; every take is still logged.

- [x] Look: one moment painted at three ink-to-comic ratios, `e-ink/look/K1..K3.png` (free), from the approved ink anchor and film C's sheets
- [x] Motion test in K2 (`e-ink/test/t1.mp4`, 6 credits, project total 220), viewed as frames: figures, costume and world hold and the wave turns into the dragon in one move. Weak: camera nearly locked (the previs camera moved), Thuy Tinh turned his back to us, the stamp got lost, brush cleaner and more digital than the still
- [x] USER 2026-12-23: K3 (comic leads, burning sky against storm). No My Nuong. Small civilians hit by the disaster in the backdrop, to give the gods scale
- [x] Previs, filled world: karst range, delta with stilt houses, rice terraces, boats, storm sky; foreground, middle and far layers in every shot
  - 2026-12-23: 19 shots, 75 s, `e-ink/previs/out/previs.mp4` (scratch music). K3 look tests of shots 4 and 15: 8 credits (14 on film E). Shot 4 good. Shot 15: camera and wave nearly frozen, landing smeared, needs a retake
- [x] Previs, story from `c-manhua/STORY.md`: water dragon, thrown karst peak and Lac birds, great wave against rising mountains with villagers on the ledge, mid-air clash, water spear, the range closing like a fist, flood drains and rooftops come up
- [x] USER gate 2026-12-23: previs approved as cut; look must be INKIER than the shot 4 test
- [x] Takes: 19 shots, one take each (13 split in two); 4, 13, 15 and 16 redone
- [x] Score, effects, mix, QA, delivery

### Results (2026-12-23, user: "pretty good")
Unlisted on YouTube: https://youtu.be/iME76JvKr-0 (AI use declared). Workflow page updated, earlier rounds collapsed: https://claude.ai/artifact/J8xDX4wNbbMN6SGNNzAytF (private; its source `e-ink/workflow-site/` is git-ignored).
`e-ink/film/son-tinh-thuy-tinh-epic.mp4`: 72.0 s, 1080p24, h264+aac, -14.0 LUFS, -1.2 dBTP. 110 credits on film E: 14 on look tests, 96 on the shots. Checked as frames, frame-difference scan (no frozen frames or hidden cuts) and loudness; not listened to.
Known flaws: Flow's visible mark stays; the dragon's eyes are white and its colour shifts from blue-grey to green; short smears at 9 s, 15 s and 50 s; shot 13b is upscaled from 360p by us because Flow's 720p upscale never arrived; score is an MP3 for the same reason.

## 2026-12-23 son-thuy: film F, a fight at the level of the Higgsfield action videos

Why: user on film E and before: "alright but nothing on the level of vidgen action scenes shown by recent youtube videos under higgsfield animation"; get as close as possible.

Measured against (frames and transcripts read 2026-12-23): Hell Grind fight (s-eeHOkkLss 78-188 s), Santa (Bp54xQIiUFY 1154-1193 s), ITOKIRI (_pCSCiFnKPg).
What film E lacks: close-ups (almost none), cut pace (3.8 s a shot; the Hell Grind clash cuts about every second), camera height and travel (nearly all eye-level wides), darkness and fog (every frame evenly lit and fully detailed), resolution (takes were 360p, upscaled).

- [x] Free look test, `f-cinema/look/`: close-ups work. Clash wides fell back to a side-on comic poster, and the comic sheets override any other look, so the look lives in the sheets and the staging in the previs
- [x] USER gate 1 (2026-12-23): look A, Google Flow only, pilot capped at 60 credits
- [x] Dark ink sheets of the two fighters (free), `f-cinema/look/sheet-*.png`; Son Tinh's enraged face came out as the wrong man and is cropped off
- [ ] After the pilot: sheets for the dragon, soldier classes of water and stone, location front and back views
- [ ] Shot list: about 60 s, 35 to 40 shots in 5 sequences of 15 s or less. Each shot has lens, camera height, distance in metres, timing, contact point. Rules: no two neighbouring shots at the same size; a face or hand insert at least every 4 shots; contact is always seen, then a reaction; one bullet-time shot; one long travelling shot
- [ ] Previs only for shots whose camera or contact is hard to say in words; simple shots go straight to video from a still
- [x] PILOT, 13.7 s, `f-cinema/film/pilot.mp4`, 12 shots in 4 takes (c1 3 s, c2 3 s, c3 4 s, c4 3 s), Flow Omni 720p at 3 credits a second = 39 credits, cap 60 (ledger project `son-thuy-f`)
  - [x] Previs `f-cinema/previs/pilot.js` (render.py, board.py), 13 painted stills `f-cinema/keys/` (src/keys.py + keys.json), 4 take prompts `f-cinema/prompts/`
  - [x] Take c1 (9 credits), seen as frames only: face and foot-stamp shots hold the look and cut on time. Shot 3 ignored its still and previs: centred, near-static, Thuy Tinh sits on top of Son Tinh's head, wave too small
  - [x] Stills c13, c21, c33, c43 fixed by free edits; takes c2, c3, c4, c1 again, and c34 (bullet time alone). 57 of 60 credits spent
  - [x] Lesson: give Omni only the painted stills, one per shot, no character sheets, and open with "repaint the source video shot for shot"; with the sheets attached it ignored the staging. A shot whose camera matters gets its own 3 s take with start, middle and end stills
  - [x] Joined with sound by `src/pilot_edit.py` + `src/pilot_shots.json`; checked as frames, cuts and levels
  - [ ] Deleting old film A / scratch / film E working files: user said yes, the permission check refused the command; still on disk (7.7 GB free now)
  - Command: `omni.py --video f-cinema/previs/out/cN.mp4 --ref <its stills in order> sheet-son-crop.png sheet-thuy.png --prompt @f-cinema/prompts/cN.txt --seconds N --res 720p --project son-thuy-f --cap 60 --out f-cinema/takes/cNa.mp4` (from d-graphic/src)
- [x] USER gate 2 (2026-12-23): "good direction, maybe less manhua style and a bit more Vietnam historical comic, then all good"
- [ ] Look shift, free test in `f-cinema/look/vn/` (V1 pen hatching and matte washes; V2 same plus Dong Son age costume). Recommended: V2, with the wave foam changed because it reads as a Japanese print, and longer loincloths instead of kung-fu trousers. Waiting on: user's pick, credit budget for the full film (asked: up to 300), Helium open again (browser went offline 23:45 ICT; V2 close-up not made)
- [x] USER 2026-12-24: look V2, no credit limit. Go for the full film (still log every take)
- [x] Look master `look/v2/anchor.png`: V2 with Ly / Nguyen dynasty wave bands, true loincloths, blade without hilt, pilot darkness; then sheets (two fighters, water soldiers, stone soldiers, dragon, location)
- [x] Full shot list `f-cinema/SHOTS.md`; previs of all 45 shots (`previs/film.js`), animatic `film/animatic.mp4` 68 s, sent to the user 2026-12-24
- [x] 51 stills: `src/stills.py` writes the jobs, `src/paint.py stills.json` paints them into `keys2/`; 10 duel stills done, 41 left
- [x] Duel sequence (C0 C1 C2 C4) sent to the user 2026-12-24: `film/duel.mp4`, 11.5 s, built by `src/film_edit.py duel` from `src/cut_duel.json`
- [x] USER gate 3 (2026-12-24): "still a bit stop motion and lacking fluid", "also weapon inconsistency", otherwise good to go
- [x] Fluid motion test 2026-12-24 (`film/clash-abc.mp4`, sent): A Omni on the livelier 3D (C2x) still poses; B Omni from stills only (C2i) livelier, star flash, jumps to the last angle; C Veo first and last still (C2k, 8 s, 10 credits) played at 2x is a real fight and the smoothest. 148 credits so far
- [x] USER gate 4 (2026-12-24): C. Fight shots = Veo first still (and last still where there is one), 8 s, sped up in the edit; Omni on 3D for camera shots
- [x] Duel remade: `src/veo.py` V1-V5 (50 credits), `src/cut_duel2.json`, speed maps in `film_edit.py`, `film/duel2.mp4` 13.5 s, -14.0 LUFS; flashes and ring cut out; sent. Left: hilt visible in clash and push, Thuy Tinh gains a small cape in the clash
- [x] Stills: 31 of 41 painted 2026-12-24; Nano Banana 3 daily limit hit, resets about 01:30-02:00 on 25 Dec. Then `python -X utf8 paint.py stills.json` in `src/` paints e1-e10 and repairs 17 (`REPAIR` in stills.py, originals kept as `.v7.png`)
- [x] Veo takes V6-V9 good (50 credits with V10a); preview `film/war.mp4` 10.4 s from `src/cut_war.json`, sent
- [x] V10 retake `V10b`: no wings; use frames 40-70 and 95-160 (two heads at 72-93, stones after 160). Film F at 258 credits. Shared prompt no longer asks for stone chips everywhere
- [x] 02:08 on 25 Dec: session job paints e1-e10 and 17 repairs (needs this session open)
- [x] USER gate 5 (2026-12-24): "new clip looking great", method and look approved
- [x] Veo takes V11-V17 good, film F at 328 credits. Usable frames: V11 16-118 (then the wave breaks the village, too early), V12 16-100, V13 0-130 (then a curling Japanese-style wave), V14 all, V15 60-175, V16 64-130 (spear floats before), V17 40-85 and 125-185 (stone shoulders come and go between)
- [x] USER 2026-12-24: generous with Flow credits, take what is needed; go straight to a full first cut, no scene checks
- [x] Duel retakes V18-V21 a+b (film F 408 credits; 4 clips take 11 min instead of 16). Best: V18b 22-126, V19a 24-60, V19b 58-96 and 122-180, V20b 30-120, V21b 10-62. Star flash at V19a 110 and V21a 11, avoid
- [x] `src/cut_part1.json` rendered (35 s, -14.0 LUFS): opening to dragon, score slam on the boulder burst; missing shots a4 a7 a9 c12 c13 b1 b2 b4 go in after the still repairs
- [x] Tonight, after the stills are checked: `veo.py V22 .. V41` (200 credits, prompts written), second version `--suffix b` for the ending and the dragon; then `cut_full.json` from `cut_part1.json` with the score slam on the burst at 31.5 s, about 75 s in all
- [x] Rest of the edit, sound, QA
- [x] 2026-12-25 first full cut `film/full.mp4` (77.3 s, 51 shots, `src/cut_full.json`, -14.0 LUFS, 7 held frames) sent to the user. Film F at 608 credits. Checked on frame sheets, not watched at speed or heard
- [x] User's verdict 2026-12-25 on `full.mp4`: first 25-30 s ok but looks sped up; 30-55 s horrible, too many chaotic cuts and scene changes, cannot follow; 55 s on much better in fluidity
- [x] Second cut `film/full2.mp4` (`src/cut_full2.json`): 81.3 s, 33 shots instead of 51 (2.5 s average, was 1.5 s), about 1.5x speed instead of 2x and over, in-between frames drawn by optical flow in `film_edit.py`, 2 held frames, -14.0 LUFS. Middle is one chain: burst, thrown and up (V21b), Thuy Tinh calls the dragon (V42a 12-99, wings after 100), house (V9a in one run), vault, skull (V29b 8-84), peak, rain. Film F at 638 credits
- [x] User's verdict 2026-12-25 on `full2.mp4`: "Still slop", wrap up for now. Film F is parked, not approved
- 2026-12-25 cleanup: 275 rebuildable or duplicate files (1.8 GB) deleted for good at the user's request; the earlier film F joins can be rebuilt with `film_edit.py duel|duel2|war|part1`
- Clips that Flow will not download (player stuck loading): `src/direct.py V28a` collects them from the clip's own link, no second purchase. If every page hangs, close our stuck tabs and `browse restart`
- [ ] Weapons: `look/v2/weapons.png` is the only design; same models in `pilot.js`, sheet is a reference in every still with a weapon
- [x] Lesson: the video tool copies colours and shapes from the previs, so `previs/dress.js` dresses it like the painting first; prompts must describe the place and costumes
- [x] Remaining sequences, batches rather than single takes; pick best parts of each
- [x] Edit on action, score and impact sound, loudness QA (no unlisted upload: the film was not approved)

Result (2026-12-25): parked at the second cut, below the Higgsfield bar. 638 credits, two full cuts. Longer shots and a clearer chain did not fix it, so another re-edit of the same takes is unlikely to. The user did not say which parts read as slop: ask that first if this is picked up again. Known faults: the dragon's head changes between shots, giants look alike, weapon details drift, and the agent did not watch the cut at speed before sending it.

Check: side-by-side sheet of film F and the Hell Grind clash at 2 fps, cuts per 10 s, share of close-ups, and the user watching the joined pilot.
Risk: C: has 2 GB free; needs about 10 GB before takes and renders.

## 2026-12-26 son-thuy: Omni Flash plain test (g-omni-test)

Why: user called film F "frankly terrible" and pointed to https://youtu.be/JiNEHqDYla4. Test of that method: one simplified still, one simple action, one 10 s native 720p Omni take, no 3D guide, no speed-up, no cuts.

- [x] Two free stills in a simpler look (no hatching, two tones, plain background): `g-omni-test/stills/`
- [x] Two Omni 1.2 Flash takes, 30 credits each, 60 of 60: `takes/calm.mp4` (Flow's 1080p upscale), `takes/action.mp4` (720p original)
- [x] Checked as frames, not watched at speed or heard. Both hold face, costume and place for 10 s. Calm: the flood barely rises. Action: a left punch before the asked-for right one; the stone cracks about half a second after contact
- [ ] USER verdict on both clips; if yes, next test is two fighters in one shot

## 2026-12-26 son-thuy: three more plain Omni tests (coop/omni-three-tests)

Why: the first two plain Omni takes held up. Untested: two fighters in one shot, water that really rises, and a cut between two takes. Limit 90 credits, three takes.

- [x] Free stills first, each passed on the first try: `stills/clash.png`, `stills/flood.png`; `stills/chain.png` is frame 239 of the clash
- [x] `check.py`: freezes, jumps, camera drift, labelled frame sheets, and a measured join
- [x] `takes/clash.mp4`: the water touches at frame 57, splashes at 58, one strike. No push-back, both men hold still from about 3 to 6.75 s, water runs from dry forearms, one arm hidden behind the back from 2.1 to 7 s
- [x] `takes/flood.mp4`: the level climbs from about 6% to 48% of the frame height by 9 s, then sinks back to about 39%, so "rises one way" fails; camera still. Waterfall out of the door 5.6 to 7.5 s, a new gable grows at 8.9 s; clean until about 5.5 s
- [x] `takes/chain.mp4`: starts on the clash's last frame. Foot lands and slab rises on the same frame (61), limb counts and costumes hold; hands smear for a frame at the stamp, and pebbles hang in the air. Thuy Tinh was asked to walk backwards step by step and only shifted back a little
- [x] `takes/clash-chain.mp4`: the two joined, 20 s. Step over the join 3.32 grey levels (limit 4.5), camera 0.1 px, colour shift at most 2.2
- [x] Blind reviews, scores out of 5 (readable, bodies, weight, water or effects, keep in a film): clash alone 3 2 2 2 1; flood 4 - 3 2 2; joined clip 4 4 2 3 2. None is good enough for a film untrimmed
- [ ] USER verdict on the clips

Spent 90 of 90 credits (project 150 of 150). Every live price was 30. Checked as frames, not watched at speed or heard. Lessons are in `lessons.md`.

## 2026-12-26 one-command Omni shot (coop/omni-tool)

Why: the plain Omni method works per shot, but each take needed five hand-run steps.

- [x] `scripts/omni_shot.py`: one shot file, one command; the still is free, `--pay 30` is a separate step, `--check` and `--fetch` never spend
- [x] `check.py` from g-omni-test is now `scripts/motion_check.py`
- [x] `tests/test_omni_shot.py`: real ffmpeg clips; other prices, the cap and a second purchase are refused without a browser
- [x] Reviewed and verified by a fresh Claude: r1 found a way to buy twice while waiting for the browser, an unlogged purchase after a crash, and mixed-up files for names with a dot; all fixed with tests, r2 PASS 9/10
- Not run for real yet: `--pay` and `--fetch` against Flow through this tool. Every caller of `omni.py` now needs a new output name to buy a second version of a take

## 2026-12-26 short film plan with a free animatic (coop/film-plan)

Goal: Tung can say yes or no to a 30-45 s film in one look. No credits, no uploads.

- [x] Six shots, one action each, 38 s; shot files run with `scripts/omni_shot.py` (`productions/son-thuy/h-omni-film/`)
- [x] Free first and last pictures for shots 2 to 6; shot 4 became a whole-body shot because two tries at legs only came out facing the wrong way
- [x] `animatic.py` builds `animatic.mp4` with scratch sound and `board.jpg`; both opened and looked at
- [x] Reviewed and verified by a fresh Claude: r1 7/10 found different tattoos in shots 2 and 3 and take texts that did not match their pictures; all fixed, r2 PASS 9/10
- Not checked by ear or at speed. No credits spent. Next step is a yes or no from Tung (`PLAN.md`)

## 2026-12-27 — 30 s Sơn Tinh, Thủy Tinh film in the Tưởng Giới v9 look (coop/v9-look)

Tung: the flat water and earth of the Omni plan look abysmal; use the v9 pilot as reference; earth gets magma like v9's fire. The credit cap was lifted on 27 Dec; 120 credits were spent.

- [x] Look test beside v9 frames: painted water and magma hold up (`productions/son-thuy/i-v9-look/`)
- [x] First and last pictures for six shots (free)
- [x] Veo 3.1 Lite takes, first picture to last picture; pilot = stamp and wave
- [x] 30 s cut with sound, checked in still frames (1 to 3 per second)
- [x] Reviewed by a fresh Claude, three rounds: 6, 6.5, 6 out of 10
- [x] Merged on 27 Dec at Tung's word; the last review verdict was ISSUES, its three shot faults stay open

### Results (27 Dec 2026)
- `film.mp4` (git-ignored): 30.000 s of picture and sound, 720 frames, 1080p, -14.0 LUFS, peak -3.4 dBFS, no black or frozen stretch. `pytest tests`: 16 passed. Nobody has heard it or watched it at speed.
- Open from round 3, each needs a new take: green lace in the spray (11.5-14.8 s), mushroom-shaped eruption (17.3-20.2 s), clash that ends in a round fireball (22.5-24.3 s).
- The review's two technical faults (peak level, picture 2 frames short) were fixed in `cut.py` after that review and measured, not reviewed again.
- What worked: paint the hero from behind with the style picture only, no comic reference; use the same object in the first and last picture of a rise.
- Next: `5-clash` first. Its rewritten motion text has not been tried; no take of it was bought.

## 2026-12-27 — son-thuy-90s: 15 s Omni pilot + 60 s outline + Linh cameo still (coop-agy)
- [x] Slice 1: `productions/son-thuy/j-90s/OUTLINE.md` (90.0 s, 34 shots, every shot names cause, kept `i-v9-look` timecodes + 3 retakes + 15 s pilot window).
- [x] Slice 2: `productions/son-thuy/j-90s/pilot/{p1-magma-strike,p2-water-whip,p3-brace-pushback,p4-clash-retake}.txt` (`omni_shot.py` format, `project: son-thuy-90s`, `cap: 240`, all 3 refs/file verified).
- [x] Slice 3: 4 free stills painted by `st90-flow` (0 cr, personal `/u/1`), all 4 inspected against v9 frames and approved on first paint (`j-90s/pilot/NOTES.md`).
- [x] Slice 4: 4 Omni 1.2 Flash 10 s 720p takes bought by `st90-flow` (120/240 cr, personal `/u/1`; `p3` recovered cleanly via `--fetch`), hardest first (`p1`), all 4 checked by `motion_check` and frame sheets (`0` repeated frames, `0` stills, `0` jumps).
- [x] Slice 5: `productions/son-thuy/j-90s/cut.py`, `cut.json`, `check_pilot.py` -> `productions/son-thuy/j-90s/pilot.mp4` (`15.000 s`, `1920x1080`, `24 fps`, stereo 48 kHz AAC, `-14.0 LUFS`, `-0.9 dBFS` peak, `0` black >= 0.4 s, `0` freeze >= 0.4 s; 90 frames inspected at 6 fps in `pilot-6fps-a.jpg` / `pilot-6fps-b.jpg`).
- [x] Slice 7: `productions/son-thuy/j-90s/OUTLINE-60.md` (60.0 s, 23 shots: 14.2 s kept `i-v9-look`, 15.0 s pilot, 30.8 s from 7 remaining Omni takes = 210 cr; includes Linh 1.2 s cutaway at 24.8–26.0 s).
- [x] Slice 6: `productions/son-thuy/j-90s/cameo/linh.txt` -> free still `linh.png` + zoomed crop `linh-crop.png` (0 cr; small in crowd, nobody looking/pointing; black bob, white top, `#841A1C` crimson cardigan, faintly glowing turtle shell).
### Results
- Deliverable: `productions/son-thuy/j-90s/pilot.mp4` (15.00 s, -14.0 LUFS, 120 Flow credits spent on `/u/1`, 0 retakes needed). All 3 known `i-v9-look` faults absent; water, smoke/steam and magma drive every beat. Waiting on Tung's review before buying the 7 remaining 60 s takes (210 cr).
- [x] Fix r1 + Slice 8–10 (2026-12-27): built `pilot-fast-a.mp4` (`10.33 s`), `pilot-fast-b.mp4` (`10.13 s`, approved), `OUTLINE-48.md`, 3 free Đông Sơn armour stills (`j-90s/armour/{son-tinh,thuy-tinh,pair}.png`), 5 film takes + 1 retake (`180 cr`, total `300/330 cr`), and assembled `productions/son-thuy/j-90s/film-48.mp4` (`48.29 s`, 1080p24, `-12.9 LUFS`, `-1.3 dBFS` peak, `0` black/freeze `>= 0.3 s`, verified across 4 quarters at 6 fps).

## 2026-12-31 — the next film reuses tools instead of copying a folder (unattended run)

Goal: one shared cutter and one shared paid-shot client, a verdict per film, the privacy check on every push, one short list of open work. No credits, no uploads. Films are accepted by the owner only.

- [x] 1. Paid client `omni.py` lives in `scripts/`; a test stops `scripts/` from using film code. The ledger was already one file outside the repo (`~/.banana/ledger.jsonl`) and stays there, unchanged, because it holds private chat links
- [ ] 2. `scripts/cut.py`: one cutter that reads a cut list
- [ ] 3. `i-v9-look`, then `j-90s`, moved onto it and compared with the accepted files
- [ ] 4. A status file per film folder
- [ ] 5. Privacy check on every push (GitHub workflow)
- [ ] 6. Old open boxes closed with evidence, one short list left
- [ ] 7. Motion gate before credits (only after 1 to 6)

### Results (stopped early at the weekly quota limit)
- Merged: task 1 (`ef3f048`). Ledger file identical before and after: 595 rows, 1,532 credits.
- Parked: task 2 on branch `afk/shared-cutter` (`9be019d`). `scripts/cut.py` passes its 13 tests on made-up clips. Not reviewed, and no film has been moved onto it.
- Not started: tasks 3 to 7.
- Found while measuring: the sound track is shorter than the picture in three j-90s files. `pilot.mp4` 5.1 of 15.0 s, `pilot-fast-a.mp4` 3.5 of 10.3 s, `pilot-fast-b.mp4` 3.3 of 10.1 s. Likely cause: `amix` with `duration=first` in `cut.py` and `cut_fast.py` ends the mix with the first take. `film-48.mp4` is not affected.
