# v5flow2 notes — big-move Flow clips on the personal account (2026-12-09)

Brief: `v5-brief-v5flow2.md`. Plan refs: DEC-007, ASM-002, ASM-007, TASK-05-04/05, Flow gotchas.
Driver notes: `v5-v5pool.md` (driver), `v5-v5flowday.md` (gotchas), `v5-v5nb3.md` (end frames).

**Outcome: 8 done, 0 deleted, 0 skipped, 0 reruns.** Every listed row was `status=queued` at
pre-check and ran on the first attempt, in brief order, on the personal account only
(`python -X utf8 runs/tools/flow_run.py --id <id> --account personal`, one at a time).
Personal balance **1018 -> 986** (independent final re-read included). TSV `credits` column
for the 8 rows run today sums to 32 = the observed balance drop; the 40-credit cap was not
approached. f21 (Veo) untouched (`queued`, blank credits); no work-account, inhouse,
flow_skip_b03 or flow_deleted row was run. No FLOW_DELETED occurred, so no retake rows were
created; no other failure occurred, so no id was rerun. No driver code was edited (the
720p-recovery below reuses the existing `download` step from `runs/tools/flow_drive.js` on
the clip's own project URL, via a scratch orchestrator in `runs/_tmp/v5flow2_orch.py`).

## Results (gate: motion_gate --tier B --pop --json on the raw clips; pop checked after upscale/splice per brief, numbers recorded anyway)

| id | status | credits | score | pop | pop_local | clip vs prompt |
|---|---|---|---|---|---|---|
| f13 | done | 4 | 0.2392 | 1.406 | 3.565 | Student tumbles backward into an upside-down curl beside the coin vortex, knees tucking and hair streaming; matches prompt. Loose banknotes drift with the vortex; no objects appear from nothing, no invented event. |
| f14 | done | 4 | 0.2216 | 1.244 | 3.601 | Tumble continues head-first, arms stretching down toward the coin/banknote stream as prompted; legs kick up through the turn. No new objects or invented events. |
| f24 | done | 4 | 0.0549 | 4.136 | 2.429 | Axe swings down diagonally from behind the head toward the serpent, ending extended at its claw; matches. Translucent speed-arc streaks appear during the swing (from the end frame) and dissipate by the end; serpent otherwise near-static. |
| f26 | done | 4 | 0.0686 | 3.962 | 4.271 | Left rock peak rises/grows much taller while the teal wave curls at its base; matches the prompted rise. Wave, dragons and figures mostly hold (foam shimmers only); no invented objects. |
| f27 | done | 4 | 0.0882 | 1.937 | 13.579 | Phoenix beats its wings downward then back up above the heroes; broadly matches, but mid-beat the wing ribbons stretch unnaturally toward the heroes (morph smear — the pop_local 13.579 spike). Heroes static; no new objects. |
| f02 | done | 4 | 0.0824 | 1.918 | 2.249 | Sorcerer thrusts his hand forward and dark smoke bursts toward the young man's face; matches the action, but the smoke morphs mid-clip into huge detached purple ribbons looping across the frame (invented smear) before settling by the end. |
| f25 | done | 4 | 0.0176 | 3.628 | 4.134 | Near-static: the figure's arms start already raised and the peak beside him rises only slightly near the end; the prompted move barely progresses. Mist drift only; no invented objects. |
| f30 | done | 4 | 0.0804 | 1.702 | 1.905 | Eye slowly blinks shut, upper lid lowering over the eye while the teal tear stays on the lower lid; matches well (pop_local passes at 1.905). Mist drifts; no invented objects. |

All gate runs exit 1 (`pass=false` at tier B, mostly on pop_local) — expected for raw clips
per the brief; the numbers above are the record, to be re-checked after upscale/splice.

## Dimensions (720p upscale check)

- Direct 1280x720 from the driver's "720p Upscaled" download: f13, f14, f26, f02, f25, f30.
- f24 and f27 first downloaded at 640x360 (the 720p label was clicked but Flow served the
  360p file immediately — no "_720p" suffix, "Your video has been downloaded" instant).
  Per brief, each clip's project was reopened and the "720p Upscaled" download retried once
  (upscale ran, then the file landed): both recovered to true 1280x720. The 360 originals
  are kept as `runs/_tmp/v5flow2/f24_t1_360backup.mp4` / `f27_t1_360backup.mp4`.
- Final state verified by ffprobe for all 8: **1280x720**, duration 3.92 s (f24/f27 720p
  files show 3.92 s in the final probe; the discarded 360 downloads were 4.03 s).

## Credit reconciliation (personal, observed per run)

| id | balance before -> after |
|---|---|
| f13 | 1018 -> 1014 |
| f14 | 1014 -> 1010 |
| f24 | 1010 -> 1006 |
| f26 | 1006 -> 1002 |
| f27 | 1002 -> 998 |
| f02 | 998 -> 994 |
| f25 | 994 -> 990 |
| f30 | 990 -> 986 |

Independent final balance read on a fresh `/u/1/` tab: `{"balance":986, ... "986 Google Flow credits"}`.
TSV `credits` sum for today's rows = 32 = 1018 − 986 ✓. Drop 32 < 40 cap ✓. Work account not used.

## Verification

```
python -X utf8 runs/_tmp/v5flow2_verify.py
f13..f30: status=done credits=4 personal 1280x720, strip=True (all 8)
TSV credits sum today rows: 32 | balance drop 1018->986 = 32
f21 status: queued (credits blank, untouched)
```

- Strips: `runs/ink/flow/<id>_t1_strip.png` for all 8 (ffmpeg fps=3,tile=4x3 per brief),
  each looked at; the one-line verdicts above are from those strips. Raw per-run logs and
  the orchestrator state: `runs/_tmp/v5flow2/` (`<id>_a1.log`, `<id>_gate.json`, `state.json`).
- Driver tabs: every run's tab closed by the driver (and the two recovery tabs by the
  orchestrator); final `browse tabs --action list --browser helium` = `{"tabs":[]}`.
- No git commits. No edits to the plan, shot configs, renders or driver code.
