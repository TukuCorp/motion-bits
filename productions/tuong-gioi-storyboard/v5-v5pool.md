# v5pool notes — Flow shot pool, end-frame queue, browse driver (dry run only)

Date: 2026-12-09. Brief: `v5-brief-v5pool.md`. Plan refs: DEC-004/007/008/009, ASM-002/007, PHASE-05 TASK-05-01..03.

## Deliverables

- `runs/tools/flow_queue.tsv` — 32 rows, 11 columns (`id, beat, start_png, end_png, model, prompt, take, status, credits, account, out`), paths relative to this folder.
- `runs/tools/flow_drive.js` (270 lines) — browse `execute` steps: `balance` | `prepare` | `confirm` | `download`, params via `flow_job.json` in the browse file root.
- `runs/tools/flow_run.py` (330 lines) — wrapper: `--id`, `--account work|personal`, `--dry-run`, `--min-credits 10` (default). Copies PNGs to `C:/Users/tukum/AppData/Local/Temp`, opens a Helium tab (`~/.local/bin/browse.exe tabs --action new --browser helium`), reads balance first, stops below min-credits, never switches accounts/signs in, downloads to `runs/ink/flow/<id>_t<take>.mp4`, ffprobes, updates the TSV row, closes its tab in a `finally`.
- `runs/tools/pose-queue.tsv` — 8 rows appended at window 4 (see below). agy was NOT run.

## Pool (32 rows: 10 queued, 22 needs_end)

By beat: b01 2, b02 2, b03 6, b04 1, b05 3, b06 2, b07 5, b08 1, b09a 2, b09b 2, b09c 1, b10 2, b11 2, b12 1 — all 15 panels covered (b01..b08, b09a, b09b, b09c, b10..b12), alternates for the strongest beats (b03 chain + fist alternate, b05 tumble chain, b07 chain + one `veo-lite-8s` alternate row f21; all other rows `omni-flash-360p-4s`).

Queued (both PNGs exist, 10): f05–f09 (b03 panel→p1a→p1→p1b→p2→p3) and f17–f21 (b07 p1→p2→p2a→p2b→p3 + veo alternate p2→p3).
Needs_end (22): f01–f04, f10–f16, f22–f32 — one object/limb per end-frame delta, each prompt one clear action ending with "Locked camera unless stated. No new objects, no impact effects, keep the exact black-and-white ink-wash style." Every panel image (and b03/b07 poses incl. p1a/p1b, p2a/p2b) was read before writing its prompt.

Pose-queue appends (window 4, the next number after the last window 3): `b02_p1` (feather shadows drift lower), `b02_p2` (shadow princess raises hand), `b04_p1` (Linh bows lower over beads), `b06_p2` (Linh tiptoe reach), `b08_p1` (moon lady drifts up), `b09c_p1` (phoenix wings beat down), `b11_p2` (tear falls below eye), `b12_p1` (sprout grows). All other needs_end ends (b01_p1/p2, b03_p4, b05_p1–p3, b06_p1, b09a_p1/p2, b09b_p1/p2, b10_p1/p2, b11_p1) were already in the queue. Verified: every needs_end row's end_png basename is in `pose-queue.tsv`.

## Dry run (PASS, 0 credits)

Command: `python -X utf8 runs/tools/flow_run.py --id f05 --account work --dry-run` (first queued id).

Log (final run, verbatim key lines):

```
{"step":"balance","balance":36,...,"openedVia":"header avatar",...}
[flow] balance before: 36
[flow] prepared: uploaded=True ingredients=2
{"step":"confirm","clickedRadio":"Reject","via":"ref:e65",
 "confirmation":"I'll generate 1 video using Omni 1.2 Flash (4s, 360p, 16:9)
 interpolating between your start and end frames. Would you like me to kick
 off this 1 video generation, costing 4 credits? check Approve check
 Always approve in project close Reject ..."}
[flow] clicked radio: Reject
{"step":"balance","balance":36,...,"openedVia":"Account details button",...}
[flow] balance after (dry-run): 36
[flow] DRY-RUN PASS credits 36->36; TSV row left unchanged (status stays queued)
[flow] tab closed (rc=0)
EXIT=0
```

Result: reached the confirmation, clicked **Reject** (never "Always approve"), balance before = after = **36** (work account `tah@allotropevc.com`), TSV row f05 still `queued` with blank credits, tab closed. No generation was approved in any attempt; balance stayed 36 across every read today.

Side effect to know: each dry-run attempt creates a Flow project/session on the work account (4 empty "Dec 09" projects from probing + attempts). They cost nothing; delete them in Flow home if they clutter it.

## Flow UI differences from the brief's morning facts (all handled in the driver)

1. **Balance location/label.** On the account home there is no "Account details" button; the header avatar (`.header-user-button`, wrapping `button "Google Account: ..."`) opens the "Account settings" dialog. Inside a project an "Account details" header button exists and opens the same dialog. The dialog's credit link reads **"36 AI credits"**, not "<n> Google Flow credits". Driver tries "Account details" first, falls back to the avatar, and matches `/([0-9,]+)\s*(Google Flow credits|AI credits)/`, then clicks "Close account panel" (Escape fallback).
2. **Uploads do not auto-attach.** After `setInputFiles` on "Upload media" (both temp PNGs) and the ~15 s upload, the picker lists options `"<basename> Image"`. Clicking the first option only previews it (needs the "Add to prompt" button); clicking the second attached immediately in the probe. The driver loops start→end: open picker, click option by basename, click "Add to prompt" if visible, verify the prompt-box `button "Ingredient"` count increments (0→1→2). No "I agree" rights dialog appeared.
3. **"Add ingredients to the prompt box" click point is covered** by the virtual-scroll container; the role click fails ("Can't reach button…"). Snapshot-ref clicks work. Driver's `clickSmart` tries role → ref → in-page `scrollIntoView`+click.
4. **Snapshot scoping.** Default `snapshot()` auto-scopes to `<main>`/the open modal, hiding prompt-box ingredients and radios. Driver uses `snapshot({ within: "body" })` for counting and for the radio ref (`- radio "Reject" [ref=e106]` — ref follows the label).
5. **Confirmation wording** (as briefed in substance): "I'll generate 1 video using Omni 1.2 Flash (4s, 360p, 16:9) interpolating between your start and end frames. Would you like me to kick off this 1 video generation, costing 4 credits?" Radios: Approve / Always approve in project / Reject. Reject replies "The generation was cancelled, so no credits were spent."
6. **Prompt frame names.** The agent sees the uploaded asset names, so the driver prompt references `flow_<id>_start.png` / `flow_<id>_end.png` (temp copies), not the panel basenames.

Failed attempts before the pass (each stopped safely, 0 credits, TSV untouched): balance button missing on home → avatar fallback; textbox covered by the "Add to prompt" overlay → Escape + attach loop; covered "Add ingredients" button → `clickSmart`; CLI output prefix (`tab: <id>`) broke JSON parsing → raw-decode first JSON object. Python also aborts before the confirmation step if prepare fails or ingredients ≠ 2.

## Not tested (out of scope / would spend credits)

- The `download` step (Approve → "Open video in editor" → "Download media" → menu item) is implemented from the brief's measured facts (`360p Original size` on work; `720p Upscaled` first on personal-Pro for Omni) but **not exercised** — exercising it means approving a generation. First real pilot should be watched, per brief.
- Personal account (`u/1/`) path untested; URL is parameterised, no account switching anywhere.

## Verification

```
python -X utf8 runs/_tmp/v5pool_check.py
rows: 32 queued: 10 needs_end: 22
by beat: {'b01': 2, 'b02': 2, 'b03': 6, 'b04': 1, 'b05': 3, 'b06': 2, 'b07': 5, 'b08': 1, 'b09a': 2, 'b09b': 2, 'b09c': 1, 'b10': 2, 'b11': 2, 'b12': 1}
models: {'omni-flash-360p-4s': 31, 'veo-lite-8s': 1}
pose-queue rows: 30 max window: 4
f05 row: queued (blank)
ALL CHECKS PASS
```

Checks: exactly 11 columns on header + every row; ≥25 rows; every prompt ends with the mandated suffix; status `queued` ⇔ both PNGs exist; every needs_end end_png is in `pose-queue.tsv`. `py_compile` pass; JS syntax-checked wrapped (`node --check`). No agy calls, no Flow credits spent, no git commits, no other tabs touched (only the user's lent Meet tab remained open at the end).
