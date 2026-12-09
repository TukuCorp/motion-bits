# v5popfix notes (brief v5-brief-v5popfix.md, 2026-12-09)

## 1. Active-span pop_local — `runs/tools/motion_gate.py`

- Red first: added goldens to `test_pop_local_gate` (b07.v5 and b03.v5
  must pass pop_local). Confirmed FAIL on current code: b07.v5
  pop_local = 4.126 (block [2,0], step 65), pop_local_pass=false.
- Rule chosen (attempt 1 of 3, picked by measurement): per 3×3 region,
  ACTIVE steps are those with in-region diff > 0.5 × region max (and
  > 1.0 gray floor). The denominator is the median of the active steps
  **only if** the longest active run has ≥ 6 active steps, allowing
  gaps of ≤ 2 low steps inside a run (on-twos motion alternates
  high/low); otherwise the whole-shot median is used, so a 1–2 frame
  snap still scores against the baseline. Constants:
  `POP_LOCAL_ACTIVE_FRACTION=0.5`, `POP_LOCAL_MIN_ACTIVE_RUN=6`,
  `POP_LOCAL_ACTIVE_GAP=2`. `pop_local_median` now reports the
  denominator used; `pop_local_active_steps` / `pop_local_active_run`
  report the worst block's counts. Rationale measured on the four
  evidence videos: fractions 0.25/0.35 left b07 block [2,1] at
  2.26/2.12 (still FAIL); 0.4 gave b07 worst 1.970 (too close); 0.5
  gives comfortable margins everywhere, and r2's snap block [1,0] has
  only 5 active steps in runs of 3+2 (< 6), so the guard keeps it
  failing on the whole-shot median.
- Old vs new pop_local (threshold 2.0):
  - b07.v5: **4.126 → 1.748 PASS** (worst block now [2,2] step 113;
    old worst block [2,0] now 1.310, active median 8.11 vs max 10.62)
  - b03.v5_r2: **2.838 → 2.838 FAIL** (unchanged; guard fallback)
  - b03.v5: **1.953 → 1.739 PASS** (block [1,0], step 22)
  - still: **0.000 → 0.000 PASS**
  - no-overlays renders: b07.v5_noov 4.086 → 1.738 PASS;
    b03.v5_noov 1.958 → 1.730 PASS

## 2. --draft render mode (TASK-05-00) — `runs/ink/tools/build_anim.py`, `anim_outputs.py` (new)

- `--draft` renders 960×540 at 12 fps and skips keyframe PNGs/strips.
  Cfg is deep-scaled before use: every `*_px` value by the size ratio
  (0.5), every frame-count value (holds, tweens, fades, shake,
  strip_1s_center) by the fps ratio (0.4), and motion displacements
  (warp `amp_px`, drifts, parallax, camera zoom/center range, particle
  velocities) additionally by 0.8 — the ratio of the gate's sample
  interval at 30 fps (round(30/8)/30 = 0.1333 s) to that at 12 fps
  (round(12/8)/12 = 0.1667 s). Without that factor the draft gate
  score inflated to 0.4490 (+0.073); with it, 0.3647 (−0.0118).
  Particle velocities are code-generated, scaled inline by the same
  factors.
- Line cap: moved strip/keyframe writers, output planning,
  `_resolve`/`load_big`, `_plate_matte` and `_shift` out of
  `build_anim.py` into new `runs/ink/tools/anim_outputs.py` (74 lines).
  `build_anim.py` is now exactly 1000 lines.
- Timing (measured once, this machine, 2026-12-09): full b07 render
  (1920×1080/30, no keyframes/strips) = **256.6 s** (recorded as
  `FULL_RENDER_S` in the test). Draft golden run: **25.2 s = 9.8%** of
  full (≤ 30% ✓). The full_timing render re-gated at exactly the
  pre-existing numbers (score 0.3765, pop 1.461), so the refactor did
  not change full-render output.
- Golden (`test_draft_render` in `runs/tools/test_build_anim.py`):
  draft of `b07.v5.config.json` → `runs/_tmp/v5/b07.v5_draft.mp4`,
  asserts ≤ 30% of 256.6 s, 960×540@12 (cv2 props), and gate (tier B)
  score within ±0.02 of the full 0.3765: measured **0.3647**
  (Δ −0.0118 ✓), pop_local also passes (1.572).

## 3. Verification

- `python -X utf8 runs/tools/test_motion_gate.py` → **ALL PASS**
  (incl. new goldens: b07.v5 1.748 pass, b03.v5 1.739 pass, r2 2.838
  fail, still pass).
- `python -X utf8 runs/tools/test_build_anim.py` → **ALL PASS**
  (incl. new draft golden above).
- Re-gated with `--pop` and rewrote `runs/ink/shots/b03.v5.gate.json`
  (A+: score 0.2843, pop_local 1.739, pass ✓; noov 0.2863 / 1.730 ✓)
  and `runs/ink/shots/b07.v5.gate.json` (B: score 0.3765, pop_local
  1.748, pass ✓ — previously fail on pop_local only; noov 0.3725 /
  1.738 ✓).
- Renders run: 1 full (timing, to `runs/_tmp/v5/b07.v5_full_timing.mp4`,
  256.6 s) + drafts to `runs/_tmp/v5/` only. No `runs/ink/shots/*.mp4`
  media or configs touched; no other shots/panels/plan touched; one
  render at a time; no new packages; no git commits.

## Files changed

- `runs/tools/motion_gate.py` (active-span pop_local), `runs/tools/test_motion_gate.py` (b07/b03.v5 goldens)
- `runs/ink/tools/build_anim.py` (--draft + scaling), `runs/ink/tools/anim_outputs.py` (new, extracted helpers)
- `runs/tools/test_build_anim.py` (draft golden)
- `runs/ink/shots/b03.v5.gate.json`, `runs/ink/shots/b07.v5.gate.json` (re-gated)
- this notes file; scratch renders/probes under `runs/_tmp/v5/`
