# v7yt (S7) notes — v7 3-beat pilot uploaded Unlisted (brief v7yt.md, 2026-12-10)

**Outcome: uploaded Unlisted to the "Tung Ho" channel —
https://youtu.be/fSdDHFBlkeU — title "Tưởng Giới – Đứa Con Trở Về | Pilot thủy mặc v7 (3 beats)".
Watch page verified playing the full duration (readyState 4, player duration
22.041 s, currentTime advancing); Studio Content row verified
Unlisted | 10 Dec 2026 | Uploaded. Helium tab closed (tab list empty after).**

## Pre-upload sanity check (Task 1) — all pass, upload proceeded

- Master exists: `productions/tuong-gioi-storyboard/v7/pilot/tuong-gioi-v7-pilot.mp4`,
  19,470,480 B.
- ffprobe: **duration 22.000000 s** (22.0 ± 0.1 ✓), exactly 1 H.264 video stream
  (**1920×1080**, yuv420p, 24 fps, 528 frames) and 1 AAC audio stream
  (**48000 Hz, stereo**, 195,870 bit/s).
- ebur128 (`ffmpeg -i <master> -af ebur128=peak=true -f null -`):
  **integrated −13.9 LUFS** (−14 ± 1 ✓), **true peak −1.7 dBFS/dBTP** (≤ −1.0 ✓).
  Matches `pilot/pilot_check.json` (pass: true).

## Upload copy (Task 2)

- Master 19,470,480 B < 48 MB, so per brief it was copied with faststart
  (no re-encode): `ffmpeg -y -i <master> -c copy -movflags +faststart
  C:/Users/tukum/AppData/Local/Temp/tg-upload/tuong-gioi-v7-pilot-yt.mp4`.
- Result: **19,470,480 B (< 50,000,000 ✓)**, ffprobe duration **22.000000 s** ✓,
  streams h264 1920×1080 + aac 48000 Hz 2 ch. moov moved to front (ffmpeg
  second pass).

## Upload (Task 3) — browse in Helium, own tab

- Opened `https://studio.youtube.com/` in a new Helium tab
  (`browser: "helium"`, tab 1960418057). No sign-in, 2FA, captcha or account
  switch encountered or requested.
- Channel confirmed in-page via the Account menu: **Tung Ho / @TH-jy9fj**
  before uploading.
- Create → Upload videos → `tuong-gioi-v7-pilot-yt.mp4` set on "Select files"
  (`tools.browse.upload`, via copy, 19.5 MB < 50 MB cap). Upload proceeded to
  the Details editor; player assigned https://youtu.be/fSdDHFBlkeU.
- **Title:** `Tưởng Giới – Đứa Con Trở Về | Pilot thủy mặc v7 (3 beats)`
  (filled, then read back in-page: exact match).
- **Description** (filled, read back in-page, 3,479/5,000 chars shown by Studio;
  3,574 incl. header text nodes): two-line hook
  `Teaser pilot 3 phân đoạn cho Tưởng Giới – Đứa Con Trở Về (v7 workflow: NB3 character bible + native 720p Veo 3.1 Lite + Vietnamese hit score).`,
  then `Novel: Tưởng Giới – Đứa Con Trở Về by Nhất Quang`,
  `Pipeline: Google Flow NB3 (character sheet & keyframes) + Veo 3.1 Lite (native 720p) + ffmpeg/libass subtitles`,
  then the exact audio attribution/licence lines copied from
  `productions/tuong-gioi-storyboard/v7/lanes/v7audio/CREDITS_AUDIO.md`
  (all 9 hit cues with licence, credit, source_url, date_fetched, plus the
  continuous bed line: `Yearning - Nat Keefe.mp3`, excerpt 142.0–164.0 s,
  YouTube Audio Library, "No attribution is required. Author: Nat Keefe.").
- **Audience:** `"No, it's not Made for Kids"` — verified checked in-page
  (aria-checked true; snapshot `radio "No, it's not Made for Kids" [checked]`).
  No playlist selected. Video elements left empty (Subtitles/End screen/Cards
  untouched).
- **Checks:** waited — **"Checks complete. No issues found."** (Copyright:
  No issues found).
- **Visibility:** **Unlisted** selected — verified checked in-page
  (aria-checked true; Private/Public false) → Save → **"Video published"**
  dialog captured: `https://youtu.be/fSdDHFBlkeU`, "Uploaded 10 Dec 2026".

## Verification after publish (Task 4)

- Watch page `https://youtu.be/fSdDHFBlkeU` opened in the same Helium tab:
  `<video>` **readyState 4** (≥ 3 ✓), **duration 22.041 s** (22.0 ± 0.3 ✓),
  **playing** — currentTime 4.259 s → 4.273 s (play call) → **6.974 s** after
  2.5 s, paused=false throughout. Title confirmed in page heading.
- Studio Content (`/videos`): first row —
  `0:23 | Tưởng Giới – Đứa Con Trở Về | Pilot thủy mặc v7 (3 beats) | — | Unlisted | 10 Dec 2026 | Uploaded | 0 views`
  (Unlisted ✓, today's date 10 Dec 2026 ✓).
- Helium tab closed (`tabs close` → closed [1960418057]; `tabs list` empty).

## Outputs (Task 5)

- `productions/tuong-gioi-storyboard/v7/PILOT.md` — Unlisted URL, duration,
  loudness (−13.9 LUFS / −1.7 dBTP), credits spent (30 total from
  `v7/CREDITS.md`), audio pick summary, contact-sheet paths
  (`pilot/identity_sheet.png`, `pilot/phone_preview.png`).
- This file: `productions/tuong-gioi-storyboard/v7/lanes/v7yt/NOTES.md`.

## Constraints respected

One Unlisted upload only; no existing video edited, renamed or deleted;
Helium own tab only, closed at the end; never signed in / switched accounts /
passed 2FA/captcha; writes only in `v7/PILOT.md` and `v7/lanes/v7yt/**`;
nothing committed.
