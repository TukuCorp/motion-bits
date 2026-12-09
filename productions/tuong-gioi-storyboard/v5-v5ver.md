# v5ver notes — render the three 60 s versions (brief v5-brief-v5ver.md, 2026-12-09)

**Outcome: all three versions rendered and measured. Duration/resolution/fps and
motion gate PASS on all three; loudness is the one failing measurement on all
three (see table). No fallbacks were logged by any check or render.**

## Commands run (one render at a time, DEC-009)

```
python -X utf8 runs/ink/tools/assemble_v5.py --edl runs/ink/edl-v5a.json --out runs/ink/tuong-gioi-ink-v5a.mp4 --check-only
python -X utf8 runs/ink/tools/assemble_v5.py --edl runs/ink/edl-v5b.json --out runs/ink/tuong-gioi-ink-v5b.mp4 --check-only
python -X utf8 runs/ink/tools/assemble_v5.py --edl runs/ink/edl-v5c.json --out runs/ink/tuong-gioi-ink-v5c.mp4 --check-only
python -X utf8 runs/ink/tools/assemble_v5.py --edl runs/ink/edl-v5a.json --out runs/ink/tuong-gioi-ink-v5a.mp4
python -X utf8 runs/ink/tools/assemble_v5.py --edl runs/ink/edl-v5b.json --out runs/ink/tuong-gioi-ink-v5b.mp4
python -X utf8 runs/ink/tools/assemble_v5.py --edl runs/ink/edl-v5c.json --out runs/ink/tuong-gioi-ink-v5c.mp4
```

Check-only: `check_pass: true` for all three (14/24/22 shots, 60.0 s,
`fallbacks: []`). One transient failure first: the first v5a check attempt
died in `npm run check` with Chrome `net::ERR_NO_BUFFER_SPACE` loading
segment `7b38f06c7d209bb0.mp4` (disk had 22 GB free; segment present and
valid). Immediate retry passed; logged in `runs/_tmp_v5ver_check_a.log` /
`_tmp_v5ver_check_a2.log`. Each real render also ran `motion_gate.py --tier A`
inside assemble; I re-measured independently below (same scores).

## Measurement table (independent re-measurement)

Gate = `python -X utf8 runs/tools/motion_gate.py <mp4> --tier A --json`
(motion_gate's own threshold is 0.1; brief bar is >= 0.15 — all pass both).
Loudness = `ffmpeg -i <mp4> -vn -af ebur128 -f null -`, integrated value from
the ebur128 summary. Sheet = frames at t = 1,3,…,59 s (480×270 tiles, 6×5).

| version | mp4 | duration | size | video | gate A score | LUFS (I) / LRA | sheet |
|---|---|---|---|---|---|---|---|
| v5a | runs/ink/tuong-gioi-ink-v5a.mp4 | 60.000 s | 153,793,398 B | 1920×1080, 30 fps, 1800 frames, h264 | 0.2569 PASS (cam_mean 0.692) | −15.6 LUFS / 19.0 LU | runs/ink/tuong-gioi-ink-v5a_sheet.png |
| v5b | runs/ink/tuong-gioi-ink-v5b.mp4 | 60.000 s | 134,127,305 B | 1920×1080, 30 fps, 1800 frames, h264 | 0.2157 PASS (cam_mean 0.685) | −15.6 LUFS / 19.0 LU | runs/ink/tuong-gioi-ink-v5b_sheet.png |
| v5c | runs/ink/tuong-gioi-ink-v5c.mp4 | 60.000 s | 143,589,095 B | 1920×1080, 30 fps, 1800 frames, h264 | 0.1980 PASS (cam_mean 0.637) | −15.6 LUFS / 19.0 LU | runs/ink/tuong-gioi-ink-v5c_sheet.png |

All three carry an AAC audio stream (the shared score track), so loudness was
measured, not skipped.

### The one issue: loudness

Integrated loudness is **−15.6 LUFS on all three versions — outside the
−14 ± 1 LUFS target** (by 0.6 LU beyond the −15 edge). Identical on all three
because the score track is shared. Per the brief I measured and reported only:
no gain change, no re-render, no audio added or removed. Normalising +1.6 dB
is a caller/publish-step decision (the brief forbids editing shots, EDLs and
shared tools). This is the sole reason the report-back marks all three
versions `issue`; every other measurement passes.

## Contact sheets — looked at (all three)

Each sheet (t = 1,3,…,59 s) was opened and inspected. Beat order is correct
and complete in every version: b01 purple-moon fight (1–3 s) → b02 shadow-tale
(5–7) → b03 classroom (9–11) → b04 altar kneel (13–15) → b05 coin-vortex fall
(17–19) → b06 turtles (21–23) → b07 cart/chain (25–27) → b08 moon-lantern
forest (29–31) → b09a serpent/axe (33–35) → b09b mountain/wave (37–39) →
b09c phoenix group (41–43) → b10 tree portal (45–49) → b11 eye/tear (51–53) →
b12 landscape (55) → title card TƯỞNG GIỚI / ĐỨA CON TRỞ VỀ (57–59). No black
frames (lowest mean luma over the 30 sampled frames: v5a 66.8, v5b 66.1,
v5c 67.5; nothing near black), no missing shot, no wrong beat order. The 55 s
frame in all three is the pale b12 mist landscape at the exact title-card
start (title animates in from 55.05 s), not a blank/missing frame.
Version differences are visible where the EDLs intend them (e.g. v5b's
cart/phoenix/serpent poses differ from v5a/v5c's).

## Segment cache vs the v5fix2 lane (brief task 3)

Read `runs/ink/tools/assemble_v5.py` lines 195–200: `_segment_key` hashes the
resolved path + file **size + mtime_ns** + EDL `src` + in/out/speed +
timeline duration (SHA-1, first 16 hex chars). So a re-rendered shot file
(new size and/or mtime) produces a new key and its segment regenerates — the
cache does **not** key on path alone. No change to assemble_v5.py was needed
or made.

In the event, v5fix2 did not land a re-render during this lane: `b02.v5.mp4`
(2026-12-09 18:47:30 +07:00), `b06.v5.mp4` (18:58:10) and `b08.v5.mp4`
(19:02:33) had identical size+mtime before the checks, before each render,
and after measurement. All checks/renders logged `fallbacks: []`, so every
segment came from its primary EDL source. Nothing stale was rendered.

## Notes / scratch

- This lane edited no shots, EDLs or shared tools (`assemble_v5.py`,
  `build_anim.py`, `motion_gate.py` untouched). Outputs: the three mp4s +
  three sheets above, `v5-v5ver.md`, `activeContext.md` section, and scratch
  logs `runs/_tmp_v5ver_*.log` / `runs/_tmp_v5ver_measure.json` (measure
  script kept at `%LOCALAPPDATA%\Temp\opencode\v5ver_measure.py`; its
  extracted frame dirs were deleted after the sheets were built).
- Snapshot spot-checks from the check-only runs (v5a@2.48s, v5b@19.48s,
  v5c@53.48s) also looked correct; sheets supersede them.
- Heads-up, not caused by this lane: `runs/ink/index.html` currently holds a
  `slot-v5ab-*` composition (mtime 2026-12-09 19:54 +07:00) written by a
  parallel lane after my last assemble restored its backup (assemble writes
  its composition to index.html and restores the previous file afterwards).
  My three mp4s were verified from the files themselves (ffprobe/gate/LUFS/
  sheets above), so this does not affect them, but two lanes writing
  index.html concurrently would race — worth sequencing at publish time.
  Same race hit `activeContext.md` (~19:54): the v5ab lane's overwrite
  replaced the whole file including this lane's section; my v5ver section
  was re-appended at the end, not restored over theirs.
