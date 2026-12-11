# v11yt notes — upload v11 teaser to YouTube Unlisted (0 cr)
Outcome: ok — `tuong-gioi-v11.mp4` uploaded Unlisted to Tung Ho (@TH-jy9fj) as https://youtu.be/FIrWKs8Srvg ("Tưởng Giới — teaser v11", Uploaded 12 Dec 2026); watch page plays full 90.021 s and shows the Unlisted label under the title; Studio Content top row confirms Unlisted.
Credits: 0 cr before → 0 cr after (lane only; no Flow spend — project Veo ledger already at the 200 cr cap in `v11/pilot/CREDITS.md`).
Files: `V/final/YT.md`, `V/final/YT-DESCRIPTION.txt`, this NOTES.md; upload copy (identical bytes, no re-encode) at `C:/Users/tukum/AppData/Local/Temp/opencode/tg-upload-v11/tuong-gioi-v11.mp4`.
Defects: none in the upload — Account menu in Studio would not dismiss on Escape (dismissed by clicking the dashboard heading, then Upload worked); served 854×480 at first watch sample (normal adaptive processing); Studio rounds 90.000 s to 1:31.

## Pre-upload check
- ffprobe `V/final/tuong-gioi-v11.mp4`: 90.000000 s, 45,881,814 B, 1× H.264 1920x1080 (24 fps) + 1× AAC 48000 Hz stereo — under the 50 MB browse cap, so the master was uploaded as-is (copied to the browse temp root because the project path is outside browse file roots; `upload` replied via copy).
- Loudnorm re-check: input_i −14.13 LUFS, input_tp −2.25 dBTP (matches v11asm QA).

## Upload (browse in Helium, own tab 1960419137, group v11yt, closed at the end)
- Opened `https://studio.youtube.com/` with `browser: "helium"`; landed on channel `UCoG1X_UGwkKX3K-YkinMr5w`. Account menu confirmed in-page: **Tung Ho (@TH-jy9fj)**. No sign-in, account switch, 2FA or captcha appeared or was performed.
- Upload videos -> selected the <50 MB copy; draft link assigned at file selection: https://youtu.be/FIrWKs8Srvg
- Title filled exactly `Tưởng Giới — teaser v11`; read back in-page.
- Description filled from `V/final/YT-DESCRIPTION.txt` (v8 `YT-DESCRIPTION.txt` updated for v11: teaser v11 / 90-second lines, Flow Music instrumental, Noto Sans/Serif fonts, and the v11 audio2 SFX stem sources — CC BY kevp888 gong-horn + Asian-drums-stomp, CC0 courtesy credits for Qvantor boom/reverse-swell, robertmcdonald hit, anebulafont whoosh, TheWoodlandNomad coins, mycompasstv chain, jc.sg plate); read back in-page at 2115/5000 chars.
- Audience: **"No, it's not Made for Kids"**; verified in-page: radio `VIDEO_MADE_FOR_KIDS_NOT_MFK` aria-checked=true. No playlist. Video elements left empty.
- Checks step: **"Checks complete. No issues found."** (Copyright: No issues found), waited for before continuing.
- Visibility: **Unlisted**; verified in-page: radio `UNLISTED` aria-checked=true (Private/Public false) -> Save -> "Video published" dialog: https://youtu.be/FIrWKs8Srvg, "Uploaded 12 Dec 2026", player 1:31.

## Verification after publish
Watch page `https://www.youtube.com/watch?v=FIrWKs8Srvg` opened in the same Helium tab:
- Page title "Tưởng Giới — teaser v11 - YouTube"; under the title the page shows **Unlisted** and **Tung Ho** (visibility verified on the watch page).
- `<video>` sample (`play()`, then 2.5 s wait): playErr=null, paused=false, readyState **4**, duration **90.021 s**, served 854×480, currentTime 6.35 s -> 8.85 s (advanced 2.50 s).
Studio Content (`/videos`, date descending) top row:
- **1:31 | Tưởng Giới — teaser v11 | (v11 description) | Unlisted | 12 Dec 2026 | Uploaded**
- Helium tab 1960419137 closed after verification (`tabs {action:"close"}`; final tabs list empty). Nothing else on the channel was edited, renamed or deleted. Nothing committed.

## Files written
- `productions/tuong-gioi-storyboard/v11/final/YT.md` (URL + visibility verification)
- `productions/tuong-gioi-storyboard/v11/final/YT-DESCRIPTION.txt` (description as uploaded)
- `productions/tuong-gioi-storyboard/v11/final/lanes/v11yt/NOTES.md` (this file)
- Upload copy in `C:/Users/tukum/AppData/Local/Temp/opencode/tg-upload-v11/tuong-gioi-v11.mp4` (45,881,814 B, byte-identical copy of the master)
