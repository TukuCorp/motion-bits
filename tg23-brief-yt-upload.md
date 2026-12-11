# Brief yt-upload: upload Tưởng Giới v2 (Bình Ngô) & v3 (Hai Bà Trưng) teasers to YouTube

Folder: `C:/Users/tukum/Downloads/motion-bits`.
Output notes: `_mb/yt-upload/NOTES.md` (both public YouTube URLs, verification screenshots/checks). Today is 2026-12-07 (+07).

Context: Earlier today we published Tưởng Giới v1 (papercraft) on YouTube (`<personal-account> / @TH-jy9fj`, public, not made for kids, credit to Nhất Quang): `https://youtu.be/zcWBAGtPGHE`. Now we need to upload our two newly rendered teaser versions on the **same YouTube channel (`<personal-account> / @TH-jy9fj`)** with the same settings!

Out of scope: modifying any video files; deleting existing YouTube videos; touching any user browser tabs you didn't open.

## Videos to upload (both under 50 MB)
1. **Video 1 — Tưởng Giới Teaser v2 (Bình Ngô Ink-Wash Style):**
   - File: `C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-binhngo/tuong-gioi-binhngo.mp4` (32.9 MB, 60.0s, 1920×824 @ 24fps; use `-share.mp4` only if master > 50 MB).
   - Title: `Tưởng Giới (Teaser v2 — Thủy Mặc Bình Ngô) | Tiểu thuyết Nhất Quang`
   - Description:
     ```
     Teaser chuyển thể từ tiểu thuyết kỳ ảo "Tưởng Giới – Đứa Con Trở Về" của tác giả Nhất Quang (NXB Hội Nhà Văn / Sbooks, 2022), thực hiện với sự đồng ý của tác giả.

     Phiên bản v2: phong cách thủy mặc đơn sắc (tưởng niệm/học hỏi ngôn ngữ hình ảnh Bình Ngô Đại Chiến – Việt Sử Kiêu Hùng), dựng hoàn toàn bằng công cụ miễn phí/nội bộ (HTML5 Canvas + tổng hợp âm thanh).

     Xem thêm bản v1 (Papercraft): https://youtu.be/zcWBAGtPGHE
     ```
   - Audience: **No, it's not made for kids**.
   - Visibility: **Public**.

2. **Video 2 — Tưởng Giới Teaser v3 (Hai Bà Trưng Motion Comic Style):**
   - File: `C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-haibatrung/tuong-gioi-haibatrung.mp4` (if > 48 MB, use `tuong-gioi-haibatrung-share.mp4`).
   - Title: `Tưởng Giới (Teaser v3 — Motion Comic Hai Bà Trưng) | Tiểu thuyết Nhất Quang`
   - Description:
     ```
     Teaser chuyển thể từ tiểu thuyết kỳ ảo "Tưởng Giới – Đứa Con Trở Về" của tác giả Nhất Quang (NXB Hội Nhà Văn / Sbooks, 2022), thực hiện với sự đồng ý của tác giả.

     Phiên bản v3: phong cách Motion Comic vector phẳng (học hỏi ngôn ngữ hình ảnh và kỹ thuật rack-focus từ Hai Bà Trưng – Vạn Tích / Vinamation), dựng hoàn toàn bằng công cụ miễn phí/nội bộ (HTML5 Canvas + tổng hợp âm thanh).

     Xem thêm bản v1 (Papercraft): https://youtu.be/zcWBAGtPGHE
     ```
   - Audience: **No, it's not made for kids**.
   - Visibility: **Public**.

## How to upload (use `browse` CLI in Helium!)
1. Read `C:/Users/tukum/.gemini/config/skills/browse/SKILL.md` (and check `browse --help` / `browse tabs --help`).
2. Open your own tab in the logged-in Helium browser:
   `browse tabs --action new --browser helium --url "https://studio.youtube.com"`
   Pass the returned `tab` id to every `browse execute` call! Never touch the user's other tabs.
3. Verify you are on the `<personal-account> / @TH-jy9fj` channel. If YouTube asks for a login or 2FA/CAPTCHA, STOP and report `blocked: needs login/2FA in Helium`.
4. Upload Video 1 via YouTube Studio's Create -> Upload videos button (using Playwright `setInputFiles` on the `<input type="file">`), fill Title, Description, select "No, it's not made for kids", advance through Elements/Checks to Visibility, select **Public**, wait for upload/processing to allow publishing, click **Publish**, and record the final `https://youtu.be/...` URL!
5. Repeat for Video 2 and record its `https://youtu.be/...` URL!
6. Verify both public URLs load (or show published in YouTube Studio), then close ONLY the tab(s) you opened (`page.close()`).
7. Write `_mb/yt-upload/NOTES.md` with both exact URLs, uploaded filenames/sizes, and confirmation that both are Public and Not made for kids.

## Hard rules
1. Never bypass a login, 2FA, or CAPTCHA — if blocked, stop and report.
2. Always close the Helium tab(s) you opened when done.
3. UTF-8 Vietnamese diacritics must be preserved cleanly in titles and descriptions!

## Done when
Both videos are published Public on YouTube (`<personal-account> / @TH-jy9fj`), both `https://youtu.be/...` URLs are verified and written to `_mb/yt-upload/NOTES.md`, and your browser tab is closed.

## Last action (mandatory)
hc send t18k "yt-upload finished: v2=<url1> v3=<url2> notes _mb/yt-upload/NOTES.md"
If blocked or partial, still send with true state.
