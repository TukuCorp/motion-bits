# v5ab notes — Flow-only A/B teaser (brief v5-brief-v5ab.md, 2026-12-09)

**Outcome: `runs/ink/tuong-gioi-ink-v5ab.mp4` rendered and measured, 60.000 s.
3 new clips (start-frame only), 12 personal credits spent (978 -> 966, cap 60).
Motion gate tier A FAILS on the Flow-only cut (score 0.0294 vs threshold 0.1) —
that is the A/B result, recorded below, not tuned away.**

## Per-beat table

One raw Flow clip per beat (no in-house tweens, no splices), speed/trim-fit to
the beats.json slot; transitions/subtitles/order as edl-v5a.json. EDL:
`runs/ink/edl-v5ab.json` (14 entries, sum 60.000 s).

| beat | source clip | new/reused | slot | fit | w×h | credits this lane |
|---|---|---|---|---|---|---|
| b01 | runs/ink/flow/f01t2_t2.mp4 (panel-start, done) | reused | 4 s | in 0–4, speed 1.0 | 640×360 | 0 |
| b02 | runs/ink/flow/f03t2_t2.mp4 (panel-start, done) | reused | 5 s | in 0–3.92, speed 0.784 | 1280×720 | 0 |
| b03 | runs/ink/flow/ab_b03_kb.mp4 — panel `panels/ink/b03.png`, slow Ken Burns push-in (ffmpeg zoompan 1.00→1.07, 120 f @30) | Ken Burns (option c) | 4 s | in 0–4, speed 1.0 | 1280×720 | 0 |
| b04 | runs/ink/flow/f11_t1.mp4 (panel-start, done) | reused | 4 s | in 0–3.92, speed 0.98 | 1280×720 | 0 |
| b05 | runs/ink/flow/f12_t1.mp4 (panel-start, done) | reused | 4 s | in 0–3.92, speed 0.98 | 1280×720 | 0 |
| b06 | runs/ink/flow/f15_t1.mp4 (panel-start, done) | reused | 4 s | in 0–3.92, speed 0.98 | 1280×720 | 0 |
| b07 | runs/ink/flow/ab01_t1.mp4 (new, panel start only) | **new** | 4 s | in 0–3.92, speed 0.98 | 1280×720 | 4 |
| b08 | runs/ink/flow/f36_t1.mp4 (panel-start, done) | reused | 4 s | in 0–4, speed 1.0 | 640×360 | 0 |
| b09a | runs/ink/flow/f23_t1.mp4 (panel-start, done) | reused | 4 s | in 0–3.92, speed 0.98 | 1280×720 | 0 |
| b09b | runs/ink/flow/f25_t1.mp4 (panel-start, done) | reused | 4 s | in 0–3.92, speed 0.98 | 1280×720 | 0 |
| b09c | runs/ink/flow/f27_t1.mp4 (panel-start, done) | reused | 4 s | in 0–3.92, speed 0.98 | 1280×720 | 0 |
| b10 | runs/ink/flow/ab02_t1.mp4 (new, panel start only) | **new** | 6 s | in 0–4.2, speed 0.7 (3.92 s of frames slowed + last frame held 0.4 s by assembler tpad) | 1280×720 | 4 |
| b11 | runs/ink/flow/f30_t1.mp4 (panel-start, done) | reused | 4 s | in 0–3.92, speed 0.98 | 1280×720 | 0 |
| b12 | runs/ink/flow/ab03_t1.mp4 (new, panel start only) | **new** | 5 s | in 0–3.92, speed 0.784 | 1280×720 | 4 |

b03: no Flow attempt, per brief 1c (Flow deletes every classroom clip in
v5-v5flowday.md: f05/f06/f08 + retakes all `flow_deleted`). The Ken Burns clip
was made locally from the panel with ffmpeg zoompan, nothing else.

Reuse rule applied: existing `done` clip whose `start_png` is the beat panel
(checked in runs/tools/flow_queue.tsv), best take, 1280×720 preferred where one
exists (b02/b04/b05). b01 (f01t2) and b08 (f36) have only 640×360 panel-start
takes; reused at 0 credits rather than spending on replacements ("fewest
credits possible"). Beats with no panel-start done clip — b07 (only pose-start
f17–f20), b10 (f28 inhouse), b12 (f32 inhouse) — got the new clips above.

## New clips (personal account, Omni 1.2 Flash 4 s, start frame = panel only)

Driver change (brief 1b): `flow_run.py` had no start-only mode (both frames,
2 ingredients required). Added minimal `--no-end` to
`runs/tools/flow_run.py` + `runs/tools/flow_drive.js` (prepare uploads/attaches
1 file when `job.noEnd`; prompt says "first frame … only, no end frame").
Syntax-checked (`py_compile`; flow_drive.js via wrapped `node --check`), then
dry-run on ab01: ingredients=1, agent confirmation "with the attached image as
the first frame", Reject clicked, **978 -> 978 PASS**. Queue rows ab01/ab02/ab03
added to flow_queue.tsv (end_png blank, status queued → done, credits 4 each).

| id | beat | prompt (one sentence + style suffix) | result |
|---|---|---|---|
| ab01 | b07 | The looping iron chain contracts and whips clockwise toward the two bandits, tightening from its wide arc and stopping before contact. Locked camera…ink-wash style. | done, 1280×720, 3.92 s. Strip: loop contracts → chain snaps taut horizontal toward bandits; matches. |
| ab02 | b10 | The sealed golden turtle's closed eye slowly opens halfway while the teal light circle in the banyan roots pulses brighter and mist drifts. Locked camera… | done, 1280×720, 3.92 s. First download served 640×360 despite the 720p label; recovered true 720p by reopening the project and re-clicking "720p Upscaled" (runs/_tmp/v5ab_recover720.py; 360p kept as ab02_t1.mp4.360backup.mp4). Strip: near-static, mist/light pulse only, eye opening barely reads at strip scale (the known subtle-move routing rule). |
| ab03 | b12 | The tiny teal sprout beside the stone grows taller and opens a second small leaf upward as mist drifts across the quiet landscape. Locked camera… | done, 1280×720, 3.92 s. Strip: sprout clearly grows a tall second leaf; reads well under the title card. |

Generation was one clip at a time on the personal account (`/u/1/`, Helium via
browse, own tabs, all closed by the driver each run). Two balance-read attempts
failed before any spend when Helium dropped/reconnected (0 credits charged,
retried clean). No sign-in, no account switch, no "Always approve" click
(Approve radio only, real runs; Reject in the dry-run).

## Credits

Personal balance, observed live by the driver: **978 before -> 966 after**
(ab01 978→974, ab02 974→970, ab03 970→966). TSV ab-row credits sum 12 = the
observed drop. Total spent 12 ≤ 60 cap; 3 new clips. Reused clips cost 0 this lane.

## Render + measurement

- EDL check: `python -X utf8 runs/ink/tools/assemble_v5.py --edl runs/ink/edl-v5ab.json --check-only`
  → `check_pass: true`, duration 60.0, 14 shots; only log line is the expected
  b10 hold warning ("span to 4.20s exceeds source 3.92s; last frame held").
- Render waited for lane v5ver: `v5-v5ver.md` appeared (polled every 2 min)
  before rendering, per brief task 4. Render command exactly as briefed:
  `python -X utf8 runs/ink/tools/assemble_v5.py --edl runs/ink/edl-v5ab.json --out runs/ink/tuong-gioi-ink-v5ab.mp4`
  → duration 60.0, fallbacks [].
- Independent measurement: ffprobe duration **60.000000 s**, 1920×1080, 30 fps,
  1800 frames, h264 (+ AAC score), 80,973,396 B.
- `python -X utf8 runs/tools/motion_gate.py runs/ink/tuong-gioi-ink-v5ab.mp4 --tier A --json`
  → **score 0.0294, threshold 0.1, pass=false, cam_mean 0.0667** (exit 1).
  For comparison v5a scored 0.2569 PASS in v5-v5ver.md. The Flow-only cut moves
  far less by this metric: locked cameras throughout and several near-static
  takes (b02 shadow drift, b04 bow, b06, b10, b11 blink) drag the film median
  down. This is the A/B answer the brief asked for; no retiming/re-gating was
  attempted (brief: measure and report).
- Contact sheet `runs/ink/tuong-gioi-ink-v5ab_sheet.png` (30 tiles, t≈0–59 s)
  built and looked at: beat order b01→b12 + title card correct, no black/missing
  frames. Known raw-clip artefacts visible/expected: b09c phoenix wing-ribbon
  morph smear mid-beat (f27, per v5-v5flow2.md), b01/b08 softer (640×360 sources
  upscaled), b10 near-static. Subtitles/title/score are the assembler's v4 layer
  (identical mechanism to v5a/b/c).

## Files

- `runs/ink/edl-v5ab.json`, `runs/ink/tuong-gioi-ink-v5ab.mp4`,
  `runs/ink/tuong-gioi-ink-v5ab_sheet.png`, `runs/ink/flow/ab01_t1.mp4`,
  `ab02_t1.mp4` (+`.360backup.mp4`), `ab03_t1.mp4`, `ab_b03_kb.mp4`
- Driver: `runs/tools/flow_run.py`, `runs/tools/flow_drive.js` (`--no-end` only)
- Queue rows ab01–ab03 in `runs/tools/flow_queue.tsv`; check snapshots in
  `runs/ink/snapshots-v5/v5ab/`; scratch in `runs/_tmp/v5ab_*`, `ab0*_strip.png`
- Untouched per constraints: edl-v5a/b/c, shots, build_anim.py, motion_gate.py,
  assemble_v5.py. No agy, no packages, no git commits.
