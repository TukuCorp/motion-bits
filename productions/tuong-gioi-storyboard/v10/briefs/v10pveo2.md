# Brief v10pveo2: pilot Veo 3.1 Lite take for v10 beat b11 (cap 10 cr this run, 20 cr total pilot)

Project root: `C:/Users/tukum/Downloads/motion-bits`
Approved keyframes (input): `productions/tuong-gioi-storyboard/v10/pilot/frames/b11_start.png`, `b11_end.png`
Proven driver (already adapted and tested on b06): `productions/tuong-gioi-storyboard/v10/pilot/lanes/v10pveo/` (`flow_v10_drive.js`, `lane.py`, `NOTES.md`). Copy or run from `productions/tuong-gioi-storyboard/v10/pilot/lanes/v10pveo2/`.

## Goal
Shoot 1 Veo 3.1 **Lite** frames-to-video take (8 s, 720p, 10 credits) for `b11` (start then end frame, verify `ingredients=2`, NO `@Linh` token). Save to `productions/tuong-gioi-storyboard/v10/pilot/takes/b11.mp4`.
Prompt (paste verbatim):
"Keep the exact painterly matte-painting look of the start frame, visible oil brush texture, no glossy 3D render, no photographic realism. Motion, timed: 0-2 s the boulder arcs through the air as the dragon-headed wave towers and lightning flickers; 2-4 s the boulder shatters against the wave in a white-orange burst of spray and rock; 4-6 s forked lightning flashes across the valley while the wave breaks against the rising rock wall and foam surges; 6-8 s spray and debris fall, rain streaks across, the tiny green-glowing shell holds steady on the rock. Slow push-in."

## Why
Flow does not offer Veo 3.1 Fast on either account (`FLOW-CAPS.md`). The user approved shooting `b11` on Veo 3.1 Lite (10 cr) to complete the pilot at 20 cr total (within the 30 cr pilot cap).

## Constraints
- **Hard cap: 10 credits this run** (running pilot total: 10 already spent + 10 = 20 <= 30). 1 take only; do NOT retake automatically.
- Two-step confirm literally: `confirm_probe` (read live quote = 10 credits) -> verify -> `confirm_decide` plain **Approve** only. Never click "Always approve in project".
- Routing: **Work `/u/0` first** (currently 40 cr remaining); fall back to Personal Pro `/u/1` only if `/u/0` is peak-blocked or < 10 cr. Never use Google's in-page account switcher. If sign-in, 2FA, or captcha appears, stop, close tab, and report.
- Append all balance reads and reconciliation to `productions/tuong-gioi-storyboard/v10/pilot/CREDITS.md` (do not overwrite the b06 rows).
- ONE Helium tab at a time, your own, closed in a `finally`.

## Out of scope
Other beats, assembly, audio, editing JSON or other folders, publishing.

## Done when
1. `productions/tuong-gioi-storyboard/v10/pilot/takes/b11.mp4` exists, 8 s, 1280x720 (ffprobe in `v10/pilot/lanes/v10pveo2/NOTES.md`).
2. 3 fps strip `v10/pilot/lanes/v10pveo2/strip_b11.png` generated, opened and described in `NOTES.md`.
3. `CREDITS.md` updated and reconciled (total pilot spent = 20 cr <= 30).
4. Helium tab closed (`browse tabs` shows none of yours).

## Report-back (mandatory last action)
`hc send t1m0 "v10pveo2 finished: b11 take in v10/pilot/takes, spent 10 cr (20 cr pilot total)"`
