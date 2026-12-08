# v5gate report — PHASE-01 motion gate (TASK-01-01 .. TASK-01-04)

Date: 2026-12-09. Folder: `productions/tuong-gioi-storyboard/`.
Plan of record: `plans/2026-12-09-tg-ink-v5-motion-plan.html`, PHASE-01 only.
PHASE-02..04, `build_anim.py` and `panels/` were not touched; no v4 files
were edited and nothing was committed.

## What was built

- `runs/tools/motion_gate.py` (167 lines) — the plan's interface:
  `measure(video, start=0, dur=None)` returns `(t, cam_px, moving_frac)`
  per 1/8 s step; `shot_score(rows)` returns the median moving fraction
  with short holds removed; `gate(video, tier)` returns
  `{"score", "threshold", "pass", "cam_mean"}`. CLI:
  `python -X utf8 runs/tools/motion_gate.py <video> --tier A|A+|B|C [--json]`,
  exit 0 on pass, 1 on fail. Thresholds A 10%, A+ 14%, B 20%, C 6%.
  Measurement follows the Specification exactly and is adapted from
  `runs/_tmp/v5/motion_proto.py`: 8 fps sampling, 480 px wide grayscale,
  hard-cut pairs (mean abs diff > 40) skipped, Farneback
  `(0.5,3,15,3,5,1.2,0)`, flow sampled on a 16 px grid, RANSAC similarity
  fit (`estimateAffinePartial2D`, thr 1.0) as camera, moving = residual
  > 1.0 px. Hold removal per spec point 4: a maximal run of samples below
  1% moving whose duration is at most 1.5 s is dropped before the median;
  longer holds stay in. `cam_mean` is the mean camera displacement over
  all measured (non-cut) steps.
- `runs/tools/test_motion_gate.py` — golden tests, written first and run
  red before implementation (see below). Plain asserts, no pytest.
  Covers the plan's four golden cases, the synthetic hold-removal cases
  (1.0 s and boundary 1.5 s runs removed, 3.0 s run kept, empty = 0.0),
  the static-still edge, and one CLI `--json` check.
- `runs/_tmp/v5/still.mp4` — 2.0 s still made with ffmpeg `-loop 1` from
  `panels/ink/b03.png` (ffprobe duration 2.000000). Checked before
  encoding: no ffmpeg process was running. (The background
  `gen_poses.py` agy job was running at the time; it is an image-job
  queue, not a video render, and the still encode was the only encode
  run, done sequentially.)
- `runs/ink/MOTION-v4.md` — the 14-shot baseline table (also below).

## Red/green

Test written first, run before `motion_gate.py` existed:

    ModuleNotFoundError: No module named 'motion_gate'   (exit 1)

Final run, literal output:

Command: `python -X utf8 runs/tools/test_motion_gate.py`
(run from `productions/tuong-gioi-storyboard/`)

```
PASS shot_score hold-removal (short removed, long kept, empty=0)
PASS static still edge: score 0.0, cam_mean < 0.05
PASS b03 tier A+ fails gate, score < 0.08: score=0.0382 cam_mean=4.765
PASS b07 tier B fails gate: score=0.0000 cam_mean=2.792
PASS v4 film median 0.035 +/- 0.01: score=0.0412
PASS ref showcase median 0.249 +/- 0.03: score=0.2538
PASS CLI --tier C --json on still: exit 1, JSON parses, pass=false
ALL PASS
EXIT:0
```

Notes on the anchors: raw medians before hold removal reproduce the
prototype numbers almost exactly (v4 film 3.53%, ref 24.87%); hold removal
lifts them slightly to 4.12% and 25.38%, both inside the golden tolerances.
The 0.00% medians for b07/b09a/b09b/b12 were cross-checked with the
untouched prototype, which reports the same 0.0% median for b07, b09b and
b12 — they are real, not a bug in the new code. I also looked at
`runs/ink/contact.png` and `runs/ink/ref_strip.png` before recording the
table: the v4 contact sheet is one frozen panel per beat, the reference
strip shows continuous subject action.

## TASK-01-04 — gate on all 14 v4 shots

Tiers from the plan's PHASE-02 tier table. Full table also in
`runs/ink/MOTION-v4.md`.

| Shot | Tier | Threshold | Score | Cam mean (px/step) | Verdict |
|---|---|---|---|---|---|
| b01 | B | 20% | 7.35% | 1.41 | FAIL |
| b02 | A | 10% | 8.04% | 1.87 | FAIL |
| b03 | A+ | 14% | 3.82% | 4.76 | FAIL |
| b04 | A | 10% | 3.24% | 2.46 | FAIL |
| b05 | B | 20% | 3.53% | 2.75 | FAIL |
| b06 | A+ | 14% | 6.27% | 3.20 | FAIL |
| b07 | B | 20% | 0.00% | 2.79 | FAIL |
| b08 | A | 10% | 3.92% | 1.41 | FAIL |
| b09a | B | 20% | 0.00% | 1.24 | FAIL |
| b09b | B | 20% | 0.00% | 0.87 | FAIL |
| b09c | A | 10% | 1.76% | 1.88 | FAIL |
| b10 | A+ | 14% | 0.39% | 1.14 | FAIL |
| b11 | A | 10% | 8.82% | 1.05 | FAIL |
| b12 | C | 6% | 0.00% | 0.51 | FAIL |

Result: **0/14 pass**, as expected for the slideshow build. Closest are
b11 (8.82% vs 10%) and b02 (8.04% vs 10%). These v4 renders have mist
overlays baked in, so even these low scores are flattered by overlay
motion.

## Deviations and interpretation calls

1. TASK-01-01 download skipped, per the brief (reference already at
   `source/binh-ngo/ref_showcase.mp4` and `runs/_tmp/v5/ref_showcase.mp4`).
2. `measure()` seeds the OpenCV RNG (`cv2.setRNGSeed(0)`) at entry so the
   RANSAC fit is reproducible run to run; the prototype did not. Measured
   anchors stayed within tolerance (see above).
3. Hold-run duration is defined as sample count times the median timestep
   (0.125 s at 8 fps), boundary inclusive (exactly 1.5 s is removed). The
   spec does not pin the boundary convention; the synthetic tests lock
   this interpretation in.
4. Spec point 6 (`--no-overlays` at 60% of threshold) is implemented by
   the builder in PHASE-02 (TASK-02-04 assigns `--no-overlays` to
   `build_anim.py`); `motion_gate.py` therefore has no such flag — it
   simply measures whatever video it is given, normal or overlay-off.
   The other lane can gate both renders with the same CLI.
5. CLI `--tier` defaults to `A` if omitted (the plan's command form
   always passes it). `--json` adds `video` and `tier` keys alongside the
   plan's `gate()` dict keys.
6. The test creates the still via ffmpeg only if
   `runs/_tmp/v5/still.mp4` is missing; the file was created up front for
   this run, so the test run itself encoded nothing.
7. Extra throwaway diagnostics live in `runs/_tmp/v5/` (`run_gate14.py`,
   `gate14.json`); no raw logs were pasted into deliverables.

## Done-when check

- `python -X utf8 runs/tools/test_motion_gate.py` exits 0 (output above).
- `runs/ink/MOTION-v4.md` has 14 shot rows (verified programmatically).
