# Tưởng Giới — 60 s felt-piano score (music bed only)

Date: 2026-12-07
Output: `productions/tuong-gioi/audio/score.wav` (this folder)
Score page: `productions/tuong-gioi/audio/score.html`
Render/check scripts (throwaway): `_mb/score/render_score.py`, `_mb/score/check_score.py`

This is the music bed only. Each shot clip already carries its own paper foley;
the caller does the final mix (paper 16–20 dB under the music peak, per
`.claude/skills/papercraft/references/sound.md` section 8–9).

## Build

- Read first:
  - `.claude/skills/papercraft/references/sound.md`
  - `.claude/skills/papercraft/assets/lib/paper-music.js`
    (`renderScoreOffline`, `synthFeltPiano`, `scheduleHarpPluck`,
    `scheduleWarmBell`, wooden-hall convolver)
  - `encodeWav16` from `.claude/skills/papercraft/assets/lib/paper-sound.js`
- `score.html` imports those two libs by relative path (no skill copy edited),
  composes the score as timed piano/harp notes, bells and harp flourishes, and
  renders offline with `renderScoreOffline(score, 60, { sampleRate: 48000 })`.
- Headless Chromium via Playwright serves the page over local http (ES modules
  do not load from `file://`), waits for `window.__ready`, and pulls the WAV
  blob out in base64 chunks to `score.wav`.
- One post-render step in the page, `applyFallGate`: a cosine gain dip
  21.30–22.28 s (floor 2.5 % between 21.58–22.00 s) so the fall lands in a true
  near-silence at about 21.6 s instead of a reverb tail.
- Score bus: bpm 66 (metadata; notes are timed in seconds), gain 0.5, dry 0.85,
  wet 0.34, hall 2.6 s, seed 20261207, fadeIn 0.5 s, fadeOut 1.6 s.
  Gain 0.5 was chosen after a first render at the kit default 0.58 measured
  -21.8 LUFS; 0.5 measured -23.1 LUFS (see Measured below).

## Musical plan

Key: D Bắc-mode pentatonic **D–F–G–A–C** (D minor pentatonic), calm lullaby.
Main motif (also the closing return): A4–F4–G4–A4–C5–A4–F4–D4, over a slow
Dm–F–C–Dm bass/broken-chord cycle. Cuts: 0, 5, 11, 16, 22, 28, 34, 39, 45, 50, 55, end 60.

| Time | Picture | Music |
|---|---|---|
| 0–16 s | moonlit opening, grandmother's tale, classroom | Soft solo felt piano, sparse. Bass + broken chords under the motif, a rising C5–D5 variant at 12–15 s, one long A4. No harp, no bells. |
| 16–22 s | fall into the lake | Two fading piano notes, then one accelerating descending pentatonic run D5 down to D3 (18.85–~20.4 s, steps 0.24 s → 0.10 s, short ringing notes, velocity falling), two low droplets, then the gated near-silence at ~21.6 s. |
| 22–39 s | Thanh Giang, the money mine, the shell map | Warmer and faster: harp arpeggios (0.28–0.32 s steps) woven under piano broken chords and a busier melody, chord changes on the 28 s and 34 s cuts, warm bells on 22.35 / 28.1 / 34.15 s, harp flourishes into 28 s and 34 s. |
| 39–50 s | the cage, meeting Cuội | Steadier pulse, a little tension: alternating D2/A2 bass pulse every 0.48 s, short low chord pulses, a repetitive low melody (A–F–G–A …), chord turn to Am on the 45 s cut with one soft bell. |
| 50–60 s | banyan seal, title | Opening lullaby returns (same motif, warmer voicing). Swell on the 55 s cut: harp run D3–D5 up, fuller broken Dm chord, D5 melody peak. Resolve down to a soft bell at **58.5 s** (D5, vel 0.15) over a low D, piano fading out by 60 s under the render fade. |

Counts rendered: 200 timed piano/harp notes, 6 bells, 3 harp flourishes
(meta reported by the page at render time).

## Commands

Render (headless Playwright → `score.wav`):

```
python -X utf8 C:/Users/tukum/Downloads/motion-bits/_mb/score/render_score.py
```

Check (ffprobe + WAV params + window RMS + ffmpeg ebur128):

```
python -X utf8 C:/Users/tukum/Downloads/motion-bits/_mb/score/check_score.py
```

Equivalent loudness command inside the check:

```
ffmpeg -nostdin -i productions/tuong-gioi/audio/score.wav -af ebur128=framelog=verbose:peak=true -f null -
```

## Measured (final file, gain 0.5)

- Duration: **60.000 s** (ffprobe format duration 60.000000; 2,880,000 frames at 48 kHz)
- Sample rate / channels: **48 kHz, 2 channels**, pcm_s16le, 11,520,044 bytes
- Integrated loudness (ebur128): **-23.1 LUFS** (target about -23 LUFS; the caller mixes)
- True peak (ebur128, peak=true): **-9.7 dBFS**
- Loudness range: 5.1 LU (LRA low -25.8, high -20.6 LUFS)
- Fall near-silence window 21.6–22.0 s: RMS **-69.5 dBFS**, peak 0.0012 (the gate floor)
- Section RMS (dBFS): 0–16 s -25.0 · 16–22 s -27.4 · 22–39 s -24.8 · 39–50 s -25.5 · 50–60 s -24.6; last second 59–60 s -33.5 (fading out, no truncation click)

First render for comparison: gain 0.58 → -21.8 LUFS integrated; gain lowered to
0.5 → -23.1 LUFS. No errors persisted; no fix attempts beyond that one gain step.

## Notes for the caller

- No listening pass was done in this lane (numbers only, per the brief).
  Suggested listen: section joins at 22 s (after the silence), 39 s and 55 s,
  and the 58.5 s bell under the title fade.
- Mix level: this bed is delivered at -23.1 LUFS integrated so the final mix
  can bring paper foley in 16–20 dB under the music peak and loudnorm the
  combined stem as usual. True peak -9.7 dBFS leaves ample headroom.
