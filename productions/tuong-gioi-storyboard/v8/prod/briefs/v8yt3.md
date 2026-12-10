> v8 music-options override (2026-12-10) — wins over everything below. Upload THREE files as separate Unlisted videos (not made for kids), one after another in one Helium tab session, same channel as https://youtu.be/bqzRDrjZFTU:
>  1. productions/tuong-gioi-storyboard/v8/prod/audio/tuong-gioi-v8-A-ru.mp4 — title "Tưởng Giới v8 — nhạc A · Ru (êm)"
>  2. productions/tuong-gioi-storyboard/v8/prod/audio/tuong-gioi-v8-B-hanh-trinh.mp4 — title "Tưởng Giới v8 — nhạc B · Hành trình (vừa)"
>  3. productions/tuong-gioi-storyboard/v8/prod/audio/tuong-gioi-v8-C-su-thi.mp4 — title "Tưởng Giới v8 — nhạc C · Sử thi (mạnh)"
> Description each: "Phương án nhạc để chọn (60 giây)." Each expected ~60 s. Lane folder productions/tuong-gioi-storyboard/v8/prod/lanes/v8yt3/. Never sign in/switch account/2FA/captcha.
> Report-back (last action): hc send t1j6 "v8yt3 finished: A <url> B <url> C <url> (or stopped: reason), notes productions/tuong-gioi-storyboard/v8/prod/lanes/v8yt3/NOTES.md"

> v8 override (2026-12-10): upload productions/tuong-gioi-storyboard/v8/prod/tuong-gioi-v8-silent.mp4 (60.000 s, 1920x1080, SILENT — music deferred). Title: "Tưởng Giới v8 teaser — silent cut (review)". Description: one line "Bản dựng câm 60 giây, nhạc sẽ thêm sau." Visibility Unlisted, not made for kids. Expected duration ~60 s (not 22 s). Same channel/account rules as below; never sign in, switch account, or pass 2FA/captcha.

# Brief v8yt (S7): upload verified v7 3-beat pilot Unlisted to YouTube

Project root: `C:/Users/tukum/Downloads/motion-bits`
Verified input video: `productions/tuong-gioi-storyboard/v8/prod/tuong-gioi-v8-silent.mp4`
Audio credits: `productions/tuong-gioi-storyboard/v7/lanes/v7audio/CREDITS_AUDIO.md`
Credit ledger: `productions/tuong-gioi-storyboard/v7/CREDITS.md`
Proven YouTube Studio upload reference (read-only): `productions/tuong-gioi-storyboard/v5-v6final.md`.

## Goal
Upload the verified `productions/tuong-gioi-storyboard/v8/prod/tuong-gioi-v8-silent.mp4` as one **Unlisted** video on channel **"Tung Ho" (`@TH-jy9fj`)** via `browse` in Helium, confirm the watch URL opens and plays the full duration, confirm Studio Content lists it as Unlisted, and record the URL and proof in `productions/tuong-gioi-storyboard/v7/PILOT.md` and `productions/tuong-gioi-storyboard/v8/prod/lanes/v8yt/NOTES.md`.

## Why
The user reviews the 3-beat pilot on YouTube (Unlisted) before deciding whether to greenlight the full 60 s v7 teaser (`00-brief.md:8,26`).

## Tasks
1. **Pre-upload sanity check (stop without uploading if any check fails):**
   - Confirm `productions/tuong-gioi-storyboard/v8/prod/tuong-gioi-v8-silent.mp4` exists.
   - Run `ffprobe`: confirm duration `22.0 +/-0.1 s`, exactly 1 H.264 video stream (`1920x1080`) and 1 AAC audio stream (`48000 Hz` stereo).
   - Run `ffmpeg -i ... -af ebur128=peak=true -f null -`: confirm `-14 +/-1 LUFS` and true peak `<= -1.0 dBTP`.
2. **Prepare `<50 MB` upload copy** (browse file-upload cap):
   - Create `C:/Users/tukum/AppData/Local/Temp/tg-upload/tuong-gioi-v7-pilot-yt.mp4`. If the master is already `<48 MB`, `yuv420p` H.264 + AAC with `+faststart`, copy it; otherwise encode with:
     `ffmpeg -y -i productions/tuong-gioi-storyboard/v8/prod/tuong-gioi-v8-silent.mp4 -c:v libx264 -preset slow -b:v 5.5M -maxrate 6M -bufsize 12M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart C:/Users/tukum/AppData/Local/Temp/tg-upload/tuong-gioi-v7-pilot-yt.mp4`
   - Confirm upload copy size `< 50,000,000` bytes and `ffprobe` duration matches `22.0 +/-0.1 s`.
3. **Upload via `browse` in Helium (own tab):**
   - Open `https://studio.youtube.com/` in a new Helium tab (`browser: "helium"`).
   - Confirm the active channel is **"Tung Ho" (`@TH-jy9fj`)**. If login, 2FA, captcha, or a different channel appears, close tab and stop immediately.
   - Click Create -> Upload videos -> select the `<50 MB` upload copy.
   - **Title:** `Tưởng Giới – Đứa Con Trở Về | Pilot thủy mặc v7 (3 beats)`
   - **Description:**
     - Two-line story hook (`Teaser pilot 3 phân đoạn cho Tưởng Giới – Đứa Con Trở Về (v7 workflow: NB3 character bible + native 720p Veo 3.1 Lite + Vietnamese hit score).`)
     - `Novel: Tưởng Giới – Đứa Con Trở Về by Nhất Quang`
     - `Pipeline: Google Flow NB3 (character sheet & keyframes) + Veo 3.1 Lite (native 720p) + ffmpeg/libass subtitles`
     - Exact audio attribution and licence lines copied from `productions/tuong-gioi-storyboard/v7/lanes/v7audio/CREDITS_AUDIO.md`.
   - **Audience:** select `"No, it's not Made for Kids"` (verify radio checked). No playlist. Video elements empty.
   - **Checks:** wait for `"Checks complete. No issues found."`
   - **Visibility:** select **`Unlisted`** (verify radio checked) -> Save -> capture the exact `https://youtu.be/...` URL from the `"Video published"` dialog.
4. **Verify live playback and Studio row:**
   - Open the published `https://youtu.be/...` URL in your Helium tab: verify `<video>` reaches `readyState >= 3`, plays (`currentTime` advances), and `video.duration` is `22.0 +/-0.3 s`.
   - Open Studio Content and verify the new row shows **Unlisted** and today's date (`10 Dec 2026`).
   - Close your Helium tab.
5. **Write outputs:**
   - Append/write `productions/tuong-gioi-storyboard/v7/PILOT.md` with the Unlisted URL, duration, loudness, credits spent (from `v7/CREDITS.md`), audio pick summary, and contact-sheet paths.
   - Write `productions/tuong-gioi-storyboard/v8/prod/lanes/v8yt/NOTES.md` with full verification evidence.

## Constraints
- **Run ONLY after Claude launches this lane post-Verify.**
- **One Unlisted upload only.** Never edit, rename, or delete any existing video on the channel.
- **Helium serial:** own tab only, close tab when done; never sign in, switch accounts, or pass 2FA/captcha.
- **Writes:** ONLY `productions/tuong-gioi-storyboard/v7/PILOT.md` and `productions/tuong-gioi-storyboard/v8/prod/lanes/v8yt/**`. Do not commit.

## Out of scope
Public release, editing earlier v4/v5/v6 YouTube videos, re-rendering video or audio, touching files outside `v7/`.

## Done when
- Unlisted video is published on `"Tung Ho" (@TH-jy9fj)`, watch page plays full 22 s, Studio confirms Unlisted
- `productions/tuong-gioi-storyboard/v7/PILOT.md` and `v8/prod/lanes/v8yt/NOTES.md` contain the live URL and verification outputs
- Helium tab is closed.

## Last action (mandatory)
Run without `--wait`:
`hc send t1j6 "v8yt finished: <uploaded url|stopped: reason>, notes productions/tuong-gioi-storyboard/v8/prod/lanes/v8yt/NOTES.md"`
