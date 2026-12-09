# v5flowday notes — Flow credits spent 2026-12-09 (work, then personal)

Brief: `v5-brief-v5flowday.md` + caller updates (stop b03 retries; fix fast deleted-detection;
then f01/f03/f11/f12, then f15/f22/f23; work while ≥10, then personal).

**Outcome: 11 clips done, 4 truly filter-deleted (all b03), 2 skipped (b03), 1 failed (f22).**
Credits: work 24 → 8 (my runs −16; TSV work column incl. pre-session f17/f18/f20 sums 28 = day drop 36→8);
personal 1046 → 1018 computed (TSV personal sum 28; first observed 1046 at f03t2, last observed
before 1022 at f23, f23 completed −4). Final live balance re-check was impossible: Helium/browse
disconnected at the end (`browse status`: paired, browser not connected). All per-run "balance
before" values below are from driver logs.

## Driver fix (caller-requested, done and used)

`runs/tools/flow_drive.js` + `runs/tools/flow_run.py`, syntax-checked (`node --check` wrapped, `py_compile`):

1. Downloads wait now detects "Video has been deleted" fast instead of burning 300 s in the
   Download-media wait: the warning lives on the project page, not the `/edit/` page.
2. **Persistence guard (added after two false positives):** the warning text also flashes in
   visible project-page text while a clip is still rendering (f15/f23 proof: peeked "deleted"
   at ~30 s, then rendered fine). Detection now requires repeated sightings (wait 1: 3 polls;
   wait 2: 2 project peeks ~30 s apart). Real b03 deletions persist permanently (verified by
   manual project-page reads minutes later).
3. Python exits fast on `FLOW_DELETED` or a failed download step instead of polling `~/Downloads`
   for 300 s.

False-positive cost before the guard: f01/f01t2/f03/f03t2/f11/f11t2/f12/f12t2/f15/f23 were all
thrown as FLOW_DELETED while their clips were in fact rendering/ready in Flow. They were
**recovered by downloading the existing clips from their Flow projects** (no extra credits),
marked done below. Real FLOW_DELETED = b03 rows only (f05, f06 + retakes; verified warning on
project page + balance unchanged at 20 across every such run — those deletions were refunded/never charged).

## Results (gate: motion_gate --tier B --pop; raw clips expected to fail, pop checked after upscale/splice)

| id | status | credits | acct | score | pop | pop_local | clip vs prompt |
|---|---|---|---|---|---|---|---|
| f19 | done | 4 | work | 0.0863 | 1.98 (pass) | 3.233 (fail) | Chain loop tightens and whips clockwise toward bandit as prompted; figures/cart static, no invented objects. |
| f01 | done | 4 | work | 0.0333 | 1.626 (pass) | 4.693 (fail) | Sorcerer's hand draws back from young man's head, purple energy orb/wisps materialise in hand (invented glow — prompt banned impact effects but asked "gathers energy"); young man stays still. |
| f01t2 | done | 4 | work | 0.0216 | 1.404 (pass) | 2.657 (fail) | Same action with neutral wording; dark curls rather than orb; matches, energy effect still invented. |
| f03 | done | 4 | work | 0.0039 | 1.473 (pass) | 3.886 (fail) | Attempt 1 died on "Generation approval timed out" (0 credits); attempt 2 clip: mosquito-net shadow play, figures near-static, tiny white specks drift slightly — feather drift barely visible, weak match. |
| f03t2 | done | 4 | personal | 0.0137 | 1.960 (pass) | 3.534 (fail) | Same near-static shadow play; no new objects. |
| f11 | done | 4 | personal | 0.0000 | 2.338 (fail) | 4.202 (fail) | Kneeling student bows head slightly lower over teal necklace in clasped hands; matches, very subtle (gate score 0). |
| f11t2 | done | 4 | personal | 0.0039 | 1.625 (pass) | 3.705 (fail) | Same bow, neutral wording; subdued. **File is 640×360, not 1280×720** (see dims note). |
| f12 | done | 4 | personal | 0.1029 | 1.655 (pass) | 2.461 (fail) | Student tips backward through air beside coin stream, arms fling upward, hair lifts; matches well. |
| f12t2 | done | 4 | personal | 0.1529 | 1.891 (pass) | 3.307 (fail) | Same backward tip, higher score. **File is 640×360, not 1280×720.** |
| f15 | done | 4 | personal | 0.0000 | 2.620 (fail) | 3.636 (fail) | Giant turtle lowers head toward student as teal eye/nose glow grows — prompt asked head to lift higher/open eyes wider; direction partly inverted, near-static. |
| f23 | done | 4 | personal | 0.0020 | 2.259 (fail) | 2.811 (fail) | Axeman coils mid-air with axe raised behind head facing serpent; matches start pose, motion barely progresses. |
| f05, f05t2 | flow_deleted | 0 | work | — | — | — | Both original and neutral ("the student…") prompts deleted by filter (project-page warning verified); balance stayed 20. |
| f06, f06t2 | flow_deleted | 0 | work | — | — | — | Same: deleted twice, balance unchanged. |
| f07, f09 | flow_skip_b03 | — | — | — | — | — | Not run to completion per caller (stop b03). Note f07 had one pre-update run (download timeout, logged, 0 credits charged — balance before stayed 20); its Flow project 81f6b916-174c-41a0-9c64-03ca618d8f41 may hold a clip. |
| f22 | queued (failed) | 0 | personal | — | — | — | Two attempts personal: confirm step timed out at 150 s both times (agent never offered Approve/Reject), no generation, balance stayed 1022. Left queued for a later retry. Strips not made. |

Dimensions: work clips 640×360; personal f03t2/f11/f12/f15/f23 1280×720 ✓ (720p Upscaled);
personal f11t2/f12t2 recovered at 640×360 despite the 720p label being clicked (their Flow
projects lacked a true 720p upscale / served the 360p file) — flagged, not re-run.

## Credit reconciliation

- Work: session start 24 (f19 log). Charged runs: f19 (→20), f01 (→16), f01t2 (→12), f03 attempt 2
  (→8, observed). b03 deletions and f03 attempt 1 charged 0. Final observed 8. TSV work sum 28
  incl. today's earlier f17/f18/f20 (12) → day drop 36→8 ✓.
- Personal: first observed 1046 (f03t2 log). Each later run's "balance before" drops exactly 4
  (f11 1042, f11t2 1038, f12 1034, f12t2 1030, f15 1026, f22/b 1022, f23 1022). f23 completed −4 →
  computed final 1018. TSV personal sum 28 ✓. (Live re-check blocked: browser disconnected at end.)

## Process notes

- Every generation after f19 initially threw my buggy fast-check; the guard + recovery above
  salvaged all of them. Server restarted mid-recovery once; no work lost (recovery is idempotent
  per project URL, skip-if-exists).
- One rerun rule applied: f03 attempt 1 = approval timeout (not deletion) → rerun once (deleted
  by false-positive check, clip recovered). Retake rows got new ids (f01t2 etc., take 2) because
  the driver resolves rows by first id match.
- f22's confirm timeouts are the one remaining failure: suggest retrying later or checking the
  agent session manually. f25 shows `queued` in the TSV (changed by others during the day) — not
  run, out of caller scope. f21 (Veo) untouched per brief.
- No git commits. Driver tabs all closed by the driver/recovery scripts (last `browse tabs` empty
  before the browser disconnected).
