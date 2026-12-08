# MOTION-v4 — PHASE-01 baseline gate on the v4 shots

Date: 2026-12-09. Tool: `runs/tools/motion_gate.py` (Specification in
`plans/2026-12-09-tg-ink-v5-motion-plan.html`): 8 fps sampling, 480 px wide
grayscale, Farneback flow minus a RANSAC similarity (camera) fit; a grid
point counts as moving when its residual exceeds 1.0 px. Shot score is the
median moving fraction after removing short holds (runs of at most 1.5 s
below 1% moving). Thresholds: A 10%, A+ 14%, B 20%, C 6%.

Each row below is one v4 shot in `runs/ink/assets/shots/`, gated at the tier
assigned to that beat in the plan's PHASE-02 tier table. These renders have
their mist overlays baked in, so the scores are if anything flattered by
overlay motion; the panel itself is what moves (or does not).

| Shot | Tier | Threshold | Score | Cam mean (px/step at 480 px) | Verdict |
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

Result: **0 of 14 v4 shots pass the motion gate**, as expected for a
slideshow build (one frozen panel per shot plus a camera move). The closest
shots are b11 (8.82% against a 10% tier-A bar, helped by the reflection
shimmer region) and b02 (8.04%). Four shots (b07, b09a, b09b, b12) score a
median of exactly 0.00%: at the median step, no sampled grid point moves
beyond what the camera fit explains. That 0.00% was cross-checked with the
original prototype (`runs/_tmp/v5/motion_proto.py`), which reports the same
median for b07, b09b and b12.

Golden anchors measured with the same tool on 2026-12-09: the v4 film as a
whole scores 4.12% (raw median 3.53% before short-hold removal), and the
reference window (`source/binh-ngo/ref_showcase.mp4`) scores 25.38% (raw
median 24.87%). The gate therefore fails v4 and passes the reference with a
wide margin, which is the PHASE-01 exit condition.

Reproduce one row:

    python -X utf8 runs/tools/motion_gate.py runs/ink/assets/shots/b03.mp4 --tier A+

(run from `productions/tuong-gioi-storyboard/`; exit 1 means FAIL.)
