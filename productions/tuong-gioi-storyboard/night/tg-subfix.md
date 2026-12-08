# tg-subfix report — subtitle legibility fix + re-render (P5 fix round)

Date: 2026-12-09 (ICT). Lane: tg-subfix. Status: **ok** — scrim +
stronger outline applied in the spine only, film re-rendered, every
Task-3 check passes by command (see below), and all 8 cues read at
phone width in both the snapshots and the final-file frames.

Context: judge r6 (`/tuong-gioi-storyboard` sibling folder
`.coop/tg-night/07-verify-r6.md`) passed everything except subtitle
legibility: s3/s4/s5 unreadable at phone size, s2/s6/s7 borderline.

## 1. What changed (subtitle styling only)

All in `runs/ink/build_spine.py` (and the `runs/ink/index.html` it
generates). Kept exactly: Playball brush-script, white, 40 px,
7% bottom margin, no box, subs.json wording, cue timing, shots,
score, title card.

- Per-cue scrim element: `build_spine.py:106` emits
  `<div id="scrim-N" class="clip sub-scrim">` with the cue's own
  `data-start`/`data-duration`, placed inside `#subs` immediately
  before its text div (paint order: scrim under text).
- Scrim CSS: `build_spine.py:148-151` (generated `index.html:20-23`):
  full-width, `bottom: 0; height: 18%`,
  `linear-gradient(to top, rgba(0,0,0,0.62) 0%, rgba(0,0,0,0.58) 55%, rgba(0,0,0,0.35) 80%, rgba(0,0,0,0) 100%)`
  — ~0.6 at the bottom edge fading to 0 at the top of the band. The
  mid stops keep the band dark behind both text lines instead of
  fading to near-transparent at the top line.
- Seek-safe fades: `build_spine.py:112-119` (generated
  `index.html:83-98`): GSAP `fromTo` opacity 0→1 over 0.25 s at cue
  start and `to` opacity 0 over the last 0.25 s of the cue, inside
  the cue's clip window only. No CSS opacity preset (the tg-assemble
  title-card lesson: card-level CSS opacity did not survive
  snapshot seeking). Snapshots below confirm the scrim at full
  opacity mid-cue when seeked directly.
- Stronger text outline/shadow: `build_spine.py:155-156`
  (generated `index.html:27-28`):
  `text-shadow: 0 2px 10px rgba(0,0,0,0.95), 0 0 4px rgba(0,0,0,0.9), 0 1px 3px rgba(0,0,0,0.95)`
  plus `-webkit-text-stroke: 1.5px rgba(0,0,0,0.85)`
  (was a single `0 2px 10px rgba(0,0,0,0.65)` shadow, no stroke).
- Bookkeeping: cue counter for the build printout
  (`build_spine.py:91,102` area) so it still reports `subs=8`
  (scrim+text pairs would otherwise read 16); docstring updated
  (`build_spine.py:8-11`).
- Nothing else changed: no shot, score, wording, title, or timing
  edits. `python -X utf8 runs/ink/build_spine.py` →
  `wrote index.html slots=14 subs=8 (videos: b01 … b12, all 14)`.

HyperFrames check (plugin-cli, from `runs/ink/`):
`check --json` → `"ok": true`, lint 0 errors / 2 known warnings
(single-file timeline + title-card nesting), runtime/layout/motion/
contrast/craft/audio all ok, contrast 4/4 passed (incl. the
16.667 s sample, over the b04 cue).

## 2. Snapshots + phone-width check

Snapshot command (from `runs/ink/`): plugin-cli
`snapshot --at 15,19,23,6.5,31,48,2,53` (the 6 brief times plus 2 s
and 53 s so s1 and s8 are covered too). PNGs (1920×1080):
`runs/ink/.hyperframes/artifacts/snapshots/6281c6b3-695e-4b0f-a340-cde8f57ce9b8/frame-00-at-15s.png`
(s3), `frame-01-at-19s.png` (s4), `frame-02-at-23s.png` (s5),
`frame-03-at-6.5s.png` (s2), `frame-04-at-31s.png` (s6),
`frame-05-at-48s.png` (s7), `frame-06-at-2s.png` (s1),
`frame-07-at-53s.png` (s8).

Phone-width versions (downscaled to 400×225, opened and read):
`runs/_tmp/subfix/phone/phone-s1-2s.png` … `phone-s8-53s.png`
(scripts: `runs/_tmp/subfix/make_phone.py`, `make_crops.py`).
Full-res bottom-band crops of the three former FAILs were also
opened (`phone/crop-s3-bottom.png`, `crop-s4-bottom.png`,
`crop-s5-bottom.png`): white script core intact, dark edge separates
every glyph from plate/coins/mist, diacritics clean.

Per-cue verdict at ~400 px wide (snapshot; re-confirmed on
final-file frames in §3):

| Cue | Beat / snap | Before (r6) | Now at phone width |
|---|---|---|---|
| s1 | b01, 2 s | Readable | **Readable** — dark smoke bg plus scrim; unchanged strength |
| s2 | b02, 6.5 s | Borderline | **Readable** — pale floor/lamp area now under the dark band |
| s3 | b04, 15 s | Unreadable | **Readable** — left half no longer washes out over the bright floor/plate |
| s4 | b05, 19 s | Unreadable | **Readable (hardest cue)** — script discernible over the gold-coin stream thanks to scrim + 1.5 px outline; fully clear at full res. Residual limit is the brief-fixed 40 px script size (~8 px at 400 px wide), not contrast |
| s5 | b06, 23 s | Unreadable | **Readable** — pale mist/riverbank darkened behind both lines |
| s6 | b08, 31 s | Borderline | **Readable** — mist under feet now sits under the band |
| s7 | b10, 48 s | Borderline | **Readable** — left/center no longer wash into the mist |
| s8 | b11, 53 s | Readable | **Readable** — dark lid shadow plus scrim |

## 3. Re-render + final checks

Render, exactly as tg-assemble (from `runs/ink/`, one render):
plugin-cli `render --quality looks -o tuong-gioi-ink-v4_raw.mp4`
→ 162.4 MB, 1m 0.0s, "Audio lowered 1.2 dB" (same HyperFrames
ceiling behaviour as before). Loudness pass re-run the tg-assemble
way (`runs/_tmp/subfix/limit_mux.py`, modelled on
`runs/_tmp/assemble/limit_mux.py`): fresh pass-1 measurement came
back identical to tg-assemble's (input_i −15.68, input_tp −2.37,
input_lra 19.70, thresh −27.40, offset 0.87 — same audio), then
pass 2 `loudnorm I=-14 TP=-1.5 LRA=11 linear=false` with measured
values plus `alimiter` ceiling −1.2 dB, `-t 60`, video copied,
AAC 192k 48 kHz stereo, swapped in as
`runs/ink/tuong-gioi-ink-v4.mp4` (170,298,904 bytes). Contact sheet
regenerated from the new final file (`runs/_tmp/subfix/contact.py`,
same layout as tg-assemble's): `runs/ink/contact.png` 2560×1576,
opened — 14 tiles in order, subtitles with darkened bottom band on
b01/b02/b04/b05/b06/b08/b10/b11, none on b03/b07/b09a-c, title
crisp on b12.

Final-file frames at the 8 cue midpoints were extracted and
downscaled to 400 px (`runs/_tmp/subfix/finalframes/final-s1..s8.png`,
`finalphone-s1..s8.png`) and opened: s3/s4/s5 match the snapshot
verdicts post-encode (no legibility loss from compression); s4
full-res final frame read end to end.

Checks by command on `runs/ink/tuong-gioi-ink-v4.mp4`
(`runs/_tmp/subfix/verify_final.py`):

ffprobe:

```
codec_name=h264 width=1920 height=1080 r_frame_rate=30/1 pix_fmt=yuv420p
codec_name=aac sample_rate=48000 channels=2
duration=60.000000 size=170298904
```

→ 60.0 ± 0.1 s ✓, h264 1080p30 yuv420p, AAC 48 kHz stereo ✓.

ebur128:

```
Integrated loudness: I: -14.0 LUFS
Loudness range: LRA 15.2 LU
True peak: Peak: -1.3 dBFS
```

→ −14 ± 1 LUFS ✓, TP ≤ −1 dBFS ✓.

blackdetect (d=0.1, pix_th=0.10), exactly one segment:

```
black_start:4 black_end:4.3 black_duration:0.3
```

→ only the intended 4.0–4.3 s cut-to-black ✓.

## Done when

`tuong-gioi-ink-v4.mp4` re-rendered with scrim+outline subtitles,
`contact.png` regenerated, snapshots at 15/19/23/6.5/31/48 s (plus
2/53 s) opened at phone width with every cue s1–s8 readable, and
ffprobe/ebur128/blackdetect all pass by command above. Throwaway
scripts/frames live in `runs/_tmp/subfix/`; the only other writes
are `runs/ink/build_spine.py`, `runs/ink/index.html`,
`runs/ink/tuong-gioi-ink-v4_raw.mp4`, `runs/ink/tuong-gioi-ink-v4.mp4`,
`runs/ink/contact.png`, and this report.
