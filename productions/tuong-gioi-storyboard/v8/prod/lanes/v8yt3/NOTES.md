# v8yt3 — v8 music options A/B/C uploaded Unlisted (2026-12-10)

**Outcome: all three uploaded Unlisted, not made for kids, on "Tung Ho" (@TH-jy9fj),
as separate videos, one after another in one Helium tab session:**

- **A: https://youtu.be/Dyo7GeQvSpk** — "Tưởng Giới v8 — nhạc A · Ru (êm)"
- **B: https://youtu.be/xfdWr9dwdNE** — "Tưởng Giới v8 — nhạc B · Hành trình (vừa)"
- **C: https://youtu.be/PPL7hhPZxmI** — "Tưởng Giới v8 — nhạc C · Sử thi (mạnh)"

Description on each (verified in-page and in Studio Content):
`Phương án nhạc để chọn (60 giây).`

## Brief override applied

`briefs/v8yt3.md:1-6` (v8 music-options override, 2026-12-10) wins over the
brief body and the second (silent-cut) override: upload the three music files
under `prod/audio/` as separate Unlisted videos, not made for kids, same
channel as https://youtu.be/bqzRDrjZFTU. Lane folder `lanes/v8yt3/`.
Never sign in / switch account / 2FA / captcha — none was encountered or requested.

## Pre-upload sanity check (ffprobe)

All three masters exist, **duration 60.000000 s**, exactly 1 H.264 video stream
(1920x1080) + 1 AAC audio stream (48000 Hz stereo):

- `tuong-gioi-v8-A-ru.mp4` — 56,833,251 B
- `tuong-gioi-v8-B-hanh-trinh.mp4` — 56,847,254 B
- `tuong-gioi-v8-C-su-thi.mp4` — 56,849,404 B

## Upload copies (<50 MB)

Masters > 50 MB, so each was re-encoded with the brief's proven recipe
(`libx264 -preset slow -b:v 5.5M -maxrate 6M -bufsize 12M -pix_fmt yuv420p
-c:a aac -b:a 192k -movflags +faststart`) to
`C:/Users/tukum/AppData/Local/Temp/opencode/tg-upload-v8yt3/`:

- `tuong-gioi-v8-A-ru-yt.mp4` — 41,688,894 B, ffprobe 60.010000 s, H.264 1920x1080 + AAC 48 kHz stereo
- `tuong-gioi-v8-B-hanh-trinh-yt.mp4` — 41,665,764 B, ffprobe 60.010000 s, H.264 1920x1080 + AAC 48 kHz stereo
- `tuong-gioi-v8-C-su-thi-yt.mp4` — 41,715,602 B, ffprobe 60.010000 s, H.264 1920x1080 + AAC 48 kHz stereo

## Upload (browse in Helium, own tab 1960418215, closed at the end)

- Studio channel confirmed in-page before uploading (Account menu):
  **Tung Ho (@TH-jy9fj)**, channel `UCoG1X_UGwkKX3K-YkinMr5w`.
- Reference https://youtu.be/bqzRDrjZFTU opened in the same tab first:
  title "Tưởng Giới v8 teaser — silent cut (review)", player readyState 4,
  duration 60.021 s — same channel's prior silent upload (see `lanes/v8yt/NOTES.md`).
- Per video (A, then B, then C; sequential, same tab):
  - Upload videos -> selected the <50 MB copy (browse `upload`, via copy);
    draft video link assigned at file selection.
  - Title filled exactly as specified in the override; read back in-page.
  - Description filled `Phương án nhạc để chọn (60 giây).`; read back in-page (33/5000).
  - Audience: **"No, it's not Made for Kids"**; verified in-page:
    radio `VIDEO_MADE_FOR_KIDS_NOT_MFK` aria-checked=true.
    No playlist. Video elements left empty.
  - Checks step: **"Checks complete. No issues found."** (Copyright: No issues found),
    waited for before continuing (each time).
  - Visibility: **Unlisted**; verified in-page: radio `UNLISTED` aria-checked=true
    (Private/Public false) -> Save -> "Video published" dialog with the URL
    and "Uploaded 10 Dec 2026", player 1:01.
    - A: https://youtu.be/Dyo7GeQvSpk
    - B: https://youtu.be/xfdWr9dwdNE
    - C: https://youtu.be/PPL7hhPZxmI

## Verification after publish

Watch pages opened in the same Helium tab; `<video>` sample per video
(`play()`, then 2.5 s wait), all `playErr=null`, `paused=false`:

- A `Dyo7GeQvSpk`: readyState **4**, duration **60.021 s**, served 1280x720,
  currentTime 1.31 s -> 3.81 s (advanced 2.50 s).
  Page title "Tưởng Giới v8 — nhạc A · Ru (êm) - YouTube".
- B `xfdWr9dwdNE`: readyState **4**, duration **60.021 s**, served 1280x720,
  currentTime 1.40 s -> 3.92 s (advanced 2.51 s).
  Page title "Tưởng Giới v8 — nhạc B · Hành trình (vừa) - YouTube".
- C `PPL7hhPZxmI`: readyState **4**, duration **60.021 s**, served 1280x720,
  currentTime 1.26 s -> 3.77 s (advanced 2.51 s).
  Page title "Tưởng Giới v8 — nhạc C · Sử thi (mạnh) - YouTube".

Studio Content (`/videos`, sorted by date descending) top three rows, in order:

- **1:01 | Tưởng Giới v8 — nhạc C · Sử thi (mạnh) | Phương án nhạc để chọn (60 giây). | Unlisted | 10 Dec 2026 | Uploaded**
- **1:01 | Tưởng Giới v8 — nhạc B · Hành trình (vừa) | Phương án nhạc để chọn (60 giây). | Unlisted | 10 Dec 2026 | Uploaded**
- **1:01 | Tưởng Giới v8 — nhạc A · Ru (êm) | Phương án nhạc để chọn (60 giây). | Unlisted | 10 Dec 2026 | Uploaded**

Next row is the earlier silent cut `bqzRDrjZFTU` (Unlisted, 10 Dec 2026), untouched.

- Helium tab 1960418215 closed after verification (`tabs {action:"close"}`).
  Nothing else on the channel was edited, renamed or deleted; no sign-in,
  account switch, 2FA or captcha. No git commits.

## Files written

- `productions/tuong-gioi-storyboard/v8/prod/lanes/v8yt3/NOTES.md` (this file)
- Upload copies in `C:/Users/tukum/AppData/Local/Temp/opencode/tg-upload-v8yt3/` (3 files, sizes above)
