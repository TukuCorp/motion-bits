# Brief v11pveo: pilot Veo 3.1 Lite takes for v11 b07 + b11 (cap 20 cr)

Project root: `C:/Users/tukum/Downloads/motion-bits`
Keyframes (approved by user 2026-12-11, look B ink-wash; v11lookB versions, painterly ones are in lanes/v11lookB/*_painterly.png and must NOT be used): `productions/tuong-gioi-storyboard/v11/pilot/frames/b07_start.png`, `b07_end.png`, `b11_start.png`, `b11_end.png`
Prompts: `productions/tuong-gioi-storyboard/v11/beats-v11.json` → `veo_prompt` of b07 and b11.
Proven driver: `productions/tuong-gioi-storyboard/v10/pilot/lanes/v10pveo2/` (`flow_v10_drive.js`, `lane.py`, `NOTES.md`, and `v10/pilot/CREDITS.md` for the ledger format). Copy into `productions/tuong-gioi-storyboard/v11/pilot/lanes/v11pveo/`.

## Goal
Two Veo 3.1 **Lite** frames-to-video takes (8 s, 720p, 10 cr each), start then end frame (`ingredients=2`, NO `@Linh` token): **b11 first**, then b07. Save `v11/pilot/takes/b11.mp4` and `b07.mp4`.
Prompt for each = exactly this, built by script from the JSON (no edits by hand):
`LOCK: <veo_prompt.lock>` newline `MOTION: <anticipation_0_2s> <impact_2_4s> <follow_through_4_8s>` newline `Keep the exact ink-wash look of the frames (grey ink on rice paper, thin colour washes); no glossy 3D, no photo realism, no warp or heat-haze distortion.`
Save each prompt to `prompts/<id>.txt` before sending.

## Constraints
- **Hard cap 20 cr** for this lane, 1 take per beat, no automatic retake.
- Two-step confirm: `confirm_probe` reads the live quote (must say 10 credits and Veo 3.1 - Lite) → check `running_spent + 10 ≤ 20` → plain **Approve**. Never "Always approve in project".
- Work `/u/0` first (read its balance on the home page); Personal Pro `/u/1` only if `/u/0` < 10 cr or peak-blocked. Close the tab and open the other `/u/N/` URL to switch; never Google's account switcher. Sign-in/2FA/captcha → stop, close tab, report.
- ONE Helium tab, yours only, closed in a `finally`.
- Ledger: `v11/pilot/CREDITS.md` (balance before/after each take, reconciliation).

## Out of scope
Other beats, assembly, audio, editing JSON, publishing.

## Done when
1. Both takes exist (ffprobe: 1280x720, ~8 s) and NOTES.md lists them.
2. A 3 fps strip per take (`v11/pilot/lanes/v11pveo/strip_<id>.png`), opened by you; NOTES.md says per take: does the action read in three phases, do the gods/creature move, does Linh act, does it snap back to the start pose (yes/no), usable range in seconds.
3. CREDITS.md reconciled, total ≤ 20.
4. Upload both takes and both strips: `python -X utf8 productions/tuong-gioi-storyboard/review/gphotos_upload.py --album "TG review" <files>` (check its output says added/verified).
5. NOTES.md starts with ≤ 10 summary lines.

## Report-back (mandatory last action)
`hc send t1m0 "v11pveo finished: b11 + b07 takes, spent <n> cr; snap-back b11=<y/n> b07=<y/n>"`
