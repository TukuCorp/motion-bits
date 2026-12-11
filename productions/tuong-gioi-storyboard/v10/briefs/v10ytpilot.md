# Brief v10ytpilot: upload the v10 pilot to YouTube as Unlisted

Project root: `C:/Users/tukum/Downloads/motion-bits`
Input: `productions/tuong-gioi-storyboard/v10/pilot/tuong-gioi-v10-pilot.mp4` (silent pilot cut, about 23 s)
Proven route (read for the exact steps): `productions/tuong-gioi-storyboard/v8/prod/lanes/v8yt3/NOTES.md` and `productions/tuong-gioi-storyboard/v9/pilot/lanes/v9ytpilot/NOTES.md`

## Goal
Upload the pilot to the user's channel "Tung Ho" (@TH-jy9fj) as **Unlisted**, not made for kids, and report the youtu.be URL.

## Why
The user wants to review the v10 pilot (v8 narrative extended to 90 s, painterly look: `b04` 2.5D layered parallax + `b06` fire/coins Veo Lite + `b11` Sơn–Thủy epic clash Veo Lite) on YouTube before the full 90 s run.

## Constraints
- Title exactly: `Tưởng Giới v10 pilot (b04, b06, b11) — xem duyệt`. Description exactly: `Bản pilot v10 (cốt truyện v8 kéo dài 90 s, look painterly) để duyệt chuyển động nguyên tố trước khi chạy bản đầy đủ. Phim fan-made phi thương mại, lấy cảm hứng từ Tưởng Giới (Nhất Quang, 2022). Hình ảnh tạo bằng AI (Nano Banana 3, Veo 3.1 Lite).`
- Visibility Unlisted; Audience "No, it's not Made for Kids"; no playlist; wait for "Checks complete" before saving.
- If the file is over 50 MB (the browse upload limit), re-encode a copy as in v8yt3 into `C:/Users/tukum/AppData/Local/Temp/opencode/tg-upload-v10/` (omit audio flags since silent).
- ONE Helium tab at a time, your own, closed at the end (`browse tabs --action new --browser helium --url https://studio.youtube.com`). Confirm the channel in-page is Tung Ho (@TH-jy9fj) before uploading.
- Never sign in, switch accounts, pass 2FA or solve a captcha. If any of those appears, stop, close your tab and report.
- Verify in-page: title, description, Unlisted radio aria-checked=true, "Video published" dialog with the URL.

## Out of scope
Making the video, editing the title text, making it Public, thumbnails, comments, other videos.

## Done when
1. The youtu.be URL is written to `productions/tuong-gioi-storyboard/v10/pilot/YT-URL.txt`.
2. `productions/tuong-gioi-storyboard/v10/pilot/lanes/v10ytpilot/NOTES.md` lists the checks above with what you read in-page, and that your tab is closed.

## Report-back (mandatory last action)
`hc send t1m0 "v10ytpilot finished: <youtu.be url> Unlisted"`
