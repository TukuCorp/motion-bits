Outcome: new b11 pair in v11/pilot/frames/ (1920x1080) via same-chat follow-up edits — darker muted grade, huge thuong luong, Linh 3/4 front both frames; v0 pair preserved as lanes/v11b11fix/b11_start_v0.png / b11_end_v0.png; compare.png (v0 vs new, labelled) built and opened with both new frames.
Credits: balance 940 → 940 on Personal Pro /u/1 (0 spent); NB3 calls 8/8, every reply free (0 credits), no quote > 0, no Reject needed; one Helium tab per phase, closed in finally; never signed in / switched accounts.
Start (accepted = b11_start_new3): all three fixes in — near-black muted grade, serpent head (fin crest to chin) ≈ his body height dwarfing Thuy Tinh, Linh same left-third position/size shell in both hands now 3/4 front face readable eyes to clash.
End (accepted = b11_end_new5, follow-up of fixed start): same aftermath as v0 — tall rock wall splitting wave, debris arc top-centre, both gods + serpent recoiling, Linh advanced foreground mid-stride keeping 3/4-front readable face, shell overhead both hands.
pose_check OK: python -X utf8 productions/tuong-gioi-storyboard/runs/tools/pose_check.py productions/tuong-gioi-storyboard/v11/pilot/frames/b11_start.png productions/tuong-gioi-storyboard/v11/pilot/frames/b11_end.png → OK ssim_bg=0.925 changed=0.272 (in [0.15, 0.35]).
Mean luma (Rec601, PIL/OpenCV via lane luma.py): start 86.86 (v0) → 61.62 new (−29.1%); end 84.05 (v0) → 60.61 new (−27.9%) — each ≥15% below v0.
Upload: b11_start.png + b11_end.png + compare.png → album "TG review" https://photos.google.com/u/1/album/AF1QipPsji3IJKB2jcpv0DUYAV2met9T5ER24UjzzyBK (tool: "3 items added", verified 10 items in album).
Defects: end serpent head vertical span ≈40% of frame vs Thuy Tinh body ≈42% (approx equal; head length >> body, start head ≥ body); end debris arc smaller than v0's; start fin crest touches top edge; Flow sparkle bottom-right on end (precedent accepted).

# v11b11fix notes — b11 pair follow-up edits (NB3, 0 cr), then phone review

Date: 2026-12-11. Brief: `productions/tuong-gioi-storyboard/v11/briefs/v11b11fix.md`. Rules: `plans/2026-12-11-tg-v11-workflow.md` §1b T1a (beasts may be huge, real anatomy) / T2 (near-black ~70%, muted) and §3b N4 (short follow-up edits in same chat with keep-clauses). Previous lane `v11/pilot/lanes/v11sheets/` driver copied here unchanged (`nb3_drive.js`, `run_nb3.py`, `phase.py`); all edits in the SAME Flow chat, project `0004a008-c1cb-4870-afc1-5d3ef6b119c7` on `/u/1` (`https://flow.google.com/u/1/project/0004a008-c1cb-4870-afc1-5d3ef6b119c7`), via the driver's `followup` step (reopen project URL, fill prompt, Enter), latest tile (`--tile -1`) downloaded at 2K and resized 1920x1080 Lanczos4 by the driver. Current pair copied to `b11_start_v0.png` / `b11_end_v0.png` in this lane BEFORE any overwrite. Writes only in `v11/pilot/frames/` (b11 pair) and this lane.

## Call chain (8/8 NB3, all outcome=ok, freeSeen=true, creditCost=null — run_log.jsonl)

| # | file | prompt | result |
|---|---|---|---|
| 1 | b11_start_new1.png | prompt_b11_start_fix1.txt (all 3 fixes, target = start image described vs end) | Linh 3/4 front ✓; luma 64.72 ✓; serpent head still ~26% ✗ |
| 2 | b11_start_new2.png | prompt_b11_start_serpent2.txt | serpent barely grew (~28%) ✗ |
| 3 | b11_start_new3.png | prompt_b11_start_serpent3.txt (foreground, head measured vs his body) | ACCEPTED start: head fin~0%→chin~43% ≈/≥ Thuy body 36–79% (~43%); luma 61.62 ✓ |
| 4 | b11_end_new1.png | prompt_b11_end_fix1.txt (aftermath of fixed start, keep 3 fixes) | aftermath ✓ (tall wall, debris, recoils, Linh advanced front) but serpent shrank ~28% ✗ |
| 5 | b11_end_new2.png | prompt_b11_end_serpent2.txt | head ~28% ✗ |
| 6 | b11_end_new3.png | prompt_b11_end_serpent3.txt (exact screen % 0–48) | head ~37% ✗ |
| 7 | b11_end_new4.png | prompt_b11_end_serpent4.txt (0–55%) | head ~37% ✗ |
| 8 | b11_end_new5.png | prompt_b11_end_serpent5.txt (recoil tilted DOWN, chin beside his waist) | ACCEPTED end: head ~40% vertical, length >> body, recoiling down over him; all else preserved |

Accepted files copied to frames: `b11_start.png` = b11_start_new3.png, `b11_end.png` = b11_end_new5.png. Superseded attempts kept in lane (new1/new2 start; end new1–new4).

## Visual check (opened: both new frames full-size, crops of new start right/Linh, and compare.png)

- Start: dark muted grade holds (near-black sky/shadows, cold lightning key, desaturated teal-grey water/sky, warm-muted skin/ochre, matte). Serpent: real river-serpent (wet scales, fin crest, open mouth, no rider/saddle/legs/claws/armour), neck arching from top-right over Thuy Tinh, coils in flood right edge; head dwarfs human Thuy Tinh (empty hands raised, separate). Linh: same left-third ledge position/size, shell raised in both hands, body/face 3/4 toward camera, face readable (crop checked), eyes toward clash. Gods' identity/costumes/layout and low rock wall kept.
- End: tall jagged rock wall centre-right splitting wave in spray, debris arc/falling rocks top-centre, Son recoiling staff-planted arm lowered, Thuy recoiling hands lowered, serpent recoiling head-down mouth open over him, Linh advanced to left foreground mid-stride shell overhead streaming jade light, face front-readable. Gods/serpent identities, layout, dark grade kept.
- Defects (also summary line 8): end head vertical span marginally under body height despite 4 enlargement attempts (head length and mass dwarf him; start meets ≥); end debris fan less dramatic than v0; start fin crest grazes top edge; Flow sparkle bottom-right on end/coil area (allowed precedent from v11sheets).

## Gates (exact)

- pose_check: `python -X utf8 productions/tuong-gioi-storyboard/runs/tools/pose_check.py productions/tuong-gioi-storyboard/v11/pilot/frames/b11_start.png productions/tuong-gioi-storyboard/v11/pilot/frames/b11_end.png` → `OK productions/tuong-gioi-storyboard/v11/pilot/frames/b11_end.png: ssim_bg=0.925 changed=0.272`. OK and changed in [0.15, 0.35].
- Luma: `python -X utf8 productions/tuong-gioi-storyboard/v11/pilot/lanes/v11b11fix/luma.py` (Rec601 mean, 0–255): v0_start 86.86 → new_start 61.62 (−29.1%); v0_end 84.05 → new_end 60.61 (−27.9%). Each ≥15% below its v0.
- Upload: `python -X utf8 productions/tuong-gioi-storyboard/review/gphotos_upload.py --album "TG review" --screenshot productions/tuong-gioi-storyboard/v11/pilot/lanes/v11b11fix/gphotos_album.png productions/tuong-gioi-storyboard/v11/pilot/frames/b11_start.png productions/tuong-gioi-storyboard/v11/pilot/frames/b11_end.png productions/tuong-gioi-storyboard/v11/pilot/lanes/v11b11fix/compare.png` → account t***@gmail.com via /u/1/, "uploaded batch of 3", "3 items added to album", "verified 10 item(s)", ALBUM_URL https://photos.google.com/u/1/album/AF1QipPsji3IJKB2jcpv0DUYAV2met9T5ER24UjzzyBK. (--screenshot pointed into this lane to honour the write-only constraint; upload behaviour identical.)

## Deliverables and writes

- `v11/pilot/frames/b11_start.png`, `v11/pilot/frames/b11_end.png` (1920x1080) — new pair.
- This lane: `b11_start_v0.png`/`b11_end_v0.png` (preserved pair), `b11_start_new1..new3.png`, `b11_end_new1..new5.png`, `compare.png` (1920x1160, 2x2 labelled v0 vs new — opened), `crop_new3_right.png`/`crop_new3_linh.png` (checks, opened), prompt files (8), driver copies, `run_log.jsonl` (8 ok), `balance_log.jsonl` (940 before/after; first balance read raced to null, immediate rerun read 940 — recorded in log), `luma.py`, `crop_check.py`, `make_compare.py`, `gphotos_album.png` (upload tool screenshot), this NOTES.md. Nothing else written; no Veo/video/audio. Helium: one tab per phase (balance + each NB3 call), each closed in `finally`; the upload tool opened/closed its own tab. The user's pre-existing Gmail tab was never touched.
