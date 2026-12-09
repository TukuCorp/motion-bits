# Brief v5yt: upload the four teaser cuts unlisted to YouTube

Folder: productions/tuong-gioi-storyboard (this folder). Plan: ../../plans/2026-12-09-tg-ink-v5-motion-plan.html (read DEC-004, DEC-008, DEC-009, PHASE-05 and every Gotcha/Routing rule). Shot rules: runs/SHOT-TEMPLATE-v5.md. Builder: runs/ink/tools/build_anim.py (clips config: see v5-v5splice.md section 2; --draft: see v5-v5popfix.md section 2). Clip pool: runs/tools/flow_queue.tsv and notes v5-v5flowday.md, v5-v5flow2.md (which clips are good, which have smears and where). End frames: panels/ink/poses/. Beat slot lengths: beats.json. Worked examples: runs/ink/shots/b03.v5.config.json (drawn in-between chain) and b07.v5.config.json (Flow clip splice). Today 2026-12-09.

## Goal
Four unlisted YouTube videos the user can watch while away: v5a, v5b, v5c (runs/ink/tuong-gioi-ink-v5{a,b,c}.mp4) and the Flow-only A/B cut v5ab (runs/ink/tuong-gioi-ink-v5ab.mp4). URLs in v5-v5yt.md.

## Why
The user approved unlisted uploads of all versions to compare them. Same route as the v4 upload (night/RESULT.md, night/NIGHT-RUN.md P6): YouTube Studio via browse in Helium.

## Wait first
Start uploading v5a/v5b/v5c only once productions/tuong-gioi-storyboard/v5-v5ver.md exists; v5ab only once v5-v5ab.md exists (lane v5ab is still rendering). Check every 2 min. If a notes file reports a version as broken (black frames, missing shot, wrong duration), skip that version and say so.

## Tasks
1. For each mp4: make an upload copy under 50 MB (browse caps uploads at 50 MB): ffmpeg -i <mp4> -c:v libx264 -preset slow -b:v 5.5M -maxrate 6M -bufsize 12M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart <TEMP>/tg-upload/tuong-gioi-ink-<v>-yt.mp4 (TEMP = the Windows temp dir browse files can reach; check size < 50 MB, ffprobe 60.0 s with an audio stream).
2. Open your own Helium tab: browse tabs {action:"new", browser:"helium", url:"https://studio.youtube.com/"}. Confirm the signed-in channel is "Tung Ho" (handle @TH-jy9fj, the channel that already has "Tưởng Giới · papercraft teaser"). If it is anything else, stop and write that down. Never sign in, switch accounts or pass a 2FA/captcha; stop and note it.
3. Upload each copy: Create > Upload videos, attach the file, then:
   - Title: "Tưởng Giới – Đứa Con Trở Về | Teaser thủy mặc v5a (restrained)" ; v5b "(action)" ; v5c "(emotional)" ; v5ab "Teaser A/B (Flow-only)".
   - Description: two-line hook (same as the v4 video's description, read it in Studio), then credits: "Novel: Nhất Quang", "Panels: AI-generated (Google Nano Banana) from an original storyboard; motion: Google Flow (Omni) + in-house animation", then every CC BY audio credit verbatim from _mb/sb-audio/inst/LICENSES.tsv and _mb/sb-audio/voice/LICENSES.tsv (credit + source URL + licence name).
   - Audience: No, it's not made for kids. Visibility: Unlisted. No playlist, no schedule.
   - If runs/ink/tuong-gioi.en.srt exists and its cue times still match this cut, add it as English captions; otherwise skip captions.
4. After each publish, open the video URL (youtu.be/...) and confirm it plays and shows Unlisted in Studio Content. Close your tabs at the end.
5. Write v5-v5yt.md: table version | URL | duration in player | upload copy size | captions yes/no | notes. Then run: python -X utf8 C:/Users/tukum/wiki/scripts/note.py --tool opencode "motion-bits: ink teaser v5 a/b/c + A/B uploaded unlisted (see v5-v5yt.md)".

## Constraints
Only these four uploads, all Unlisted. Do not edit, delete or change any existing video on the channel. No credits, agy, packages, git commits. Do not change any render or edit list.

## Done when
v5-v5yt.md lists four working unlisted URLs (or the reason a version was skipped).

## Last action (mandatory)
Run: hc send t1d6 "v5yt finished: <n>/4 uploaded unlisted, notes v5-v5yt.md"
