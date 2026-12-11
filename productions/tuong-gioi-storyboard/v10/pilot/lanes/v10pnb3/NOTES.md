# v10pnb3 notes — pilot keyframes for v10 (b04 layers, b06 pair, b11 pair), NB3 at 0 credits

Date: 2026-12-11. Brief: `productions/tuong-gioi-storyboard/v10/briefs/v10pnb3.md`.
Outcome: **ok — all deliverables produced (items 1–4), 0 credits spent.** All three RGBA layers (`b04_turtles`, `b04_fog`, `b04_linh`) came down with NB3 native true alpha; no manual cutout was made.

## Credits and call count

- Account: Personal Pro `/u/1/` (<personal-account>, PRO), ONE Helium tab opened by this lane (id 1960418418, closed at the end — see Closeout).
- **Balance before: 940** credits (read on https://flow.google.com/u/1/ via the lane balance step before any generation).
- **Balance after: 940** credits (navigated back to https://flow.google.com/u/1/ and read the same way after all runs; `balance_log.jsonl` in this folder). **0 credits spent, balances equal.** No positive-cost generation was ever approved; no Approve/Reject radios ever appeared. Some agent replies stated "Free, 0 credits" in variants the driver's `freeSeen` regex missed (`b04_linh`, `b06_start`, first `b06_end`, `b04_linh` retry logged `freeSeen=false`) — the unchanged 940 balance is the proof.
- **NB3 calls: 11 / 22 cap** (generations with `outcome=ok` in `run_log.jsonl`; one additional `prepare_error` line for `b04_bg` submitted no prompt and generated nothing — see retries). No sign-in / account-switch / 2FA / captcha prompt ever appeared.
- Driver: lane-local copy of the proven v9 pilot driver (`nb3_drive.js` + `run_nb3.py` verbatim, including the `--rgba` alpha-preserving flag; `setup.py` copied them read-only from `v9/pilot/lanes/v9pnb3/`). `v8/`, `v9/` and `runs/tools/` untouched. Every prompt file starts verbatim with the brief's STYLE_LOCK: "Painterly semi-realistic matte painting, visible oil brush texture, near-black shadows with one warm or cold light source, cold teal fog, big simple readable shapes, no text, no letters, no watermark." Starts with Linh attached `linh_sheet.png` copied to `C:/Users/tukum/AppData/Local/Temp/` (face/hair/clothes only; style from prompt); ends attached the approved start frame alone (first/sole ingredient, copied to Temp as `b06_start.png` / `b11_start.png`). All frames resized from 2720x1530 2K downloads to 1920x1080 with `cv2.INTER_LANCZOS4`, loaded unicode-safe via `cv2.imdecode(np.fromfile(...))`; RGBA frames kept their 4th channel through the same resize. No Veo, video or audio was generated.

### Prompt derivations from beats-v10.json (b04, b06, b11)

- `b04_bg`: written from b04 `image_prompt_en`/`layers` with Linh, the turtle elders and the fog banks all removed — an empty misty lakeshore plate (moon, far hills, still water, clear empty shore spot foreground-left).
- `b06_start`: b06 `image_prompt_en` with the chain clause replaced by its pre-strike state ("a heavy iron chain still coiled at the mouth of the cage cart about to whip out, coin sacks tied intact on the cart, two masked robbers advancing unhurt"), so the pair reads as a frames-to-video action (coiled → airborne arc). Everything else verbatim.
- `b11_start`: b11 `image_prompt_en` with the boulder/wave/lightning clauses replaced by the brief's build-up moment (boulder whole and mid-air, dragon wave arched high but not yet broken, small thin lightning fork just starting). Everything else verbatim.
- Ends: NB3 edits of the approved starts with the brief's deltas verbatim (b06 "six seconds later" chain/fire/coins/smoke/sparks; b11 "seven seconds later" shatter/wave-break/lightning), plus a keep-everything-else framing sentence.

### Retries (superseded attempts kept in this lane folder, ≤1 retry per frame)

| frame | attempts | reason |
|---|---|---|
| b04_bg | prepare_error → ok (1 generation) | First invocation failed in `prepare` (prompt textbox covered by a loading overlay in the fresh project; no prompt submitted, no generation, 0 calls). Re-run with `--in-project` in that same fresh project succeeded (v9 precedent). |
| b04_linh | v1 → v2 (final) | v1 true-alpha success but figure ~91% of frame height (bbox h=987) vs brief "small". v2 with an explicit tiny/bottom-left scale sentence: bbox h=597 (~55% of frame height, x=287–553 bottom-left). Kept `b04_linh_v1.png`; final content also kept as `b04_linh_v2.png`. |
| b06_end | v1 → v2 (final) | v1 passed pose_check (changed=0.098) with a big cage fireball and outward coins, but the chain still lay on the ground (spark strike only). v2 amplified the delta: chain now airborne in a wide arc over the robbers, pose still OK. Kept `b06_end_v1.png`. |
| b11_end | v1 (final) + v2 retry not adopted | v1 burst landed at the cliff/rock wall left-center with an enlarged lightning fork (changed=0.096). One retry (explosion forced onto the wave crest) still burst short of the wave, left the lightning identical to the start, and dropped to changed=0.066 (below the ≥0.08 aim), so the final file was restored from v1. Kept `b11_end_v1.png` (= final content) and `b11_end_v2.png` (retry attempt). |
| b04_turtles, b04_fog, b06_start, b11_start | 1 each, no retry | Accepted on first generation (see deliverables). |

## Deliverables (in `productions/tuong-gioi-storyboard/v10/pilot/frames/` — exactly these 9, verified by `post.py` final check)

All PNG 1920x1080 except the edge crop (200% crop, by design). Resized from 2720x1530 2K downloads with `cv2.INTER_LANCZOS4`.

| file | dimensions | visual verdict |
|---|---|---|
| `b04_bg.png` | 1920x1080 RGB | Empty misty lakeshore plate: large pale moon upper-right, far fogbound hills/ridges, still black water center-right, wet mossy rocks and a clear empty shore foreground-left. **No people, no turtles, no foreground fog bank.** Distant background mist is painted into the plate (not a separable layer). Flow sparkle bottom-right on the rocks (allowed). |
| `b04_turtles.png` | 1920x1080 RGBA | Three colossal mossy tortoise elders on transparent background (53.0% of pixels alpha<10; border alpha max ≤2 on all four edges — `check_alpha.py`). Center-right elder bowed low with head lowered, two more looming behind left/right "like hills". Cold moonlight rim, teal-grey palette matching `b04_bg`. Main figure component bbox x=79–1855, y=135–984 (~79% of frame height). |
| `b04_fog.png` | 1920x1080 RGBA | One wide soft teal-grey fog bank on transparent background (54.8% alpha<10; border alpha max ≤2 top/bottom/left/right, i.e. faded to ~0 at all edges as specified). Elongated horizontal cloud, denser mid-band. Cloud component bbox x=40–1873, y=192–898. |
| `b04_linh.png` (v2) | 1920x1080 RGBA | Linh alone bottom-left on transparent background (97.0% alpha<10): black chin-length bob, white t-shirt, dark rolled jeans, black flats, canvas crossbody bag with the jade-green `#2fbfa5` shell glowing at its mouth; both arms raised, head turned up toward frame-right. Figure bbox x=287–553, y=431–1027 (~55% of frame height). Raw download was 2720x1530x4 (true alpha from NB3). |
| `b04_linh_edge200.png` | 960x540 RGB | 200% crop (480x270 source px at (66,401)–(546,671), edge point x=306 y=536 on the hair silhouette) composited over mid-grey (128). **No halo/fringe visible at 200%**; the hair edge blends smoothly. |
| `b06_start.png` | 1920x1080 RGB | Night mine road, salmon-orange firelight from torches/oil drum right over dark teal edges. Foreground-left Linh (~65% crouched height, medium per beat) crouched by the huge wooden cart wheel hugging her bag, jade shell glowing at the rim. Center: iron cage cart with coin sacks tied intact, heavy chain coiled on the ground in front of it (pre-strike). Two masked robbers advancing with torches right; money mountain, watchtower and bronze drum in smoky background. Big readable shapes. Flow sparkle bottom-right on the drum (allowed). |
| `b06_end.png` (v2) | 1920x1080 RGB | Same scene ~6 s later: cage cart bursting into an orange fireball with gold coins flying, thick smoke column rising top-center, sparks arcing — and the iron chain now **airborne in a wide whip arc** from the cart over the robbers' heads. Linh, the wooden wheel, palette and framing unchanged. (v1 had more outward coins but the chain on the ground; v2 chosen for the chain read.) |
| `b11_start.png` | 1920x1080 RGB | Epic wide valley torn in two, build-up moment: Sơn Tinh (dark stone armor, ember-orange core) on the rising cliff left has hurled a **whole boulder mid-air** center-frame; Thủy Tinh (teal scale armor) stands on the **dragon-headed wave arched high but unbroken** right; a single thin lightning fork just starting top-center. Tiny Linh back-view center-bottom on the cracked rock spine (~18% of frame height) holding up the faint jade-green shell. Rain/spray, cold teal + salmon-orange palette. |
| `b11_end.png` (v1) | 1920x1080 RGB | Same scene ~7 s later: boulder **shattered in a white-orange burst** of spray and rock fragments at the risen rock wall/cliff center-left, rock wall cracked glowing orange; the forked lightning has grown into a long bolt lighting the whole valley sky. Gods, tiny Linh with jade glow, palette and framing unchanged. (Retry v2, kept in lane as `b11_end_v2.png`, put the burst nearer the wave head but left the lightning unchanged and measured below the aim.) |

Inspection artefact (lane only, not a deliverable): `b04_composite_preview.png` — `b04_bg` + `b04_turtles` + `b04_linh` + `b04_fog` alpha-composited at native positions, built by `post.py`. It shows the stack reads as one scene (moonlit shore, colossal turtles behind shore mist, small Linh left with glowing bag), but at native placement the fog bank's dense center covers Linh's head/arms and the center turtle's feet rest on the muddy shore foreground — see defects.

## pose_check (exact output)

Commands: `python -X utf8 productions/tuong-gioi-storyboard/runs/tools/pose_check.py productions/tuong-gioi-storyboard/v10/pilot/frames/b06_start.png productions/tuong-gioi-storyboard/v10/pilot/frames/b06_end.png` (and likewise b11). Superseded attempts: b06_end v1 `OK … ssim_bg=0.994 changed=0.098`; b11_end v2 retry `OK … ssim_bg=0.985 changed=0.066`.

```
OK productions/tuong-gioi-storyboard/v10/pilot/frames/b06_end.png: ssim_bg=0.994 changed=0.086
OK productions/tuong-gioi-storyboard/v10/pilot/frames/b11_end.png: ssim_bg=0.997 changed=0.096
```

Both pass the hard gate (`ssim_bg >= 0.80`, `changed` in [0.02, 0.35]) and meet the ≥0.08 aim. `post.py` final check re-ran both on the final files with identical values.

## Linh identity and defects

- **Identity:** `linh_sheet.png` canon = black chin-length bob, white t-shirt, dark rolled jeans, canvas crossbody bag, black flats. b06 (profile, medium crouch): bob/tee/jeans/bag all match; jade shell glows at the bag rim in both frames. b11 (back view, tiny): bob/white tee/jeans/bag strap read correctly, raised hand holding the glowing shell. b04_linh (largest): bob, white tee, rolled jeans, flats, crossbody bag with glowing shell all match canon. The `#2fbfa5` jade hue is consistent across b04_linh (bag glow), b06 (bag rim) and b11 (raised shell).
- **b04_linh:** v2 tiptoe is **not clearly readable** (flats look planted; heels are not visibly raised in the still) although the reaching-up/looking-up pose is clear. Rendering is flatter/brighter than the painterly `b04_bg` (see composite preview) — the parallax lane will likely want a brightness/texture pass.
- **b04_turtles:** the three elders read as standing/walking on the shore rather than bodies cut at a waterline (no waterline cut in the layer); in the composite the center turtle's feet rest on the muddy foreground. Sinking the layer so the fog/waterline hides the feet is a downstream compositing choice. The Flow sparkle is a **separate opaque alpha component** (73x73 px at x=1704–1776, y=864–936) — cropping to the figure component excludes it, on all three RGBA layers.
- **b04_fog:** edge fade verified numerically (border alpha max ≤2 on all sides), but the bank's centre is near-opaque pale fog; at native composite position it obscures Linh's head/arms. The parallax lane should drift/offset the bank (or lower its opacity) rather than use it centred.
- **b04_bg:** distant mist is baked into the plate behind the far shore (by design — no foreground fog bank); the empty foreground-left spot is clear for compositing Linh.
- **b06:** the bag token reads as a small domed turtle shell (head/flippers hint) rather than a flat engraved shell map in both frames — glow/colour right, object shape imperfect. End v2's coins burst mostly inside the cage (fewer flying outward than v1) in exchange for the airborne chain arc.
- **b11:** end v1's explosion point is at the cliff/rock wall center-left, short of the dragon wave itself, and the wave/dragon remains intact (the "wave breaking" clause is only implied by spray at the wall, not rendered on the crest). The lightning grows to a long valley-wide fork (the sky changes, but pose_check still passes at ssim_bg=0.997). In the start frame the "just starting" lightning is already a developed fork.
- **Residual Flow sparkle** visible bottom-right on the RGB frames (allowed by the brief); on the RGBA layers it is the separate alpha component noted above.
- Driver note: the x1-output setting step failed on several `prepare` runs (Agent settings button covered by a panel overlay); every agent reply nonetheless generated exactly 1 image and every reply stated Free / 0 credits in some variant. No generation produced duplicates.

## Visual inspection — sheet.png

`productions/tuong-gioi-storyboard/v10/pilot/lanes/v10pnb3/sheet.png` (1440x1216, built by `post.py`): canon `linh_sheet.png` + b04_bg, `b04_turtles`/`b04_fog`/`b04_linh` (RGBA over checkerboard), `b04_linh_edge200`, b06_start, b06_end, b11_start, b11_end, and the lane-only composite preview — all labelled. Inspected by opening the sheet, each isolate frame, the edge crop and the composite preview directly.

## Closeout

- Balance before/after: **940 → 940 (0 spent)**; NB3 calls **11 / 22** (plus 1 no-generation `prepare_error` invocation for `b04_bg`).
- Helium tab 1960418418 (this lane's only tab) **closed** via `browse tabs --action close`; `browse tabs --action list` afterwards returned `{"tabs":[]}`.
- Writes confined to `v10/pilot/frames/` (9 PNGs above), `v10/pilot/lanes/v10pnb3/` (driver copy, `setup.py`/`make_retries.py`/`check_alpha.py`/`post.py`, prompts incl. `*_retry.txt`, `balance.py`/`balance_log.jsonl`, `run_nb3.py`/`run_log.jsonl`, retries `b04_linh_v1.png`, `b04_linh_v2.png`, `b06_end_v1.png`, `b06_end_v2.png`, `b11_end_v1.png`, `b11_end_v2.png`, `b04_composite_preview.png`, `sheet.png`, this NOTES.md), Temp copies (`linh_sheet.png`, `b06_start.png`, `b11_start.png`, `flow_job.json`), and the v10pnb3 tick-off section in `activeContext.md`. `beats-v10.json`, `v7/`, `v8/`, `v9/` and `runs/tools/` untouched. Nothing committed. No subagents launched. No Veo/video/audio generated.
