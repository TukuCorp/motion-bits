# Sea Dreams medley — ABC Song removed (single pass)

**YouTube upload:** https://youtu.be/cTm-n-eB-nA (Unlisted, "Baby Einstein Sea Dreams Crib Soother - Full Music Cycle (No ABC Song)", 8:42 / 522.8 s, 1280x720).

Source: https://youtu.be/364F_7BbeTw — "Baby Einstein Sea Dreams Crib Soother (Newest Version) – Full Music Cycle | 10 Hours" (Mr. Derek).

## What was done

- Source audio: first 33 min of the video (132 Mbps audio, format 140), normalized to one analysis WAV.
- The 10 h video loops the soother's full music cycle. Measured loop period: **590.6 s** in the source timeline (one cycle repeats ~3x per 30 min; identical audio across rounds).
- Cross-checked against The Electronic Toy Archive's "newer version, all audio content (HQ audio)" recording (xTFMsxDsFXc): it is the same performance at ~4.38% lower speed/pitch; commenter timestamps gave the 8-melody boundaries and names for most pieces.
- One cycle contains **8 melodies** (7 silence-delimited pieces; P2 contains two):
  1. ~595.5–693.5 s — Waltz No. 15 / Brahms' Lullaby (matched album previews; Shazam also guessed Brahms Lullaby)
  2. ~693.8–754.1 s — Ave Maria (Bach/Gounod; preview match + ref comments)
  3. ~754.3–838.0 s — Clair de Lune (Debussy; preview match + ref comments)
  4. ~838.9–906.2 s — Prelude No. 1 in C major / Prelude No. 7 in A? (ref comments; closest previews: Chopin Prelude No. 7)
  5. ~908.5–989.8 s — Symphony No. 9 "From the New World", Largo (Dvorak; ref comments)
  6. ~995.5–1054.0 s — Für Elise (Beethoven; Shazam 3/3, preview match 0.83)
  7. ~1059.0–1117.8 s — Nocturne, Op. 32, No. 1 (Chopin; Shazam + preview)
  8. ~1118.3–1177.3 s — **the ABC-song segment** (only remaining unidentified melody; removed)
- Edit: trimmed the source audio from **595.40 s to 1118.20 s** (music onset of melody 1 through end of melody 7; 522.80 s) so the last melody (ABC song) is excluded. Start/end sample positions verified by correlation (1.0). No loop; natural inter-track gaps kept; no loudness alteration (source is -24.6 LUFS).
- Rendered a 1280x720 30 fps static frame ("Sea Dreams / Full Music Cycle · single pass") with the trimmed AAC audio, H.264 + AAC 192k, faststart. Uploaded Unlisted via the user's Helium browser (channel Tung Ho, UCoG1X_UGwkKX3K-YkinMr5w).

## Caveat

The 8th melody (P7, removed) could not be matched to an iTunes/album preview (the naming was by elimination from the 7 other identified melodies + user's request). If the user's "ABC song" refers to a different melody (e.g. M4 / P3), the trim points would need to change to cut that segment instead.

## Verification

- Final: 522.8 s, 1280x720, 30 fps, H.264 yuv420p, AAC 44.1k stereo, 14.9 MB; preview frame opened (`frame-check.jpg`); first/last 20 s align to source at 595.40 s / 1098.20 s with corr 1.0.
- Upload verified via youtube oembed: title + author Tung Ho returned for https://youtu.be/cTm-n-eB-nA.
- Cleanup: reference downloads, preview audio, venvs and analysis artifacts removed after upload.
