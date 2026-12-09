# v5nb3 notes — remaining end frames via Flow Nano Banana 3 image edit (personal, 0 credits)

Date: 2026-12-09. Brief: `v5-brief-v5nb3.md`. Outcome: **14 end frames queued, 0 failed.**
Credits (personal `/u/1/`): **1018 -> 1018** (read before the first edit, after every generated
row by the driver, and once more independently at the end; never dropped, 0 spent).

## Driver changes

- `runs/tools/flow_run.py` (552 lines): new `--edit-end <id> --account personal` (personal only).
  Copies `panels/ink/<beat>.png` to `C:/Users/tukum/AppData/Local/Temp/flow_<beat>.png`, builds
  the brief's exact prompt with the delta for that `end_png` from `runs/tools/pose-queue.tsv`,
  reads balance before/after each attempt, resizes the 2K download with cv2 `INTER_LANCZOS4`
  to the panel's exact size (1376x768), deletes the raw download, closes its tab. Any credit
  cost (positive cost wording or Approve/Reject radios) -> Reject clicked in-page, exit 3 =
  stop the whole run, TSV unchanged. Balance drop after a download also exits 3. Pose check:
  ok -> `queued`; fail -> one retry in a new project; second fail -> `end_failed` with the
  image kept as `<name>_rejected.png`. Generation failure -> `end_failed`, continue.
- `runs/tools/flow_drive.js` (622 lines): steps `edit_prepare` | `edit_wait` | `edit_download`
  implementing the brief's measured steps on top of the proven v5pool patterns (snapshot-ref
  clicks, picker attach loop, one `button "Ingredient"`).

UI wording measured live (broader than the brief's examples, all handled): cost replies appear
as "credit cost: Free / 0 credits", "(Free, 0 credits)", "Free (0 credits)", or "this edit will
cost 0 credits (Free)". Ready is **not** only "Your edited image is ready." — the agent says
"I've generated the edited image with …" and the tile is a button **"Open image in editor"**
(group "Media options gallery"), which the download step clicks to reach `/edit/`, then
"Download media" -> menuitem "2K Original size (2K)" (downloaded files 2720x1530,
`flow_<beat>.png_<hash>.png` in `~/Downloads`).

## Bugs found and fixed (all generations were free; balance stayed 1018 throughout)

1. **Pilot f02, `edit_wait` timeout (300 s).** First version only matched "Your edited image
   is ready." and missed the actual wording above, so it timed out after the image had
   generated. Fixed ready detection (generated-the-edited-image text + "Open image in editor"
   button) and salvaged that project's image by download (no re-generation): pose_check pass,
   f02 queued. Project `750c2180-9e2a-4736-9ffe-d906b7c0dceb`.
2. **First loop, `edit_download` failed on 12/13 rows.** On `/edit/` the "Download media"
   button starts **disabled** while the editor stage loads; the old 15 s click timed out
   (the one success, f29, loaded fast enough). Those rows were marked `end_failed` by the
   driver, reset to `needs_end`, and the step fixed to wait up to 120 s for the button to
   enable (plus a wait for the size menu). Pilot f04 then passed, and the re-run queued all
   remaining rows on attempt 1. Within that first loop f32's attempt 1 had also pose-failed
   narrowly (changed_frac 0.0193 < 0.02) before its attempt 2 hit the download bug; after the
   reset its fresh attempt 1 passed (0.0215). No row needed the pose-retry or `_rejected`
   path in the final runs.
3. Side effect: every attempt creates a Flow project on the personal account (including the
   failed first loop), so there are extra empty/"Dec 09" projects in Flow home. They cost
   nothing; delete in Flow if they clutter it. No video generations were run, no git commits.

Residual seen in several 2K downloads: Flow's small sparkle watermark at bottom-right
(e.g. b02_p2, b06_p2, b10_p1/p2, b12_p1). Tiny; pose_check passes regardless. Flagging for
the video/splice lanes.

## Results (all 14 former `needs_end` rows)

Verified by re-running `pose_check` on every pair after the runs
(`runs/ink/flow/nb3_pose_table.json`): `needs_end remaining: []`, `queued_ok_all: True`,
every end frame exactly panel-sized (1376x768).

| id | end_png | ssim_bg | changed_frac | ok | visual note |
|---|---|---|---|---|---|
| f02 | panels/ink/poses/b01_p2.png | 0.983 | 0.045 | true | Sorcerer's hand thrust forward, purple-black smoke bursting from palm toward the young man; moon/figures otherwise identical. |
| f04 | panels/ink/poses/b02_p2.png | 0.972 | 0.026 | true | Shadow princess's hand raised, white feathers scattering/falling from her fingers; grandmother, child, archer unchanged. |
| f10 | panels/ink/poses/b03_p4.png | 0.977 | 0.031 | true | Linh's arm lowered, fist clenched at her side, jaw set toward teacher; classroom unchanged. |
| f13 | panels/ink/poses/b05_p2.png | 0.983 | 0.145 | true | Linh upside-down mid-tumble, knees tucked, hair streaming; coin vortex unchanged. |
| f14 | panels/ink/poses/b05_p3.png | 0.976 | 0.147 | true | Linh head-first, arms stretched down toward the coin stream; vortex unchanged. |
| f16 | panels/ink/poses/b06_p2.png | 0.988 | 0.042 | true | Tiny Linh on tiptoes, both hands reaching higher to the offered shell; turtles unchanged. |
| f24 | panels/ink/poses/b09a_p2.png | 0.980 | 0.069 | true | Axe swung down diagonally mid-strike with ink speed streaks; serpent/forest unchanged. |
| f26 | panels/ink/poses/b09b_p2.png | 0.980 | 0.256 | true | Mountain/rock peak raised much higher, wave curling and crashing at its base; dragons and both figures keep panel positions. |
| f27 | panels/ink/poses/b09c_p1.png | 0.987 | 0.103 | true | Phoenix wings beaten downward, wingtips swept lower; heroes below unchanged. |
| f28 | panels/ink/poses/b10_p1.png | 0.988 | 0.022 | true | Golden turtle's eye half open (lid lifted, amber eye partly visible) vs closed in panel; tree/girl unchanged. |
| f29 | panels/ink/poses/b10_p2.png | 0.987 | 0.026 | true | Turtle's eye fully open and glowing gold; everything else identical. |
| f30 | panels/ink/poses/b11_p1.png | 0.988 | 0.123 | true | Eye blinked shut, teal tear still on the lower lid; face otherwise identical. |
| f31 | panels/ink/poses/b11_p2.png | 0.989 | 0.026 | true | Open eye, teal tear fallen below the eye onto the cheek; face otherwise identical. |
| f32 | panels/ink/poses/b12_p1.png | 0.984 | 0.021 | true | Teal sprout taller with a second small leaf opened upward beside the stone; tree/landscape unchanged. |

Contact sheet: `runs/ink/flow/nb3_ends_sheet.png` (960x3752, panel | end pairs at 480 px wide,
row order f02 f04 f10 f13 f14 f16 f24 f26 f27 f28 f29 f30 f31 f32) — looked at; the subtle
pairs (f04, f10, f16, f28, f29, f32) were also viewed full-size. In every pair only the
described delta changed; framing, camera, background and other characters are unchanged.
Raw per-run logs: `runs/ink/flow/nb3_results.jsonl` (includes the first-loop download-bug
failures, superseded by the re-run).

## Verification

```
python -X utf8 runs/_verify_v5nb3.py   (scratch, removed after use)
needs_end remaining: []
... 14 rows, all status=queued, panel_shape == end_shape == [768, 1376, 3], ok=true ...
queued_ok_all: True
```

Balance: driver read 1018 before and after every generated row; independent final read
(balance step on a fresh `/u/1/` tab): `{"balance":1018,"snippet":"1,018 Google Flow credits"}`.
No `needs_end` rows remain; no `end_failed` rows from this task; TSV credits/account columns
left blank for these rows (image edits cost 0; the columns track video credits).
