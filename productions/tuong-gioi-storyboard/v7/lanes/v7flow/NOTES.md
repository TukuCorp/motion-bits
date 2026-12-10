# v7flow notes — native-720p Veo 3.1 Lite takes for the 3 pilot beats

Date: 2026-12-10. Brief: `productions/tuong-gioi-storyboard/v7/briefs/v7flow.md` (S4).
Outcome: **ok — 3 accepted native-720p clips, 30 credits spent (cap 60), 1 take per beat, 0 retakes needed.**

## Routing and model (what differed from the brief's assumptions)

- **Work `/u/0` balance was 8 credits** (read at open, tah@allotropevc.com) — below the 10-credit Veo Lite cost — so per the brief's routing rule the `/u/0` tab was closed and all takes ran on **personal Pro `/u/1`** (930 credits at start, tukumalu91@gmail.com). No 360p Omni was run anywhere; `/u/0` spent 0.
- **Frames-only, no `@Linh`:** the S3 probe in `v7/lanes/v7bible/NOTES.md` proved Veo 3.1 Lite Frames-to-Video + `@Linh` in one call is NOT supported, so `@Linh` was not recreated. The approved NB3-baked `<beat>_start.png` + `<beat>_end.png` frames were attached (both, in order, verified `ingredients=2` per prepare) and the `@Linh` token was stripped from each `flow_prompt` ("Keep Linh's face, …").
- **v7_06 duration deviation (evidence-based):** the brief assumed Veo 3.1 Lite supports 6 s Frames-to-Video. The live agent refused: *"Veo 3.1 - Lite only supports 8-second videos, so it can't generate a 6-second video"* (alternatives offered: Veo Lite 8 s / 10 cr, or Omni 6 s 720p / 18 cr). No confirmation radios appeared and the balance was verified unchanged (910, 0 spent). v7_06 was therefore generated as an **8 s Veo Lite take at the same flat 10 credits** and is trimmed to the 6 s pilot slot below (the brief's own verify range is "~6-8 s"). Omni 6 s was not used.
- Each take: live confirmation text was read before clicking — *"I'll generate 1 8-second … video using Veo 3.1 - Lite, interpolating … costing 10 credits?"* — then the plain **Approve** radio was clicked. **"Always approve in project" was never clicked.** No clip was filter-deleted; no prompt rewording was needed.
- Downloads: "720p Original size" menu item only, via the editor's Download media. All three files are native 1280x720 (see ffprobe below), not upscaled 360p.
- Helium: one own tab per take (fresh `https://flow.google.com/u/1/` tab, closed after each take) plus the initial `/u/0/` tab, also closed. Final `browse tabs` list: empty.

## Winners (all Take 1 accepted on first strip inspection; no Take 2s)

| beat | winner file | clean trim span for assembly | ffprobe |
|---|---|---|---|
| v7_03 (8 s slot) | `v7_03_t1.mp4` | **in 0.00 / out 7.93 — full clip** | h264 1280x720, 24 fps, 190 frames, 7.930 s, 2,885,425 B (+ AAC audio stream) |
| v7_05 (8 s slot) | `v7_05_t1.mp4` | **in 0.00 / out 7.93 — full clip** | h264 1280x720, 24 fps, 190 frames, 7.930 s, 3,012,986 B (+ AAC audio stream) |
| v7_06 (6 s slot) | `v7_06_t1.mp4` | **in 0.00 / out 6.00** (trim the 6.00–7.93 tail: Linh turns back toward camera-left/front; alternate span 2.00–7.93 ends on her front-facing dash pose if assembly prefers the end-frame look) | h264 1280x720, 24 fps, 190 frames, 7.930 s, 5,269,445 B (+ AAC audio stream) |

Trim timing basis (3 fps strips, tile = t/3): v7_06 holds the brace ~0–1 s, chain whips taut across the right half ~1.3–3.3 s knocking bandits back, Linh ducks by the wheel and sprints clear to the right ~4–5.7 s; cutting at 6.00 s ends the sprint before the direction reversal.

## Strip verdicts (3 fps contact strip per take, inspected visually)

- `v7_03_t1_strip.png` — **accept.** Locked MCU held. Linh (bob, white T, crossbody strap) matches `linh_sheet.png` faces: eyes lowered over the cracked plate → lifts the jade beads to her chest → gaze rises camera-left with quiet resolve; incense curls throughout; teal glow blooms at the beads mid-clip (strong on chest/hands ~4–5 s but the face stays clean). No face melt, no morph smear, no new objects. Progression matches start→end keyframes.
- `v7_05_t1_strip.png` — **accept.** Locked medium-wide. Elder turtle progressively lowers its head toward Linh, eye ignites teal, and the glowing shell ends cradled in her raised hands; her face (small, foreground-left) stays stable and recognizable, no melt/smear. Mist drifts behind. End state matches `v7_05_end.png`.
- `v7_06_t1_strip.png` — **accept (trimmed span above).** Chain bursts from the cage and whips in a clean taut arc (~1.3–3.3 s), bandits stagger back in dust, Linh ducks low by the wheel clutching her bag then sprints clear with hair streaming; final front-facing tiles keep the same face/bob/white-T. No face melt; mid-clip her face turns in profile (hair/face still coherent). Note the framing drifts wider than the locked start frame as she sprints — usable action, flagged for assembly.

Strips were built exactly per brief: `ffmpeg -vf "fps=3,scale=320:-2,tile=6x4"`.

## Credits (reconciles with `v7/CREDITS.md`)

- `/u/0` work: 8 (open read) → 8. Spent **0** (below the 10-credit take cost; routing rule invoked).
- `/u/1` personal: 930 → 920 (v7_03 t1) → 910 (v7_05 t1; the refused v7_06 6 s attempt in between spent 0, balance re-verified 910) → 900 (v7_06 t1 at 8 s).
- **Total spent: 30 credits ≤ 60 cap; 1 take/beat ≤ 2.** Every balance read (including two failed selector reads on v7_03, superseded by a 920 project-page read) is logged in `v7/CREDITS.md` with the reconciliation section.

## Method / lane artifacts (all under `v7/lanes/v7flow/`)

- `lane.py` — stepwise driver (open/balance/prepare/probe/decide/download/close) over the browse CLI; `flow_v7_drive.js` is a lane-local copy of the proven `runs/tools/flow_drive.js` with two added steps (`confirm_probe` waits for the radios and returns the cost text **without clicking**, `confirm_decide` clicks only the Approve/Reject radio chosen after the cost was read). `runs/tools/` untouched.
- `prompts/<beat>_prompt.txt` — `flow_prompt` from `beats-v7.json` with `@Linh` stripped; `prompt_<beat>_t1.txt` — the exact submitted prompt per take (model/duration/frame names + beat prompt). Submit format follows the proven v5 runner: "Make ONE video with Veo 3.1 Lite, N seconds, Frames to Video: first frame …, last frame … (10 credits). …"
- Frame copies uploaded from `C:/Users/tukum/AppData/Local/Temp/flow_v70{3,5,6}_{start,end}.png` (copies of the approved v7bible keyframes, per brief).
- `probe_<beat>_t1.json` — the confirm-probe captures showing the 10-credit Veo Lite confirmation per approved take; `<beat>_t1_ffprobe.json` — download-time probes.
- One operational note for future lanes: on v7_03 the first download wait (420 s in-page) timed out just before the clip finished rendering, and the "Open video in editor" tile then appeared; re-running the download step on the same project completed it with no extra spend. Balance reads work from the project page ("Account details") and a fresh home tab, but not from the `/edit/` page (no header avatar) — after-download balances were therefore read after navigating back.

## Done-when check

- Three accepted native-720p clips under `v7/lanes/v7flow/` (`v7_03_t1.mp4`, `v7_05_t1.mp4`, `v7_06_t1.mp4`), each ffprobe-verified 1280x720 and strip-inspected: **yes**.
- `v7/CREDITS.md` reconciles every balance drop, total_spent 30 ≤ 60: **yes**.
- This NOTES.md names the winning file and clean span per beat: **yes**.
- Helium tabs closed (final tab list empty): **yes**.
