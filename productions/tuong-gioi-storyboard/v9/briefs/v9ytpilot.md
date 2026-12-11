# Brief v9ytpilot: upload the v9 pilot to YouTube as Unlisted

Project root: `C:/Users/tukum/Downloads/motion-bits`
Input: `productions/tuong-gioi-storyboard/v9/pilot/tuong-gioi-v9-pilot.mp4` (silent pilot cut, about 23 s; Claude builds it before launching you)
Proven route (read for the exact steps): `productions/tuong-gioi-storyboard/v8/prod/lanes/v8yt3/NOTES.md`

## Goal
Upload the pilot to the user's channel "Tung Ho" (@TH-jy9fj) as **Unlisted**, not made for kids, and report the youtu.be URL.

## Why
The user wants to review the pilot on YouTube (phone-friendly) before the full 90 s run.

## Constraints
- Title exactly: `Tưởng Giới v9 pilot (b01, b05, b10) — xem duyệt`. Description exactly: `Bản pilot để duyệt look và chuyển động (không phải bản cuối). Phim fan-made phi thương mại, lấy cảm hứng từ Tưởng Giới (Nhất Quang, 2022). Hình ảnh tạo bằng AI (Nano Banana 3, Veo 3.1).`
- Visibility Unlisted; Audience "No, it's not Made for Kids"; no playlist; wait for "Checks complete" before saving.
- If the file is over 50 MB (the browse upload limit), re-encode a copy as in v8yt3: `libx264 -preset slow -b:v 5.5M -maxrate 6M -bufsize 12M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart` into `C:/Users/tukum/AppData/Local/Temp/opencode/tg-upload-v9/`. A silent file has no audio stream: omit the audio flags.
- ONE Helium tab at a time, your own, closed at the end (`browse tabs --action new --browser helium --url https://studio.youtube.com`). Confirm the channel in-page is Tung Ho (@TH-jy9fj) before uploading.
- Never sign in, switch accounts, pass 2FA or solve a captcha. If any of those appears, stop, close your tab and report.
- Verify in-page: title, description, Unlisted radio aria-checked=true, "Video published" dialog with the URL.

## Out of scope
Making the video, editing the title text, making it Public, thumbnails, comments, other videos.

## Done when
1. The youtu.be URL is written to `productions/tuong-gioi-storyboard/v9/pilot/YT-URL.txt`.
2. `productions/tuong-gioi-storyboard/v9/pilot/lanes/v9ytpilot/NOTES.md` lists the checks above with what you read in-page, and that your tab is closed.

## Report-back (mandatory last action)
`hc send t1m0 "v9ytpilot finished: <youtu.be url> Unlisted"`
