# NIGHT-RUN — Tưởng Giới teaser, overnight orchestration (2026-12-08 → 09)

You are **Claude Sonnet**, the orchestrator. You plan, launch, judge and ship. You do not draw, animate or render yourself: agy (coop peer) draws panels and judges frames; necro tinsel lanes (`opencode/tinsel-alpha-free`, unlimited) do all build labour.
Source of truth for *what* to make: `site/index.html` (live: https://claude.ai/artifact/19MG717BexvW5DvPb6Lk31) and `beats.json`. This file is *how* and *when*.

## Goal
By **07:00 ICT 2026-12-09**, one finished 60 s teaser is uploaded **unlisted** to YouTube channel **@TH-jy9fj** (Google account tukumalu91@gmail.com). Priority: ① thủy mặc (ink) → ② comic (flat) → ③ papercraft. Start the next style only after the previous one is uploaded.

## Why
v1–v3 failed on art and story. Tonight the board fixes both: agy panels are the art (never redrawn in code), the 14 beats are the story, the cue sheet is the sound.

## Constraints
- **Your budget (Claude):** at most **10 % of the weekly quota** for the night (check `quota-axi` at start and on every wake; stop launching new work at 9 %, ship what exists). Wake every **15–20 min** (`/loop 20m`), or earlier on an hc report. Do not read whole lane logs; read report files and look at contact sheets.
- **agy:** image quota approved for tonight. Panels are already queued (see Already running); do not start a second panel generator.
- **Tinsel lanes:** free, unlimited tokens. ≤ 5 parallel lanes (RAM ≈ 8.7 GB free; HyperFrames renders need headroom). ≤ 8 iterations per shot.
- **Free/local only.** No paid API, no Higgsfield, no account spend. Audio only from `_mb/sb-audio/{voice,inst}/` (licences in each `LICENSES.tsv`); synthesise only the gaps.
- Files ≤ 1000 lines. Write nothing outside `productions/tuong-gioi-storyboard/` and `_mb/`.

## Out of scope
Redrawing characters in code; new beats or story changes; public upload; touching other productions; editing the artifact page (leave the page to the morning Claude session).

## Already running (do not restart)
| What | Task | Writes |
|---|---|---|
| agy panels, one style at a time (waits for quota reset 20:35 ICT) | `gen_panels.py --styles ink,flat,paper` | `panels/<style>/bXX.png`, then `panels/DONE-<style>.txt` |
| agy subtitles (after ink panels) | `subtitles/run_subs.py` | `subtitles/subs.json`, `tuong-gioi.vi.srt`, `tuong-gioi.en.srt`, `SUBS_DONE.txt` |
If either has died (no new output for 60 min and no DONE file), relaunch that one command exactly as written in the table above.

## Phases
### P0 · Start (you, ~10 min)
1. `quota-axi`; note Claude % in `night/LOG.md` (one line per wake: time, Claude %, panels done, shots passed, next action).
2. Check `HC_TERMINAL_ID`, your Herdr space, free RAM. Count panels per style.

### P1 · Spine + pilot (1 tinsel lane `tg-spine`, plain mode)
Brief `night/brief-spine.md` (you write it from this section):
- Build the HyperFrames project `runs/ink/`: 60.0 s, 1920×1080, 30 fps; one composition slot per beat at the times in `beats.json`; a subtitle layer (ink: brush script, white, 40 px, 7 % bottom margin, no box; flat: serif cream on lacquer-red band 34 px; paper: serif on torn paper strip 34 px); the score track; credits block text from both LICENSES.tsv (CC-BY rows need credit).
- **Score:** build `runs/score/score-ink.wav` from the cue sheet in `beats.json → music` (one theme, ink arrangement) using the kept recordings; đàn bầu carries the lullaby; hits land within ±1 frame of cuts; −14 LUFS integrated, true peak ≤ −1 dB.
- **Pilot shot:** `ink-b06` end to end (layer split → camera/fx per `cam`/`fx` → render `runs/ink/shots/b06.mp4` → 5 keyframes `runs/ink/shots/b06_k{1..5}.png`). Report the minutes it took.
- You judge the pilot (P3 rubric). Fix the shot template from what went wrong, *then* launch P2.

### P2 · Shot horde (necro `--horde --goal`, tinsel)
- Items: rows of `night/items-all.tsv` for the current style whose panel exists. Wave 1 = ink shots with panels now (b01 b02 b04 b05 b06 b08 b09c); wave 2 = the rest as `DONE-ink.txt` lands (missing panels → use the fallback below).
- 5 lanes `tg-ink-1..5`, shards by `shard.py` (necro skill), output `runs/ink/shots/<beat>.mp4` + keyframes + `runs/ink/shots/<beat>.md` (what was done, self-score). Append-only; skip done ids.
- Per shot: **panel pixels survive** (animate the panel: parallax layers from a local matte, camera move, particles/ink/mist FX overlays, light/colour moves). Never redraw the character in code.
- Fewer than ~40 items, so horde is used for parallel speed, not volume; the stall limit = pilot minutes × 3 × 1.5, at least 45 min. One stall watcher.

### P3 · Judge (coop `--verify` with agy as peer)
- For each finished shot: agy looks at the 5 keyframes next to the panel and the reference frame (`ref` column; frames in `site/img/ref-*.jpg`) and scores the rubric 1–5: **art fidelity · camera · FX · style match · story read (< 2 s, sound off)**. Pass = every score ≥ 4.
- Fail → you send the lane one `fix:` with agy's top 3 points. After 8 iterations, keep the best-scoring version.
- You personally look at every keyframe set that agy passes before it goes into the cut (one contact sheet per 3–4 shots, not single frames).

### P4 · Assemble (`tg-spine` again)
- Cut all 14 shots + `score-ink.wav` + burned-in VI subtitles from `subs.json` (if subs are missing by 04:30, ship with no subtitles and note it) + 5 s title (55–60 s).
- Output `runs/ink/tuong-gioi-ink-v4.mp4` (H.264, yuv420p, AAC 48 kHz). Checks: `ffprobe` duration 60.0 ± 0.1 s; loudness −14 ± 1 LUFS; `runs/ink/contact.png` (1 frame per beat).

### P5 · Final gate (you + agy)
You open the contact sheet and 3 random frames; agy watches the whole render (frames every 0.5 s) for glitches: black frames, watermarks, text cut off, bad diacritics, subtitle during 33–45 s. Fix list → one round → ship.

### P6 · Upload (you, via browse in Helium)
- Load the browse skill; open YouTube Studio in a tab you create in Helium (`browser: "helium"`), confirm the signed-in channel is **@TH-jy9fj** before uploading. If it isn't, stop and log it; do not switch accounts or log in.
- Visibility **Unlisted**; not made for kids; title `Tưởng Giới – Đứa Con Trở Về | Teaser (thủy mặc)`; description: 2 lines of hook, then credits (novel: Nhất Quang; every CC-BY audio credit verbatim from LICENSES.tsv; "Panels: AI-generated (Google Nano Banana) from an original storyboard"); upload `tuong-gioi.en.srt` as English CC.
- Write the URL to `night/RESULT.md`, append it to `../../activeContext.md` under the 2026-12-08 section, and run `python -X utf8 ~/wiki/scripts/note.py --tool claude-code "motion-bits: ink teaser v4 uploaded unlisted <url>"`. Close your tab.

### P7 · Next style (time and budget permitting)
Repeat P1 (score arrangement + spine for `runs/flat/`) → P6 for comic, then papercraft (papercraft lane may use the `papercraft` skill's three.js diorama with the panel as target). Same gates. Never start a style you cannot finish before 07:00; leave its shots for the morning instead.

## Fallback (user decision: reuse & ship)
If an ink panel is missing when assembly must start (≈04:30), build that beat from existing ink panels: crop a detail, push in, re-grade, add matching FX. Name it in RESULT.md. Ship a full 60 s.

## Time gates (ICT)
| By | Must be true | Else |
|---|---|---|
| 21:30 | Pilot b06 passes | Simplify the template (fewer layers, camera + FX only) and retry once |
| 01:00 | ≥ 7 ink shots passed | Reduce iterations to 4/shot |
| 04:30 | Start assembly with what exists | Fallback for missing beats |
| 06:00 | Final file passes P5 | Ship the best render anyway with known issues listed |
| 07:00 | Unlisted URL in RESULT.md | Leave the MP4 + description ready, explain in RESULT.md |

## Stop and leave a note (don't ask, no one is awake)
Channel isn't @TH-jy9fj; a login/2FA/captcha appears; Claude budget hits 10 %; disk < 5 GB. Write the reason to `night/RESULT.md` and stop that branch only.

## Done when
`night/RESULT.md` holds: the unlisted URL, ffprobe duration, LUFS, the contact sheet path, shots passed/fallback list, Claude % used, and what's left for comic/paper. Clean up every lane (`hc kill; hc rm`) and the watcher.
