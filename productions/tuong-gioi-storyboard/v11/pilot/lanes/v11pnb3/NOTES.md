Outcome: completed with defects noted — 4 PNGs at 1920x1080 in v11/pilot/frames/, both pose_check pairs OK with changed in [0.15, 0.35], 0 credits.
Balance before = after = 940 (Personal Pro /u/1, home-page reads before and after; balance_log.jsonl).
NB3 calls: 8 generations / 16 cap, all outcome=ok, freeSeen in run_log (b11_start 3 tries, b11_end 2, b07_start 2, b07_end 1).
Linh height/position (grid-measured on 1920x1080, see measure_*.png): b11_start ~26% tall, centre x~26% (left third; staging 18% — within +8 pts); b11_end ~27%, centre x~34% (moved screen-right along spine).
Linh b07: b07_start ~50% tall, centre x~31% (left-center; staging 32% — OVERSIZED, +18 pts, defect); b07_end ~43%, centre x~28% (pushed up behind Thạch Sanh).
Faces: b07 both clear 3/4 readable; b11 profile faces readable on zoom, bodies 3/4-back — weaker than spec, noted below.
Defects: b07 Linh oversized vs 32% staging (both frames); b11 boulder cropped by top edge in start; b11 end dragon head still intact (wave split at wall below it); b07 end Linh's screen-right move is small (mainly upright + shell raised); Flow sparkle bottom-right on b11 frames.
No text/letters in any frame. ONE Helium tab (1960418517) opened and closed; tabs list empty after close.

# v11pnb3 notes — pilot keyframes for v11 (b07 Thạch Sanh, b11 Sơn–Thủy), NB3 at 0 credits

Date: 2026-12-11. Brief: `productions/tuong-gioi-storyboard/v11/briefs/v11pnb3.md`.
Beats: `productions/tuong-gioi-storyboard/v11/beats-v11.json` b07 + b11 (`start_frame_prompt_en`, `end_frame_delta_en`, `staging`, `action_verb`, `others_motion`). Rules: `plans/2026-12-11-tg-v11-workflow.md` §§0, 1, 3 (R1 integrated painting, R2 staging, R3 mid-action, R4 aftermath, R6). Order executed: **b11_start first**, then b11_end, then b07_start, b07_end.

## Credits and call count

- Account: Personal Pro `/u/1/` (<personal-account>, PRO), ONE Helium tab opened by this lane (id 1960418517, `browse tabs --action new --browser helium --url https://flow.google.com/u/1/`), closed at the end (`browse tabs --action close`; list afterwards `{"tabs":[]}`).
- **Balance before: 940** (home page https://flow.google.com/u/1/ read before any generation).
- **Balance after: 940** (navigated back to https://flow.google.com/u/1/ home page and re-read after all runs; also read 940 on the project page in between). **0 credits spent, balances equal.** Every agent reply stated Free / 0 credits in some variant (`run_log.jsonl` `freeSeen=true` except b11_end v1 `freeSeen=false` — its snippet shows "Free, 0 credits" wording the regex missed; unchanged 940 is the proof). No Approve/Reject radios ever appeared; driver would have clicked Reject on any positive cost. No sign-in / account-switch / 2FA / captcha prompt ever appeared.
- **NB3 calls: 8 / 16 cap** (`run_log.jsonl`, all `outcome=ok`, no prepare_errors): b11_start ×3, b11_end ×2, b07_start ×2, b07_end ×1. Per-frame try caps honoured (b11 ≤3, b07 ≤2). Superseded attempts kept in this lane folder as `<name>_vN.png`.
- Driver: lane-local copy of the proven v10 driver (`nb3_drive.js`, `run_nb3.py` copied unedited from `v10/pilot/lanes/v10pnb3/`; `balance.py`/`post.py` written for this lane). `v10/`, `v7/` and `runs/tools/` untouched. Identity reference `linh_sheet.png` copied to `C:/Users/tukum/AppData/Local/Temp/` before attaching (face/hair/clothes only). Starts attached linh_sheet (1 ingredient); ends attached the approved start frame alone (1 ingredient, Temp copy `b11_start.png` / `b07_start.png`). All frames resized from 2720x1530 2K downloads to 1920x1080 with `cv2.INTER_LANCZOS4`, loaded unicode-safe via `cv2.imdecode(np.fromfile(...))` (driver). No Veo, video or audio generated.

### Prompt derivations

- `b11_start` / `b07_start` (final attempts): `start_frame_prompt_en` **verbatim** (starts with the STYLE_LOCK), followed by the proven NB3 wrapper ("create ONE single image only, native 2K, 16:9. Tell me the credit cost before generating. Use the attached character sheet (linh_sheet.png) for Linh's face, hair and clothes only; the picture STYLE comes from this prompt.") plus a scale/pose reinforcement sentence (Linh at her `linh_height_pct`, 3/4 face readable, both opponents mid-wind-up). Retry prompts (`prompt_b11_start_retry.txt`, `prompt_b11_start_retry2.txt`, `prompt_b07_start_retry.txt`) strengthened the scale with explicit frame-percent head/feet positions after v1 attempts missed Linh's size.
- `b11_end` / `b07_end`: NB3 edit of the approved start (sole ingredient) with `end_frame_delta_en` verbatim + "Keep the camera, the valley layout, the palette and Linh's identity unchanged." plus a large-aftermath amplification sentence (R4) so the edit is not a near-copy; the b11 retry amplified further (named the five large changes: debris fan, new rock wall, recoiling gods, Linh moved ~10% of frame width right, falling rain/rock) after v1 measured changed=0.121.

### Retries (superseded attempts kept in this lane folder)

| frame | attempts | reason |
|---|---|---|
| b11_start | v1 → v2 → v3 (final) | v1: excellent faces/gods but Linh ~53% of frame height (foreground giant) vs 18% staging. v2: Linh ~22% at left third but back-view (face hidden) and boulder cropped at top. v3 (final): Linh ~26% at left third, face in profile looking toward clash, both gods mid-wind-up, boulder held overhead (top slightly cropped, see defects). Kept `b11_start_v1.png`, `b11_start_v2.png`, `b11_start_v3.png` (= final). |
| b11_end | v1 → v2 (final) | v1 read as aftermath (boulder shattered, rock wall risen) but pose_check changed=0.121 (< 0.15 R4 floor) and Linh had not visibly moved. v2 amplified: changed=0.193, Linh clearly moved screen-right along the spine with a jade trail. Kept `b11_end_v1.png`, `b11_end_v2.png` (= final). |
| b07_start | v1 → v2 (final) | v1: face excellent but Linh ~76% visible height, cropped at the knees/shins at the bottom edge, plus a stray sword in the rocks at left. v2: full body head-to-shoes, face clear 3/4, Thạch Sanh mid-wind-up, serpent rearing in fire, Lý Thông behind pillar — but Linh still ~50% tall vs 32% staging (2-try cap reached, accepted with defect noted). Kept `b07_start_v1.png`, `b07_start_v2.png` (= final). |
| b07_end | v1 (final), no retry | Thạch Sanh landed crouched centre with axe lowered, serpent recoiled sparking/smoking screen-right, Linh pushed up behind him clutching the glowing shell, sparks raining. pose_check OK changed=0.298. Kept `b07_end_v1.png` (= final). |

## Deliverables (in `productions/tuong-gioi-storyboard/v11/pilot/frames/` — exactly these 4, 1920x1080 RGB)

Resized from 2720x1530 2K downloads with `cv2.INTER_LANCZOS4`.

| file | dimensions | visual verdict |
|---|---|---|
| `b11_start.png` (v3) | 1920x1080 | Wide valley torn in two, one integrated painting. Screen-left Sơn Tinh (dark stone body, ember-orange core cracks) leans into his wind-up hoisting the whole boulder overhead with both arms; screen-right Thủy Tinh (teal scale armor, fist drawn back) stands on the coiled dragon wave, wave arched and unbroken; forked lightning centre. Linh on the cracked rock spine at the left third, ~26% of frame height, side-on in profile facing the clash, jade shell raised overhead in both hands, crossbody bag visible. **Defect:** boulder top is clipped by the top frame edge; Linh's body is 3/4-back with face in strict profile (readable on zoom, small at full frame) rather than a clear 3/4 front face. Flow sparkle bottom-right (allowed). |
| `b11_end.png` (v2) | 1920x1080 | Same valley/camera/palette ~seconds later, clear aftermath: boulder gone from Sơn Tinh's hands, big rock fragments arcing/falling across the top-centre sky; a tall jagged **new rock wall** stands centre-valley splitting the wave with white foam; Sơn Tinh recoils arms-down screen-left, Thủy Tinh recoils on the wave screen-right; Linh has **moved screen-right along the rock spine** closer to the wall, shell overhead streaming a jade trail, rain/debris falling around her. **Defect:** dragon head itself remains intact above the wall (split reads at the wall/waterline, not through the head). Flow sparkle bottom-right (allowed). |
| `b07_start.png` (v2) | 1920x1080 | Demon cave mouth, one warm firelight source from frame-right torches/burning debris, sparks and smoke. Upper centre Thạch Sanh **mid-wind-up**, axe drawn back over his shoulder, leaning back in loincloth; screen-right the many-armed serpent Chằn Tinh **rears** with open jaws over fire-wreathed coils; Lý Thông's dark silhouette crouches behind the pillar lower screen-right. Linh full-body at left-center braced low behind Thạch Sanh, face clear 3/4 right looking up at the serpent, both hands clutching her crossbody bag with the jade shell glowing at her chest. **Defect:** Linh ~50% of frame height vs 32% staging (see measurements); serpent fire is at its coil base rather than wreathing the foremost coil. |
| `b07_end.png` (v1) | 1920x1080 | Aftermath, same cave/camera/palette: serpent's coils thrown back screen-right smoking with axe sparks raining through the smoke and a strike spark on its body; Thạch Sanh has landed **crouched centre-frame** shielding the gap, axe lowered to the ground; Linh pushed halfway up behind him toward the cave-mouth light, face 3/4 right readable, glowing shell gripped in both hands at her chest; Lý Thông presses low behind the pillar lower screen-right. **Defects:** Linh's screen-right travel is small (she reads mainly as risen from the brace, still left of Thạch Sanh); the shell is held in her hands rather than glowing from the bag. |

Inspection artefacts (lane only): `sheet.png` (below), `measure_<beat>.png` (5%-row / 10%-column grid overlays used for the Linh measurements), `crop_<beat>_linh.png` (2× Linh crops used to verify faces).

## pose_check (exact output)

Commands: `python -X utf8 productions/tuong-gioi-storyboard/runs/tools/pose_check.py productions/tuong-gioi-storyboard/v11/pilot/frames/b11_start.png productions/tuong-gioi-storyboard/v11/pilot/frames/b11_end.png` (and likewise b07). Superseded attempt noted: b11_end v1 `OK … b11_end.png: ssim_bg=0.998 changed=0.121` — OK by the tool's own 0.02–0.35 band but below this brief's R4 floor of 0.15, hence the retry.

```
OK productions/tuong-gioi-storyboard/v11/pilot/frames/b11_end.png: ssim_bg=0.998 changed=0.193
OK productions/tuong-gioi-storyboard/v11/pilot/frames/b07_end.png: ssim_bg=0.967 changed=0.298
```

Both pairs OK (ssim_bg ≥ 0.80) **and** changed in [0.15, 0.35]: b11 = 0.193, b07 = 0.298. `post.py` final check re-ran both on the final files with identical values.

## Linh staging measurements (grid read on measure_*.png, 1920x1080)

Method: each final frame overlaid with horizontal lines every 5% of height and vertical lines every 10% of width (`measure_*.png` in this lane); Linh's top-of-head and shoe lines and her body-centre x read off the grid, then confirmed on 2× crops (`crop_*_linh.png`). Heights are full head-to-shoe extents.

| frame | staging | measured height | measured position | verdict |
|---|---|---|---|---|
| b11_start | left third, 18%, 3/4 right | ~26% (head ~62% down, shoes ~88% down) | body centre x ~26% (left third) | height within +8 pts of staging ✓; position ✓; face profile only (body 3/4-back) — partial |
| b11_end | (delta: moved screen-right along spine) | ~27% (head ~63%, shoes ~89%) | body centre x ~34% | moved right vs start ✓, height consistent ✓; profile face as above |
| b07_start | left-center, 32%, 3/4 right | ~50% (head ~42%, shoes ~92%) | body centre x ~31% (left-center) | position ✓, face clear 3/4 ✓, **height +18 pts over staging ✗ (defect; ≥30% brief goal met, R2 action range 30–50% essentially met)** |
| b07_end | (delta: pushes up toward light screen-right) | ~43% (head ~41%, shoes ~84%) | body centre x ~28% | pushed up ✓, clear 3/4 face ✓; screen-right travel small; height above staging as in start |

No frame has text/letters/watermark (checked full-frame and in crops; only the allowed Flow sparkle bottom-right on the two b11 frames).

## Linh identity and other defects

- **Identity:** `linh_sheet.png` canon = black chin-length bob, white t-shirt, dark rolled jeans, canvas crossbody bag with jade shell, black flats. b07 (both): bob/tee/jeans/flats/bag all match canon; face matches the sheet's 3/4 view well (start: shell glowing in bag; end: shell held glowing at chest). b11 (both): bob/white tee/rolled jeans/flats/bag strap match; shell is a glowing whole turtle held overhead (start) — shape reads as a small turtle rather than a flat engraved shell map, hue `#2fbfa5` consistent. Bag in b11 also shows a second green glint at its mouth (shell-in-bag + shell-in-hands double-read) — minor.
- **b11_start:** boulder clipped by the top edge (whole mass readable, top cut). Linh's face is a small strict profile and her torso is turned away (3/4-back): at full frame she reads as "small girl facing the gods from behind-side", not the spec's readable 3/4 face. This was the best of the 3 allowed tries (v1 face-clear but ~53% tall; v2 ~22% but pure back view).
- **b11_end:** dragon head/neck intact above the new wall; the "wave split by the rock wall" reads in the water/foam at the wall, not through the crest. Thủy Tinh's pose changes little between start/end (recoil reads mainly via Sơn Tinh and the debris/wall).
- **b07_start:** Linh oversized (~50% vs 32%) — she dominates the left foreground more than the staging intends, though the shot still reads as one integrated painting with all bodies mid-action. Serpent's fire sits at the coil base.
- **b07_end:** Thạch Sanh's crouch and the serpent's recoil/sparks are strong; Linh's push-up reads, but her net screen-right displacement is small and her shell has left the bag into her hands.
- **Residual Flow sparkle** bottom-right on both b11 frames (allowed by the v10 precedent); none noticed on b07 finals.

## Visual inspection — sheet.png

`productions/tuong-gioi-storyboard/v11/pilot/lanes/v11pnb3/sheet.png` (1440x608): canon `linh_sheet.png` beside the four final frames, each labelled (`b11_start (v3 final)`, `b11_end (v2 final)`, `b07_start (v2 final)`, `b07_end (v1 final)`). Inspected by opening the sheet, each full frame, its grid aid and its 2× Linh crop directly.

## Closeout

- Balance before/after: **940 → 940 (0 spent)**, both read on the /u/1 home page; NB3 calls **8 / 16** (b11_start 3, b11_end 2, b07_start 2, b07_end 1), all `outcome=ok` in `run_log.jsonl`, no prepare errors, no Reject clicks needed.
- Helium tab 1960418517 (this lane's only tab) **closed** via `browse tabs --action close --tab 1960418517`; `browse tabs --action list` afterwards returned `{"tabs":[]}`.
- Writes confined to `v11/pilot/frames/` (4 PNGs), `v11/pilot/lanes/v11pnb3/` (copied driver `nb3_drive.js`/`run_nb3.py`, `balance.py`, `goto_home.js`, `setup_prompts.py`, `make_b11_retry.py`, `make_b11_retry2.py`, `make_b11_end_retry.py`, `make_b07_retry.py`, `make_crops.py`, `post.py`, prompt files incl. retries, `run_log.jsonl`, `balance_log.jsonl`, superseded attempts `b11_start_v1.png`, `b11_start_v2.png`, `b11_start_v3.png`, `b11_end_v1.png`, `b11_end_v2.png`, `b07_start_v1.png`, `b07_start_v2.png`, `b07_end_v1.png`, `measure_*.png`, `crop_*_linh.png`, `sheet.png`, this NOTES.md), Temp copies (`linh_sheet.png`, `b11_start.png`, `b07_start.png`, `flow_job.json`), and the v11pnb3 tick-off section in `activeContext.md`. `beats-v11.json`, `v7/`, `v10/` and `runs/tools/` untouched. Nothing committed. No subagents launched. No Veo/video/audio generated.
