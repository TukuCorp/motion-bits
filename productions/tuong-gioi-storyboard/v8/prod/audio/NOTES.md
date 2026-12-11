# v8audio — 3 music options for the v8 60 s silent cut

Date: 2026-12-10. Brief: `productions/tuong-gioi-storyboard/v8/prod/briefs/v8audio.md`
(v8 override at the top; the v7 brief below it was reference only).
Outcome: **ok** — all 3 options generated free in Flow Music, trimmed/mixed to
exactly 60.000 s, muxed over the silent cut with video copied (not re-encoded).
Voiceover OFF. No blind A/B in this run. Helium tab closed after downloads.

Picture: `productions/tuong-gioi-storyboard/v8/prod/tuong-gioi-v8-silent.mp4`
(60.000 s, cuts from `prod/shots-v8.json`: b04 fall 20.0 s, b07 fight 35.0 s,
b09 seal s09a 45.0 s, s09b tear 50.0–53.0 s, b10 poster 53.0 s, title write-on 53.4 s).

## Flow Music (free check)

- Signed-in session in Helium (account shown `<music-account>`, PLUS) — no sign-in,
  account switch, 2FA or captcha was performed by the agent.
- Compose panel: **Instrumental mode ON**, Sound description = prompt below,
  Generate clicked. No paid cost was shown at any step; the first generation's
  preference screen stated verbatim **"No credits used."** Zero Flow video credits.
- Downloads: WAV (48 kHz stereo PCM16) per chosen take into the lane `raw/` folder.
  Session: `82604243-3aee-460f-8905-8c6ae38edf68`. My Helium tab was closed when
  downloads finished (tab list empty afterwards).

## Per option

Common mix chain (`lanes/v8audio/mix_v8.py`, re-run:
`python -X utf8 mix_v8.py` then `measure_final.py`): one continuous 60 s bed trim,
0.3 s fade-in / 1.0 s fade-out; bed-only dips — primary **−24 dB dip 52.50–53.00 s**
(right before the s10 poster at 53.0 s, after the s09b tear) and a secondary
−18 dB dip 49.55–50.00 s (right before the s09b tear at 50.0 s); licensed local hits
lightly processed (pitch −0.5 st, 80 Hz high-pass, short room echo) at the key cuts
below; two-pass `ffmpeg loudnorm` (TP ceiling −2.5 dBTP, stricter than the brief's
−1.5 because pass 1 at −2.0 showed the AAC mux rising ~+0.5 dB — C MP4 TP was −1.48).
Per-option loudnorm targets were iterated once (A −13.9, B −14.4, C −14.0) so the
*measured* integrated loudness lands on −14.

### A "Ru" — low intensity

- Prompt used: "Instrumental only, no vocals with words. Vietnamese lullaby film
  score, at least 60 seconds, low intensity. Dan bau monochord and sao truc bamboo
  flute over soft warm pads, sparse temple bell, gentle slow rise, quiet intimate
  ending for a poster. Tender, mournful, ink-wash mood. No choir, no drums, no rap,
  no modern synth lead."
- Source track: "Tuong Gioi A Ru", id `20955bf1-0d70-46cc-8307-6c5b0e43aafe`
  (172.629 s WAV; the unchosen sibling take `3308c218-bac2-4de4-a5c5-0d3de6bb0242`
  was kept in the library but not downloaded/used).
- Trim: **108.000–168.000 s** of the source (its quiet tail section by 1 s RMS arc;
  source RMS means −18…−22 dBFS there vs −12…−14 in its loud middle).
- Hits (scale 0.45): reverse whoosh 20.0 s + coins 20.3 s (b04 fall), trống cái drums
  35.0 s + chain whip 36.5 s (b07 fight), cồng chiêng gong 45.4 s (b09 seal),
  trống đồng hit + boom 53.4 s and a soft gong ring 54.2 s (b10 title).
- Feel: a hushed lullaby bed that mostly breathes under the action, so the poster
  arrives quiet and intimate rather than triumphant.

### B "Hành trình" — medium intensity

- Prompt used: "Instrumental only, no vocals with words. Vietnamese journey film
  score, at least 60 seconds, medium intensity. Dan tranh zither ostinato and trong
  com rice drum, steady building pulse, sao truc flute, swell at the climax then warm
  resolve for a poster ending. Adventurous, hopeful, ink-wash mood. No choir, no rap,
  no trap beat, no modern synth lead."
- Source track: "Tuong Gioi B Hanh trinh", id `39266263-6ea5-4987-bb4f-328a2b1b9bc0`
  (177.888 s WAV).
- Trim: **0.000–60.000 s** of the source (its own arc: −26 dBFS intro building to
  ≈−15 dBFS by 25–60 s, so the build lands from b03 at film 13 s, holds through the
  journey, and settles warm for the poster).
- Hits (scale 0.75): same key-cut layout as A (whoosh+coins 20.0/20.3, trống cái
  35.0 + chain 36.5, gong 45.4, trống đồng+boom 53.4), no extra soft gong ring.
- Feel: a steady road-movie pulse that carries Linh from Thanh Giang to the seal
  and resolves warmly on the poster.

### C "Sử thi" — high intensity

- Prompt used: "Instrumental only, no vocals with words except wordless choir ahhs.
  Vietnamese epic film score, at least 60 seconds, high intensity. Trong dong bronze
  drums and taiko-style war drums, low strings, wordless choir, cong chieng gongs,
  big climax swell then a huge final postertitle [sic] slam. Majestic, heroic,
  ink-wash mood. No lyrics, no rap, no trap beat, no pop singing."
- Source track: "Tuong Gioi C Su thi", id `96aa9bab-cb0a-414f-a4b7-77500b51ee48`
  (157.451 s WAV).
- Trim: **15.000–75.000 s** of the source (continuous loud section, −12…−16 dBFS,
  rising toward its end; stops before the source's 77 s section dip/break).
- Hits (scale 1.0): same key-cut layout as B, plus a boom under the seal at 45.0 s
  (biggest hits of the three: gong peak 0.62, trống đồng/boom 0.55/0.50 at 53.4).
- Feel: a wall of bronze drums and wordless choir that peaks at the seal and slams
  the poster title.

## Measurements (exact, final files)

All WAVs: `pcm_s16le, 48000 Hz, 2 channels, duration 60.000000 s`.
All MP4s: video `h264 1920x1080` copied from the silent cut (video stream MD5
identical to `tuong-gioi-v8-silent.mp4` for all three — verified in
`measure_final.py`), audio AAC 48 kHz stereo, container duration 60.000000 s.

| file | loudnorm I (WAV) | loudnorm TP (WAV) | ebur128 I / LRA (WAV) | loudnorm I / TP (MP4 audio) |
|---|---|---|---|---|
| tuong-gioi-v8-A-ru.wav/.mp4 | −14.08 LUFS | −2.49 dBTP | −13.9 LUFS / 5.5 LU | −14.11 LUFS / −2.21 dBTP |
| tuong-gioi-v8-B-hanh-trinh.wav/.mp4 | −14.02 LUFS | −2.48 dBTP | −13.9 LUFS / 4.8 LU | −14.05 LUFS / −2.29 dBTP |
| tuong-gioi-v8-C-su-thi.wav/.mp4 | −14.00 LUFS | −2.45 dBTP | −14.0 LUFS / 2.6 LU | −14.07 LUFS / −1.96 dBTP |

All inside the brief gates: 60.000 s, −14 LUFS integrated (−14.11…−14.00 by
loudnorm, −14.0…−13.9 by ebur128), TP ≤ −1.5 dBTP on both WAV and MP4 audio.

Dip proof (1 s-window RMS, final WAVs; primary dip centre 52.65–52.95 s):

| option | before 51.5–52.35 s | dip centre 52.65–52.95 s | after 53.15–54.0 s | pre-tear centre 49.7–49.95 s |
|---|---|---|---|---|
| A-ru | −14.9 dBFS | **−39.6 dBFS** | −12.0 dBFS | −36.7 dBFS |
| B-hanh-trinh | −14.4 dBFS | **−40.5 dBFS** | −13.4 dBFS | −35.4 dBFS |
| C-su-thi | −14.0 dBFS | **−37.2 dBFS** | −11.7 dBFS | −30.6 dBFS |

Arc spot-check (final WAV 5 s RMS block means, dBFS): A stays the most dynamic
(−18.3 at 10–15 s, −14.8 at 55–60 s), B builds −16.2 → −11.6 (35–40 s) → −15.1
(55–60 s warm settle), C is flat-loud (−14.2 → −11.8 at the 45–50 s seal → −13.7).

## Hit licences (pool `_mb/sb-audio/`, rows from its `LICENSES.tsv` files)

Processed (pitch/HP/echo) before mixing; used in all options:

- `cong-chieng_gong-pagoda_kevp888-578506.mp3` — CC BY 4.0, kevp888 / Kevin Luce,
  https://freesound.org/people/kevp888/sounds/578506/
- `trong-cai_asian-drums_kevp888-578508.mp3` — CC BY 4.0, kevp888 / Kevin Luce,
  https://freesound.org/people/kevp888/sounds/578508/
- `substitute-trong-dong_drum-hit_robertmcdonald-139507.mp3` — CC0,
  https://freesound.org/people/robertmcdonald/sounds/139507/
- `whoosh_reverse-swell_qvantor_freesound-877966.mp3` — CC0 (courtesy: Qvantor),
  https://freesound.org/people/Qvantor/sounds/877966/
- `coins_pouring_thewoodlandnomad_freesound-363089.mp3` — CC0 (TheWoodlandNomad),
  https://freesound.org/people/thewoodlandnomad/sounds/363089/
- `chain_whip-crack_mycompasstv_freesound-456897.mp3` — CC0 (mycompasstv),
  https://freesound.org/people/mycompasstv/sounds/456897/
- `boom_cinematic_qvantor_freesound-879258.mp3` — CC0 (courtesy: Qvantor),
  https://freesound.org/people/Qvantor/sounds/879258/

Flow Music beds: generated instrumental takes by the signed-in account; keep the
session/track ids above with any publication paperwork for the chosen option.

## Files

- `prod/audio/tuong-gioi-v8-A-ru.mp4` / `.wav`
- `prod/audio/tuong-gioi-v8-B-hanh-trinh.mp4` / `.wav`
- `prod/audio/tuong-gioi-v8-C-su-thi.mp4` / `.wav`
- `prod/audio/NOTES.md` (this file)
- Lane `prod/lanes/v8audio/`: `raw/` Flow WAV downloads, `raw-mix-*.wav` pre-master
  mixes, `mix_v8.py`, `measure_final.py`, `analyze_beds.py`, `measurements.json`,
  `mix-results.json`, `rms_analysis.json`.

Writes stayed under `prod/audio/` and `prod/lanes/v8audio/`; nothing committed.
