# v10ytpilot — v10 pilot uploaded Unlisted (2026-12-11)

**Outcome: uploaded Unlisted, not made for kids, on "Tung Ho" (@TH-jy9fj):**

- **https://youtu.be/nsmIhdLETfc** — "Tưởng Giới v10 pilot (b04, b06, b11) — xem duyệt"

Description (verified in-page and in Studio Content):
`Bản pilot v10 (cốt truyện v8 kéo dài 90 s, look painterly) để duyệt chuyển động nguyên tố trước khi chạy bản đầy đủ. Phim fan-made phi thương mại, lấy cảm hứng từ Tưởng Giới (Nhất Quang, 2022). Hình ảnh tạo bằng AI (Nano Banana 3, Veo 3.1 Lite).`

## Pre-upload sanity check (ffprobe)

Master exists, silent (no audio stream):

- `productions/tuong-gioi-storyboard/v10/pilot/tuong-gioi-v10-pilot.mp4` — 24,062,073 B
- ffprobe: 1 H.264 video stream, 1920x1080, yuv420p, 24 fps, 552 frames,
  duration **23.000000 s**; no audio stream.

24.1 MB < 50 MB browse upload limit, so no re-encode was needed. A straight
copy was placed at
`C:/Users/tukum/AppData/Local/Temp/opencode/tg-upload-v10/tuong-gioi-v10-pilot.mp4`
(24,062,073 B, SHA256 identical to source:
`aeb01a320deeb021d79a08ba2fe123ab6d2e34153729be866f6c50cf402ea6a8`)
and selected via browse `upload` (via: copy).

## Upload (browse in Helium, own tab 1960418453, closed at the end)

- Studio channel confirmed in-page before uploading (Account menu):
  **Tung Ho (@TH-jy9fj)**, channel `UCoG1X_UGwkKX3K-YkinMr5w`
  (read in-page: "Tung Ho / @TH-jy9fj"; dashboard URL
  `/channel/UCoG1X_UGwkKX3K-YkinMr5w`).
- Upload videos -> selected the pilot copy; draft video link assigned at
  file selection: https://youtu.be/nsmIhdLETfc
- Title filled exactly: `Tưởng Giới v10 pilot (b04, b06, b11) — xem duyệt`;
  read back in-page from the title textbox (exact text, also on a later
  Details-tab re-check before Save).
- Description filled exactly as above; read back in-page (exact text,
  also on the Details-tab re-check).
- Audience: **"No, it's not Made for Kids"**; verified in-page:
  radio `VIDEO_MADE_FOR_KIDS_NOT_MFK` aria-checked=true
  (`VIDEO_MADE_FOR_KIDS_MFK` false; re-checked true on Details tab).
  No playlist selected. Video elements left empty.
- Checks step: waited for **"Checks complete. No issues found."**
  (Copyright: No issues found) before continuing to Visibility.
- Visibility: **Unlisted**; verified in-page twice (on arrival and after
  a Details-tab re-check): radio `UNLISTED` aria-checked=true
  (PRIVATE/PUBLIC false) -> Save -> **"Video published"** dialog with
  https://youtu.be/nsmIhdLETfc and "Uploaded 11 Dec 2026", player 0:23.

## Verification after publish

Watch page opened in the same Helium tab; `<video>` sample
(`play()`, then 2.5 s wait), `playErr=null`, `paused=false`:

- `nsmIhdLETfc`: readyState **4**, duration **23.021 s**, served 1280x720,
  currentTime 3.05 s -> 5.56 s (advanced 2.51 s).
  Page title "Tưởng Giới v10 pilot (b04, b06, b11) — xem duyệt - YouTube".

Studio Content (`/videos`, sorted by date descending) top row:

- **0:23 | Tưởng Giới v10 pilot (b04, b06, b11) — xem duyệt | Bản pilot v10 (cốt truyện v8 kéo dài 90 s, look painterly) để duyệt chuyển động nguyên tố trước khi chạy bản đầy đủ. Phim fan-made phi thương mại, lấy cảm hứng từ Tưởng Giới (Nhất Quang, 2022). Hình ảnh tạo bằng AI (Nano Banana 3, Veo 3.1 Lite). | Unlisted | 11 Dec 2026 | Uploaded**

Next row is the earlier v9 pilot (Unlisted, 11 Dec 2026), untouched.

- Helium tab 1960418453 closed after verification (`tabs {action:"close"}`,
  confirmed gone: tab list empty). It was the only tab opened by this lane.
- Nothing else on the channel was edited, renamed or deleted; no sign-in,
  account switch, 2FA or captcha. No git commits.

## Files written

- `productions/tuong-gioi-storyboard/v10/pilot/YT-URL.txt` (the youtu.be URL)
- `productions/tuong-gioi-storyboard/v10/pilot/lanes/v10ytpilot/NOTES.md` (this file)
- Upload copy in `C:/Users/tukum/AppData/Local/Temp/opencode/tg-upload-v10/` (1 file, size above)
