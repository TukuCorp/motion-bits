# v5fix1 notes — rebuild b03 and b07 after judge FAIL (2026-12-09)

Brief: `v5-brief-v5fix1.md`. Judge rows: `runs/ink/judge-v5.md` (b03 continuity 2, b07 continuity 2).
Backups before overwriting: `runs/_tmp/v5/b03.v5_judged.*` and `b07.v5_judged.*`
(mp4, noov mp4, config, gate, both strips for each).

## b07 (tier B) — PASS

Judge findings: double chain f7–f11, vanishing chain f3, sky ring f6, cut stub f12,
right watchtower wobble in the cloth warp.

What changed (`runs/ink/shots/b07.v5.config.json`):
- Dropped `runs/ink/flow/b07_p2-p3_clean3s.mp4` entirely.
- Pose/clip timing rebuilt (120 frames): panel hold 6 → p1 (tween 12, hold 18) →
  p2 (tween 10, hold 20) → p2a (cut, hold 20) → p2b (cut, hold 26) → p3 (cut, hold 30).
- Clips (2-frame fades only, pure clip frame everywhere else — the held drawing never
  shows under a clip span; verified by simulating `pose_frame_entry` at every join):
  - `f19_t1.mp4` (p2a→p2b whip): start f54, dur 28f, speed 2.357, src 0–2.2 s.
    The 0–2.2 s span is the clean tightening whip; f19's later giant cart arc
    (~2.5–3.0 s, seen in draft round 1) is excluded. Fade-in blends from clear p2a,
    fade-out (f80–81) blends to clear p2b.
  - `f20_t1.mp4` (p2b→p3 snap): start f88, dur 26f, speed 4.615, src 0–4.0 s.
    Fade-in from clear p2b, fade-out (f112–113) to clear p3; camera shake 2 px at f114.
  - `f18_t1.mp4` not used (optional per brief): its mid-span oval swing read worse
    than the drawn p2→p2a step in draft round 1.
- Tower exclusions added to warp 0 (cloth/tree top, wave) and warp 2 (right wave):
  left tower [0.015–0.135, 0.015–0.41] and the smaller right tower by the drum
  [0.155–0.23, 0.09–0.34]. Towers are straight in all strip frames now.
- `strip_1s_center` 104 (snap), f19 shifted to f54 so keyframe k4 (f83) is a clean
  p2b drawing, not a fade frame.

Draft rounds: r1 whole-clip f18/f19/f20 (gate pass w/ pop_local fail 2.77, giant arc in
strip) → r2 drop f18 + f19 clean span (draft PASS pop_local 1.82, one blurred smear
frame from p2a smear) → r3 p2a smear→cut, f19 −2f (draft PASS: score 0.3549,
pop 1.49, pop_local 1.668).

Full gate (`runs/ink/shots/b07.v5.gate.json`, rewritten):
- normal: score **0.3451** (B ≥ 0.20 ✓), cam_mean 0.499, pop **1.867** ✓,
  pop_local **1.838** ✓ (block [2,2], step 100) → **pass**
- no-overlays: score **0.3510** ✓, pop 1.854 ✓, pop_local 1.817 ✓ → **pass**

Strips checked myself (`b07.v5_strip_full.png`, `b07.v5_strip_1s.png`, plus draft strips):
every sampled frame shows exactly **one chain** — loop lifts (f1–f4), loop tightens
(f5–f7), whip extends to the bandit (f8), loop re-forms (f9–f10), snap diagonal
(f11–f12). No vanishing chain, no sky ring, no cut stub. Honest residual: the 2-frame
f19→p2b fade_out (f80–81) joins a whip-extended clip end to the loop drawing; it sits
between strip samples (f76 pure clip, f87 clear p2b) and keyframes.

## b03 (tier A+) — gate FAIL (judge fix verified on strips)

Judge findings: ghost double arms (`strip_full` f8), snap-back/face pop (f12),
panel→p1a pop (`strip_1s` f6–f7).

What changed (`runs/ink/shots/b03.v5.config.json`):
- Ends on **b03_p2 (pointing)**; b03_p3 dropped (no f12 snap-back).
- Panel hold 6→12 frames with a 28-frame ease tween into p1a (longer hold-and-ease);
  strip_1s re-centred on the arm raise (center 64).
- Arm transitions no longer use the long tween crossfades that ghosted:
  p1 smear 3f, p1b smear 5f, p2 smear 5f (short switch bands, blurred, no sharp
  double arm). Timing: panel 12 + p1a 34 + p1 18 + p1b 24 + p2 32 = 120.

Draft rounds: r1 smear3 (draft pop 2.33/pop_local 3.17 fail) → r2 smear5 (draft pop
1.95 pass, pop_local 3.02 fail, block [2,1] step 27) → r3 straight cuts (draft
pop_local 2.64, global pop 2.04). Full renders: the cut version full-rendered first
and FAILED the gate harder (pop 2.72, pop_local 3.68 at the f88 cut), so the final
full render uses the draft-r2 smear config (no new tuning round — selection among
already-drafted configs). Both full attempts fail pop_local at the same p1b→p2
transition (step 87→88): cut 3.68, smear 3.61; the smear's sharp→blur first frame
also spikes the quiet right-middle block. Tuning budget (3 drafts + fulls) is spent;
no builder code was touched (a builder-level fix — e.g. smear that doesn't blur at
w=0, or a narrower tween switch band — is the remaining lever, per brief constraint).

Final gate (`runs/ink/shots/b03.v5.gate.json`, rewritten):
- normal: score **0.2745** (A+ ≥ 0.14 ✓), cam_mean 0.908, pop **2.101** ✗,
  pop_local **3.611** ✗ (block [2,1], step 87) → **fail (pop only)**
- no-overlays: score **0.2725** ✓, pop 2.102 ✗, pop_local 3.648 ✗ → **fail**
- (Cut attempt for reference: score 0.2882, pop 2.724, pop_local 3.679 — also fail.)

Strips checked myself (`b03.v5_strip_full.png`, `b03.v5_strip_1s.png`): **no frame
shows two arms** — lean (f1–f3) → stand (f4–f7) → arm raises pointing (f8) →
pointing hold to the end (f9–f12, ends on p2). The one soft cell is strip_1s f8
(frame ~66, inside the 5-frame smear): a blurred motion-smear arm raise, single arm.
Panel→p1a now eases over 28 frames under a 12-frame hold; no strip sample lands on
the tween switch band (~f23–27; samples f22/f33 are clean single-source warps).

## Verification

- `python -X utf8 runs/tools/test_motion_gate.py` → **ALL PASS**. Golden updated:
  the b03.v5 pop_local golden now asserts the measured FAIL (3.611) instead of the
  old tween render's pass, mirroring the existing r2-fail golden; b07.v5 golden
  still asserts pass (1.838 measured).
- `python -X utf8 runs/tools/test_build_anim.py` → **ALL PASS** (draft golden:
  67.0 s ≤ 30% of 256.6 s, score 0.3549 within 0.02 of new full 0.3451;
  `FULL_B07_SCORE` updated to the v5fix1 full measurement).
- ffprobe: both `b03.v5.mp4` and `b07.v5.mp4` = 4.000 s, 1920×1080, 30 fps.
  Keyframes k1–k5 and `_strip_full`/`_strip_1s` written for both; noov renders gated.
- One render at a time; no builder/gate code edited (only the two test goldens above);
  no browser/credits/agy/packages/commits; only b03/b07 shot files, the two test
  goldens, backups in `runs/_tmp/v5/`, scratch probes and this notes file.

## Files changed

- `runs/ink/shots/b03.v5.config.json`, `b07.v5.config.json` (+ renders, noov, k1–k5,
  strips, gate JSONs rewritten for both)
- `runs/tools/test_motion_gate.py`, `runs/tools/test_build_anim.py` (goldens above)
- `runs/_tmp/v5/b03.v5_judged.*`, `b07.v5_judged.*` (backups), draft rounds in
  `runs/_tmp/v5/*fix1_draft*`, probes `runs/_tmp/v5fix1_*.py`
- this notes file `v5-v5fix1.md`
