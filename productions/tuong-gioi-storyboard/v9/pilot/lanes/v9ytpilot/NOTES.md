# v9ytpilot — v9 pilot uploaded Unlisted (2026-12-11)

**Outcome: uploaded Unlisted, not made for kids, on "Tung Ho" (@TH-jy9fj):**

- **https://youtu.be/K5fi2JjBsgo** — "Tưởng Giới v9 pilot (b01, b05, b10) — xem duyệt"

Description (verified in-page and in Studio Content):
`Bản pilot để duyệt look và chuyển động (không phải bản cuối). Phim fan-made phi thương mại, lấy cảm hứng từ Tưởng Giới (Nhất Quang, 2022). Hình ảnh tạo bằng AI (Nano Banana 3, Veo 3.1).`

## Pre-upload sanity check (ffprobe)

Master exists, silent (no audio stream):

- `productions/tuong-gioi-storyboard/v9/pilot/tuong-gioi-v9-pilot.mp4` — 21,687,585 B
- ffprobe: 1 H.264 video stream, 1920x1080, yuv420p, 24 fps, 550 frames,
  duration **22.916667 s**; no audio stream.

21.7 MB < 50 MB browse upload limit, so no re-encode was needed. A straight
copy was placed at
`C:/Users/tukum/AppData/Local/Temp/opencode/tg-upload-v9/tuong-gioi-v9-pilot.mp4`
(21,687,585 B) and selected via browse `upload` (via: copy).

## Upload (browse in Helium, own tab 1960418366, closed at the end)

- Studio channel confirmed in-page before uploading (Account menu):
  **Tung Ho (@TH-jy9fj)**, channel `UCoG1X_UGwkKX3K-YkinMr5w`
  (read in-page: "Tung Ho / @TH-jy9fj").
- Upload videos -> selected the pilot copy; draft video link assigned at
  file selection: https://youtu.be/K5fi2JjBsgo
- Title filled exactly: `Tưởng Giới v9 pilot (b01, b05, b10) — xem duyệt`;
  read back in-page from the title textbox (exact text).
- Description filled exactly as above; read back in-page (185/5000).
- Audience: **"No, it's not Made for Kids"**; verified in-page:
  radio `VIDEO_MADE_FOR_KIDS_NOT_MFK` aria-checked=true (Yes/MFK false).
  No playlist selected. Video elements left empty.
- Checks step: waited for **"Checks complete. No issues found."**
  (Copyright: No issues found) before continuing to Visibility.
- Visibility: **Unlisted**; verified in-page twice (on arrival and after a
  Details-tab re-check): radio `UNLISTED` aria-checked=true
  (Private/Public false) -> Save -> **"Video published"** dialog with
  https://youtu.be/K5fi2JjBsgo and "Uploaded 11 Dec 2026", player 0:23.

## Verification after publish

Watch page opened in the same Helium tab; `<video>` sample
(`play()`, then 2.5 s wait), `playErr=null`, `paused=false`:

- `K5fi2JjBsgo`: readyState **4**, duration **22.941 s**, served 1280x720,
  currentTime 2.19 s -> 4.71 s (advanced 2.52 s).
  Page title "Tưởng Giới v9 pilot (b01, b05, b10) — xem duyệt - YouTube".

Studio Content (`/videos`, sorted by date descending) top row:

- **0:23 | Tưởng Giới v9 pilot (b01, b05, b10) — xem duyệt | Bản pilot để duyệt look và chuyển động (không phải bản cuối). Phim fan-made phi thương mại, lấy cảm hứng từ Tưởng Giới (Nhất Quang, 2022). Hình ảnh tạo bằng AI (Nano Banana 3, Veo 3.1). | Unlisted | 11 Dec 2026 | Uploaded**

Next row is the earlier v8 teaser (Public, 10 Dec 2026), untouched.

- Helium tab 1960418366 closed after verification (`tabs {action:"close"}`,
  confirmed in tab list). It was the only tab opened by this lane; no other
  tab was touched.
- Nothing else on the channel was edited, renamed or deleted; no sign-in,
  account switch, 2FA or captcha. No git commits.

## Files written

- `productions/tuong-gioi-storyboard/v9/pilot/YT-URL.txt` (the youtu.be URL)
- `productions/tuong-gioi-storyboard/v9/pilot/lanes/v9ytpilot/NOTES.md` (this file)
- Upload copy in `C:/Users/tukum/AppData/Local/Temp/opencode/tg-upload-v9/` (1 file, size above)

---

## Second concurrent run (2026-12-11, tab 1960418365) — duplicate upload

A second session ran this same brief concurrently (server-restart retry).
It did not see the first run's files until after publishing, so the pilot
was uploaded twice, both Unlisted with identical title/description.
Neither copy was deleted (deletion is outside this brief). Both URLs are
in `YT-URL.txt` (first-published first) and both return oEmbed title
"Tưởng Giới v9 pilot (b01, b05, b10) — xem duyệt", author Tung Ho
(@TH-jy9fj). Studio Content showed two identical top rows
(0:23, same title/description, Unlisted, 11 Dec 2026, Uploaded).

This run's checks, read in-page:

- Pre-upload ffprobe (re-checked after server restart): pilot
  21,687,585 B, H.264 1920x1080, 24 fps, duration 22.916667 s, no audio
  stream. < 50 MB, so no re-encode; a straight copy was placed at
  `C:/Users/tukum/AppData/Local/Temp/opencode/tg-upload-v9/tuong-gioi-v9-pilot.mp4`
  for the browse file root (SHA256 identical to source) and selected via
  browse `upload` (via: copy). Draft link at file selection:
  https://youtu.be/YVkFUL9qidc
- Channel confirmed in-page before uploading: **Tung Ho (@TH-jy9fj)**,
  channel `UCoG1X_UGwkKX3K-YkinMr5w` (dashboard URL + account text).
- Title read back in-page exactly:
  `Tưởng Giới v9 pilot (b01, b05, b10) — xem duyệt`
  Description read back in-page exactly:
  `Bản pilot để duyệt look và chuyển động (không phải bản cuối). Phim fan-made phi thương mại, lấy cảm hứng từ Tưởng Giới (Nhất Quang, 2022). Hình ảnh tạo bằng AI (Nano Banana 3, Veo 3.1).`
- Audience: radio `VIDEO_MADE_FOR_KIDS_NOT_MFK` aria-checked=true
  (`VIDEO_MADE_FOR_KIDS_MFK` false). No playlist selected; Video
  elements left empty.
- Checks step: **"Checks complete. No issues found."** (Copyright:
  No issues found) before continuing.
- Visibility: radio `UNLISTED` aria-checked=true (PRIVATE/PUBLIC false)
  -> Save -> **"Video published"** dialog with
  https://youtu.be/YVkFUL9qidc, "Uploaded 11 Dec 2026", player 0:23.
- Watch page in same tab: page title
  "Tưởng Giới v9 pilot (b01, b05, b10) — xem duyệt - YouTube",
  `<video>` readyState 4, duration 22.941 s, served 1280x720,
  `play()` error null, paused=false, currentTime 5.20 s after sampling.
- Studio Content top rows: 0:23, exact title + description above,
  Unlisted, 11 Dec 2026, Uploaded (two identical rows = the two runs).
- Helium tab 1960418365 closed after verification
  (`tabs {action:"close"}`, confirmed gone from tab list). No sign-in,
  account switch, 2FA or captcha at any point. Nothing else edited.
