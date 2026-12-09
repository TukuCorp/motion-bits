# v5edl notes — three 60 s edit lists + assembler (brief v5-brief-v5edl.md, 2026-12-09)

**Outcome: 3 EDLs parse and sum to exactly 60.000 s; `--check-only` PASS for all
three versions (npm run check exit 0 + 4 snapshots each, all 12 looked at);
no full renders run, per brief (two render lanes own the CPU).**

## 1. Semantics (shared by all three EDLs)

- Beat slot times are fixed (beats.json): b01 0–4, b02 4–9, b03 9–13, b04 13–17,
  b05 17–21, b06 21–25, b07 25–29, b08 29–33, b09a 33–37, b09b 37–41,
  b09c 41–45, b10 45–51, b11 51–55, b12 55–60. Each beat's entries sum to its
  slot, so music sync (assets/score-ink.wav, full track, unchanged) and the
  subtitle timeline are untouched; versions differ *inside* the slots.
- Entry timeline duration = `(out − in) / speed`; `in`/`out` are source
  seconds in `src` (paths relative to the storyboard root). The transition
  overlays the first `transition_dur` seconds of the entry it belongs to.
  `subtitle: false` suppresses a cue when the cue midpoint falls in that
  entry (on top of the v4 no-subtitle windows 33–45 s and 55–60 s, kept).
- Assembler (`runs/ink/tools/assemble_v5.py`, 519 lines) prepares one
  trimmed/sped segment per entry with ffmpeg (lanczos to 1920×1080@30,
  last-frame hold if a span runs past the source end), cached under
  `runs/ink/assets/v5/segments/` by a key of resolved path + size/mtime +
  in/out/speed — so segments shared across versions are prepared once, and
  when a `.v5.mp4` lands its key changes and the segment regenerates.
  Missing shot → v4 shot → panel still with push-in, every fallback logged.
  Composition mirrors build_spine.py (slots/subtitles/title/score; helpers
  `beat_range`/`still_for` imported, build_spine.py not edited), written to
  `index.html` for check/render and restored afterwards (v4 index intact).
  `ink_bleed` here is a spine overlay (dark ink blotches scale up and clear);
  the matte morph in build_anim is the stronger form, flagged for the
  caller's render review.
- Fallback state at check time: only `b03.v5.mp4` and `b07.v5.mp4` existed,
  so every other `.v5` entry fell back to its v4 shot (logged per run);
  Flow entries used the real takes. Snapshots therefore show v4 takes
  except b03/b07 and the v5b Flow spans — by design, re-check after the
  shot lanes land.

## 2. v5a — restrained ink (14 entries)

Intent: one full-span v5 shot per beat at natural speed; mood-shared
ink-bleed morphs (PHASE-04 joins), fade_black only on score silences,
subtitles as v4. The reference rhythm: subject-motion bursts inside
unhurried slots.

| tl | beat | src | in–out | spd | trans | sub |
|---|---|---|---|---|---|---|
| 0 | b01 | shots/b01.v5 | 0.00–4.00 | 1.00 | cut | Y |
| 4 | b02 | shots/b02.v5 | 0.00–5.00 | 1.00 | fade_black/0.3s | Y |
| 9 | b03 | shots/b03.v5 | 0.00–4.00 | 1.00 | ink_bleed/0.6s | Y |
| 13 | b04 | shots/b04.v5 | 0.00–4.00 | 1.00 | cut | Y |
| 17 | b05 | shots/b05.v5 | 0.00–4.00 | 1.00 | ink_bleed/0.6s | Y |
| 21 | b06 | shots/b06.v5 | 0.00–4.00 | 1.00 | cut | Y |
| 25 | b07 | shots/b07.v5 | 0.00–4.00 | 1.00 | cut | Y |
| 29 | b08 | shots/b08.v5 | 0.00–4.00 | 1.00 | cut | Y |
| 33 | b09a | shots/b09a.v5 | 0.00–4.00 | 1.00 | ink_bleed/0.6s | Y |
| 37 | b09b | shots/b09b.v5 | 0.00–4.00 | 1.00 | cut | Y |
| 41 | b09c | shots/b09c.v5 | 0.00–4.00 | 1.00 | cut | Y |
| 45 | b10 | shots/b10.v5 | 0.00–6.00 | 1.00 | fade_black/0.4s | Y |
| 51 | b11 | shots/b11.v5 | 0.00–4.00 | 1.00 | cut | Y |
| 55 | b12 | shots/b12.v5 | 0.00–5.00 | 1.00 | ink_bleed/0.7s | Y |

Transitions: ink_bleed at b03, b05, b09a, b12 entries; fade_black at b02
(score silence 4.0–4.3) and b10 (breath 44.9–45.3).

## 3. v5b — action-forward (24 entries)

Intent: hard cuts on hits; action beats split into sped takes; subtitles
off during bursts (cues hidden: b01, b05). Breath beats kept natural.
Flow spans are trimmed to clean parts, strip-verified this session:
f02's purple-ribbon smear occupies ~1.3–2.9 s, so only its settled tail
pose (3.10–3.92 s) is used; f27's wing smear ~1.3–1.9 s, so the up-beat
from 2.2 s is used. b05 is the f12t2→f13→f14 end-frame chain at 1.5×
(720p takes upscaled lanczos by the segment step, ASM-002).

| tl | beat | src | in–out | spd | trans | sub |
|---|---|---|---|---|---|---|
| 0 | b01 | flow/f01t2_t2 | 0.00–1.95 | 1.30 | cut | — |
| 1.5 | b01 | shots/b01.v5 | 0.90–3.11 | 1.30 | cut | — |
| 3.2 | b01 | flow/f02_t1 | 3.10–3.92 | 1.02 | cut | — |
| 4 | b02 | shots/b02.v5 | 0.00–5.00 | 1.00 | fade_black/0.3s | Y |
| 9 | b03 | shots/b03.v5 | 0.00–4.00 | 1.00 | cut | — |
| 13 | b04 | shots/b04.v5 | 0.00–4.00 | 1.00 | cut | Y |
| 17 | b05 | flow/f12t2_t2 | 0.00–1.95 | 1.50 | cut | — |
| 18.3 | b05 | flow/f13_t1 | 0.00–1.95 | 1.50 | cut | — |
| 19.6 | b05 | flow/f14_t1 | 0.00–2.10 | 1.50 | cut | — |
| 21 | b06 | shots/b06.v5 | 0.00–4.00 | 1.00 | cut | Y |
| 25 | b07 | flow/f19_t1 | 0.00–1.80 | 1.80 | cut | — |
| 26 | b07 | flow/f20_t1 | 0.00–1.80 | 1.80 | cut | — |
| 27 | b07 | shots/b07.v5 | 2.20–4.00 | 0.90 | cut | — |
| 29 | b08 | shots/b08.v5 | 0.00–4.00 | 1.00 | cut | Y |
| 33 | b09a | shots/b09a.v5 | 0.00–1.60 | 1.60 | cut | — |
| 34 | b09a | flow/f24_t1 | 0.00–3.00 | 1.00 | cut | — |
| 37 | b09b | flow/f26_t1 | 0.00–2.40 | 1.20 | cut | — |
| 39 | b09b | shots/b09b.v5 | 1.00–3.00 | 1.00 | cut | — |
| 41 | b09c | flow/f27_t1 | 2.20–3.92 | 1.72 | cut | — |
| 42 | b09c | shots/b09c.v5 | 0.00–3.00 | 1.00 | cut | — |
| 45 | b10 | shots/b10.v5 | 0.00–6.00 | 1.00 | fade_black/0.4s | Y |
| 51 | b11 | flow/f30_t1 | 0.00–2.00 | 2.00 | cut | — |
| 52 | b11 | shots/b11.v5 | 0.50–3.50 | 1.00 | cut | Y |
| 55 | b12 | shots/b12.v5 | 0.00–5.00 | 1.00 | cut | — |

Transitions: cut everywhere except the two score-silence fade_blacks.
Near-static Flow takes (f03, f11, f15, f23, f25) are deliberately unused
(routing rule: subtle moves go in-house; big moves only to Flow).

## 4. v5c — emotional/character (22 entries)

Intent: character beats slowed to 0.8–0.9× and held (tale, rise-then-point,
grief, wonder, blink+tear), long 0.7–0.8 s ink bleeds on mood joins,
subtitles as v4. Action beats read at lowered speed so poses carry.

| tl | beat | src | in–out | spd | trans | sub |
|---|---|---|---|---|---|---|
| 0 | b01 | shots/b01.v5 | 0.00–3.60 | 0.90 | cut | Y |
| 4 | b02 | shots/b02.v5 | 0.00–4.00 | 0.80 | ink_bleed/0.7s | Y |
| 9 | b03 | shots/b03.v5 | 0.00–1.60 | 0.80 | ink_bleed/0.8s | Y |
| 11 | b03 | shots/b03.v5 | 1.60–4.00 | 1.20 | cut | Y |
| 13 | b04 | shots/b04.v5 | 0.00–2.00 | 0.80 | cut | Y |
| 15.5 | b04 | shots/b04.v5 | 2.00–3.50 | 1.00 | cut | Y |
| 17 | b05 | shots/b05.v5 | 0.00–3.40 | 0.85 | ink_bleed/0.7s | Y |
| 21 | b06 | shots/b06.v5 | 0.00–1.60 | 0.80 | cut | Y |
| 23 | b06 | shots/b06.v5 | 1.60–4.00 | 1.20 | cut | Y |
| 25 | b07 | shots/b07.v5 | 0.00–3.60 | 0.90 | cut | Y |
| 29 | b08 | shots/b08.v5 | 0.00–2.40 | 0.80 | ink_bleed/0.8s | Y |
| 32 | b08 | shots/b08.v5 | 2.40–3.40 | 1.00 | cut | Y |
| 33 | b09a | shots/b09a.v5 | 0.00–3.40 | 0.85 | cut | Y |
| 37 | b09b | flow/f26_t1 | 0.00–1.92 | 0.80 | cut | Y |
| 39.4 | b09b | shots/b09b.v5 | 0.80–2.08 | 0.80 | cut | Y |
| 41 | b09c | shots/b09c.v5 | 0.00–3.20 | 0.80 | cut | Y |
| 45 | b10 | shots/b10.v5 | 0.00–3.20 | 0.80 | fade_black/0.4s | Y |
| 49 | b10 | shots/b10.v5 | 3.20–4.80 | 0.80 | cut | Y |
| 51 | b11 | flow/f30_t1 | 0.00–1.60 | 0.80 | ink_bleed/0.8s | Y |
| 53 | b11 | shots/b11.v5 | 0.40–2.00 | 0.80 | cut | Y |
| 55 | b12 | shots/b12.v5 | 0.00–3.20 | 0.80 | ink_bleed/0.8s | — |
| 59 | b12 | shots/b12.v5 | 1.60–2.40 | 0.80 | cut | — |

Note: slowed entries intentionally show a shortened span (e.g. b01
0–3.6 s stretched over the 4 s slot) — the tail is dropped, not held.

## 5. Verification (this session)

- Scratch checks (`runs/_tmp/test_assemble_v5.py`): all 3 EDLs validate,
  totals 60.000; a deliberately broken EDL is rejected with all problems
  listed; the panel-still push-in segment path renders a 1.0 s segment;
  subtitle gating hides exactly the v5b b01/b05 cues. ALL OK.
- `python -X utf8 runs/ink/tools/assemble_v5.py --edl runs/ink/edl-v5{a,b,c}.json --check-only`
  → `check_pass: true` ×3 (npm run check in runs/ink, exit 0), duration
  60.0, shots 14/24/22. 54 segments cached under
  `runs/ink/assets/v5/segments/` (shared across versions).
- Snapshots (2.48 / 19.48 / 27.48 / 53.48 s per version, clear of joins
  and transition overlays), all looked at:
  `runs/ink/snapshots-v5/v5a/at-{2.48,19.48,27.48,53.48}s.png` (and
  `v5b/`, `v5c/`). Findings: subtitles legible on their scrims; v5b b01
  correctly subtitle-free, b05 shows the f13 tumble upscaled cleanly,
  b11 subtitle returns; v5c b07 shows an earlier chain position than
  v5a (slowed take); no blank/black/missing-media frames. v4
  `index.html` verified restored after every run.
- No full renders run (brief task 4); no `tuong-gioi-ink-v5*.mp4` exists.
  The gate therefore has not been measured on finals yet — `assemble()`
  runs it automatically on the caller's render.
- This lane edited only: the 3 EDLs, `runs/ink/tools/assemble_v5.py`,
  snapshots/segments under runs/ink, `activeContext.md`, this file, and
  scratch under `runs/_tmp/` (gen_edl_v5.py, test_assemble_v5.py,
  verify_edl.py). Unrelated uncommitted changes in the tree (build_spine
  title restyle, shot configs from parallel lanes) predate this lane.

## 6. Render commands for the caller (one at a time, DEC-009)

After the v5 shots land, optionally re-run `--check-only` per version to
confirm the real takes, then render each (segments for landed shots
regenerate automatically via the cache key):

```
python -X utf8 runs/ink/tools/assemble_v5.py --edl runs/ink/edl-v5a.json --out runs/ink/tuong-gioi-ink-v5a.mp4
python -X utf8 runs/ink/tools/assemble_v5.py --edl runs/ink/edl-v5b.json --out runs/ink/tuong-gioi-ink-v5b.mp4
python -X utf8 runs/ink/tools/assemble_v5.py --edl runs/ink/edl-v5c.json --out runs/ink/tuong-gioi-ink-v5c.mp4
```

Each prints `{duration, shots, gate}` (motion_gate `--tier A` on the
render) and logs any remaining fallbacks to stderr.
