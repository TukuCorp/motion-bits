Outcome: v11 switched to look B (ink + limited colour). New b11 pair, b07 pair and Thach Sanh sheet in look B at 1920x1080 in `v11/pilot/frames/` + `v11/design/sheet_thach_sanh.png`; labelled `sheet.png` (1920x1740) made and opened.
Credits/calls: balance 940 -> 940 on Personal Pro /u/1 (balance_log.jsonl), 0 spent, no quote >0 ever shown, no Reject needed. NB3 calls 9/16: b11_start edits x3, b11_end x2, sheet_thach_sanh x1, b07_start x1, b07_end x2. One Helium tab per phase.py invocation, closed in finally; never signed in/switched.
Lint: `python -X utf8 V/tools/lint_beats.py` -> OK 14 beats 90.0 s (new STYLE_LOCK in beats + lint LOCK).
pose_check b11: OK ssim_bg=0.981 changed=0.168 (in [0.15,0.35]). pose_check b07: OK ssim_bg=0.967 changed=0.242 (in range). Commands use full `v11/pilot/frames/` paths, `runs/tools/pose_check.py`.
Files: frames/b11_start.png (=edit3), b11_end.png (=end v2), b07_start.png (=v1), b07_end.png (=end v2); design/sheet_thach_sanh.png (=try1); lane sheet.png; design/style_anchor_B.png (copy of B).
Defects: b11_start left forest-sliding weak (tiers/debris yes, explicit sliding forest patches no), serpent neck still partly S under its >=4 wave loops; shell reads as whole glowing turtle in b07/b11 ends; b07 Linh kneels in front between Thach's legs in start (brief said behind); small Flow sparkles (b11_end trough, Ly Thong back, sheet corner). No text/letters anywhere.
Upload: 4 frames + sheet_thach_sanh + sheet.png -> album "TG review" https://photos.google.com/u/1/album/AF1QipPsji3IJKB2jcpv0DUYAV2met9T5ER24UjzzyBK (6 added, verified 20 items; see §Upload).

# v11lookB notes — look B switch + b11 and b07 pilot pairs finished in look B (NB3, 0 cr)

Date: 2026-12-11. Brief: `productions/tuong-gioi-storyboard/v11/briefs/v11lookb.md`. Lane driver copied unchanged from `v11/pilot/lanes/v11epic/` (`nb3_drive.js`, `run_nb3.py`, `phase.py`) into `v11lookB/`. Reference order on fresh generations: image 1 `style_anchor_B.png` (style only), then character sheets in shot, then `linh_sheet.png`, each role named in prompt. Follow-up edits in same chats by the copied driver's `followup` step (no new inputs, prior chat references). Temp input copies with exact basenames in `C:/Users/tukum/AppData/Local/Temp/v11lookB/`. Writes only in the brief-named files, `v11/pilot/frames/` and this lane (plus Temp copies/upload staging).

## Part 1 — docs
- `plans/2026-12-11-tg-v11-workflow.md`: §3 STYLE_LOCK replaced with the look B lock verbatim; added line "Look B chosen 2026-12-11; style anchor image 1 = V/pilot/lanes/v11epic/b11_start_B.png" in §3; §1b T2 replaced with "ink-grey paper base, colour only as thin washes on key subjects, jade reserved for Linh's shell"; §3b N1 style anchor set to b11_start_B.png.
- `v11/beats-v11.json`: old lock swapped for the new lock in all 26 occurrences (13 `start_frame_prompt_en` prefixes + 13 `veo_prompt.lock`). `v11/tools/lint_beats.py` LOCK updated to match. Lint prints OK (above).
- `v11/design/style_anchor_B.png` copied from `v11epic/b11_start_B.png`. Old painterly frames preserved first in this lane: `b11_start_painterly.png`, `b11_end_painterly.png`, `b07_start_painterly.png`, `b07_end_painterly.png`.

## Call chain (9 NB3 generations, cap 16; run_log.jsonl, all outcome=ok, freeSeen or snippet "Free/0 credits", balance 940->940)
| # | name | project | result |
|---|---|---|---|
| 1 | b11_start_edit1 | 814b7a13 (B chat) followup | OK tile2/lineage download — wave towers above peak fixed; Linh still ~20%, serpent tiers weak |
| 2 | b11_start_edit2 | 814b7a13 followup | OK but near no-op (changed 0.022 vs edit1 by compare.py) — tiers/coils/sizes barely moved |
| 3 | b11_start_edit3 | 814b7a13 followup | OK — FINAL b11_start: Linh ~15%, gods ~11-12%, >=4 serpent loops, wave towers |
| 4 | b11_end_v1 | 814b7a13 followup | OK image, wall breaks wave + Thuy recoils, but Linh/serpent/Son barely moved; pose_check changed=0.096 (<0.15) rejected |
| 5 | b11_end_v2 | 814b7a13 followup | OK — FINAL b11_end: changed=0.168, Linh advanced to cliff edge, both gods recoil, serpent back, debris arcs |
| 6 | sheet_thach_sanh_try1 | 8798f6be NEW, inputs [style_anchor_B.png] | OK first try — FINAL sheet |
| 7 | b07_start_v1 | 0714f4a2 NEW, inputs [style_anchor_B.png, sheet_thach_sanh.png, linh_sheet.png] | OK first try — FINAL b07_start |
| 8 | b07_end_v1 | 0714f4a2 followup tile1 | OK image, spark burst + Linh risen, but Thach standing not crouched; changed=0.197 |
| 9 | b07_end_v2 | 0714f4a2 followup tile2 | OK — FINAL b07_end: Thach crouch-lunges shielding, changed=0.242 |
B-chat download note: the "Open image in editor" button count lagged the tile index on follow-ups (fallback clicked the largest lineage image); every download was verified by opening the image and by hash/compare against the previous candidate, so no wrong-tile frame was promoted. A pre-flight editor-info probe of the B project timed out finding tile buttons (no generation, no cost) and was not retried.

## Visual verdicts (each final opened full-size; sheet.png opened)
- **b11_start (edit3):** look B ink preserved, gods' identities/layout kept. (b) flood wall curls over clearly above the highest peak PASS; (d) Linh ~15% (head ~70% down, shoes ~85%), Son ~11%, Thuy ~12%, faces readable PASS; (c) serpent head > house at upper-right with loops at centre-arch, right coil, lower arch and bottom coil through the wave PASS-ish (neck segment still S-shaped); (a) left half has several ridge tiers/debris/waterfalls across it, but whole forests sliding off are not explicit (trees/debris on slopes only) PARTIAL. Small Flow sparkle at trough right edge.
- **b11_end (v2):** centre rock wall has broken the wave, spray column collapsed to foam at wall base, large rock debris arcs across centre sky, serpent head/neck thrown back upper-right, Son recoils arm-wide on peak, Thuy recoils arms-wide on wave, Linh advanced screen-right to the cliff edge over trough, shell jade forward, face readable in profile/3-4. PASS with sparkle defect above.
- **sheet_thach_sanh (try1):** four views of the same young woodcutter (front/3-4/profile/face close-up), plain brown short tunic open at chest, rope belt, big axe in front + shouldered in profile, kind-fierce face, human ~7-head proportions, look B ink. PASS. Minor: profile hand fingers merge slightly; tiny sparkle lower-right of close-up.
- **b07_start (v1):** cave ink look B, Thach matches his new sheet (wind-up, axe back both hands), Chan Tinh a HUGE real serpent filling right half (thick coils, huge fanged head, no arms/legs/claws/armour/glowing core), Ly Thong behind pillar lower-right, Linh kneeling braced with readable face looking up, jade shell at chest. Defects: Linh kneels in front between Thach's legs (not behind him), shell reads as a whole glowing turtle held in hands, cave centre is pale empty wash, sparkle on Ly Thong's back.
- **b07_end (v2):** axe spark/fire burst on serpent's foremost coil, serpent thrown back smoking with head recoiled up, Thach crouch-lunges low behind Linh shielding the gap axe lowered, Linh risen running screen-right with glowing shell gripped, face readable, Ly Thong flat behind pillar. Defects: crouch is a lunge rather than deep crouch, shell=turtle read as above, sparkle on Ly Thong.

## pose_check (exact finals)
```
OK productions/tuong-gioi-storyboard/v11/pilot/frames/b11_end.png: ssim_bg=0.981 changed=0.168
OK productions/tuong-gioi-storyboard/v11/pilot/frames/b07_end.png: ssim_bg=0.967 changed=0.242
```
Both OK by the tool (ssim_bg >= 0.80) and changed in [0.15, 0.35]. Rejected superseded: b11_end_v1 changed=0.096 (below 0.15 floor) despite tool OK.

## Upload
All Helium tabs were closed by phase.py `finally` before upload. Command: `python -X utf8 productions/tuong-gioi-storyboard/review/gphotos_upload.py --album "TG review" --screenshot productions/tuong-gioi-storyboard/v11/pilot/lanes/v11lookB/gphotos_album.png <4 frames> <design/sheet_thach_sanh.png> <lane/sheet.png>` (--screenshot into this lane per the v11epic precedent, to honour write-only-in-lane). Output (upload_verify.log): account t***@gmail.com via /u/1/, batch uploaded 6 files, "6 items added to album", verified 20 items, ALBUM_URL https://photos.google.com/u/1/album/AF1QipPsji3IJKB2jcpv0DUYAV2met9T5ER24UjzzyBK.

## Deliverables and writes
- `plans/2026-12-11-tg-v11-workflow.md` (§§1b T2, 3, 3b N1), `v11/beats-v11.json` (lock swap), `v11/tools/lint_beats.py` (LOCK), `v11/design/style_anchor_B.png`, `v11/design/sheet_thach_sanh.png`, `v11/pilot/frames/{b11_start,b11_end,b07_start,b07_end}.png` (1920x1080).
- This lane: driver copies, prompt files (b11 start edit1-3, b11 end v1-2, sheet, b07 start v1, b07 end v1-2), candidates (b11_start_edit1/2/3, b11_end_v1/v2, sheet_thach_sanh_try1, b07_start_v1, b07_end_v1/v2), `*_painterly.png` preserved originals, `sheet.png`, `make_sheet.py`, `compare.py`, `run_log.jsonl` (9 lines), `balance_log.jsonl` (940/940), `editor_info_result.json` (failed probe, no cost), `gphotos_album.png`, `upload_verify.log`, this NOTES.md. Nothing committed. No Veo/video/audio.
