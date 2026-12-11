# Brief v11thumb: set the custom YouTube thumbnail of the v11 teaser (0 cr)
## Goal
Video https://youtu.be/FIrWKs8Srvg (channel Tung Ho @TH-jy9fj, Unlisted) gets the custom thumbnail `productions/tuong-gioi-storyboard/v11/final/thumbnail/thumb_b11.jpg` (1280x720, Sơn Tinh vs Thủy Tinh).
## How
YouTube Studio in the user's signed-in Helium, same route/account as `v11/briefs/v11yt.md` used (read `v11/final/YT.md`). Video details → Thumbnail → Upload file → Save. Keep visibility Unlisted; change nothing else.
## Constraints
ONE Helium tab (browse, browser helium), closed in finally. Never sign in, switch accounts in Google's UI or pass 2FA/captcha → stop and report. If Studio says the channel needs verification for custom thumbnails, stop and report that (do not verify).
## Done when
Studio shows the new thumbnail saved; `https://img.youtube.com/vi/FIrWKs8Srvg/maxresdefault.jpg` (or hqdefault) fetched with curl after ~2 min looks like the frame (save as `v11/final/thumbnail/yt_check.jpg` and open it). Append result to `v11/final/YT.md`.
## Report-back (mandatory last action)
`hc send t1m0 "v11thumb finished: <ok|stopped: reason>"`
