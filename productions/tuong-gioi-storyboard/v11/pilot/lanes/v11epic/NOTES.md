Outcome: 3 epic-wide b11 variants in this lane (1920x1080) — A thủy mặc mono+jade (=A2), B ink+limited colour (=B3), C painterly dark (=C3) — same extreme-wide composition (rising range left, sky-tall wave+colossal serpent right, collision centre, tiny Linh foreground); variants.png 2x2 with current b11_start built and opened. v11/pilot/frames/ NOT overwritten.
Credits: balance 940 -> 940 on Personal Pro /u/1 (balance_log.jsonl), 0 spent. NB3 submissions 11/12 (10 successful generations + 1 Flow-error attempt; recovery download not a generation) — see call chain. No quote >0, no Reject needed. One Helium tab per phase, closed in finally; never signed in/switched.
Files: b11_start_A.png, b11_start_B.png, b11_start_C.png, variants.png (1920x1160); superseded tries kept as *_v0/*2/*3 in lane.
Defects: gods still over 10-14% spec in A (Son ~16%, Thuy ~22%); Linh ~20% A/B and ~25% C vs 15-18% spec (facing now readable in all three); wave crest reaches below the highest peak in all three (strict "taller than mountains" FAIL, wall itself colossal); C's shell reads as a whole glowing turtle; A Thuy's hands touch the serpent's neck (feet separate on wave).
Upload: 3 variants + variants.png -> album "TG review" https://photos.google.com/u/1/album/AF1QipPsji3IJKB2jcpv0DUYAV2met9T5ER24UjzzyBK (verified 14 items; see §Upload).

# v11epic notes — Sơn Tinh–Thủy Tinh clash made epic: 3 look variants of b11 (NB3, 0 cr)

Date: 2026-12-11. Brief: `productions/tuong-gioi-storyboard/v11/briefs/v11epic.md`. Driver copied unchanged from `v11/pilot/lanes/v11b11fix/` (`nb3_drive.js`, `run_nb3.py`, `phase.py`) into this lane. Attach order all variants: image 1 style (A/B `s08_start.png` style-only; C `b10_end.png`), image 2 `sheet_son_tinh.png`, image 3 `sheet_thuy_tinh.png`, image 4 `linh_sheet.png`, each role named in prompt (workflow §3b N1/N3). Prompts: `prompt_b11_start_A/B/C.txt`, follow-ups `prompt_b11_start_*_fix1.txt`, C2 `prompt_b11_start_C_fix2.txt`. Temp anchor copies in `C:/Users/tukum/AppData/Local/Temp/` (exact basenames). Writes only in this lane (plus Temp anchor/upload staging); `v11/pilot/frames/` untouched (read-only for the variants grid's 4th cell).

## Call chain (11 submissions, cap 12; run_log.jsonl)

Server restarts aborted several shell calls while their python kept running in background; checking log/process before any re-issue kept this honest. Outcome:

| # | log name | project | result |
|---|---|---|---|
| 1 | b11_start_A | 03014aa4 | OK — A v1 (gods ~20%, Linh profile) |
| 2 | b11_start_B (d213) | d213d65a | OK but Thuy astride serpent + jade beam — REJECTED base |
| 3 | b11_start_B (814) | 814b7a13 | OK — good B base (Thuy separate, gods ~13%, Linh profile) |
| 4 | b11_start_C (f17) | f17bb2ad | OK — superseded by duplicate below |
| 5 | b11_start_C (6924) | 69240a27 | OK — C base (Linh ~40% back-view) |
| 6 | b11_start_A2 attempt 1 | 03014aa4 | Flow error "Something went wrong"; driver re-downloaded tile 0 (MD5 identical to A v0) — submission counted, no image |
| 7 | b11_start_A2 (background dup of #6) | 03014aa4 | OK tile 1 — Linh face readable; FINAL A |
| 8 | b11_start_B2 | d213d65a | OK but rider+beam returned with readable Linh — REJECTED |
| 9 | b11_start_B3 | 814b7a13 | OK — Linh readable, no beam, Thuy separate; FINAL B |
| 10 | b11_start_C2 | 69240a27 | OK — Linh ~25% profile, shell overhead; superseded |
| 11 | b11_start_C3 | 69240a27 | Generation OK (tile 2) but outcome=no_download_file |
| — | b11_start_C3_recovery | 69240a27 | Download-only recovery of tile 2 (`recover_c3.py`), resized 1920x1080 — FINAL C, not a generation |

Finals promoted by local copy (MD5 verified): A=A2 `1fe6c5852b0e`, B=B3 `1e1c8bdadaad`, C=C3 `c32e61067a25`. Rejected/superseded tries preserved in lane (`*_v0`, `b11_start_B2.png`).

## Composition check per variant (opened full-size: finals + variants.png)

Common spec: extreme wide low camera on cracked spine, ~45% storm sky, range tearing up left, wave taller than mountains right with colossal serpent, centre collision brightest, tiny villages/rice/dyke below, Linh 15-18% 3/4-front foreground left, gods 10-14%, nothing banned. Sizes are visual estimates from the opened frames.

### A — thủy mặc mono + jade (final = A2)
- Style (mono ink on rice paper, only jade #2fbfa5): PASS
- Mountain range rising in tiers, soil waterfalls: PASS (tiers + waterfalls; sliding forests implied by debris/trees on slopes)
- Sky-tall wave: FAIL strict — curling pale wall is colossal but its crest (~41% down) sits below Son's peak (~33% down)
- Giant serpent: PASS (head upper-right, fin crest, smooth wet head, neck arching through wave, coils in flood)
- Collision spray centre, tallest/brightest: PASS
- Villages/rice fields/bamboo dyke below: PASS (tiny, lower-left/centre)
- Linh size/facing: FAIL size ~20% (spec 15-18); PASS facing (3/4, face readable, running, shell forward flaring jade)
- Gods' size: FAIL (Son ~16%, Thuy ~22% vs 10-14%); human proportions/identity PASS; Thuy feet planted on wave separate from serpent (hands touch its neck — borderline, noted)
- Nothing banned: PASS (no golem/armour/horns/trident/rider/beam; plain staff thrust skyward, lightning silhouette)

### B — ink + limited colour (final = B3)
- Style (ink + ochre earth/Son, teal-black water, jade shell only): PASS
- Mountain range rising: PASS (ochre tiers, soil waterfalls, debris)
- Sky-tall wave: FAIL strict — teal-black wall curls over but crest (~40% down) below peak (~31% down)
- Giant serpent: PASS (head upper-right larger than houses, fin crest, arching neck + coils)
- Collision spray: PASS (bright white centre, taller than figures)
- Villages/rice fields/dyke: PASS (tiny below centre-left)
- Linh: FAIL size ~20% (slight over); PASS facing (3/4 readable, running, shell forward, NO beam)
- Gods' size: PASS (Son ~13%, Thuy ~13%; Thuy on own feet on crest separate, arms driving wave down)
- Nothing banned: PASS

### C — painterly dark (final = C3)
- Style (STYLE_LOCK matte, near-black, one cold lightning key): PASS
- Mountain range rising: PASS (main peak cluster + background range, waterfall; less "whole range tearing" than A/B)
- Sky-tall wave: FAIL strict — crest ~33% down vs peak ~35% down, roughly equal not taller
- Giant serpent: PASS (colossal, head upper centre-right, fin crest, body arching through wave)
- Collision spray: PASS (brightest, centre)
- Villages/rice fields/dyke: PASS (tiny houses/fields bottom centre-right, dyke lines)
- Linh: FAIL size ~25% (spec 15-18); PASS facing (3/4 readable, running, shell held forward at chest); defect: shell still reads as a whole glowing turtle
- Gods' size: PASS (Son ~13%, Thuy ~14%, separate on crest)
- Nothing banned: PASS (Flow sparkle bottom-right, precedent accepted)

All three: strong diagonal lower-left Linh → upper-right serpent head PASS; dark-mass vs pale-water value grouping PASS; gods human-proportioned (scale from land/water, not bodies) PASS anatomy.

## Credits
Balance before 940 (`balance_log.jsonl` line 1, Personal Pro /u/1, <personal-account>) → after 940 (line 2). Every successful generation's Flow reply stated Free / 0 credits; no positive quote ever shown, no Reject click ever needed (driver auto-rejects >0). Helium: one tab per phase via `phase.py`, closed in `finally`; the user's own tab(s) never touched for signing in; tabs list empty of lane tabs at end. (C3's agent reply used "(0 credits)" phrasing the driver's freeSeen regex missed — balance 940→940 is the proof.)

## Upload
`python -X utf8 productions/tuong-gioi-storyboard/review/gphotos_upload.py --album "TG review" --screenshot productions/tuong-gioi-storyboard/v11/pilot/lanes/v11epic/gphotos_album.png b11_start_A.png b11_start_B.png b11_start_C.png variants.png` → account t***@gmail.com via /u/1/, batch uploaded (selector attempt timed out, menu fallback succeeded), "4 items added to album", verified 14 item(s) (10 prior + these 4; timestamp-label check passed for all 4), ALBUM_URL https://photos.google.com/u/1/album/AF1QipPsji3IJKB2jcpv0DUYAV2met9T5ER24UjzzyBK. Full output preserved in `upload_verify.log` (the tool was re-run once after a server restart lost the first run's stdout; the re-run's add-step found the files already in the album by timestamp and re-verified). --screenshot pointed into this lane to honour the write-only-in-lane constraint; upload behaviour identical.

## Deliverables and writes
- This lane: `b11_start_A.png` / `b11_start_B.png` / `b11_start_C.png` (1920x1080 finals), `variants.png` (1920x1160, 2x2 labelled A/B/C/current, opened), prompt files (3 initial + A/B/C fix1 + C fix2), driver copies (`nb3_drive.js`, `run_nb3.py`, `phase.py`), `run_log.jsonl` (12 lines incl. recovery), `balance_log.jsonl` (2 lines, 940/940), `make_variants.py`, `recover_c3.py`, `gphotos_album.png` (upload tool screenshot), `upload_verify.log`, superseded tries (`*_v0`, `b11_start_A2/B2/B3/C2/C3.png`), this NOTES.md, `__pycache__/`.
- Nothing written to `v11/pilot/frames/`; no Veo/video/audio; nothing committed. Temp copies only outside repo (`s08_start.png`, `b10_end.png`, `sheet_son_tinh.png`, `sheet_thuy_tinh.png`, `linh_sheet.png` in Temp; gphotos staging temp).
