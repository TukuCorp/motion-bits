> v8 new-track override (2026-12-10) — wins over everything below.
> Goal: ONE new instrumental track in Flow Music (user is signed in in Helium; never sign in/switch/2FA/captcha; free only — stop if any cost shows) whose composition itself moves: opens in option B's world "Hành trình" (đàn tranh ostinato + trống cơm, warm, medium), grows gradually into option C's world "Sử thi" (trống đồng/taiko-style drums, low strings, wordless choir, high intensity) through the middle, then settles back into B's đàn tranh theme for a warm resolve at the end. Not a crossfade of the old files.
> Timing to the 60 s picture (prod/shots-v8.json): 0-13 s B (b01 promise, b02 altar); 13-24 s rising (b03 Tộc Rùa, b04 coin-gate fall); 24-45 s C full (b05 ambush, b06 Cuội, b07 cave fight, b08 Sơn–Thủy); 45-53 s C peaks at the seal then falls away (b09, tear at 50 s); 53-60 s B theme returns on the poster.
> Read the B and C prompts in productions/tuong-gioi-storyboard/v8/prod/audio/NOTES.md and reuse their wording. Write the arc into the prompt (Flow Music sound description); if one generation cannot hold the arc, use Flow Music's extend/section tools if present; generate up to 4 candidates and pick the one whose loudness curve (ebur128 short-term per 5 s window) best follows low→high→low, with the B melody audible at start and end.
> Output: prod/final/music-new/raw/*.wav, chosen track trimmed/faded to exactly 60.000 s → prod/final/music-new/music-BCB.wav, same dips as before (−18 dB 49.55-50.00, −24 dB 52.50-53.00) and the licensed hits at 20.0/35.0/45.0/53.4 s; loudnorm two-pass to −14 LUFS, TP ≤ −2.5 dBTP. NOTES.md in productions/tuong-gioi-storyboard/v8/prod/lanes/v8bcb/ with prompt(s), track ids, per-5 s loudness table, pick reason.
> Tools/scripts: reuse productions/tuong-gioi-storyboard/v8/prod/lanes/v8audio/mix_v8.py and measure_final.py as a base (copy into your lane folder).
> Report-back (last action): hc send t1j6 "v8bcb finished: <ok|stopped: reason>, notes productions/tuong-gioi-storyboard/v8/prod/lanes/v8bcb/NOTES.md"

## Reference: v8 audio brief

> v8 override (2026-12-10) — this section wins over anything below.
> Goal: 3 music options for the v8 60 s silent cut productions/tuong-gioi-storyboard/v8/prod/tuong-gioi-v8-silent.mp4, differing in mood/intensity. User is signed in to flowmusic.app in Helium (never sign in/switch accounts/2FA/captcha yourself; if a login wall appears, stop and report). Free generations only; if any step shows a paid cost, stop and report.
> Options (Vietnamese timbres, instrumental, no vocals with words; hard cuts from prod/shots-v8.json):
>  A "Ru" — low intensity: lullaby, đàn bầu + sáo trúc + soft pads, gentle rise, quiet poster.
>  B "Hành trình" — medium: đàn tranh ostinato + trống cơm, steady build from b03, swell at b09, warm resolve on the poster.
>  C "Sử thi" — high: trống đồng/taiko-style drums, low strings, wordless choir, hits on major cuts, big peak at b09 seal, slam on poster title.
> Each: generate/extend to ≥60 s, trim/fade to exactly 60.000 s, place a near-silence dip (~0.5 s) right before s09b tear → poster, a few hits on key cuts (b04 fall, b07 fight, b09 seal, b10 title). Mix to −14 LUFS integrated, true peak ≤ −1.5 dBTP (ffmpeg loudnorm two-pass). Mux each over the silent video WITHOUT re-encoding video: prod/audio/tuong-gioi-v8-{A-ru,B-hanh-trinh,C-su-thi}.mp4, plus the WAVs.
> No blind A/B in this run. Write prod/audio/NOTES.md: per option prompt used, source track ids, trims, ebur128 numbers, a one-line feel.
> Lane folder: productions/tuong-gioi-storyboard/v8/prod/lanes/v8audio/. Writes only under prod/audio/ and that lane folder.
> Report-back (last action): hc send t1j6 "v8audio finished: <ok|stopped: reason>, notes productions/tuong-gioi-storyboard/v8/prod/audio/NOTES.md"

## Reference: v7 audio brief (tools, flowmusic steps, gotchas)

# Brief v7audio (S5): 22 s pilot soundtrack (Flow Music + VN hit pool) and blind A/B kit

Project root: `C:/Users/tukum/Downloads/motion-bits`
Storyboard cut points: `productions/tuong-gioi-storyboard/v7/beats-v7.json` (`v7_03` 0.0-8.0 s, `v7_05` 8.0-16.0 s, `v7_06` 16.0-22.0 s; total **22.000 s**).
Licensed on-disk VN instrument & foley pool: `C:/Users/tukum/Downloads/motion-bits/_mb/sb-audio/inst/` and `_mb/sb-audio/voice/` (with `LICENSES.tsv` in each folder).
Reference loudness/silence-gate code (read-only): `productions/tuong-gioi-storyboard/runs/score/build_score.py`.
v6 comparison track (read-only): `productions/tuong-gioi-storyboard/runs/score/score-v6.wav`.
Audio research basis: `.coop/tg-v7/research/v7aud.md` (recommendations 3, 5-11).

## Goal
Produce a continuous, Vietnamese-textured **22.000 s** pilot soundtrack (`productions/tuong-gioi-storyboard/v7/lanes/v7audio/score-v7-pilot.wav`, 48 kHz stereo, `-14 +/-1 LUFS`, `TP <= -1.0 dBTP`) using **Google Flow Music (`flowmusic.app`, free)** as the continuous musical bed layered with onset-synced Vietnamese instrument/foley hits from `_mb/sb-audio/` and a smooth silence dip at `7.6-8.0 s` (VO **OFF**), plus a **truly blinded same-duration A/B kit** (`ab-1.wav`, `ab-2.wav` — and `ab-1.mp4`, `ab-2.mp4` if a silent pilot picture exists) against a matching 22.000 s excerpt of `score-v6.wav`.

## Why
v4-v5's sample collage failed continuity (`v5-brief-v6audio.md:9`), while v6's stock track ("Samurai Showdown") sounded generic-Japanese with no foley or silence breaths (`v7aud.md:44-53`). This PC has only 14.3 GiB free disk and no CUDA GPU (`v7aud.md:59-62`), so we use zero-install Google Flow Music + our already-licensed local Vietnamese instrument/foley stems.

## Tasks
1. **Generate 2-3 instrumental bed candidates in Google Flow Music (one short Helium step):**
   - Open one own Helium tab at `https://www.flowmusic.app/` (uses existing logged-in Google account; stop immediately if login/2FA/captcha appears).
   - **Screenshot the exact terms/pricing/licence wording shown in-page** to `productions/tuong-gioi-storyboard/v7/lanes/v7audio/flowmusic_terms.png` (`v7aud.md:296`).
   - Prompt (instrumental only, no vocals): `"INSTRUMENTAL ONLY. Vietnamese ink-wash animated fantasy trailer score, 30 to 60 seconds. Starts quiet and mournful with sparse plucked strings and subtle bamboo flute, swells into deep majestic bronze-drum pulse and soaring bamboo flute, then drives into intense fast war drums and gongs before a clean resonant final hit. No vocals, no choir, no trap beat, no modern synth."`
   - Download the best 2-3 takes (WAV if available, else MP3) into `productions/tuong-gioi-storyboard/v7/lanes/v7audio/raw/`. Close the Helium tab immediately once downloads finish.
   - *(Fallback only if `flowmusic.app` is unavailable or blocks download on this account: use one continuous restrained instrumental excerpt from `_mb/v6audio/Yearning - Nat Keefe.mp3` or `Samurai Showdown` ONLY if Flow Music fails, and clearly log why in `NOTES.md`.)*
2. **Pick the best continuous 22.000 s bed window** (inspect 1 s RMS energy curve with Python/ffmpeg: quiet `0-7.6 s`, swelling `8.0-16.0 s`, driving `16.0-21.5 s`, clean resolve `21.5-22.0 s`). Cut **ONE continuous 22.000 s excerpt** with NO internal splices/loops, 0.3 s fade-in and 0.8 s qsin fade-out.
3. **Layer onset-synced licensed Vietnamese hits and foley (offline `ffmpeg` / Python script under `v7/lanes/v7audio/mix_pilot.py`):**
   - Apply a smooth `-24 dB` volume dip on the music bed across `7.55-8.05 s` (act-break breath between `v7_03` altar grief and `v7_05` Thanh Giang reveal; follow `build_score.py:238-246`).
   - Lightly process each raw Freesound file (subtle high-pass/EQ/pitch `-0.5` semitone or short room reverb so it is not an unmodified raw sound, per Content-ID caution in `v7aud.md:321`), and mix at tasteful levels (within ~6 dB of bed, never clipping):
     - `0.4 s`: `_mb/sb-audio/inst/chuong-chua_bell_trp-574663.mp3` (temple bell over altar)
     - `1.2 s`: `_mb/sb-audio/inst/dan-bau_phrase_molinsky-497060.mp3` (mournful monochord phrase, low under bed)
     - `2.2 s`: `_mb/sb-audio/voice/plate_shatter_jcsg_freesound-565642.mp3` (subtle ceramic accent)
     - `8.3 s`: `_mb/sb-audio/inst/substitute-trong-dong_drum-hit_robertmcdonald-139507.mp3` + `_mb/sb-audio/inst/sao-truc_flute-night_kevp888-578505.mp3` (Thanh Giang reveal)
     - `13.2 s`: `_mb/sb-audio/inst/cong-chieng_gong-pagoda_kevp888-578506.mp3` (gong swell as turtle hands over shell)
     - `16.0 s`: `_mb/sb-audio/inst/trong-cai_asian-drums_kevp888-578508.mp3` (ambush drum reinforcement)
     - `18.2 s`: `_mb/sb-audio/voice/chain_whip-crack_mycompasstv_freesound-456897.mp3` (sharp iron chain whip)
     - `21.0 s`: `_mb/sb-audio/voice/boom_cinematic_qvantor_freesound-879258.mp3` (final pilot sting)
   - Run **two-pass `ffmpeg loudnorm=I=-14:TP=-2.0:LRA=11`** to 48 kHz stereo PCM -> `productions/tuong-gioi-storyboard/v7/lanes/v7audio/score-v7-pilot.wav`. Verify `ffprobe` = `22.000 s` and `ebur128` = `-14 +/-1 LUFS`, `TP <= -1.0 dBTP`.
4. **Build the length-matched blind A/B kit (`v7aud.md:346-356`):**
   - Slice one continuous `22.000 s` excerpt from `productions/tuong-gioi-storyboard/runs/score/score-v6.wav` (`32.0-54.0 s`, spanning its mid-build, climax, and quiet tail), apply `0.3 s` fade-in + `0.8 s` fade-out and identical two-pass `loudnorm=I=-14:TP=-2.0:LRA=11` -> `score-v6-22s.wav` (48 kHz stereo).
   - Using a logged integer seed in Python, randomly assign `[score-v7-pilot.wav, score-v6-22s.wav]` to `productions/tuong-gioi-storyboard/v7/lanes/v7audio/ab-1.wav` and `ab-2.wav`.
   - Write the mapping ONLY into `productions/tuong-gioi-storyboard/v7/lanes/v7audio/ab_key.json` (`{"seed": ..., "ab-1": "...", "ab-2": "..."}`). **Do NOT reveal which is `ab-1` or `ab-2` inside `NOTES.md`** so agy can listen completely blind!
5. **Write attribution file `productions/tuong-gioi-storyboard/v7/lanes/v7audio/CREDITS_AUDIO.md`** copying exact licence/author/URL rows from `_mb/sb-audio/inst/LICENSES.tsv` and `_mb/sb-audio/voice/LICENSES.tsv` for every sound actually mixed, plus the Flow Music terms summary from `flowmusic_terms.png`.
6. **Write `productions/tuong-gioi-storyboard/v7/lanes/v7audio/NOTES.md`** with exact `ffprobe` / `ebur128` measurements for `score-v7-pilot.wav`, `ab-1.wav`, and `ab-2.wav` (WITHOUT revealing the blind key).

## Constraints
- **Zero local AI model installs** (no Stable Audio, ACE-Step, PyTorch, Demucs, Piper, edge-tts; C: has only 14.3 GiB free and no GPU).
- **Zero Flow video credits spent.**
- **Voiceover OFF.**
- **Helium serial:** own tab only for `flowmusic.app`, close immediately after download; never sign in, switch account, or pass 2FA/captcha.
- **Writes:** ONLY under `productions/tuong-gioi-storyboard/v7/lanes/v7audio/`. Do not touch `runs/score/score-v6.wav` or `_mb/sb-audio/`. Do not commit.

## Out of scope
Video generation, subtitle styling, YouTube upload, blind listening pick (agy listens to `ab-1` / `ab-2` and writes `v7/AUDIO-AB.md` before reading `ab_key.json`).

## Done when
- `score-v7-pilot.wav`, `ab-1.wav`, `ab-2.wav` all measure `22.000 +/-0.05 s`, 48 kHz stereo, `-14 +/-1 LUFS`, `TP <= -1.0 dBTP`
- `flowmusic_terms.png` (or logged fallback reason), `ab_key.json`, `CREDITS_AUDIO.md`, and `NOTES.md` exist (with `NOTES.md` keeping the blind key unrevealed)
- Helium tab is closed.

## Last action (mandatory)
Run without `--wait`:
`hc send t1j6 "v7audio finished: <ok|stopped: reason>, notes productions/tuong-gioi-storyboard/v7/lanes/v7audio/NOTES.md"`
