# Tưởng Giới v7 pilot — Unlisted on YouTube (2026-12-10)

**Unlisted video: https://youtu.be/fSdDHFBlkeU**
Title: `Tưởng Giới – Đứa Con Trở Về | Pilot thủy mặc v7 (3 beats)`
Channel: Tung Ho (`@TH-jy9fj`) — confirmed in the Account menu in Helium before upload.
Uploaded 10 Dec 2026, Visibility row in Studio Content: **Unlisted | 10 Dec 2026 | Uploaded**.

## File and loudness

- Master: `productions/tuong-gioi-storyboard/v7/pilot/tuong-gioi-v7-pilot.mp4`
  (19,470,480 B, ffprobe duration 22.000000 s; 1× H.264 1920×1080 yuv420p,
  1× AAC 48000 Hz stereo).
- Loudness (`ffmpeg -af ebur128=peak=true`): integrated **−13.9 LUFS**
  (−14 ± 1 LUFS ✓), true peak **−1.7 dBTP** (≤ −1.0 ✓). Cross-check:
  `pilot/pilot_check.json` — pass: true (integrated −13.9, TP −1.7,
  black/freeze/motion checks pass).
- Upload copy: `C:/Users/tukum/AppData/Local/Temp/tg-upload/tuong-gioi-v7-pilot-yt.mp4`
  — master was < 48 MB, so stream-copied with `+faststart`
  (`ffmpeg -c copy -movflags +faststart`); 19,470,480 B (< 50,000,000 ✓),
  ffprobe duration 22.000000 s, H.264 1920×1080 + AAC 48000 Hz stereo.

## Credits spent (from `v7/CREDITS.md`)

- **total_spent = 30 credits (≤ 60 cap)**, 1 take per beat, all Veo 3.1 Lite
  native 720p at a confirmed 10 credits each.
- Personal `/u/1` Pro: 930 → 900 (v7_03 t1, v7_05 t1, v7_06 t1 at 8 s; the 6 s
  v7_06 attempt was refused before spend, balance verified unchanged).
  Personal spend: 30. Work `/u/0`: 8 credits at open, never spent (below the
  10-credit cost; brief routing then sent all takes to personal).

## Audio pick summary

From `v7/lanes/v7audio/NOTES.md` / `CREDITS_AUDIO.md`: Flow Music generation
was blocked by a login gate, so the brief's fallback route was used — bed is
one continuous excerpt of `Yearning - Nat Keefe.mp3` (YouTube Audio Library,
142.0–164.0 s, no attribution required), with a −24 dB act-break dip at
7.55–8.05 s, plus processed Freesound hits (temple bell, dan bau phrase,
ceramic accent, trong dong, sao truc/CC BY kevp888, gong/CC BY, ambush
drums/CC BY, chain whip, cinematic boom) mixed in `mix_pilot.py` and
loudnormed two-pass to `I=-14:TP=-2.0`. Full exact attribution and licence
lines are in `v7/lanes/v7audio/CREDITS_AUDIO.md` and copied into the YouTube
description.

## Contact sheets / artifacts

- `productions/tuong-gioi-storyboard/v7/pilot/identity_sheet.png`
- `productions/tuong-gioi-storyboard/v7/pilot/phone_preview.png`
- `productions/tuong-gioi-storyboard/v7/pilot/pilot_check.json`

Full upload verification evidence: `productions/tuong-gioi-storyboard/v7/lanes/v7yt/NOTES.md`.

---

# Tưởng Giới v8 silent teaser — Unlisted on YouTube (2026-12-10, brief briefs/v8yt.md + v8 override)

**Unlisted video: https://youtu.be/bqzRDrjZFTU**
Title: `Tưởng Giới v8 teaser — silent cut (review)`
Description: `Bản dựng câm 60 giây, nhạc sẽ thêm sau.`
Channel: Tung Ho (`@TH-jy9fj`) — confirmed in the Account menu in Helium before upload.
Uploaded 10 Dec 2026, Visibility row in Studio Content: **Unlisted | 10 Dec 2026 | Uploaded** (1:01).

## File and loudness

- Master: `productions/tuong-gioi-storyboard/v8/prod/tuong-gioi-v8-silent.mp4`
  (55,407,248 B, ffprobe duration 60.000000 s; 1× H.264 1920x1080 yuv420p,
  1× AAC 48000 Hz stereo).
- Loudness/silence (`ffmpeg -af ebur128=peak=true,volumedetect`): integrated
  **−70.0 LUFS** (silence floor), true peak **−inf dBTP**, mean/max volume
  **−91.0 dB** — digital silence, per the v8 override (music deferred); the
  v7-pilot −14 LUFS target does not apply to this silent cut.
- Upload copy: `C:/Users/tukum/AppData/Local/Temp/tg-upload/tuong-gioi-v7-pilot-yt.mp4`
  — master was > 48 MB, so encoded with the brief's libx264 command
  (`-b:v 5.5M -maxrate 6M -bufsize 12M -pix_fmt yuv420p -c:a aac -b:a 192k
  -movflags +faststart`); **40,175,246 B** (< 50,000,000 ✓), ffprobe duration
  60.010000 s, H.264 1920x1080 + AAC 48000 Hz stereo.
- Watch-page verification: readyState 4, duration 60.021 s in the player,
  currentTime advancing (1.35 s → 3.86 s over 2.5 s, not paused).
  Checks step read "Checks complete. No issues found." before publishing.

## Credits spent

- From `v7/CREDITS.md` (brief Task 5): v7 pilot **total_spent = 30 credits**
  (≤ 60 cap), 1 take per beat, all Veo 3.1 Lite native 720p at 10 credits each.
- The uploaded v8 file's own ledger (`v8/prod/CREDITS.md`):
  **total_spent = 90 credits (≤ 100 cap)**, 9 paid Veo 3.1 Lite takes
  (work /u/0 spend 50, personal /u/1 spend 40; two filter-deleted takes at
  0 net credits).

## Audio pick summary

None — silent cut per the v8 override ("music deferred"). No audio is mixed
in (AAC track is digital silence, −91 dB mean/max, −inf dBTP), so no
`CREDITS_AUDIO.md` attribution lines were copied into the description.
The v7 pilot's audio pick (Yearning bed + Freesound hits) remains recorded
in the section above and in `v7/lanes/v7audio/CREDITS_AUDIO.md`.

## Contact sheets / artifacts

- `productions/tuong-gioi-storyboard/v8/prod/qa/v8_identity_sheet.png`
- `productions/tuong-gioi-storyboard/v8/prod/qa/v8_phone_preview.png`
- `productions/tuong-gioi-storyboard/v8/prod/qa/v8_strip_3fps.png`
- `productions/tuong-gioi-storyboard/v8/prod/qa/v8_check.json`

Full upload verification evidence: `productions/tuong-gioi-storyboard/v8/prod/lanes/v8yt/NOTES.md`.
