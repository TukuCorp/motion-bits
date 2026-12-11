# Brief v11pasm: assemble the v11 pilot and upload it Unlisted

Project root: `C:/Users/tukum/Downloads/motion-bits`
Inputs: `productions/tuong-gioi-storyboard/v11/pilot/takes/b07.mp4`, `b11.mp4`; `use_range_s` of b07 and b11 in `v11/beats-v11.json`; take notes in `v11/pilot/lanes/v11pveo/NOTES.md` (usable ranges win over the JSON if they differ: say which you used).
Patterns: `productions/tuong-gioi-storyboard/v10/pilot/assemble_pilot.py` (scale, concat, strip) and the upload route in `productions/tuong-gioi-storyboard/v10/briefs/v10ytpilot.md` + `v10/pilot/lanes/v10ytpilot/NOTES.md`.

## Goal
1. `v11/pilot/assemble_pilot.py` → `v11/pilot/tuong-gioi-v11-pilot.mp4`: b07 (its beat length, 8 s) then b11 (8 s), each trimmed to its usable range, scaled 1280x720 → 1920x1080 Lanczos, 24 fps, yuv420p, libx264 crf 18, joined with `-filter_complex concat` (never `-c copy`), hard cut between them, no warps, silent. Then `v11/pilot/pilot_strip.png` (1 frame per second, grid).
2. Upload it to the channel "Tung Ho" (@TH-jy9fj) as **Unlisted**, not made for kids. Title exactly: `Tưởng Giới v11 pilot (b07 Thạch Sanh, b11 Sơn Tinh – Thủy Tinh) — xem duyệt`. Description exactly: `Bản pilot v11: thử công thức cảnh hành động (Linh chủ động, khung cuối là hậu quả, chuyển động ba pha) trước khi chạy bản 90 s. Phim fan-made phi thương mại, lấy cảm hứng từ Tưởng Giới (Nhất Quang, 2022). Hình ảnh tạo bằng AI (Nano Banana 3, Veo 3.1 Lite).`

## Constraints
- Upload rules exactly as in the v10ytpilot brief: one Helium tab, yours, closed at the end; confirm the channel in-page; wait for "Checks complete"; never sign in, switch accounts, pass 2FA or solve a captcha (stop and report).
- Over 50 MB → re-encode an upload copy in `C:/Users/tukum/AppData/Local/Temp/opencode/tg-upload-v11/`.
- Write only in `v11/pilot/` and that Temp folder.

## Done when
1. ffprobe of the pilot: 1920x1080, 24 fps, duration 16.0 s ± 0.1, in NOTES.md.
2. pilot_strip.png exists and you opened it.
3. The youtu.be URL is in `v11/pilot/YT-URL.txt`; `v11/pilot/lanes/v11pasm/NOTES.md` lists the in-page checks (title, description, Unlisted checked, published dialog) and that your tab is closed.

## Report-back (mandatory last action)
`hc send t1m0 "v11pasm finished: <youtu.be url> Unlisted, 16.0 s"`
