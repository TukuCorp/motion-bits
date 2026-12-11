# Brief v10pveo: pilot Veo takes for v10 beats b06 (Lite) and b11 (Fast epic), cap 30 credits

Project root: `C:/Users/tukum/Downloads/motion-bits`
Approved keyframes (input): `productions/tuong-gioi-storyboard/v10/pilot/frames/b06_start.png`, `b06_end.png`, `b11_start.png`, `b11_end.png`
Proven driver (read-only; copy and adapt into `productions/tuong-gioi-storyboard/v10/pilot/lanes/v10pveo/`): `productions/tuong-gioi-storyboard/v9/pilot/lanes/v9pveo/` (worked for Lite in the v9 pilot) and `productions/tuong-gioi-storyboard/v8/prod/lanes/v8veo/`, plus the v8 brief `productions/tuong-gioi-storyboard/v8/prod/briefs/v8veo.md` (follow its confirm steps literally: two-step `confirm_probe` then `confirm_decide`, plain Approve only, never "Always approve in project").

## Goal
Shoot 1 take each, start then end frame as the two frames (verify `ingredients=2`), NO `@Linh` token:
1. `b06`: Veo 3.1 **Lite**, 8 s, 720p, 10 cr. Save `v10/pilot/takes/b06.mp4`. Prompt (paste exactly):
   "Keep the exact painterly matte-painting look of the start frame, visible oil brush texture, no glossy 3D render, no photographic realism. Motion, timed: 0-2 s the iron chain strains taut and embers gather at the cart; 2-4 s the chain whips across and the coin sacks burst into an orange fireball with gold coins flying outward; 4-8 s the fire rolls up into a thick smoke column, sparks arc and fall, the crouched girl stays low and still. Camera locked."
2. `b11`: Veo 3.1 **Fast** (select the Fast model in the Flow model selector; expected about 20 cr, read the live quote), 8 s, 720p. Save `v10/pilot/takes/b11.mp4`. Prompt (paste exactly):
   "Keep the exact painterly matte-painting look of the start frame, visible oil brush texture, no glossy 3D render, no photographic realism. Motion, timed: 0-2 s the boulder arcs through the air as the dragon-headed wave towers and lightning flickers; 2-4 s the boulder shatters against the wave in a white-orange burst of spray and rock; 4-6 s forked lightning flashes across the valley while the wave breaks against the rising rock wall and foam surges; 6-8 s spray and debris fall, rain streaks across, the tiny green-glowing shell holds steady on the rock. Slow push-in."
3. **Flow capability probe (read the UI only, spend nothing):** while in the Flow video editor, record in `v10/pilot/FLOW-CAPS.md` every model option offered with its credit price per 8 s (Lite, Fast, Quality, others), whether Extend / Scene Builder / Ingredients / camera-control / audio toggle exist, what each costs, and the exact resolution and durations available. Add one screenshot of the model selector (`caps_models.png`).

## Why
Pilot of the 90 s v10 film. The user approved the storyboard; these two takes judge the elemental motion (fire/smoke explosion, water/rock/lightning clash) and the Fast vs Lite difference before the full run.

## Constraints
- **Hard cap 30 credits for the pilot**, 1 take per beat. A b06 retake (Lite, 10 cr) is allowed after a hard defect only if `running_spent + quote <= 30`. A b11 Fast retake would exceed the cap: do not shoot it, report to `t1m0` instead. Before every Approve read the live quote and check `running_spent + quote <= 30`. Record every balance read in `productions/tuong-gioi-storyboard/v10/pilot/CREDITS.md` (columns: time_utc, account, shot_take, event, balance, running_spent, note).
- Retake only if a take shows a hard defect on the 3 fps strip you inspect yourself (frozen frame, wrong palette, text artifacts, figures melting). A retake needs a changed neutral prompt.
- Routing: Work `/u/0` first while its balance is at least the quote, then Personal Pro `/u/1`. Never use Google's in-page account switcher. If either prompts to sign in, switch accounts, pass 2FA or a captcha, stop, close your tab and report. No peak-hour bypass.
- If Flow deletes a take for a filter, check the balance is unchanged (refund) before a retry with a neutral prompt.
- ONE Helium tab at a time, your own, closed in a `finally`.
- Never use Omni 360p. Never Quality (~100 cr) in this pilot.
- If the Fast quote is above 30 cr, or Fast is not offered, do NOT shoot b11: write what you saw in FLOW-CAPS.md and report.

## Out of scope
Other beats, assembly, audio, editing JSON or other folders, publishing.

## Done when
1. `b06.mp4` and `b11.mp4` exist, 8 s (ffprobe shown in NOTES.md: size, duration).
2. For each: a 3 fps strip PNG (`strip_b06.png`, `strip_b11.png`) that you opened and described in NOTES.md (what moves, any defects).
3. `CREDITS.md` reconciles: total spent <= 30, balances before/after for each account used. `FLOW-CAPS.md` written.
4. Tab closed (`browse tabs` shows none of yours).

## Report-back (mandatory last action)
`hc send t1m0 "v10pveo finished: b06 and b11 takes in v10/pilot/takes, spent <N> cr, FLOW-CAPS.md written"`
