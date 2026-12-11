# Brief v11sheets: Sơn Tinh + Thủy Tinh character sheets, then b11 frames with a reference pack (NB3, 0 cr)

Project root: `C:/Users/tukum/Downloads/motion-bits`
Read first: `plans/2026-12-11-tg-v11-workflow.md` §3 (STYLE_LOCK) and **§3b (NB3 recipe N1-N6)**; `productions/tuong-gioi-storyboard/v11/design/son-thuy-bible.md` §4-§5 (designs, character lines 5.1, staging line for b11 in 5.2, negative list 5.3).
Driver to copy into `productions/tuong-gioi-storyboard/v11/pilot/lanes/v11sheets/`: `productions/tuong-gioi-storyboard/v11/pilot/lanes/v11pnb3/` (it ran fine today; extend it to attach several images in order).
Style anchors (our own approved painterly frames; copy to `C:/Users/tukum/AppData/Local/Temp/` before attaching): `productions/tuong-gioi-storyboard/v9/pilot/frames/b10_end.png` (fire, ship, Linh) and `b05_start.png` (fog, fleet). Linh: `productions/tuong-gioi-storyboard/v7/lanes/v7bible/linh_sheet.png`. Never attach teardown frames or anything from `source/`.

## Goal
1. **Probe** (no generation): how many images Flow's image prompt accepts and how they are ordered; write it to `v11/pilot/FLOW-CAPS-NB3.md`.
2. `v11/design/sheet_son_tinh.png` and `sheet_thuy_tinh.png`: one turnaround sheet each (front, 3/4, profile, face close-up; plain dark neutral background; full body, human proportions), from STYLE_LOCK + the bible's 5.1 character line + negative list 5.3. Attach image 1 = `b10_end.png` and say in the prompt "image 1 is the painting style to match: brush texture, light and palette only, not its content".
3. `v11/pilot/frames/b11_start.png` (supersede the old one; keep the old as `v11/pilot/lanes/v11sheets/b11_start_golem.png`, same for the end): prompt order per N3 (camera + lens, light, back → mid → fore, then action) built from the bible's b11 staging line 5.2 + beats-v11.json b11 `start_frame_prompt_en` for Linh. Attach in this order and name each in the prompt: image 1 style anchor `b10_end.png`, image 2 `sheet_son_tinh.png`, image 3 `sheet_thuy_tinh.png`, image 4 `linh_sheet.png`. Both gods human-scale at about 28-34 % of frame height, power shown by the rock wall rising and the flood/rain wall; Linh on the left third at about 18 %, 3/4, shell raised.
4. `v11/pilot/frames/b11_end.png` as a **short follow-up edit in the same chat** (N4) with the bible's aftermath (rock wall split the wave, debris falling, Linh moved along the spine) and a keep-clause for camera, gods' identity and layout.
5. Fix defects with short follow-up edits, not new generations (boulder/wave cropped, extra limbs, text). Upscale the final b11 pair to 4K in Flow if the editor offers it at 0 cr, then downscale to 1920x1080 Lanczos4.

## Gates
- `python -X utf8 productions/tuong-gioi-storyboard/runs/tools/pose_check.py v11/pilot/frames/b11_start.png v11/pilot/frames/b11_end.png` (full paths) OK with changed in [0.15, 0.35].
- Your visual check against the bible's negative list, item by item (golem, glowing core, armour, horns, dragon rider...): write PASS/FAIL per item in NOTES.md.

## Constraints
- 0 credits; Personal Pro `/u/1`; any quote > 0 → Reject and stop. NB3 calls ≤ 18 (sheets ≤ 3 tries each). One Helium tab, yours, closed in a `finally`. Never sign in or switch accounts in Google's UI.
- Write only in `v11/design/` (the two sheets), `v11/pilot/frames/` (b11 pair), `v11/pilot/lanes/v11sheets/`, `v11/pilot/FLOW-CAPS-NB3.md`.

## Done when
1. Both sheets + the new b11 pair exist; `v11/pilot/lanes/v11sheets/sheet.png` shows sheets, old b11 pair and new b11 pair side by side, labelled; you opened it.
2. pose_check OK in range; negative-list check all PASS (or the failing item named).
3. NOTES.md starts with ≤ 10 summary lines (balance before/after, calls, how many images Flow accepts, defects).

## Report-back (mandatory last action)
`hc send t1m0 "v11sheets finished: 2 god sheets + new b11 pair, changed=<x>, Flow accepts <n> images, 0 cr"`
