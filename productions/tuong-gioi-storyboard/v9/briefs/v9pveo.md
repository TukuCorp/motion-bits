# Brief v9pveo: pilot Veo 3.1 Lite takes for v9 beats b05 and b10 (cap 30 credits)

Project root: `C:/Users/tukum/Downloads/motion-bits`
Prompts: `productions/tuong-gioi-storyboard/v9/beats-v9.json` (`veo_motion_prompt` of b05 and b10)
Approved keyframes (input): `productions/tuong-gioi-storyboard/v9/pilot/frames/b05_start.png`, `b05_end.png`, `b10_start.png`, `b10_end.png`
Proven driver (read-only; copy and adapt into `productions/tuong-gioi-storyboard/v9/pilot/lanes/v9pveo/`): `productions/tuong-gioi-storyboard/v8/prod/lanes/v8veo/` (flow drive script, `lane.py`, `NOTES.md`) and the brief `productions/tuong-gioi-storyboard/v8/prod/briefs/v8veo.md` (follow its Tasks 1-3 literally: two-step `confirm_probe` then `confirm_decide`, plain Approve only, never "Always approve in project").

## Goal
Shoot 1 Veo 3.1 Lite frames-to-video take (8 s, 720p, 10 credits) each for `b05` and `b10`, using start then end frame as the two frames (verify `ingredients=2`), the beat's `veo_motion_prompt` verbatim, NO `@Linh` token. Save the winners to `productions/tuong-gioi-storyboard/v9/pilot/takes/b05.mp4` and `b10.mp4`.

## Why
Pilot of the 90 s v9 film. The user approved the full version at about 90 credits and these two pilot takes within a 30 credit cap, to judge the motion before the rest.

## Constraints
- **Hard cap 30 credits for the pilot**, at most 2 takes per beat. Before every Approve read the live quote and check `running_spent + quote <= 30`. Record every balance read in `productions/tuong-gioi-storyboard/v9/pilot/CREDITS.md` (columns: time_utc, account, shot_take, event, balance, running_spent, note).
- Retake only if a take shows a hard defect on the 3 fps strip you inspect yourself (Linh melting, wrong palette, frozen frame, text artifacts). A retake needs a changed neutral prompt, not the same one.
- Routing: Work `/u/0` first while its balance is at least 10, then Personal Pro `/u/1`. Never use Google's in-page account switcher. If either prompts to sign in, switch accounts, pass 2FA or solve a captcha, stop, close your tab and report. No peak-hour bypass.
- If Flow deletes a take for a filter, check the balance is unchanged (refund) before a retry with a neutral prompt.
- ONE Helium tab at a time, your own, closed in a `finally`.
- Veo Lite native 720p, 8 s only. Do not use Omni 360p.

## Out of scope
Other beats, assembly, audio, editing JSON or other folders, publishing.

## Done when
1. `b05.mp4` and `b10.mp4` exist, 8 s, 1280x720 (ffprobe shown in NOTES.md).
2. For each: a 3 fps strip PNG (`strip_b05.png`, `strip_b10.png`) that you opened and described in NOTES.md (what moves, any defects).
3. `CREDITS.md` reconciles: total spent <= 30, balances before/after for each account used.
4. Tab closed (`browse tabs` shows none of yours).

## Report-back (mandatory last action)
`hc send t1m0 "v9pveo finished: b05 and b10 takes in v9/pilot/takes, spent <N> cr"`
