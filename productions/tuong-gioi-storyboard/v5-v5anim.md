# v5anim report — PHASE-02 animation builder + pilots (2026-12-09, incl. fix round)

Builder: `runs/ink/tools/build_anim.py` (imports helpers from
`build_shot.py`; loop re-implemented around them, see SHOT-TEMPLATE-v5).
Pose checker: `runs/tools/pose_check.py`. Tests:
`runs/tools/test_build_anim.py` — red first (module missing), now all
pass including the pilot gate goldens and the registration goldens
(re-run at the end, exit 0). `runs/tools/motion_gate.py`'s own test
also passes.

Features: poses with hold_frames + blend cut|smear|dissolve, **pose
registration** (ORB + RANSAC homography on the unchanged region,
warpPerspective onto the panel grid, residual logged per pose),
warps sway|wave|rotate|breathe in feathered masks with face-exclusion
polygons, ink bleed, depth plate, --no-overlays, 5 keyframes + 4×3
strip PNG.

Fix round (caller-reported pops):
1. **Pose registration added** (`register_pose`): ORB matches filtered
   to the unchanged region (|panel−pose| <= 18 at the panel point),
   `cv2.findHomography` RANSAC, wild-fit rejection, warp to panel grid;
   logs inliers / residual px / corner displacement / background MAD
   before→after. Golden tests: `test_register_pose_b07p1` (aligned bg
   MAD 3.061→2.958, inliers 686, residual 0.51px) and a synthetic
   10,−6px shift recovered exactly (corner disp 11.7px, MAD 35.97→0.01).
   Honest measurement note: for b07_p1 the *global* framing was
   already aligned — corner displacement 0.5px, phase correlation and
   ECC agree <1px in every region. The visible pop is redraw jitter in
   subject details (spoke angles, cage bars, guard limbs redrawn per
   pose), which no global homography can remove; registration +
   smear transitions mitigate it, and the strip no longer shows a
   framing jump between panel and p1 thumbs.
2. **Blend rule**: character pose changes now use cut (b03) or smear
   (b07 action); dissolve reserved for slow FX morphs. b03's 6-frame
   dissolves showed two Linh heads in strip frame 3; with cut the new
   strip is clean.

## b03 Literature class — tier A+ (renders total: 3 normal + 2 no-overlays incl. fix round)

Poses used (pose_check vs panel, all ok, eyeballed full-size):
- b03_p1 (Linh stands tall): ssim_bg 0.947, changed 0.134, ok
- b03_p2 (points at teacher): ssim_bg 0.950, changed 0.078, ok
- b03_p3 (boy turns, surprised): ssim_bg 0.951, changed 0.069, ok
Dropped: none. Sequence panel(18f) → p1(30) → p2(36) → p3(36), all
**cut** transitions (fix round; was dissolve 6f). Registration logs:
p1 residual 0.24px corner 0.3px MAD 3.945→3.864; p2 0.11px; p3 0.11px
(b03 poses were already aligned; registration is near-identity there,
as expected). Warps: hair sway + shirt sway + bag sway (face
excluded), teacher dress sway, bottom fog wave. Camera static zoom
1.15 (DEC-003).

Gate, normal render (fix-round render):
```json
{"video": "runs/ink/shots/b03.v5.mp4", "tier": "A+", "score": 0.2686, "threshold": 0.14, "pass": true, "cam_mean": 0.120}
```
Gate, --no-overlays render:
```json
{"video": "runs/ink/shots/b03.v5_noov.mp4", "tier": "A+", "score": 0.2706, "threshold": 0.14, "pass": true, "cam_mean": 0.130}
```
History: r1 (wave amp 12, dissolve 8) scored 0.351 but desks wobbled;
r2 (amp 8, dissolve 6) 0.267 with clean stills but a dissolve ghost in
one strip thumb; fix round (cut + registration) 0.269, strip clean,
no double heads. Panel motion is not the camera (cam 0.120px) and not
the overlays (noov ≈ normal score).

Self-score (1–5): art fidelity 4 · camera 4 · FX 4 · style 5 ·
story read 5 · subject motion 4. Strip reads lean → stand → point →
boy reacts without sound. Cut transitions are abrupt by design
(acting beat), noted honestly.

## b07 Gold-money mine — tier B (renders total: 4 normal + 2 no-overlays incl. fix round)

Poses used (pose_check vs panel, all ok, eyeballed):
- b07_p1 (chain slack; earlier probe edit, copied/resized exactly as
  gen_poses.py does): ssim_bg 0.969, changed 0.140, ok
- b07_p2 (chain high arc): ssim_bg 0.964, changed 0.163, ok
- b07_p3 (chain taut strike): ssim_bg 0.966, changed 0.156, ok
Dropped: none of those present. b07_p4 (guard recoil) never arrived —
agy image quota exhausted (caller confirmed it will not arrive this
session); the shot ends on the taut-chain pose instead of the recoil.
Sequence panel(14f) → p1(24) → p2(24) → p3(58), smear transitions
(holds shifted so keyframes miss smear windows). Registration logs:
p1 residual 0.51px corner 0.5px MAD 3.061→2.958 (686 inliers);
p2 0.68px / 0.6px / 3.356→3.128; p3 0.69px / 1.1px / 3.315→3.035.
Warps: tarp wave, wheel rotate (±3°, face excluded), chain-region
wave (guard faces excluded), hair sway, ground dust wave. Camera
slight push 1.08→1.12.

Gate, normal render (fix-round render):
```json
{"video": "runs/ink/shots/b07.v5.mp4", "tier": "B", "score": 0.2725, "threshold": 0.2, "pass": true, "cam_mean": 0.346}
```
Gate, --no-overlays render:
```json
{"video": "runs/ink/shots/b07.v5_noov.mp4", "tier": "B", "score": 0.2824, "threshold": 0.2, "pass": true, "cam_mean": 0.348}
```
History: r1 (wheel ±7°, chain amp 14) scored 0.478 but bent the wheel
rim; r2 tuned warps down (0.275) but k3 landed on a smear frame; r3
shifted holds (0.273, sharp k3); fix round (registration + same
timing) 0.273 / 0.282 — scores unchanged because registration is
near-identity on these poses, which is itself the honest finding
(see fix-round note 1). No-overlays ≈ normal: motion is in the panel.

Self-score (1–5): art fidelity 3 · camera 4 · FX 4 · style 4 ·
story read 4 · subject motion 5. Strict points: wheel rim still
slightly wavy at 200% under the rotate warp; smear frames blurry by
design; residual redraw jitter in spokes/cage between poses remains
(smaller than the framing pop reported, not zero).

## b06 depth-plate trial (TASK-02-07) — SKIPPED per caller

Halo verdict for the report-back line: **fail** = trial not run/passed.
Caller confirmed the plates will not arrive this session (agy image
quota exhausted), and instructed to skip them. Not "halos observed".
Ready whenever a plate exists: `runs/ink/shots/b06.v5.config.json`
(v4 b06 camera/overlays + plate parallax 0.4, threshold 18, dilate 6,
feather 12) and the plate code path is smoke-tested on synthetic
plates (runs/_tmp/v5/smoke_plate.py, rc 0) — that proves compositing
runs, NOT halo quality. The 200% edge-crop check on the real plate
still needs doing before plates are trusted.

## Files

- runs/ink/tools/build_anim.py (warps/poses/bleed/plate/registration), runs/tools/pose_check.py, runs/tools/test_build_anim.py
- runs/ink/shots/b03.v5.config.json, b03.v5.mp4, b03.v5_noov.mp4, b03.v5_k1..k5.png, b03.v5_strip.png
- runs/ink/shots/b07.v5.config.json, b07.v5.mp4, b07.v5_noov.mp4, b07.v5_k1..k5.png, b07.v5_strip.png
- runs/ink/shots/b06.v5.config.json (ready, unrendered — plate skipped)
- runs/SHOT-TEMPLATE-v5.md (registration + blend rules added)

Done-when check: test_build_anim.py exits 0 (registration goldens +
pilot gate goldens, re-run after fix renders); b03.v5 and b07.v5 exist
at 1920×1080/30fps/4.0s (ffprobe verified, 120 frames) with strips;
gate results recorded above for both shots, normal + --no-overlays.
