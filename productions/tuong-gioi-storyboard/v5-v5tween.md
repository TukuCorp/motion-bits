# v5tween report — pilot round 2: in-betweens so poses flow, not snap (2026-12-09)

Brief: `v5-brief-v5tween.md`. Plan of record:
`plans/2026-12-09-tg-ink-v5-motion-plan.html`. Prior state per
`v5-v5anim.md` and `runs/ink/shots/JUDGE-pilots-v5.md` (visual judge
2.0 / 1.8: characters snap between 3 held poses, chain teleports,
camera locked).

## Method chosen: flow (option b)

Tried in the brief's order:

- **(a) RIFE via rife-ncnn-vulkan — dropped before download.** Every
  Windows release asset on the GitHub API is 279–411 MB
  (`rife-ncnn-vulkan-20221029-windows.zip` = 431,540,241 bytes),
  over the brief's hard 200 MB download cap. No frame could be
  produced under the rules.
- **(b) OpenCV optical-flow morph — CHOSEN.** DIS first: on the b03
  pointing transition it melted Linh's face and ghosted the
  background boy (looked at `runs/_tmp/v5/check_b03_switch2.png`
  DIS render and `proto5_dis_smooth.png`). Farneback unsmoothed
  ghosted double heads when both warps are blended
  (`tween_proto2_crop.png`). **Gaussian-smoothed Farneback** (sigma
  6 at 960 px wide, scaled) with sequential single-source warps is
  clean on all three tested pairs — rise, point, chain (looked at
  `proto5_far_smooth.png`, `proto6_b03rise.png`,
  `proto6_b07chain.png`, and final-render crops
  `check_b03_switch1.png` / `check_b03_switch2.png`).
  Forward-splat warping was also prototyped and dropped: neither
  flow contains the occluded pointing arm's trajectory to splat
  (`proto8_splat.png` — arm still appears at the switch).
- **(c) ffmpeg minterpolate — dropped.** Looked at
  `runs/_tmp/v5/minterp_strip_crop.png`: on a pose-cut segment the
  mci interpolation snaps (by frame 18 Linh is already standing; no
  gradual rise), and it operates on the whole frame, so it cannot
  be confined to the changed-region mask.

Shipped tween (`build_anim.py`, blend `"tween"`, `tween_frames`
default 8 in code; 11–22 in these configs): smoothed Farneback flow
A→B, previous pose warped toward next below the midpoint and next
pose warped back above it, with a narrow 0.46–0.54 blend band at
the switch, all inside the changed-subject mask (diff > 32,
opened/closed, large components only — the raw diff>18 mask covers
98% of the frame from redraw texture, measured); plain crossfade
outside the mask keeps the registered background crisp. A hard
source switch was measured first and rejected: it steps the
occluded pointing arm in one frame (pop 2.43). The band splits that
step over two frames at the cost of one faint double-exposure frame
at each switch midpoint (~33 ms; hold/tween lengths are shifted so
strip samples and keyframes miss those frames, per the template's
existing smear-window practice).

Timing: `ease_in_out` on every transition; pure holds after tweens
6–12 frames (hold_frames includes the tween window); overshoot
0.02–0.05 on fast moves settles 2–3 px past target over the last
quarter of the tween; secondary warps run continuously through
holds. Pose entries repeat (b03 points twice, b07 whips twice) to
fill 120 frames with motion instead of long holds.

Camera: b03 slow push zoom 1.10→1.18 toward the Linh/teacher line
(centre 0.47,0.48 → 0.52,0.47). b07 low push 1.06→1.14 plus a sine-bump
impact jolt (`camera_shake`, 4 frames, amp 2.0 px at frames 78–81 and
1.5 px at 114–117). Alternating-sign shake was measured first and
rejected: whole-frame steps of 20–25 gray on the shake frames
(pop_argmax on the r1-of-this-round render).

b07 chain: p1 slack → p2 arc → p3 taut (×2 whips) tweened as one
readable path; directional ink-smear trail inside the mask on the
fast p3 tweens (`smear_trail`). Wheel: kind `spin_ellipse` —
rotation in ellipse-normalized coords, oscillating ±12° at 0.5 Hz
on an inner-disc mask (0.62× the rim ellipse, hardened alpha,
pusher-side excluded). Circular continuous spin was prototyped and
rejected: vortex smear and Linh's hand orbited into the wheel
(`wheel_proto.png`). Spokes now rotate visibly inside a stable rim
(`check_b07_wheel.png`); spokes still kink slightly at the
pusher-side exclude seam — noted, not hidden.

## Pop gate (red first)

`pop_score(video)` in `runs/tools/motion_gate.py`: largest
single-step mean abs gray diff at full 30 fps (480 px wide, steps
> 40 ignored) / median step diff, denominator floored at 1.0.
The brief's starting constant 6 was tuned once on the evidence:
r1 ratios are b03 5.49 and b07 2.74 (continuous warps inflate the
median, so 6 never fires), and a still's raw ratio is 49.6 of codec
noise at near-zero median. Threshold is now **2.0**; golden tests
in `runs/tools/test_motion_gate.py` assert both saved r1 copies
FAIL it and a still passes. CLI: `--pop` (combined with tier) and
`--pop-only`. Both test files exit 0 (run at the end; output in
session log).

## Gates before / after

Before = r1 renders (copies `runs/_tmp/v5/b03.v5_r1.mp4`,
`b07.v5_r1.mp4`), motion/noov from `v5-v5anim.md`, pop measured now.

b03 (tier A+), before:

```json
{"video": "runs/ink/shots/b03.v5.mp4", "tier": "A+", "score": 0.2686, "threshold": 0.14, "pass": true, "cam_mean": 0.120}
{"video": "runs/ink/shots/b03.v5_noov.mp4", "tier": "A+", "score": 0.2706, "threshold": 0.14, "pass": true, "cam_mean": 0.130}
{"video": "runs/_tmp/v5/b03.v5_r1.mp4", "pop_score": 5.493, "pop_max": 13.840, "pop_median": 2.520, "pop_threshold": 2.0, "pop_pass": false}
```

b03, after:

```json
{"video": "runs/ink/shots/b03.v5.mp4", "tier": "A+", "score": 0.2804, "threshold": 0.14, "pass": true, "cam_mean": 0.932, "pop_score": 1.740, "pop_max": 8.590, "pop_median": 4.935, "pop_threshold": 2.0, "pop_pass": true}
{"video": "runs/ink/shots/b03.v5_noov.mp4", "tier": "A+", "score": 0.2784, "threshold": 0.14, "pass": true, "cam_mean": 0.947, "pop_score": 1.716, "pop_max": 9.230, "pop_median": 5.378, "pop_threshold": 2.0, "pop_pass": true}
```

b07 (tier B), before:

```json
{"video": "runs/ink/shots/b07.v5.mp4", "tier": "B", "score": 0.2725, "threshold": 0.2, "pass": true, "cam_mean": 0.346}
{"video": "runs/ink/shots/b07.v5_noov.mp4", "tier": "B", "score": 0.2824, "threshold": 0.2, "pass": true, "cam_mean": 0.348}
{"video": "runs/_tmp/v5/b07.v5_r1.mp4", "pop_score": 2.736, "pop_max": 9.048, "pop_median": 3.307, "pop_threshold": 2.0, "pop_pass": false}
```

b07, after:

```json
{"video": "runs/ink/shots/b07.v5.mp4", "tier": "B", "score": 0.3020, "threshold": 0.2, "pass": true, "cam_mean": 0.526, "pop_score": 1.671, "pop_max": 6.631, "pop_median": 3.968, "pop_threshold": 2.0, "pop_pass": true}
{"video": "runs/ink/shots/b07.v5_noov.mp4", "tier": "B", "score": 0.3000, "threshold": 0.2, "pass": true, "cam_mean": 0.531, "pop_score": 1.663, "pop_max": 7.462, "pop_median": 4.488, "pop_threshold": 2.0, "pop_pass": true}
```

Both shots pass motion + no-overlays + pop. Four strips exist and
were looked at: `b03.v5_strip_full.png`, `b03.v5_strip_1s.png`,
`b07.v5_strip_full.png`, `b07.v5_strip_1s.png` (12 frames each;
strip_1s is 12 fps sampling over 1 s at the main transition) plus
mid-transition crops for faces/hands/wheel.

## Renders

6 per shot (cap), normal + no-overlays counted together.
b03: DIS hard-switch, Farneback hard-switch, band blend, band +
18f point tween (final), plus 2 no-overlays (first superseded).
b07: three shake iterations on the DIS tween, final
Farneback+band+ellipse-wheel, plus 2 no-overlays (first superseded).
One render at a time; process check before each (no other
ffmpeg/build_anim render running).

## Honest self-score (1–5, judged on the final strips + crops)

b03: art fidelity 4 · camera 4 · FX 3 · style 4 · story read 4 ·
subject motion 4. **Snapping remaining? No** — no pose teleports
(pop 1.74, crops clean); residuals: one faint double-exposure
frame at each switch midpoint (~33 ms, reads as smear in motion,
kept off strip samples), and the pointing arm completes its jab
over the two band frames rather than travelling the whole tween.
The lean→stand→point gesture repeats once; the boy's turn (p3)
still reads better in the strip than as motion.

b07: art fidelity 3 · camera 3 · FX 4 · style 4 · story read 4 ·
subject motion 4. **Snapping remaining? No** — chain, wheel and
cloth move continuously (pop 1.67; strip_1s shows the loop opening
into the strike). Residuals: spokes kink slightly at the
pusher-side seam; the 2 px impact jolt is present but subtle at
strip scale; Linh's stride and the guards' recoil still have no
poses to tween between (p4 never arrived in the earlier round), so
only the chain/wheel/cloth carry the action.

## Files

- `runs/tools/motion_gate.py` (pop_score, --pop, --pop-only),
  `runs/tools/test_motion_gate.py` (pop goldens vs r1 copies)
- `runs/ink/tools/build_anim.py` (tween blend, spin_ellipse warp,
  mask hardening, camera_shake, overshoot, smear trail, strip_1s)
- `runs/tools/test_build_anim.py` (tween synthetic test; pilot
  cam_mean bound updated to the brief's 1.0 px cap)
- `runs/ink/shots/b03.v5.config.json`, `b07.v5.config.json`
  (rewritten timelines, cameras, wheel warp)
- `runs/ink/shots/b03.v5.mp4`, `b03.v5_noov.mp4`, `b07.v5.mp4`,
  `b07.v5_noov.mp4`, keyframes, both strips per shot
- `runs/SHOT-TEMPLATE-v5.md` (tween rule, timing rule, camera rule,
  pop gate, failure fixes)
- `runs/_tmp/v5/` scratch: r1 copies, prototypes (`tween_proto*`,
  `proto5–9`, `wheel_proto*`, `minterp_*`, `check_*` crops),
  `pop_probe.py`, `pop_argmax.py`
