# bn-score — Tưởng Giới v2 trailer score (60.0 s)

Date: 2026-12-07 (+07) · Brief: `tg23-brief-bn-score.md` · Script: `make_score.py` (468 lines, numpy + scipy, deterministic seed 20261207) · Audio: `score.wav`

## Verification (measured on the delivered file)

`ffprobe`:
```
codec_name=pcm_s16le  sample_rate=48000  channels=2
duration=60.000000  size=11520078 bytes
```

`ffmpeg -af ebur128=peak=true` (summary):
```
Integrated loudness:  I: -13.4 LUFS   (threshold -23.6 LUFS)
Loudness range:       LRA: 4.6 LU     (LRA low -15.5 / high -10.9)
True peak:            Peak: -1.8 dBFS
```
Sample peak −1.76 dBFS, **zero clipped/full-scale samples**, final sample exactly 0.
Stereo correlation 0.98 (centered drone/sub with panned percussion, plucks and whooshes).

## Mastering

Two-pass ffmpeg `loudnorm` (`I=-13:TP=-1.5:LRA=6`, measured params re-applied with `linear=true`).
The raw mix measures I=−21.12 LUFS (input) with a large crest, so the linear pass overshot the
true-peak ceiling (−1.26 dBTP at TP=−1.5). The script therefore re-measures the mastered file and,
if TP > −1.5 dBTP, repeats at a stricter ceiling (−2.0 dBTP here) until compliant.
Final result: **I = −13.4 LUFS (≈ −13 target), true peak −1.8 dBFS (≤ −1.5 required), LRA 4.6 LU** (target 6; the loud, dense trailer bed compresses to 4.6).

## Musical design

Palette: D minor / Vietnamese ngũ cung pentatonic (D–F–G–A–C) throughout.
All synthesized, no samples: Karplus-Strong plucked đàn tranh (sparse IIR comb via `scipy.signal.lfilter`),
detuned saw/triangle sub-cello drone (low-passed, 0.11 Hz breath LFO, per-section gain),
taiko war-drum (sine pitch-sweep punch ≈135→38 Hz + low-passed noise body + resonant rim partials),
band-passed noise whooshes, inharmonic-partial temple/bronze bells, sawtooth low-brass swells/stabs,
porcelain shatter (high-pass noise + metallic pings), chain clanks (inharmonic bursts).

| Shot | Time | Content | RMS |
|---|---|---|---:|
| s01 | 0.0–5.0 | Ominous drone + slow heartbeat taiko (lub-dub) + crimson whoosh @2.5 s | −12.0 dBFS |
| s02 | 5.0–11.0 | Warm đàn tranh pentatonic motif (D5 A4 F4 G4 A4 C5…) with quiet echo | −15.2 |
| s03 | 11.0–16.0 | Rising rhythmic pulse (drum interval 0.50→0.24 s) + ribbon-whip whooshes @13.5/@15.15 | −12.8 |
| s04 | 16.0–22.0 | Porcelain shatter @16.6, underwater sub-drop 85→27 Hz @18.5, droplet plucks | −13.7 |
| s05 | 22.0–28.0 | Low brass swell (D3 F3 A3 C4) + temple bells @23.5/@26.0 (Xứ Thanh Giang) | −12.0 |
| s06 | 28.0–34.0 | Paper-storm whoosh series + urgent 0.42 s drum drive + pluck arpeggio | −14.4 |
| s07 | 34.0–39.0 | Taut ticking rim-drums @4 Hz + syncopated pluck tension (map) | −15.2 |
| s08 | 39.0–45.0 | Peak: fast saw ostinato (16ths @150 bpm), heavy taiko, chain clanks | −13.7 |
| s09 | 45.0–50.0 | Poetic breath: moonlight pad + shimmer plucks + soft bell (quietest section, still alive) | −16.0 |
| s10 | 50.0–55.5 | Crescendo riser (noise + sine gliss D3→D5 + accelerating drum roll), stings 54.7–55.5, **sub-boom @55.5** | −13.9 |
| s11 | 55.5–60.0 | Dark tail + distant bronze bell @56.2, clean fade to silence at 60.0 | −13.6 |

Density check: only 2 of 1200 50 ms windows fall below −60 dBFS (the final fade) — minimal silence,
matching the reference's dense trailer wall. Ends exactly at 0, no click.

## Reproduce

```
python productions/tuong-gioi-binhngo/audio/make_score.py
ffprobe -v error -show_entries format=duration -show_entries stream=sample_rate,channels productions/tuong-gioi-binhngo/audio/score.wav
ffmpeg -i productions/tuong-gioi-binhngo/audio/score.wav -af ebur128=peak=true -f null -
```

Throwaway experiments/analysis: `_mb/bn-score/` (timing test, mastering A/B, per-section analyzer).
