# SHOT-TEMPLATE-v5 — build one animated ink shot (poses + warps + gate)

> v5 keeps the v4 INTACT PANEL RULE (`runs/SHOT-TEMPLATE.md`): every frame
> is panel/pose/plate pixels + warps + overlays. Nothing is redrawn in
> code, no polygon cutouts of the panel. Subject motion now comes from
> (a) extra full-panel pose drawings, (b) local remap warps inside
> feathered masks, (c) overlays, (d) ink-bleed transitions, and
> (e) depth plates on wide shots only. Camera holds still (or nearly)
> during subject action (DEC-003).

Builder: `runs/ink/tools/build_anim.py` (imports the primitive helpers
from `build_shot.py` — `poly_mask`, `feather`, `mist_band`,
`mist_puff_layer`, `radial_sprite`, `paste_add`, `smoothstep`,
`ease_in_out`; the frame loop is re-implemented around them because
`build_shot.build` is monolithic and poses/warps must enter pre-camera).
Tests: `python -X utf8 runs/tools/test_build_anim.py` (plain asserts).
Gate: `runs/tools/motion_gate.py` (thresholds A 0.10, A+ 0.14, B 0.20, C 0.06)
**plus the pop check** (below): motion + no-overlays + pop must all pass.

## Pose check (do this first, per pose)

```
python -X utf8 runs/tools/pose_check.py panels/ink/<beat>.png panels/ink/poses/<beat>_p<n>.png --json
```

ok = background SSIM >= 0.80 and 2% <= changed_frac <= 35% (changed =
max-channel diff > 18). Drop poses that fail — a drifted pose pop is
worse than no pose; fall back to warps for that motion. Also eyeball
every kept pose full-size: identity, line weight and framing must match
the panel (the image model sometimes re-crops slightly).

## Pose registration (mandatory, automatic in the builder)

Before use, every pose is aligned to its panel by `register_pose` in
build_anim.py: ORB matches restricted to the unchanged region
(panel points with |panel − pose| <= 18, the pose_check criterion;
fallback to all matches if too few survive), `cv2.findHomography`
RANSAC, guardrails against wild fits, then `warpPerspective` onto the
panel grid. Each render logs per pose: inliers, mean reprojection
residual (px), max corner displacement (px), and background mean abs
diff before→after on a fixed mask. Read those lines before trusting a
render: residual should be ~<1 px; a large corner displacement means
the edit came back re-framed and registration just saved the shot.
Opt out only with a stated reason (`"register_poses": false` in the
shot config, `"register": false` on one pose). Note registration fixes
global framing only — subject details the model redrew differently
(spoke angles, cage bars) still jitter; smear/cut transitions hide
that better than dissolves. Golden tests:
`test_register_pose_b07p1` (aligned bg MAD drops vs unaligned) and
`test_register_pose_synthetic_shift` (known translation recovered).

## Pose prompt pattern (for the image lane)

"Edit this exact image (attach panels/ink/<beat>.png). Keep the
composition, camera, background, line weight, ink texture and every
character identical; change only <ONE pose delta>. Output at 2K if the
tool allows." Save to `panels/ink/poses/<beat>_p<n>.png` at panel size
(upscale with lanczos if needed). One object per edit; never ask for an
isolated character (agy redraws those; faces drift).

## Config schema (additions to the v4 config)

Copy `runs/ink/shots/b06.config.json` shape; set `"intact_panel": true`,
width 1920, height 1080, fps 30, duration from beats.json. Add:

- `"panel_hold_frames"`: frames the base panel shows before pose 1
  (default 30 when poses exist).
- `"poses"`: `[{"img": "panels/ink/poses/b07_p1.png", "hold_frames": 22,
  "blend": "tween|smear|cut|dissolve", "tween_frames": 16,
  "overshoot": 0.04, "smear_trail": false}]`. The blend describes
  the transition INTO that pose. Holds should sum (+ panel hold)
  to duration*fps; past the end the last pose holds.
  **Tween rule (v5tween): character pose changes use `tween` —
  smoothed-Farneback flow morph inside the changed-subject mask
  (diff>32, opened/closed, large components only, dilated+feathered;
  plain crossfade outside the mask keeps the background crisp).
  Sequential single-source warps (prev pose warped toward next below
  the midpoint, next warped back above it) with a narrow 0.46–0.54
  blend band at the switch: a hard switch steps an occluded limb in
  one frame (pop 2.43 measured on b03's pointing arm), the band
  splits it over two frames at the cost of one faint double-exposure
  frame at w=0.5. Blending both warps across the whole transition
  ghosts double heads/torsos (proto2); unsmoothed DIS melts faces
  (proto5); forward splatting cannot paint occluded limbs neither
  flow tracks (proto8). `tween_frames` default 8 (code), 11–22 in
  practice; shot-level default `"tween_frames"` in cfg applies when a
  pose omits it. `"smear_trail": true` adds directional motion blur
  inside the mask peaking mid-tween (b07 chain tip on its fastest
  tween). Dissolves remain only for slow FX morphs, never poses.**
  **Timing rule (v5tween): ease slow-in/slow-out on every transition
  (`ease_in_out`); pure holds after a tween 6–14 frames max
  (hold_frames includes the tween window); `"overshoot"` 0.02–0.05
  on fast moves adds a 2–3 px settle past the target over the last
  quarter of the tween, back to exact pose at its end; secondary
  warps run continuously through holds so no frame is ever frozen.
  Repeat pose entries (same img again) to fill the shot with motion
  instead of long holds — b03 points twice, b07 whips twice.**
  Shift hold/tween boundaries so strip samples and keyframe fractions
  (8/30/50/70/92%) do not land on the transition midpoint ghost frame
  (b03 point tween 18f puts its midpoint at frame 44, samples at
  32/43/54 miss it).
- `"warps"`: `[{"mask": [[x,y],...], "kind": "sway|wave|rotate|breathe|spin_ellipse",
  "amp_px": 10, "hz": 1.0, "pivot": [x,y], "phase": 0, "feather": 0.02,
  "exclude": [[[x,y],...]]}]` (normalized coords). Masks go on cloth,
  hair, smoke, water, foliage, tarps, chains, wheels — NEVER faces;
  use "exclude" polygons over faces near a mask and check face crops.
  sway = sinusoidal translation; wave = translation with phase travelling
  along the mask (axis x displacement default, "waves" = cycles across
  the mask); breathe = scale about pivot (rim displacement = amp_px);
  rotate = rotation about pivot (angle from "amp_deg" or amp_px/radius;
  optional "spin_deg_per_sec" for continuous rotation). "feather_px"
  overrides the "feather" frame-width fraction.
- `"bleed"`: `{"to": "panels/ink/b04.png", "start": 3.4, "dur": 0.6,
  "seed": 5}` — ink-morph into the next panel inside the shot.
- `"plate"`: `{"img": "panels/ink/plates/b06_bg.png", "parallax": 0.4,
  "threshold": 18, "dilate_px": 6, "feather_px": 12}` — wide shots only:
  the panel (or each pose) is matted over the clean plate by
  |panel − plate| > threshold, dilated and feathered; the plate shifts
  by parallax × the panel shift. Requires `"parallax"` non-zero and
  panel depth 1.0 (default when a plate is present). Check subject
  edges at 200% in 3 keyframes for halos before trusting it.

**Camera rule (v5tween): a slow motivated push replaces the locked
frame — b03 zoom 1.10→1.18 toward the Linh/teacher line (centre
0.47→0.52), b07 low push 1.06→1.14 — but the camera stays secondary:
gate `cam_mean <= 1.0` px (b03 measures 0.93, near the cap; a wider
push fails it). Impact hits use `"camera_shake": [{"at_frame": N,
"frames": 4, "amp_px": 2.0, "dx": 1.0, "dy": 0.6}]` — a smooth
sine-bump jolt in one direction and back. Alternating-sign offsets
blow the pop gate (steps of 20–25 gray measured at 7 px amp; keep
amp_px ≤ 2). Centre must stay inside the clamp
`0.5/zoom <= centre <= 1 − 0.5/zoom`.**

## Render + strip

```
python -X utf8 runs/ink/tools/build_anim.py --config runs/ink/shots/<beat>.v5.config.json \
    --out runs/ink/shots/<beat>.v5.mp4 --keyframes runs/ink/shots \
    --keyframe-prefix <beat>.v5 --strip runs/ink/shots/<beat>.v5_strip_full.png \
    --strip-1s runs/ink/shots/<beat>.v5_strip_1s.png
```

One render at a time (check no other ffmpeg render is running). Writes
the mp4 (4.0 s, 1920×1080, 30 fps), 5 keyframes at 8/30/50/70/92%, and
**two** 4×3 strips: `_strip_full` (12 frames evenly over the shot) and
`_strip_1s` (12 frames at 12 fps over the 1 s around the main
transition, centre from `"strip_1s_center"` in cfg). Look at both
strips, every keyframe, and mid-transition crops (faces, hands,
wheels) before claiming anything — thumbs hide melt and swirl.

## Gate (both renders + pop, mandatory)

```
python -X utf8 runs/tools/motion_gate.py runs/ink/shots/<beat>.v5.mp4 --tier <A|A+|B|C> --pop --json
python -X utf8 runs/ink/tools/build_anim.py --config ... --out runs/ink/shots/<beat>.v5_noov.mp4 --no-overlays
python -X utf8 runs/tools/motion_gate.py runs/ink/shots/<beat>.v5_noov.mp4 --tier <tier> --pop --json
python -X utf8 runs/tools/motion_gate.py runs/ink/shots/<beat>.v5.mp4 --pop-only --json
```

Pass = normal score >= tier threshold AND --no-overlays score >= 60% of
threshold (proves the panel itself moves, not just mist) AND
`pop_score <= POP_THRESHOLD` on the normal render.

**Pop gate (v5tween): `pop_score(video)` = largest single-step mean
abs gray diff at full 30 fps (480 px wide, steps > 40 ignored as hard
cuts) / median step diff, denominator floored at 1.0 gray level.
Constant tuned once on the r1 evidence: raw ratios were b03 5.49,
b07 2.74 (continuous warps inflate the median, so the brief's initial
6 would never fire), still 49.6 of pure codec noise at near-zero
median; threshold is now 2.0 — both r1 pilots fail it, a still passes
(0.07), and a tweened transition must keep its peak step within 2×
the shot's normal step. Golden tests in `test_motion_gate.py` run
against the saved r1 copies in `runs/_tmp/v5/`.** Iterate
<= 6 renders per shot (count normal + no-overlays together); keep the
best and say so honestly if it fails.

## Failure fixes found on the pilots

- Gate score huge but strip looks melty (b03 r1: score 0.35): the broad
  bottom "fog" wave was bending desk legs. Spend the margin — amp 12→8,
  hz 1.0→0.9 kept score 0.27 with clean stills. Aim gate ~1.5–2×
  threshold, not maximum.
- Dissolve ghosts: an 8-frame dissolve between poses with big limb
  movement double-exposes in strip thumbs. 6 frames max for acting
  beats; smear (3-frame blurred) for fast action.
- Pose pop at a transition (fix round): two causes, different fixes.
  (a) Global re-framing by the image model → pose registration (ORB +
  homography, logged residual) before use. (b) Dissolve double-exposure
  of heads/limbs → cut (or ≤2-frame smear) for character pose changes;
  dissolve only for slow FX. b03 strip frame 3 showed two Linh heads
  under a 6-frame dissolve; with cut the strip is clean.
- Warp on a face reads as melting: hair/cloth masks sit next to faces —
  add "exclude" polygons over every face inside feather reach, and crop
  faces at 100% from k2/k5 before scoring.
- Pose framing drift: image edits can come back slightly re-cropped.
  pose_check ssim_bg catches gross drift (reject those poses); the
  builder's registration aligns the rest and logs the residual —
  eyeball the strip anyway, since a few pixels of framing error ghost
  the whole frame under a dissolve (another reason character poses
  cut instead of dissolve).
- Wheel rotate: oscillate (±7°) instead of continuous spin unless the
  wheel is meant to roll — continuous remap rotation smears spokes
  through the ground contact patch. Generate ellipse mask points
  programmatically (24-gon), pivot at the hub.
- Mist overlays fool the gate: always gate the --no-overlays render.
- Pop spikes diagnose by argmax step (`runs/_tmp/v5/pop_argmax.py`):
  b07's spike sat exactly on the impact-shake frames (alternating
  offsets step the whole frame); a sine-bump jolt at amp 2 px passes.
  b03's spike sat on the tween source switch (occluded pointing arm);
  the 0.46–0.54 blend band splits it (2.43 → 1.74).
- Tween flow choice is per-pair visible only in crops: DIS melted
  b03's pointing face and ghosted the background boy; smoothed
  Farneback (sigma 6 at 960 px, scaled) is clean on rise/point/chain.
  Blending both warps across a transition ghosts whole torsos;
  forward splatting cannot paint limbs neither flow tracks.
- Wheel spokes: circular rotation inside an elliptical wheel mask
  vortex-smears at large angles and orbits the pusher's hand into the
  wheel. Use kind `spin_ellipse` (rotation in ellipse-normalized
  coords), oscillating ±12° at 0.5 Hz on an inner-disc mask (0.62×
  rim ellipse) with `"harden": true` (kills feather tails that drag
  faces/legs) and an exclude over the pusher's side of the disc.
  Spokes still kink slightly at the exclude seam — acceptable at
  strip scale, noted honestly.
- RIFE (rife-ncnn-vulkan) was dropped before downloading: every
  Windows release asset is 279–411 MB, over the 200 MB cap. The
  flow-morph tween above is the shipped method.

## Self-score (per shot, in <beat>.v5.md)

1–5 on: art fidelity · camera · FX · style · story read · subject
motion (judged on the strip). Pass = gate pass; report scores honestly.
