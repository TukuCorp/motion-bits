# v5shotb notes: in-house tween shots b02, b04, b06, b08, b10, b12

Date: 2026-12-09. Lane: v5shotb. All six shots fully in-house (no Flow clips):
`panel -> p1 (-> p2)` consecutive-drawings tweens (blend `tween`, ease-in-out,
overshoot 0.02) plus template warps/camera/mist from each beat's v4 config.
Long tweens (45–80 f) carry most of each shot; warps run continuously through
holds. Pose registration left on (builder default). No builder/gate files edited.

Pose check (all ok, background SSIM >= 0.80, changed 2–35%):
b02_p1 0.880/12.1%, b02_p2 0.972/2.6%, b04_p1 0.936/6.3%, b06_p1 0.975/10.7%,
b06_p2 0.988/4.2%, b08_p1 0.967/6.5%, b10_p1 0.988/2.2%, b10_p2 0.987/2.6%,
b12_p1 0.984/2.1% (vs panel). Consecutive changed fractions: b02 p1->p2 12.6%,
b06 p1->p2 10.9% (above the ~6% DEC-004 guide; long 45–55 f tweens spread them,
pop_local still passes); others <= 6.5%.

Draft rounds: b02/b04/b06 passed round 1. b08 (0.092 < A 0.10), b10 (0.100 <
A+ 0.14) and b12 (0.000 < C 0.06) failed round 1 and passed round 2 after
raising warp amp/hz and adding a mid-mist wave (b10/b12) and a left-trunk sway
(b08). No round 3 needed. Warp masks avoid faces and turtle eyes (moon-lady
disc and Linh/Cuoi heads excluded in b08; Linh head and turtle eye excluded
in b10; turtle eyes excluded in b06). b06's old pilot config was not reused:
its plate file `panels/ink/plates/b06_bg.png` does not exist, so the v5 b06
was rebuilt plate-free from the v4 config (eye glows kept).

Full renders: one per shot to `runs/ink/shots/<beat>.v5.mp4` plus
`<beat>.v5_noov.mp4`, k1–k5 and both strips, exactly as b03/b07. Gate JSON in
`runs/ink/shots/<beat>.v5.gate.json` (`normal` + `no_overlays`).

| beat | source (drawings) | tier | score | cam_mean | pop | pop_local | pass | rounds | what still looks wrong (strip frame) |
|---|---|---|---|---|---|---|---|---|---|
| b02 | panel -> b02_p1 -> b02_p2 (tweens 55f/55f) | A | 0.1902 | 0.871 | 1.462 | 1.507 | yes (noov 0.2000) | 1 | Princess arm raise only reads in the last strip frames (`_strip_full` frame 12); king shadow shift is small. Net-cloth sway subtle at strip scale. |
| b04 | panel -> b04_p1 (tween 70f) | A | 0.2137 | 0.979 | 1.428 | 1.515 | yes (noov 0.2137) | 1 | Bow is very subtle (head lower only by the last frames); cam_mean 0.979 is just under the 1.0 guidance cap. |
| b06 | panel -> b06_p1 -> b06_p2 (tweens 45f/45f) | A+ | 0.2020 | 0.880 | 1.429 | 1.660 | yes (noov 0.2255) | 1 | Linh is tiny, so tiptoe/reach reads weakly in strip frames 9–12; turtle head lift is subtle and the eye-glow ignite carries the beat. |
| b08 | panel -> b08_p1 (tween 70f) | A | 0.4490 | 0.936 | 1.555 | 1.447 | yes (noov 0.4510) | 2 | Score is 4.5x threshold (warp-heavy after round 2); foliage/root sway is strong but faces checked intact at 100% crop. Moon lady drift reads well. |
| b10 | panel -> b10_p1 -> b10_p2 (tweens 55f/55f) | A+ | 0.3922 | 1.114 | 1.513 | 1.531 | yes (noov 0.3961) | 2 | cam_mean 1.114 exceeds the template's <=1.0 camera guidance (large root/mist warps contaminate the camera fit; the actual push is only 1.05->1.13 over 6 s). Turtle eye opening + gold glow only clearly visible in the final strip frames, and small. |
| b12 | panel -> b12_p1 (tween 80f) | C | 0.1706 | 0.334 | 1.593 | 1.490 | yes (noov 0.1863) | 2 | Sprout growth/second leaf is tiny at the bottom edge and only reads in the last strip frames; most measured motion is mist/foliage warp (kept calm: amp <= 10, no subject warp near the sprout). |

Gate pass = normal score >= tier threshold AND no-overlays >= 60% of threshold
AND pop <= 2.0 (all six also pass pop_local <= 2.0 on the normal render).

ffprobe (all 1920x1080, 30/1 fps): b02 5.000 s, b04 4.000 s, b06 4.000 s,
b08 4.000 s, b10 6.000 s, b12 5.000 s. Durations match beats.json slots.

Tests (2026-12-09, after all renders):
`python -X utf8 runs/tools/test_motion_gate.py` -> ALL PASS (exit 0)
`python -X utf8 runs/tools/test_build_anim.py` -> ALL PASS (exit 0)

## Last action

Run the brief's report-back command after this file:
`hc send t1d6 "v5shotb finished: 6/6 shots pass, failing none, tests PASS, notes v5-v5shotb.md"`
