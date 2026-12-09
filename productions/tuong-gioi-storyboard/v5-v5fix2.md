# v5fix2 notes (brief v5-brief-v5fix2.md, 2026-12-09)

Rebuilds of b02, b06, b08 after judge-v5 FAILs. Judged renders/configs copied
first to `runs/_tmp/v5/<beat>.v5_judged.*` (mp4, noov, config, gate, k1–k5,
both strips). One render at a time. No builder files edited
(`build_anim.py`, `clip_player.py`, `anim_outputs.py`, `motion_gate.py`
untouched); only the three shot configs/renders/gate JSONs changed, plus
scratch scripts under `runs/_tmp/v5/`.

Discrepancy found: brief says f35/f36 are 1280×720; ffprobe shows both
**640×360, 24 fps, 4.032 s**. `clip_player` lanczos-upscales to 1920×1080
and registers the first frame to the panel (f35: corner disp 17.5 px at
draft scale, bg MAD 11.674→4.748; f36: 17.4 px, 7.832→3.937). Both clips
checked on 12-frame strips before splicing: f35 turtle lowers head and
Linh reaches throughout, clean; f36 both walkers alternate steps and
lantern swings throughout, clean.

## b02 (tier A, 5.0 s = 150f) — judge: frozen f1–f11, ghost-double arm f9–f11

Fix per finding parts: (1) motion in first second, (2) grandmother gesture
early, (3) princess chain spread over slot with no two-arm crossfade,
(4) lamp flicker.

- Final sequence (holds include tween windows): panel 4f →
  `b02_g1` tween12/hold18 (f4–21: grandmother hands spread, lamp flame
  grows tall/orange) → `b02_p1` tween10/hold16 (f22–37) → `b02_p1a`
  tween12/hold18 (f38–55) → `b02_p2` tween10/hold22 (f56–77) →
  `b02_p1a` tween10/hold16 → `b02_p2` tween10/hold16 →
  `b02_p1a` tween10/hold16 → `b02_p2` tween10/hold24 (ends raised).
  The p1a↔p2 repeats fill the back half with the same raised-hand
  puppet gesture instead of a long final hold (template repeat rule).
  Honest note: `b02_g1` is a full-panel drawing, so g1→p1 returns the
  grandmother's hands to the panel pose as the princess starts moving;
  it reads as one gesture cycle, not a freeze.
- Lamp flicker warp added: `breathe` amp 3 px, hz 2.6 on the lamp
  glass/flame mask [[0.537,0.600]…[0.534,0.700]], pivot at flame base.
  Net/lamp sway warps and mist from the judged config kept.
- Draft rounds (3 used): r1 (tween14–16, princess raised ~2.7 s) passed
  gate/pop but the raise still landed late on the strip; r2 replaced
  princess steps with smear-2 — draft strip showed whole-frame blur
  frames and pop_local **2.443 FAIL** (block [2,2], step 15 at the
  p1→p1a step); r3 (final) all princess steps as short tweens
  (10–12f, builder's 0.42–0.58 switch band = ~1 faint frame).
  Boundaries were checked against strip/keyframe sample frames so
  samples land outside the band frames.
- pose_check vs panel: b02_p1a ssim 0.972 changed 2.38% ok; b02_g1
  ssim 0.974 changed 2.43% ok.
- Gate (full): normal **0.2020** (A ≥ 0.10), cam 0.844, pop 1.475,
  pop_local 1.520 PASS; no-overlays **0.2059** (≥ 0.06), pop 1.484,
  pop_local 1.523 PASS. Overall pass.
- Looked at `_strip_full`, `_strip_1s`, k1, k3: lamp flame grows in
  f2 (~0.5 s), princess arm down→half-raised→raised across f5–f6,
  raised with varying height after; **no two arms in any strip frame**;
  grandmother/child faces clean in k1/k3.

## b06 (tier A+, 4.0 s = 120f) — judge: frozen f1–f9, head-lower/reach late

- Final: panel hold 6 → `b06_p1` tween18/hold36 (f6–41, motion inside
  first second) → clip `f35_t1` **start 0.9 s, dur 2.5 s, speed 1.4,
  src_start 0.2** (src 0.2–3.7 s: turtle lowers shell into Linh's
  hands), fade_in 3 / fade_out 6 to underlying `b06_p1b` (cut entry at
  f42, hidden under the clip; pose_img_at(clip end) = p1b, so no held
  drawing shows through the fades). Ends on p1b hold with warps/glows.
  Dropped `b06_p2` (its head-up pose would reverse the handoff).
- pose_check: b06_p1b vs panel ssim 0.987, changed 8.84%, ok.
- Eye-glow correction (draft round 2): first full render's k5 showed
  the central elder's glow core sitting ~40 px above the lowered eye.
  Measured teal-eye centroids: p1 main (0.485,0.329) far (0.407,0.335);
  p1b main (0.470,0.421) far (0.393,0.425). Central glow sprites moved
  to (0.478,0.398) / (0.400,0.402), peak_alpha 1.0→0.85; shell accent
  glow peak 0.13→0.09 (shell moves in clip). Draft2 crop verified glow
  centred on both eyes at end frame. Honest cost: b06 was fully
  rendered twice (normal + noov each); the flaw was only visible at
  full-res k5, not in the 960-px draft sheet.
- Gate (full, final config): normal **0.2078** (A+ ≥ 0.14), cam 0.881,
  pop 1.455, pop_local 1.661 PASS; no-overlays **0.2275** (≥ 0.084),
  pop 1.437, pop_local 1.762 PASS. Overall pass.
- Looked at both strips + k2 + final k5: turtle head lowers
  progressively from f5 onward, Linh's hands meet the shell in the
  last frames; no frozen first half; glow on the eyes in k5.

## b08 (tier A, 4.0 s = 120f) — judge: frozen mid-stride, moon rim dented k4–k5

- Final: panel hold 108 with clip `f36_t1` **start 0.2 s, dur 3.4 s,
  speed 1.15, src_start 0.0** (src 0–3.91 s, both walkers alternate
  steps, lantern swings), fade_in 2 (panel→clip frame 0, same
  composition) / fade_out 8 to `b08_s1` (cut entry at f108; underlying
  pose before that is the panel, so no mid-tween drawing shows under
  the fades). Walk occupies f6–107 — most of the slot.
- Moon mask: disc measured on the panel (bright-blob bbox norm
  x 0.586–0.842, y 0.085–0.561, centre (0.714,0.323)). A 24-gon ellipse
  exclude centred (0.714,0.323) rx 0.160 ry 0.292 (margin > warp
  feather) added to warps 1–3 (top roots sway, hanging-root sway,
  bottom wave) — warps run after clips, so this also protects the
  clip's moon. pose_check: b08_s1 vs panel ssim 0.981, changed 3.07%, ok.
- Gate (full): normal **0.4588** (A ≥ 0.10), cam 0.874, pop 1.487,
  pop_local 1.753 PASS; no-overlays **0.4667** (≥ 0.06), pop 1.452,
  pop_local 1.745 PASS. Overall pass.
- Looked at both strips + k4 + k5: alternating steps and lantern swing
  in every strip frame from f1; **moon rim round in all frames**
  including k4/k5 (no dent at the left/top rim where the judged
  render warped).

## Verification

- ffprobe: b02/b06/b08 `.v5.mp4` and `.v5_noov.mp4` all 1920×1080,
  30 fps, durations 5.000 / 4.000 / 4.000 s.
- Gate JSONs rewritten: `runs/ink/shots/b02.v5.gate.json`,
  `b06.v5.gate.json`, `b08.v5.gate.json` (normal + no_overlays +
  overall_pass=true for all three).
- `python -X utf8 runs/tools/test_motion_gate.py` → **ALL PASS** (exit 0)
- `python -X utf8 runs/tools/test_build_anim.py` → **ALL PASS** (exit 0)
- Draft rounds used: b02 3/3, b06 2/3, b08 1/3. Full renders: b02 ×1,
  b06 ×2 (see eye-glow note), b08 ×1, each + 1 no-overlays render.
  One render at a time throughout.
- No browser, credits, agy, packages, or git commits. No other shots
  touched.

## Files changed

- `runs/ink/shots/b02.v5.config.json`, `b06.v5.config.json`,
  `b08.v5.config.json` (+ renders, noov, k1–k5, strips, gate JSONs)
- `runs/_tmp/v5/<beat>.v5_judged.*` copies, draft renders and scratch
  scripts under `runs/_tmp/v5/`
- this notes file
