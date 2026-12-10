# v8ytfinal notes — HELD before publish (2026-12-10)

**Status: STOPPED / WAITING — no upload published.** A HOLD message from
t1j6 arrived mid-task ("the user is deciding whether to upload the master
themselves. Do NOT click Publish/Save. Finish preparing the upload copy,
then stop and wait"). No Publish/Save was clicked; nothing was uploaded.

## Brief applied (FINAL override, wins over everything below it)

- Brief: `productions/tuong-gioi-storyboard/v8/prod/briefs/v8ytfinal.md`
  FINAL override (2026-12-10): upload
  `productions/tuong-gioi-storyboard/v8/prod/final/tuong-gioi-v8-final.mp4`
  (60.000 s) PUBLIC to the same channel as https://youtu.be/bqzRDrjZFTU.
- Title (exact): `Tưởng Giới – Đứa Con Trở Về · teaser v8 (fan-made)`
- Description: full text of
  `productions/tuong-gioi-storyboard/v8/prod/final/YT-DESCRIPTION.txt`
  EXCEPT its first line (the title), line breaks and URLs kept.
- Audience: No, not made for kids. Visibility: PUBLIC. No paid promotion,
  no other settings changed. Never sign in / switch account / 2FA / captcha.
- Report-back (to run only when the task actually finishes):
  `hc send t1j6 "v8ytfinal finished: <url|stopped: reason>, notes productions/tuong-gioi-storyboard/v8/prod/lanes/v8ytfinal/NOTES.md"`

## Pre-upload checks (done)

- Master `productions/tuong-gioi-storyboard/v8/prod/final/tuong-gioi-v8-final.mp4`
  exists: **54,599,231 B, duration 60.000000 s**, 1x H.264 video
  1920x1080 @24fps, 1x AAC 48000 Hz stereo (ffprobe).
- Master is **above the 50 MB browse copy-in cap**, so a `<50 MB` upload
  copy was prepared with the brief's proven recipe (same as the v6final
  lane, `productions/tuong-gioi-storyboard/v5-v6final.md:57-60`):
  `ffmpeg -y -i <master> -c:v libx264 -preset slow -b:v 5.5M -maxrate 6M
  -bufsize 12M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart <copy>`
- Upload copy:
  `C:/Users/tukum/AppData/Local/Temp/opencode/tg-upload/tuong-gioi-v8-final-yt.mp4`
  — **41,629,306 B (< 50,000,000), duration 60.010000 s**, H.264 yuv420p
  1920x1080 + AAC 48000 Hz stereo (ffprobe, re-verified after HOLD).

## Channel check (done, read-only)

- Browse in Helium (`browser:"helium"`), own tab id `1960418225`,
  `https://studio.youtube.com/` -> channel
  `UCoG1X_UGwkKX3K-YkinMr5w`. Account menu confirms **Tung Ho (@TH-jy9fj)**.
  No sign-in, account switch, 2FA or captcha encountered or requested.
- Reference video check: opening https://youtu.be/bqzRDrjZFTU now shows
  "Video unavailable / This video has been removed by the uploader", so the
  channel could not be re-verified from that page. The Studio account is the
  "Tung Ho" (@TH-jy9fj) channel named in the brief and used for the proven
  v5/v6 uploads.
- The Helium Studio tab was left open at the channel dashboard for the
  possible manual upload; it has not been closed yet because the task is
  held, not finished.

## Held / next steps (when released)

1. Create -> Upload videos -> select the upload copy above (or the master
   if the user prefers and the path is available).
2. Title exactly: `Tưởng Giới – Đứa Con Trở Về · teaser v8 (fan-made)`
3. Description: `YT-DESCRIPTION.txt` minus its first line, breaks/URLs kept;
   read it back in-page and match before submitting.
4. Audience "No, it's not Made for Kids" (verify radio), no playlist /
   paid promotion / other settings changed.
5. Visibility **PUBLIC**, publish, capture the `https://youtu.be/...` URL.
6. Verify: open watch page (duration ~60 s, Public, title + description
   present), close the Helium tab, update this file, then run the
   report-back `hc send` above as the last action.
