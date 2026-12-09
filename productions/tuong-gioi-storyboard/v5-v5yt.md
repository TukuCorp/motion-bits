# v5yt notes — upload the four teaser cuts unlisted to YouTube (brief v5-brief-v5yt.md, 2026-12-09)

**Outcome: 4/4 uploaded Unlisted to the "Tung Ho" channel, each verified in
Studio Content as Unlisted and opened on its watch URL (video element
readyState 4, duration 60 s, playing). No version skipped.**

## Results

| version | URL | duration in player | upload copy size | captions | notes |
|---|---|---|---|---|---|
| v5a | https://youtu.be/e94PVSdOJIE | 1:01 | 41,199,431 B | no | Title "Tưởng Giới – Đứa Con Trở Về \| Teaser thủy mặc v5a (restrained)". Checks: No issues found. Studio Content: Unlisted, 9 Dec 2026. Watch page: playing, 60 s. |
| v5b | https://youtu.be/ATq5wOLmpxc | 1:01 | 41,544,822 B | no | Title "Tưởng Giới – Đứa Con Trở Về \| Teaser thủy mặc v5b (action)". Checks: No issues found. Studio Content: Unlisted, 9 Dec 2026. Watch page: playing, 60 s. |
| v5c | https://youtu.be/Lo4tV2f_Xqo | 1:01 | 41,542,620 B | no | Title "Tưởng Giới – Đứa Con Trở Về \| Teaser thủy mặc v5c (emotional)". Checks: No issues found. Studio Content: Unlisted, 9 Dec 2026. Watch page: playing (currentTime advancing), 60 s. |
| v5ab | https://youtu.be/kr45OTdNioM | 1:01 | 42,706,209 B | no | Title "Tưởng Giới – Đứa Con Trở Về \| Teaser thủy mặc v5ab — Teaser A/B (Flow-only)". Checks: No issues found. Studio Content: Unlisted, 9 Dec 2026. Watch page: playing, 60 s. |

Captions: no for all four — `runs/ink/tuong-gioi.en.srt` does not exist (the
brief's condition), so captions were skipped per brief. (A copy exists at
`subtitles/tuong-gioi.en.srt`; not used, as the brief names the runs/ink path.)

## Wait / hold handling

- v5a/v5b/v5c: waited for `v5-v5ver.md` (present; all three 60.000 s, motion
  gate PASS, no black/missing frames — loudness −15.6 LUFS was the only flag).
  Held on the coordinator's "hold" message, proceeded on its "go" message
  (audio fixed in place to −14 LUFS). No upload copy had been made before the
  hold, so none had to be deleted/remade; the copies were transcoded from the
  fixed files after the go.
- v5ab: `v5-v5ab.md` was not yet present at start (lane still rendering);
  checked periodically and it appeared (rendered, 60.000 s, no black/missing
  frames; motion-gate FAIL 0.0294 is the recorded A/B result, not a
  broken/black-frame/missing-shot/wrong-duration flag, so it was not skipped).
  Before transcoding, its audio was replaced with the score per the
  coordinator's instruction:
  `ffmpeg -i runs/ink/tuong-gioi-ink-v5ab.mp4 -i runs/score/score-ink.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest <tmp>`,
  then the tmp file was moved over `runs/ink/tuong-gioi-ink-v5ab.mp4`
  (verified 60.000 s, H.264+AAC after the move).

## Upload copies (all < 50 MB, 60 s with audio)

Command per brief, sources `runs/ink/tuong-gioi-ink-v5{a,b,c,ab}.mp4`,
output `C:\Users\tukum\AppData\Local\Temp\opencode\tg-upload\tuong-gioi-ink-<v>-yt.mp4`:

```
ffmpeg -i <mp4> -c:v libx264 -preset slow -b:v 5.5M -maxrate 6M -bufsize 12M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart <dst>
```

ffprobe on each copy: H.264 video + AAC audio, duration 60.0–60.01 s, sizes in
the table above.

## Channel / upload settings

- Own Helium tab via browse (`browser:"helium"`, studio.youtube.com). Signed-in
  channel confirmed as "Tung Ho" (dashboard + existing "Tưởng Giới · papercraft
  teaser"); no sign-in, account switch, 2FA or captcha encountered.
- Each upload: Create > Upload videos; Audience "No, it's not Made for Kids";
  Visibility Unlisted; no playlist, no schedule.
- Description (1226 chars on all four): the v4 video's two-line hook, read in
  Studio from "Tưởng Giới – Đứa Con Trở Về | Teaser (thủy mặc)"
  (youtu.be/GAbqeWOX4Ow), then:
  - "Novel: Nhất Quang"
  - "Panels: AI-generated (Google Nano Banana) from an original storyboard; motion: Google Flow (Omni) + in-house animation"
  - every CC BY audio credit from `_mb/sb-audio/inst/LICENSES.tsv` and
    `_mb/sb-audio/voice/LICENSES.tsv` (credit + source URL + licence name) —
    6 entries in total carry a CC BY licence in those TSVs:
    Nguyen Thanh Tung (CC BY 3.0, Len ngan), kevp888/Kevin Luce ×3
    (578505, 578508, 578506; CC BY 4.0), xserra (320220; CC BY 4.0),
    drotzruhn byssanlull (CC BY 4.0, Freesound 405202).
- Verification after each publish: "Video published / 1:01" dialog, Studio
  Content row shows Unlisted for all four, and each youtu.be watch URL opened
  with the player at readyState 4 / 60 s (playing). Browser tab closed at end.
- Nothing else on the channel was edited, deleted or re-set. No renders/EDLs
  changed (except the instructed v5ab audio replacement in place), no git
  commits.
