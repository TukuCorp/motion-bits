# v9pnb3 notes — pilot keyframes for v9 (b01 layers, b05 pair, b10 pair), NB3 at 0 credits

Date: 2026-12-11. Brief: `productions/tuong-gioi-storyboard/v9/briefs/v9pnb3.md`.
Outcome: **ok — all deliverables produced (items 1–4), 0 credits spent.** Item 4 (`b01_linh.png`) succeeded via NB3 native transparency; no manual cutout was made.

## Credits and call count

- Account: Personal Pro `/u/1/` (<personal-account>, PRO), ONE Helium tab opened by this lane (id 1960418348, closed at the end — see Closeout).
- **Balance before: 910** credits (read on https://flow.google.com/u/1/ via the lane balance step before any generation).
- **Balance after: 910** credits (read the same way on https://flow.google.com/u/1/ after all runs; `balance_log.jsonl` in this folder). **0 credits spent, balances equal.** No positive-cost generation was ever approved; no Approve/Reject radios ever appeared. Every agent reply stated Free / 0 credits (the driver's `freeSeen` regex missed two reply variants — `b10_end` retry and `b01_linh` retry logged `freeSeen=false` — the unchanged 910 balance is the proof).
- **NB3 calls: 11 / 16 cap** (generations with `outcome=ok` in `run_log.jsonl`; one additional `prepare_error` line for `b01_bg` submitted no prompt and generated nothing — see retries). No sign-in / account-switch / 2FA / captcha prompt ever appeared.
- Driver: lane-local copy of the proven v8nb3 `nb3_drive.js` (verbatim) + `run_nb3.py` (one adaptation: `--rgba` flag preserves the 4th channel instead of `IMREAD_COLOR`, for `b01_linh` only; otherwise identical). `v8/`, `v7/` and `runs/tools/` untouched. Starts attached `linh_sheet.png` copied to `C:/Users/tukum/AppData/Local/Temp/`; ends attached the approved start frame alone (first/sole ingredient, copied to Temp as `b05_start.png` / `b10_start.png`). Prompts extracted from `beats-v9.json` `image_prompt_en` into `prompt_<name>.txt` with the v8-style NB3/one-image header ("Use Nano Banana 3 to create/EDIT … Tell me the credit cost before generating"); the style instruction states the picture STYLE comes from the prompt (painterly semi-realistic matte painting, NOT ink-wash) and `linh_sheet.png` is for Linh's face/hair/clothes only. `b01_bg` used the b01 prompt with the Linh clause replaced by an empty-foreground-spot clause (no ingredient attached). All frames resized from 2720x1530 2K downloads to 1920x1080 with `cv2.INTER_LANCZOS4`, loaded unicode-safe via `cv2.imdecode(np.fromfile(...))`, except `b01_linh.png` which kept its 4th channel (BGRA) through the same resize.

### Retries (superseded attempts kept in this lane folder, ≤1 retry per frame)

| frame | attempts | reason |
|---|---|---|
| b05_start | v1 → v2 (final) | v1 Linh ~50% of frame height, beat calls for a tiny silhouette. v2 with an appended scale sentence: Linh ~25% height bottom-left, boats/banners dominate. Kept `b05_start_v1.png`. |
| b05_end | v1 → v2 (final) | v1 passed pose_check but changed=0.027 (below the ≥0.08 aim, delta barely visible). Retry amplified the advance: changed=0.117. Kept `b05_end_v1.png`. |
| b10_start | v1 → v2 (final) | v1 Linh large (~65% height, waist-up cropped by her boat hull) vs beat "small … bottom-left". v2 with appended scale sentence: Linh ~38% height, fireball dominates center-right. Kept `b10_start_v1.png`. |
| b10_end | v1 → v2 (final) | v1 REJECT changed=0.002 (delta not rendered). Retry amplified: changed=0.078. Kept `b10_end_v1.png`. |
| b01_bg | prepare_error → ok (1 generation) | First invocation failed in `prepare` (prompt textbox covered by a loading overlay in the fresh project; no prompt submitted, no generation, 0 calls). Re-run with `--in-project` in that same fresh project succeeded. |
| b01_linh | v1 (final content) + v2 retry not adopted | v1 true-alpha success but figure ~91% of frame height and flat/anime rendering. One retry (scale/style sentence) ignored the scale request (still ~89% height) and put a duplicate shell in her bag, so the final file was restored from v1. Kept `b01_linh_v1.png` (= final content) and `b01_linh_v2.png` (retry attempt). |
| editor probes (no calls) | Person chip click, Extract menu open | Read-only UI inventory on the b05_start editor (see "Transparent-layer UI" below). No Edit/Extract/Remove-background operation was invoked. |

## Deliverables (in `productions/tuong-gioi-storyboard/v9/pilot/frames/` — exactly these 7, verified by `final_check.py`)

All PNG 1920x1080 except the edge crop (200% crop, by design). Resized from 2720x1530 2K downloads with `cv2.INTER_LANCZOS4`.

| file | dimensions | visual verdict |
|---|---|---|
| `b05_start.png` (v2) | 1920x1080 RGB | Wide foggy river valley before dawn, painterly matte painting. Lead wave-prow boat mid-frame with tall cloak silhouette of Thủy Tinh at the prow, rows of muted deep-teal banners, soldier ranks and host boats in fog behind; small warm shore torch bottom-left; Linh a small back-view silhouette (~25% height) on wet shore rocks holding the jade-green shell like a small glowing dot. Palette ash-green/teal-grey with warm torch accent. Flow sparkle bottom-right (allowed). |
| `b05_end.png` (v2) | 1920x1080 RGB | Same scene advanced: lead boat larger in the middle, banners streamed further right, fog shifted; Linh, shore rocks and palette unchanged. The shore torch's lean is not clearly readable (torch reads upright in both frames) — flagged for the Veo lane. |
| `b10_start.png` (v2) | 1920x1080 RGB | Salmon-orange fire field over dark edges. Huge fireball on the lead tide boat center-right under burning teal banners, two soldier silhouettes thrown mid-air, diagonal burning-arrow streaks from far-left shore archers. Foreground bottom-left: Linh (~38% height) on her fire boat holding the raised jade-green glowing shell. Defect: the held shell reads as a small turtle effigy (head/flippers) rather than a shell map. |
| `b10_end.png` (v2) | 1920x1080 RGB | Same scene a beat later: fireball expanded to fill the center-right/top, both thrown figures higher and further right mid-arc, burning arrows striking/sparking on the lead boat's deck, thicker smoke columns top-right. Linh, her boat and raised shell unchanged. |
| `b01_bg.png` | 1920x1080 RGB | Dark village hall interior, warm torchlight frame-left, gold-ochre turtle shell glowing jade-green on the low table at center, seated elder silhouettes in the dark background left-center. **No people in the foreground; foreground-right is clear empty floor** for compositing Linh. Defects: the shell is a domed turtle shell, not the flat bright rectangle "map" of the b01 prompt; the hall is brighter/less near-black than the prompt's chiaroscuro spec. |
| `b01_linh.png` (v1 content) | 1920x1080 RGBA | Linh alone on a transparent background (91% of pixels alpha<10). Black chin-length bob, white t-shirt, dark rolled jeans, black flats, canvas crossbody bag; three-quarter leaning pose, head bowed looking down at her open hands held low, jade-green `#2fbfa5` glow lighting her hands (faint on her chin). Figure alpha bbox x=974–1419, y=61–1042 (~91% of frame height — oversized for direct overlay on `b01_bg`, see defects). Raw download was 2720x1530x4 (true alpha from NB3). |
| `b01_linh_edge200.png` | 960x540 RGB | 200% crop (480x270 source px at (794,46)–(1274,316), edge point x=1034 y=181 on the hair silhouette) composited over mid-grey (128). **No halo/fringe visible at 200%**; the hair edge blends smoothly. Slight jade tint is painted into the hair tips near her face (in-figure colour, not an alpha halo). |

Inspection artefact (lane only, not a deliverable): `b01_composite_preview.png` — `b01_linh` alpha-composited over `b01_bg` at native positions, built by `make_edge.py`. It shows Linh at native scale towers over the table (head near the roof beams) and renders brighter/flatter than the painterly bg; the downstream parallax lane must scale her to roughly 55–60% of frame height and will likely want a brightness/texture pass.

## pose_check (exact output)

Commands: `python -X utf8 productions/tuong-gioi-storyboard/runs/tools/pose_check.py …/v9/pilot/frames/b05_start.png …/b05_end.png` (and likewise b10). Superseded attempt noted: b10_end v1 measured `REJECT … ssim_bg=0.997 changed=0.002`.

```
OK productions/tuong-gioi-storyboard/v9/pilot/frames/b05_end.png: ssim_bg=0.985 changed=0.117
OK productions/tuong-gioi-storyboard/v9/pilot/frames/b10_end.png: ssim_bg=0.996 changed=0.078
```

Both pass the hard gate (`ssim_bg >= 0.80`, `changed` in [0.02, 0.35]`). b05 meets the ≥0.08 aim (0.117); b10 at 0.078 sits just under the aim after its single permitted retry (v1 was 0.002 REJECT). `final_check.py` re-ran both checks on the final files with identical values.

## Transparent-layer UI (what Flow offered, probed read-only on the b05_start editor)

- Home banner (on https://flow.google.com/u/1/): *"Introducing Nano Banana 3 — Our most precise image model yet, with native 2K generation, **true transparency** and sharper visuals."*
- Image editor (`/edit/…`) on a generated frame offers segmented layer chips for the image contents (on b05_start: Sky, Water, Mountain ×2, Person, Boat ×6, Torch), plus **Select**, **Crop**, and group actions **Edit** / **Animate**.
- Clicking the **Person** chip opens a "Move Person" panel with buttons **Edit**, **Extract**, **Colour**, **Remove**, a textbox *"Describe changes for the person"*, and a disabled **Start generation** button.
- Clicking **Extract** opens a submenu with two NB3 operations: **Remove background NB3** (`background_replace`) and **Extract NB3** (`library_add`), plus Done.
- Route used for `b01_linh`: NB3's native transparency via prompt (transparent-background/RGBA request) produced a true-alpha 2K PNG directly — verified in the download (4 channels, alpha 0–255, 90.9% transparent). The editor's Extract / Remove-background NB3 operations were **not invoked** (not needed once the download carried alpha; invoking them would have spent generative calls). No local/manual cutout of any kind was made — the alpha in `b01_linh.png` is NB3's own, exactly as downloaded (only the required 2K→1920x1080 Lanczos resize was applied).

## Linh identity and defects

- **Identity:** `linh_sheet.png` canon = black chin-length bob, white t-shirt, dark rolled jeans, canvas crossbody bag, black flats. b05 (back view, small): bob/tee/jeans/bag strap read correctly, face not visible. b10 (profile/three-quarter, small): bob, white tee, jeans, bag; jade shell raised and glowing. b01_linh (largest): face (downcast), bob parting, white tee, rolled dark jeans, crossbody bag and flats all match canon. The `#2fbfa5` jade hue is consistent across b05 (hand glow dot), b10 (raised shell + glow), b01_bg (shell glow pooling on the table) and b01_linh (hands/chin glow).
- **b01_linh style/scale defects (flagged for the parallax lane):** figure is ~91% of frame height at native placement (oversized vs the b01_bg table/floor scale — scale to ~55–60% when compositing); rendering is flatter/more illustrative and brighter than the painterly b01_bg (see composite preview in the sheet). The Flow sparkle is a **separate opaque alpha component** (73x73 px at x=1704–1776, y=864–936) floating in the transparent area — cropping the layer to the figure component (x=974–1419) excludes it; a naive full-frame overlay would show it on the hall floor.
- **b05:** v1 Linh oversize fixed by retry (v2 ~25% height, still above the named ~15% framing-correction target but reads as a small shore silhouette). End-frame torch lean not clearly rendered.
- **b10:** held token reads as a turtle effigy (head/flippers) in both start and end — the glow/colour are right, the object shape is wrong. v1's shell was a rounder shell pattern but with an oversized Linh; v2's scale/explosion composition was judged the better pilot frame.
- **b01_bg:** domed shell instead of flat map rectangle; hall brighter than the near-black spec. The plate's functional requirement (empty foreground-right spot, no foreground people, background elders retained) is met.
- **Residual Flow sparkle** visible bottom-right on b05/b10/b01_bg frames (allowed by the brief); on `b01_linh` it is the separate alpha component noted above.
- Driver note: the x1-output setting step failed on most `prepare` runs (Agent settings button covered by a panel overlay); every agent reply nonetheless generated exactly 1 image, and the one `b01_bg` re-run logged `x1set=true`. No generation produced duplicates.

## Visual inspection — sheet.png

`productions/tuong-gioi-storyboard/v9/pilot/lanes/v9pnb3/sheet.png` (1440x912, built by `build_sheet.py`): canon `linh_sheet.png` + b05_start, b05_end, b10_start, b10_end, b01_bg, `b01_linh` (RGBA on mid-grey), `b01_linh_edge200`, and the lane-only composite preview — all labelled. Inspected by opening the sheet, each frame, the edge crop and the composite preview directly.

## Closeout

- Balance before/after: **910 → 910 (0 spent)**; NB3 calls **11 / 16** (plus 1 no-generation `prepare_error` invocation).
- Helium tab 1960418348 (this lane's only tab) **closed** via `browse tabs --action close`; the tab list afterwards no longer contains it (one pre-existing tab, 1960418208, remained and was never touched).
- Writes confined to `v9/pilot/frames/` (7 PNGs above), `v9/pilot/lanes/v9pnb3/` (driver copy with the `--rgba` adaptation, `setup.py`, prompts incl. `*_retry.txt`, `balance.py`/`balance_log.jsonl`, `run_nb3.py`/`run_log.jsonl`, editor probes `probe_editor.*`, `probe_person.*`, `probe_extract.*` and their `.txt` outputs, `make_edge.py`, `build_sheet.py`, `final_check.py`, retries `*_v1.png`/`b01_linh_v2.png`, `b01_composite_preview.png`, `sheet.png`, this NOTES.md), Temp copies (`linh_sheet.png`, `b05_start.png`, `b10_start.png`, `flow_job.json`), and the v9pnb3 tick-off section in `activeContext.md`. `beats-v9.json`, `v7/`, `v8/` and `runs/tools/` untouched. Nothing committed. No subagents launched. No Veo/video/audio generated.
