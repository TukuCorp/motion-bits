# v6final notes — judged music on v6, checked, uploaded unlisted (brief v5-brief-v6final.md, 2026-12-09)

**Outcome: uploaded Unlisted to the "Tung Ho" channel —
https://youtu.be/Vn4O3I8Pt4E — title "Tưởng Giới – Đứa Con Trở Về | Teaser thủy mặc v6".
Watch page verified playing (readyState 4, duration 60.021 s in the player);
Studio Content row verified Unlisted, 9 Dec 2026.**

## Wait condition

Both prerequisites were waited for (2 min polling from ~21:06): the agy judge
pick `runs/ink/judge-v6-music.md` appeared ~21:26 and the v6flow picture +
notes `v5-v6flow.md` / `runs/ink/tuong-gioi-ink-v6.mp4` ~22:00. Neither
reported failure (the "failed" wording in v5-v6flow.md refers to the free
720p-recovery attempts for b01/b08, after which new takes were made per
brief; the v6 render itself succeeded, 60.000 s).

## Track (Task 1)

- Judge winner: **cand-2 — "Samurai Showdown" by Sir Cubworth** (23/25; see
  `runs/ink/judge-v6-music.md`).
- Licence (exact line from `v5-v6audio.md`, read in the YouTube Audio Library
  UI): "You can use this audio track in any of your videos, including videos
  that you monetise. No attribution is required."
- Fit fix applied: the judge's recommended window shift (−5 s, i.e. 40–100 s
  instead of the fitted 45–105 s). A 40 s start was verified quiet at the open
  (1 s RMS −25…−34 dB in the first seconds of the original
  `_mb/v6audio/Samurai Showdown - Sir Cubworth.mp3`; a 37 s start would open
  loud at −13.6 dB). Re-cut as ONE continuous excerpt, no internal edits,
  0.5 s fade-in / 2 s fade-out (qsin), two-pass loudnorm to −14 LUFS with a
  −2.0 dBTP ceiling (≤ −1 dBTP as briefed, with AAC headroom), 48 kHz stereo
  → `runs/score/score-v6.wav`: **60.000000 s, measured −14.26 LUFS integrated,
  true peak −1.99 dBTP**.
- The judge's optional −3 dB opening duck was not applied: it is not part of
  the brief's re-cut recipe (which forbids internal edits), and the shifted
  40 s window already opens quietly over b01/b02 (verified by RMS above).

## Mux + checks (Tasks 2–3) — all pass, nothing stopped the upload

- Mux (brief's exact command, video copied): `runs/ink/tuong-gioi-ink-v6-final.mp4`,
  77,018,923 B.
- ffprobe: **duration 60.000000 s**, exactly one H.264 video stream
  (1920×1080, 30 fps, 1800 frames) and one AAC audio stream.
- ebur128 (`peak=true`): **integrated −14.2 LUFS** (target −14 ± 1),
  **true peak −1.9 dBTP** (≤ −1). Loudnorm analysis cross-check: −14.27 LUFS /
  −1.94 dBTP.
- blackdetect (`d=0.1:pix_th=0.10`): **no black segments found**.
- freezedetect (`n=-60dB:d=2`): **no frozen run > 2 s**.
- Contact sheet `runs/ink/tuong-gioi-ink-v6-final_sheet.png` (1 frame / 2 s,
  30 tiles) built and looked at: beats b01→b12 plus title card in order,
  visible change between tiles (b02 lamp flame grows, b04 prostration
  deepens, b06 turtle head lowers, b10 portal→eye, b11 blink/tear, b12
  sprout grows), b09c wings clean at 41–45 s samples, no melting/warping
  frames, no black/missing frames.

## Upload (Tasks 4–5)

- Upload copy (`libx264 -preset slow -b:v 5.5M -maxrate 6M -bufsize 12M
  -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart`):
  `C:\Users\tukum\AppData\Local\Temp\opencode\tg-upload\tuong-gioi-ink-v6-yt.mp4`,
  **42,895,624 B (< 50 MB)**, ffprobe 60.01 s, H.264 yuv420p + AAC.
- Browse in Helium, own tab (`browser:"helium"`, studio.youtube.com). Channel
  confirmed in-page as **"Tung Ho" (@TH-jy9fj)** before uploading; no sign-in,
  account switch, 2FA or captcha encountered (or requested).
- Title: "Tưởng Giới – Đứa Con Trở Về | Teaser thủy mặc v6".
- Description: copied from the v5b video (youtu.be/ATq5wOLmpxc, opened in
  Studio Content → Video details, 1225 chars; read-only, nothing saved
  there), keeping its two-line hook and "Novel: Nhất Quang" line, changing
  the panels line to end "motion: Google Flow (Omni)", and replacing the six
  CC BY audio credits with:
  `- "Samurai Showdown" by Sir Cubworth — YouTube Audio Library licence:
  "You can use this audio track in any of your videos, including videos that
  you monetise. No attribution is required."`
  (Filled text read back in-page and matched before submitting.)
- Audience: "No, it's not Made for Kids" (radio verified checked). No
  playlist selected. Video elements left empty. Checks step: **"Checks
  complete. No issues found."** Visibility: **Unlisted** (radio verified
  checked) → Save → "Video published" dialog with
  https://youtu.be/Vn4O3I8Pt4E.
- Verification after publish: watch URL opened — player readyState 4,
  duration 60.021 s, playing (currentTime advancing, not paused); Studio
  Content row shows **Unlisted | 9 Dec 2026 | Uploaded**. My Helium tab was
  closed. Nothing else on the channel was edited or deleted; no EDLs, shots
  or shared tools were touched; no git commits.

## Files

- `runs/score/score-v6.wav` (judged track, −5 s window shift, 60.000 s)
- `runs/ink/tuong-gioi-ink-v6-final.mp4` (v6 picture + new music, 60.000 s)
- `runs/ink/tuong-gioi-ink-v6-final_sheet.png` (contact sheet, looked at)
- Upload copy: `%TEMP%\opencode\tg-upload\tuong-gioi-ink-v6-yt.mp4` (42.9 MB)
- URL: https://youtu.be/Vn4O3I8Pt4E
