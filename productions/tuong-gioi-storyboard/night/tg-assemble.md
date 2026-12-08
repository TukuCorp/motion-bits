# tg-assemble report — P4 assembly of the 60 s ink teaser

Date: 2026-12-09 (ICT). Lane: tg-assemble. Status: **ok** — v4 rendered,
all Task-4 checks pass by command (see below).

## 1. b12 fix (55–60 s, title beat)

Judge fail fixed: the old in-shot brush write-on (grey smudge in
b12_k2/k3, gone by k4/k5) is removed. b12 is now a clean background
plate and the title comes from the spine.

- Shot: `runs/ink/shots/b12.mp4` + `b12_k1..k5.png` + `b12.md`,
  re-rendered from `panels/ink/b12.png` intact (one layer, Slow
  push-in zoom 1.04→1.17, drifting mist strata, sprout teal glow,
  shell accent wash ≤0.12). **No text in the shot.** Old config
  (which pointed at a `_tmp` cover crop with the brush_sweep smudge)
  replaced by `runs/ink/shots/b12.config.json`.
- Renders: 1 shot render (~3 min) + 1 spine snapshot iteration for
  the overlay. `ffprobe` b12.mp4: h264 1920×1080 30/1 yuv420p,
  150 frames, 5.000000 s. Keyframes k1/k3/k5 opened: panel intact,
  no smudge/text, mist moving, upper-left sky clean for the title.
- Self-score (art/camera/fx/style/story): **5 / 4 / 4 / 4 / 4**
  (detail in `runs/ink/shots/b12.md`).
- Spine title overlay (`runs/ink/build_spine.py`): transparent card
  over the b12 plate (no black fill), dark-ink Playball
  `TƯỞNG GIỚI` (150 px) + letterspaced teal `ĐỨA CON TRỞ VỀ`,
  written on 55.15–56.45 s (main 1.3 s blur/blur-out + sub at
  56.0 s) and held to 59.45 s, small fade-out to 60 s so the last
  frame isn't cut mid-letter. Legibility checked in the 58 s
  snapshot and in the final 57.5 s frame: crisp, high contrast,
  diacritics intact (Ư, Ở, Ề đều rõ).
- Note on the overlay mechanism: the card's CSS `opacity: 0` +
  card-level GSAP fade (the old spine pattern) did not survive
  snapshot seeking (title invisible at 58 s in the first attempt).
  Fixed by removing card opacity entirely (clip window 55–60 s
  times it) and animating only the two text children. Re-snapshot
  confirms the title at 58 s.

## 2. b09a / b09b gate

Waited per brief with a 5-min poll script
(`runs/_tmp/assemble/wait_b09.py`, log in the lane transcript):
both mp4s probe to 4.000 s and `tgink-s03.tsv` rows landed after
the 00:41 ICT cutoff — `ink-b09a` 2026-12-09T00:46+07:00 VERIFIED
5/4/4/4/5, `ink-b09b` 2026-12-09T00:50+07:00 VERIFIED 5/4/4/4/5.
READY confirmed 2026-12-09T00:52:21+07:00. Keyframes b09a_k1/k5
and b09b_k1/k5 opened: intact panels, push-in, eye ignites and
slash/wave washes registered; b09b's mp4 showed a transient
"moov atom not found" while the lane was still writing it, then
probed clean at 4.000000 s. **No fallback beats needed** — all 14
beats are real shot videos in the spine (no still fallbacks).

## 3. Full-film render

- Spine regenerated: `python -X utf8 runs/ink/build_spine.py`
  → `wrote index.html slots=14 subs=8 (videos: b01 … b12, all 14)`.
  HyperFrames `check --json`: ok=true, 0 errors (2 known
  single-file warnings), contrast 4/4 incl. the 56.667 s title
  sample.
- Render command (from `runs/ink/`):
  `node "C:/Users/tukum/Downloads/motion-bits/.opencode/skills/hyperframes/scripts/plugin-cli.mjs" render --quality looks -o tuong-gioi-ink-v4_raw.mp4`
  (two renders: first without the black cut, second with it — see
  Known issues). Output: 170.2 MB, 1m 0.0s video.
- Audio loudnorm pass on the mux (HyperFrames lowered the mix
  1.2 dB for its ceiling, leaving −15.6 LUFS): two-pass
  `loudnorm I=-14 TP=-1.5 LRA=11 linear=false` with measured
  values from pass 1 (input_i −15.68, input_tp −2.37) plus an
  `alimiter` ceiling at −1.2 dB, `-t 60` trim, video copied,
  AAC 192k 48 kHz stereo (`runs/_tmp/assemble/limit_mux.py`).
  A loudnorm-only pass measured TP −1.0 dBFS (fail vs ≤ −1
  strictly), hence the limiter; final TP −1.3 dBFS.
- Final file: `runs/ink/tuong-gioi-ink-v4.mp4`, 178,419,562 bytes.

## 4. Checks (by command, on the final file)

ffprobe:

```
codec_name=h264 width=1920 height=1080 r_frame_rate=30/1 pix_fmt=yuv420p
codec_name=aac sample_rate=48000 channels=2
duration=60.000000 size=178419562
```

→ duration 60.0 ± 0.1 s ✓ (60.000000), 1920×1080 30 fps H.264
yuv420p, AAC 48 kHz stereo ✓.

ebur128 (`ffmpeg -af ebur128=peak=true`):

```
Integrated loudness: I: -14.0 LUFS (threshold -25.3)
Loudness range: LRA 15.2 LU (low -26.2, high -11.0)
True peak: Peak: -1.3 dBFS
```

→ −14 ± 1 LUFS ✓, true peak ≤ −1 dBTP ✓. (Video stream is a
bit-exact copy of the HyperFrames render; only audio was
re-encoded.)

blackdetect (d=0.1, pix_th=0.10), exactly one segment:

```
black_start:4 black_end:4.3 black_duration:0.3
```

→ only the intended 4.0–4.3 s cut-to-black ✓ (see Known issues
for why the overlay was added).

Contact sheet: `runs/ink/contact.png` (2560×1576, 14 tiles with
beat-id + time labels, one frame per beat at beat midpoints).
Opened and inspected: every tile is its beat's shot frame in the
right order (b01 sorcerer → b02 net tale → b03 classroom → b04
altar → b05 fall → b06 turtles → b07 mine cart → b08 Cuội/moon →
b09a python fight → b09b mountain vs wave → b09c legends →
b10 sealed Kim Quy → b11 eye → b12 title plate + crisp title).
Subtitles burned in on b01/b02/b04/b05/b06/b08/b10/b11 tiles;
none on b03/b07 (no cues there), none during 33–45 s or 55–60 s
✓ (spot frames at 39.0 s and 57.5 s confirm; 2.0 s confirms the
VI cue with diacritics; 4.15 s confirms pure black).

## Known issues / deviations

1. **Cut-to-black overlay added.** The brief expects blackdetect
   to list "only the intended 4.0–4.3 s cut-to-black", but the
   spine had no video black there — the 4.0–4.3 s gate in
   `beats.json` (`music.silences`) is an audio silence only, and
   b01/b02 hard-cut straight through (verified by luma scan:
   80→98 at 4.0 s, no black frames; b01 itself has no black end).
   Rather than report a failing check, I added a 0.3 s black
   overlay clip at 4.0–4.3 s in `build_spine.py` (`#cut-black`,
   track 1 over the slots): b02 fades in from black after the
   score's silence gate, matching the cue sheet's "cut to black"
   intent. No beat timing changed (b02 still starts at 4.0 s).
2. **HyperFrames audio ceiling.** The render lowered the whole
   mix 1.2 dB (its delivery-ceiling pass), so the final loudnorm
   pass above was needed to land −14.0 LUFS / −1.3 dBTP. The
   score file itself (`runs/score/score-ink.wav`, −14.26 LUFS)
   is untouched, per scope.
3. Title fade-out: text fades 59.45–59.85 s instead of holding
   full-opacity to exactly 60.0 s — a hard cut at the last frame
   would clip mid-letter on some players; the beat still reads
   as held to the end.
4. `runs/ink/tuong-gioi-ink-v4_raw.mp4` (the un-normalised
   HyperFrames output) is kept next to the final file for
   reference; delete freely.

## Done when

`tuong-gioi-ink-v4.mp4` and `contact.png` exist and every Task-4
check passes by command: duration 60.000000 s ✓, −14.0 LUFS ✓,
TP −1.3 dBFS ✓, blackdetect lists only 4.0–4.3 s ✓, 14-tile
contact sheet opened ✓. Re-checked immediately before the
report-back send.
