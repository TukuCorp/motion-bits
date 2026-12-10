# v8yt — v8 silent teaser uploaded Unlisted (2026-12-10)

**Outcome: uploaded Unlisted to the "Tung Ho" channel —
https://youtu.be/bqzRDrjZFTU — title "Tưởng Giới v8 teaser — silent cut (review)".
Watch page verified playing (readyState 4, duration 60.021 s in the player);
Studio Content row verified Unlisted, 10 Dec 2026.**

## Brief override applied

`briefs/v8yt.md:1` (v8 override, 2026-12-10) supersedes the brief body's
v7-pilot values where they conflict:

- Input `productions/tuong-gioi-storyboard/v8/prod/tuong-gioi-v8-silent.mp4`
  (60.000 s, 1920x1080, SILENT — music deferred), not the 22 s pilot.
- Title `Tưởng Giới v8 teaser — silent cut (review)` and one-line description
  `Bản dựng câm 60 giây, nhạc sẽ thêm sau.`
- Expected duration ~60 s (not 22 s); loudness target −14 LUFS does not apply
  to a silent cut — silence was verified instead (below).
- Same channel/account rules: never sign in, switch account, or pass
  2FA/captcha. None was encountered or requested.

## Pre-upload sanity check

- Master exists: `tuong-gioi-v8-silent.mp4`, 55,407,248 B.
- ffprobe: duration **60.000000 s**, exactly 1 H.264 video stream
  (1920x1080, yuv420p, 24 fps, 1440 frames) and 1 AAC audio stream
  (48000 Hz stereo).
- Loudness/silence (`ffmpeg -af ebur128=peak=true,volumedetect`): integrated
  **−70.0 LUFS** (ebur128 silence floor), true peak **−inf dBTP**,
  `volumedetect` mean_volume **−91.0 dB**, max_volume **−91.0 dB**
  (5761024 samples, all in the −91 dB histogram bin). Confirms the override's
  SILENT spec; the −14 ± 1 LUFS / ≤ −1.0 dBTP check from the brief body is
  superseded for this silent cut.

## Upload copy (<50 MB)

Master was 55.4 MB (> 48 MB), so encoded with the brief's command
(`libx264 -preset slow -b:v 5.5M -maxrate 6M -bufsize 12M -pix_fmt yuv420p
-c:a aac -b:a 192k -movflags +faststart`) to
`C:/Users/tukum/AppData/Local/Temp/tg-upload/tuong-gioi-v7-pilot-yt.mp4`:

- Size **40,175,246 B** (< 50,000,000 ✓).
- ffprobe: duration **60.010000 s**, H.264 1920x1080 yuv420p + AAC 48000 Hz
  stereo (silent audio re-encoded; encoder produced 17 KiB of audio frames).

## Upload (browse in Helium, own tab)

- Opened `https://studio.youtube.com/` in a new Helium tab
  (`browser:"helium"`, tab 1960418175; closed at the end, `tabs` lists none).
- Active channel confirmed in the Account menu in-page before uploading:
  **Tung Ho (@TH-jy9fj)** (`#channel-handle` "@TH-jy9fj", account name
  "Tung Ho"). No sign-in, account switch, 2FA or captcha encountered.
- Create -> Upload videos -> selected the upload copy above (browse `upload`
  via copy, file `tuong-gioi-v7-pilot-yt.mp4`).
- Title filled: `Tưởng Giới v8 teaser — silent cut (review)` (read back
  in-page, 39 chars in the title box).
- Description filled (override one-liner, read back in-page):
  `Bản dựng câm 60 giây, nhạc sẽ thêm sau.` — status showed 39/5000.
  The brief body's v7 hook / pipeline / CREDITS_AUDIO lines were not used,
  per the override (silent cut, music deferred, no audio credits to copy).
- Audience: **"No, it's not Made for Kids"** selected; verified in-page:
  radio `VIDEO_MADE_FOR_KIDS_NOT_MFK` aria-checked=true.
  No playlist. Video elements left empty.
- Checks step: **"Checks complete. No issues found."** (Copyright: No issues
  found), waited for before continuing.
- Visibility: **Unlisted** selected; verified in-page: radio `UNLISTED`
  aria-checked=true (Private/Public false), snapshot showed
  `radio "Unlisted" [checked]`. Save -> **"Video published"** dialog:
  https://youtu.be/bqzRDrjZFTU, "Uploaded 10 Dec 2026", player 1:01.

## Verification after publish

- Watch URL opened in the same Helium tab
  (`https://www.youtube.com/watch?v=bqzRDrjZFTU`): `<video>` found,
  **readyState 4**, **duration 60.021 s** (60.0 ± 0.3 ✓), served 1280x720,
  `paused=false`; `play()` sample: currentTime **1.35 s -> 3.86 s** over a
  2.5 s wait (advancing, not paused; playErr null). Page title
  "Tưởng Giới v8 teaser — silent cut (review) - YouTube".
- Studio Content (`/videos`, sorted by date): new top row shows
  **1:01 | Tưởng Giới v8 teaser — silent cut (review) |
  Bản dựng câm 60 giây, nhạc sẽ thêm sau. | Unlisted | 10 Dec 2026 |
  Uploaded**.
- Helium tab closed after verification (`tabs {action:"close"}` returned
  the tab; status `tabs: []`). One Unlisted upload only; nothing else on the
  channel was edited, renamed or deleted; no sign-in/account switch/2FA.

## Credits spent

- Per brief Task 5, from `v7/CREDITS.md`: v7 pilot **total_spent = 30 credits**
  (≤ 60 cap), 1 take per beat, Veo 3.1 Lite 10 credits each
  (personal /u/1 930 -> 900; work /u/0 never spent).
- The file actually uploaded is the v8 silent cut; its ledger is
  `v8/prod/CREDITS.md`: **total_spent = 90 credits (≤ 100 cap)** = 9 paid
  Veo 3.1 Lite takes x 10 (work /u/0 spend 50, personal /u/1 spend 40; two
  filter-deleted generations at 0 net credits).

## Audio pick summary

None — silent cut per the v8 override ("music deferred"). The AAC track is
digital silence (mean/max −91 dB, TP −inf; see above). No audio attribution
was copied into the YouTube description; `v7/lanes/v7audio/CREDITS_AUDIO.md`
belongs to the earlier v7 pilot (youtu.be/fSdDHFBlkeU, see `v7/PILOT.md`).

## Contact sheets / artifacts

- `productions/tuong-gioi-storyboard/v8/prod/qa/v8_identity_sheet.png`
- `productions/tuong-gioi-storyboard/v8/prod/qa/v8_phone_preview.png`
- `productions/tuong-gioi-storyboard/v8/prod/qa/v8_strip_3fps.png`
- `productions/tuong-gioi-storyboard/v8/prod/qa/v8_check.json`
- Upload copy: `C:/Users/tukum/AppData/Local/Temp/tg-upload/tuong-gioi-v7-pilot-yt.mp4` (40,175,246 B)

## Files written

- `productions/tuong-gioi-storyboard/v7/PILOT.md` (appended v8 section)
- `productions/tuong-gioi-storyboard/v8/prod/lanes/v8yt/NOTES.md` (this file)
- Nothing committed.
