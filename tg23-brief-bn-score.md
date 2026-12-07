# Brief bn-score: synthesize 60.0 s epic ink-wash trailer score for Tưởng Giới v2 (Bình Ngô)

Folder: `C:/Users/tukum/Downloads/motion-bits`.
Work only in `productions/tuong-gioi-binhngo/audio/`. Throwaway files go in `_mb/bn-score/`. Today is 2026-12-07 (+07).

Context: We are assembling a 60.0-second ultrawide *Tưởng Giới* ink-wash trailer (`productions/tuong-gioi-binhngo/pipeline.md`) modeled on *Bình Ngô Đại Chiến | Tiền Truyện* (`teardown/binh-ngo/shots.md`). The reference has a dense, driving, dark epic trailer wall (~−12 to −13 LUFS integrated, minimal silence, rising tension into a rapid finale sting, then a dramatic drop on the final title card).

## Task
1. Write a clean Python script `productions/tuong-gioi-binhngo/audio/make_score.py` (numpy + scipy/wave or pure stdlib + numpy; <= 500 lines) that synthesizes a rich, musical, cinematic **60.0 s, 48 kHz stereo** WAV (`productions/tuong-gioi-binhngo/audio/score.wav`):
   - **Musical palette (D minor / Vietnamese ngũ cung pentatonic D-F-G-A-C):**
     - Deep sub/cello ostinato drone (warm detuned sawtooth/triangle low-pass filtered with slow LFO breath)
     - Driving taiko / war-drum percussion (pitched sub-punch + filtered noise body + resonant rim hits) synced to shot boundaries:
       - `0–5s` (s01): ominous deep drone + slow heartbeat war-drum + crimson energy whoosh at 2.5s
       - `5–11s` (s02): warm ethereal plucked đàn tranh / Karplus-Strong pentatonic motif over soft drone
       - `11–16s` (s03): rising rhythmic pulse + sharp wind whoosh on ribbon whip
       - `16–22s` (s04): porcelain shatter transient + deep underwater sub-drop at 18.5s
       - `22–28s` (s05): majestic low brass-like swell + resonant temple bell over Xứ Thanh Giang reveal
       - `28–34s` (s06): rushing wind/paper-storm whooshes + urgent driving war-drums
       - `34–39s` (s07): taut ticking war-drum & plucked tension motif over the map
       - `39–45s` (s08): peak percussion intensity — metallic chain-clank accents, heavy taiko hits, fast driving ostinato
       - `45–50s` (s09): brief poetic breath — shimmering pentatonic plucks + moonlight pad (still alive, not silent)
       - `50–55.5s` (s10): colossal crescendo riser + rapid sting hits (54.7–55.5s) slamming into a massive sub-boom at 55.5s!
       - `55.5–60.0s` (s11): dark resonant tail + single distant bronze bell fading cleanly to silence at 60.0s.
   - Normalize/master with ffmpeg `loudnorm=I=-13:TP=-1.5:LRA=6` so integrated loudness is ~−13 LUFS, true peak <= −1.5 dBTP, zero clipping!
2. Verify with `ffprobe` (exactly 60.00 s, 48000 Hz stereo) and `ffmpeg -af ebur128` (record I, LRA, Peak in `NOTES.md`).
3. Write `productions/tuong-gioi-binhngo/audio/NOTES.md`.

## Done when
`productions/tuong-gioi-binhngo/audio/score.wav` exists (60.0s, 48kHz stereo, ~−13 LUFS, Peak <= −1.5 dBTP) and `NOTES.md` exists.

## Last action (mandatory)
hc send t18k "bn-score finished: score.wav 60.0s, file productions/tuong-gioi-binhngo/audio/score.wav"
