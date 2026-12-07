# Brief hbt-score: synthesize 60.0 s dynamic orchestral motion-comic score for Tưởng Giới v3 (Hai Bà Trưng)

Folder: `C:/Users/tukum/Downloads/motion-bits`.
Work only in `productions/tuong-gioi-haibatrung/audio/`. Throwaway files go in `_mb/hbt-score/`. Today is 2026-12-07 (+07).

Context: We are assembling a 60.0-second 16:9 *Tưởng Giới* flat-vector motion comic (`productions/tuong-gioi-haibatrung/pipeline.md`) modeled on Vạn Tích's *Hai Bà Trưng* (`teardown/hai-ba-trung/shots.md`). The reference's sonic signature is **dramatic dynamics**: integrated **−14.3 LUFS** (LRA ~11–13 LU), warm Western epic-orchestral strings/brass/drums, a **1.2 s near-silence + black act-break dip**, a **−9 dB quiet emotional trough** during the grief & `t=106s` rack-focus oath pivot, then resonant **war-horn blasts** exploding into a triumphant heroic rally climax!

## Task
1. Write a clean Python script `productions/tuong-gioi-haibatrung/audio/make_score.py` (numpy + wave; <= 500 lines) that synthesizes a rich, musical **60.0 s, 48 kHz stereo** WAV (`productions/tuong-gioi-haibatrung/audio/score.wav`):
   - **Timeline synced to `productions/tuong-gioi-haibatrung/pipeline.md` (10 shots = 60.0 s):**
     - `0.0–6.0s` (s01 Poster -> Map): noble orchestral string swell + warm brass fifths (E minor / G major heroic).
     - `6.0–12.0s` (s02 Spotlight Cradle): tender solo cello/harp-like arpeggio in warm major/minor.
     - `12.0–18.0s` (s03 Doorway tension): pulsing low strings building dramatic tension.
     - `18.0–19.2s` (s04 Black Act-Break): **near-silence dip** (exact ref 93.6–96.5s signature!).
     - `19.2–28.5s` (s04 Grief Wide + s05 Double ECU): **−9 dB quiet emotional trough** — fragile sustained high string + sparse single piano/bell notes (mirrors ref 100–110s −25.2 dB dip!).
     - `28.5–36.0s` (s06 **t=106s Rack-Focus Pivot**): starts whisper-quiet on the blurred hand grip, then a slow, spine-tingling low cello + timpani roll crescendo rises as the attendant bows in oath!
     - `36.0–42.0s` (s07 War Horns ECU -> Falling): **bold deep bronze war-horn blast** at 36.2s & 37.4s -> urgent orchestral brass + pounding epic drums at 38.2s!
     - `42.0–48.0s` (s08 Heroic Rally Wide): full-throttle epic orchestral climax (driving timpani/toms, soaring brass melody, thick string chords).
     - `48.0–54.0s` (s09 Cyan Sky Tableau): triumphant, bright, open heroic major chord resolution with shimmering high strings.
     - `54.0–60.0s` (s10 Title & Credits): graceful decrescendo tail into a warm decaying chord fading cleanly to silence at 60.0s.
   - Normalize/master with ffmpeg `loudnorm=I=-14.3:TP=-1.5:LRA=11` so integrated loudness is ~−14.3 LUFS, true peak <= −1.5 dBTP, preserving the wide dynamic range!
2. Verify with `ffprobe` (exactly 60.00 s, 48000 Hz stereo) and `ffmpeg -af ebur128` (record I, LRA, Peak in `NOTES.md`).
3. Write `productions/tuong-gioi-haibatrung/audio/NOTES.md`.

## Done when
`productions/tuong-gioi-haibatrung/audio/score.wav` exists (60.0s, 48kHz stereo, ~−14.3 LUFS, Peak <= −1.5 dBTP) and `NOTES.md` exists.

## Last action (mandatory)
hc send t18k "hbt-score finished: score.wav 60.0s, file productions/tuong-gioi-haibatrung/audio/score.wav"
