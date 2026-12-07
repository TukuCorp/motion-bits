# hbt-score — *Tưởng Giới* v3 (Hai Bà Trưng) dynamic orchestral score

Deliverables (2026-12-07):

- `score.wav` — 60.000 s, 48 kHz stereo, `pcm_s16le`, 11,520,078 bytes.
- `make_score.py` — 453 lines, numpy + wave synthesis; deterministic (seed 20261207).
  Reproduce with: `python -X utf8 productions/tuong-gioi-haibatrung/audio/make_score.py`
  It writes the raw mix to `_mb/hbt-score/raw_score.wav` and masters `score.wav`
  with ffmpeg loudnorm in the same run.

## Synthesis

Additive voices (harmonics, vibrato, stereo detune/echoes) for strings,
brass, cello, horn, harp and bell, plus pitch-swept kick/tom, modal
timpani and cymbal/noise hits. Everything is placed on the `pipeline.md`
10-shot / 60.0 s beat sheet:

| Time | Shot | Music | Measured RMS (final file) |
|---|---|---|---|
| 0.0–6.0 s | s01 Poster → Map | E minor → G major string swell, warm brass fifths | −15.98 dBFS |
| 6.0–12.0 s | s02 Spotlight Cradle | Tender cello melody, harp arpeggio (G–Em–C–D) | −19.81 dBFS |
| 12.0–18.0 s | s03 Doorway tension | Pulsing low strings, rising timpani, B-dominant glare | −20.61 dBFS |
| 18.0–19.2 s | s04 Black Act-Break | **Near-silence dip** (gate to digital zero) | digital zero (−∞) |
| 19.2–28.5 s | s04 Grief + s05 Double ECU | **Quiet trough**: fragile E5/B4/G5 high strings, sparse bell notes (20.2/22.8/25.2/27.4 s) | −24.26 dBFS (−8.3 dB vs s01, −11.8 dB vs climax) |
| 28.5–36.0 s | s06 Rack-Focus Pivot (t=106 s) | Whisper-quiet low cello, exponential timpani-roll crescendo | −25.14 → −19.51 dBFS (+5.6 dB across pivot) |
| 36.0–42.0 s | s07 War Horns → Falling | **Horn blasts at 36.2 s (E2) and 37.4 s (G2)**, urgent brass + pounding drums from 38.2 s | horns −14.08 dBFS, peak −1.70 dBFS |
| 42.0–48.0 s | s08 Heroic Rally Wide | Full climax (Em–C–G–D), driving timpani/toms, soaring brass | −12.49 dBFS (loudest section) |
| 48.0–54.0 s | s09 Cyan Sky Tableau | Bright G-major resolution, shimmering high-string arpeggio | −13.76 dBFS |
| 54.0–60.0 s | s10 Title & Credits | Decrescendo G–Em–C–Em tail, final chord fades to exact silence at 60.0 s | −19.67 dBFS; 59–60 s −29.39 dBFS |

Spectral spot-checks on the final file confirm the pitched content:
horn 1 peaks include 83 Hz (E2) plus harmonics, horn 2 includes 98 Hz
(G2), the grief trough is dominated by 659 Hz (E5) and 495 Hz (B4),
42.5 s shows E/B (E minor climax) and 48.5 s shows G/B (G major).

## Mastering

ffmpeg `loudnorm=I=-14.3:TP=-1.7:LRA=11` (single-pass dynamic; the
two-pass measurement reported linear normalization unsafe for this
crest factor, so the script falls back to dynamic). TP is set 0.2 dB
below the −1.5 dBTP ceiling because a TP=−1.5 pass overshot to
−1.42 dBTP measured; TP=−1.7 delivers −1.62 dBTP (loudnorm measure) /
−1.6 dBFS (ebur128), satisfying Peak ≤ −1.5 dBTP.

## Verification (final `score.wav`)

`ffprobe`:

```
codec_name=pcm_s16le
sample_rate=48000
channels=2
duration=60.000000
size=11520078
```

`ffmpeg -af ebur128=peak=true` summary:

```
Integrated loudness:  I: -14.3 LUFS   (threshold -24.8 LUFS)
Loudness range:       LRA: 11.8 LU    (threshold -34.8 LUFS)
True peak:            Peak: -1.6 dBFS
```

Cross-check with the loudnorm filter's own measurement:
`input_i=-14.50, input_tp=-1.62, input_lra=11.40` (the two meters
differ slightly in gating/oversampling; both put loudness at
≈ −14.3…−14.5 LUFS and true peak below −1.5 dBTP).

Done criteria: 60.0 s ✓, 48 kHz stereo ✓, ≈ −14.3 LUFS ✓,
Peak ≤ −1.5 dBTP ✓, signature silence dip + quiet trough + horn
blasts + climax dynamics preserved ✓.
