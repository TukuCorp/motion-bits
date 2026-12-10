# v8veo notes — native-720p Veo 3.1 Lite F2V takes for Tưởng Giới v8 (7 new shots)

Date: 2026-12-10. Brief: `productions/tuong-gioi-storyboard/v8/prod/briefs/v8veo.md`.
Outcome: **ok — 7 accepted native-720p winners, 90 credits spent (hard cap 100), 9 paid takes, 2 filter-deleted generations at 0 net credits.**

## Winners

All clips h264 1280x720, 24 fps, 190 frames, 7.930 s, downloaded via "720p Original size" (native, not upscaled). Trim spans are exact-length windows of each shot's `dur` from `shots-v8.json`, chosen from the 3 fps strips to avoid tail reversals/smears. Machine-readable copy: `prod/takes/manifest.json`.

| shot | winner file | trim_in | trim_out | ffprobe |
|---|---|---:|---:|---|
| s01 | `prod/takes/s01_t1.mp4` | 0.00 | 6.00 | h264 1280x720, 24 fps, 7.930 s |
| s04 | `prod/takes/s04_t1.mp4` | 0.00 | 4.00 | h264 1280x720, 24 fps, 7.930 s |
| s06 | `prod/takes/s06_t1.mp4` | 0.00 | 6.00 | h264 1280x720, 24 fps, 7.930 s |
| s07 | `prod/takes/s07_t2.mp4` | 0.00 | 5.00 | h264 1280x720, 24 fps, 7.930 s |
| s08 | `prod/takes/s08_t2.mp4` | 0.00 | 5.00 | h264 1280x720, 24 fps, 7.930 s |
| s09a | `prod/takes/s09a_t1.mp4` | 0.00 | 5.00 | h264 1280x720, 24 fps, 7.930 s |
| s09b | `prod/takes/s09b_t1.mp4` | 0.00 | 3.00 | h264 1280x720, 24 fps, 7.930 s |

## Strip verdicts (3 fps, `fps=3,scale=320:-2,tile=6x4`, inspected visually per take)

- `s01_t1_strip.png` — **accept.** 5yo Linh face sharp throughout; small hand vow rises ~1.3–2 s and holds; lamp flicker, shadow feathers on net; **zero teal**; no melt. Trim 0.00–6.00 (hold after the vow, no reversal).
- `s04_t1_strip.png` — **accept.** Diagonal coin/joss-paper waterfall streams past; small Linh silhouette tumbles cleanly head-first, teal bag peek intact; Phoenix wingbeat sweeps across the moon. Trim 0.00–4.00.
- `s06_t1_strip.png` — **accept.** Chú Cuội raises pointing arm ~0.7 s in and holds; Linh level beside him, face clear/sharp, lantern sway subtle; Chị Hằng moon holds; no extra figures. Trim 0.00–6.00.
- `s07` original prompt (t1) — **flow_deleted.** Safety filter deleted the clip ("Video has been deleted"); balance verified unchanged, 0 net credits. Retried once with a neutral reword ("leaps across in a wide arc" instead of axe-drive/clash wording), which generated.
- `s07_t2_failed_strip.png` (safety-retry, superseded file kept in this lane as `s07_t2_failed_duplicate.mp4`) — **retake-candidate, rejected.** Duplicate Linh (two Linhs in frame at ~1 s, lane `s07check/f1.png`), Linh scale-teleports to the arch at ~2.5 s, teal wash covers her shirt at ~4 s, hero gains a white shirt by ~5 s. No clean 5.0 s span exists in this file.
- `s07_t2_strip.png` (Pass-2 visual retake, current winner; neutral prompt + "exactly ONE Linh figure … never duplicated … T-shirt stays plain white" fix) — **accept as best-available under the caps.** Full-frame checks (`s07check2/f1.png`, `f25.png`): single Linh, white shirt, face coherent, darting continuously to the arch 0–3.3 s; hero leap/serpent recoil clean. Residual defect: ~3.5–5.0 s the hero morphs to the arch beside Linh and her back catches teal glow (`s07check2/f4.png`), at small distant scale near the exit. Trim 0.00–5.00 keeps the clean head of the action and ends before the ~6.5 s tail reset visible in strip row 4. Assembly should expect the arch-morph in the last ~1.5 s of the slot.
- `s08_t1_strip.png` (superseded file kept in this lane as `s08_t1_superseded.mp4`) — **retake-candidate, rejected.** Strong first 3 s (full-res `s08check/f2.png`), then Sơn Tinh's body melts into the rising peaks (~3.5 s onward, head/arms embedded in rock), heavy black ink splatter 4–6 s, and a tail reset/loop at ~6 s with the beam vanishing. No clean 5.0 s span.
- `s08` retake attempt 1 — **flow_deleted** (0 net credits, balance verified unchanged). Retried with a simplified neutral prompt (see Pass 2 below); its first 420 s download wait timed out, project page inspected (generation started, not deleted), download re-run on the same project with no extra spend.
- `s08_t2_strip.png` (current winner) — **accept.** Sơn Tinh stays fully visible lifting rocks/peaks on the left throughout; peaks rise beside him; dragon wave crests with smooth white foam on the right (no splatter); Linh sprints the center ridge with the `#2fbfa5` beam intact in every tile (beam flares where it meets the mist ~2.7–4 s); final pose holds with no reset through 7.93 s. Trim 0.00–5.00.
- `s09a_t1_strip.png` — **accept.** Linh's face sharp/stable in all tiles; teal ring expands cleanly ~0–4.5 s burning the talismans (small flame accents on the burning papers); Kim Quy's eye ignites teal ~2.7 s and holds; settles with no reversal. Trim 0.00–5.00.
- `s09b_t1_strip.png` — **accept.** Zero face melt; one slow blink ~0.7–1.3 s; single luminous teal tear slips down the cheek; faint grandmother silhouette holds cleanly inside the halo. Trim 0.00–3.00.

## Routing, prompts, and credit discipline

- Preflight: all 14 keyframes present under `prod/frames/`; all 7 `veo_motion_prompt` texts extracted from `shots-v8.json` verified free of `@Linh` tokens (frames-only F2V). Lane-local copies: `flow_v8_drive.js` + adapted `lane.py` (dest `prod/takes/<shot>_t<n>.mp4`, temp copies `flow_v8_<shot>_{start,end}.png`, brief-exact prompt format requesting 8 s). `v7/` and `runs/tools/` untouched.
- Account order honored: **Work `/u/0` first** — fresh 50 cr read at open (12:10 UTC, outside the ~14:00–17:00 UTC peak block); spent down 50 → 0 over s01, s04, s06, s07 safety-retry, s08_t1. Only then closed `/u/0` and opened **Personal Pro `/u/1`** (950 cr read) for s09a, s09b, and both Pass-2 retakes. Google's in-page account switcher never used; no sign-in/2FA/captcha prompt ever appeared. No 360p Omni anywhere.
- Every generation: fresh Helium tab on the active account, start+end attached in order (verified `ingredients=2` in every prepare), `confirm_probe` read aloud before deciding. Each live quote read **"generate 1 8-second video using Veo 3.1 - Lite … costing 10 credits"**; `running_spent + 10 <= 100` verified before each plain **Approve**; "Always approve in project" never clicked. Full ledger with `running_spent` column and reconciliation: `prod/CREDITS.md`.
- Credits: **total_spent = 90 <= 100** (9 paid takes x 10 cr). Paid per shot: s07 = 2 (safety-retry + visual retake), s08 = 2 (t1 + retake2), all others = 1. The two filter-deleted generations (s07 original, s08 retake attempt 1) cost 0 net (balances verified unchanged immediately after). Pass 2 was spent only on strip failures (s07, s08); s09a passed on Take 1 so its planned retake budget was saved. Superseded paid files are kept in this lane folder (`s07_t2_failed_duplicate.mp4`, `s08_t1_superseded.mp4`), not in `prod/takes/`, so `prod/takes/` holds exactly the 7 winners + `manifest.json`.
- Per-shot prompt artifacts: `prompts/<shot>_prompt.txt` (verbatim from shots-v8.json), `prompt_<shot>_t<n>.txt` (exact submitted prompt), `prompts/s07_prompt_neutral.txt`, `prompts/s07_prompt_retake.txt`, `prompts/s08_prompt_retake.txt`, `prompts/s08_prompt_retake2.txt`; `probe_<shot>_t<n>.json` captures each live 10-credit quote; `<shot>_t<n>_ffprobe.json` per download. Frame-level defect checks for s07/s08 verdicts kept in `s07check/`, `s07check2/`, `s08check/`.

## Closeout

- Done-when: 7 winners under `prod/takes/`, each ffprobe-verified 1280x720 and strip-inspected: **yes**. `prod/takes/manifest.json` lists winner path + exact `[trim_in, trim_out]` per shot (trim length = shot `dur`, within clip duration): **yes**. `prod/CREDITS.md` reconciles every balance read, total 90 <= 100: **yes**. This NOTES.md names winners, trims, verdicts, credits: **yes**.
- Helium: one own tab at a time, each closed after its balance read; final `browse tabs --action list` returned `{"tabs":[]}`.
- Writes confined to `prod/takes/`, `prod/lanes/v8veo/`, and `prod/CREDITS.md`. `shots-v8.json`, `prod/frames/`, `v7/`, `runs/tools/` untouched. Nothing committed. No subagents launched. No warps/heat-haze — raw Flow takes only.
