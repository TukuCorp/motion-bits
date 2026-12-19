- **Look:** theatrical cel-paint action anime over Bronze-Age Văn Lang; crisp tapered ink line, two-tone cel shading with hard rim light, gouache skies; colour script amber dusk → amber/teal → storm teal → lightning → white-out → amber; ST-L / TT-R staging keeps Sơn Tinh screen-left and Thủy Tinh screen-right in every shot.
- **Strongest image:** `look/hero-2.png` (E2 delta crossing) — inside the curling barrel of a storm wave, Sơn Tinh sprinting up tumbling karst cubes screen-left, Thủy Tinh crouched on the inner water wall screen-right, the amber delta tiny through the barrel opening; both silhouettes and the speed/scale read instantly.
- **Weakest image:** `look/style.png` — gorgeous gouache storm/amber delta with the curl wave, lightning, bronze drum and bamboo stakes, but its shading is softer, painterly gradient work rather than strictly flat two-tone cel; it anchors palette and staging strongly and line/cel discipline slightly less, and it propagates that softness to the sheets and heroes.
- **Images used:** 18 Nano Banana 3 images generated in total — 9 for the original phase-1 package, 1 `--continue` edit for `look/hero-3.png` (blue irises → dark brown, everything else kept), and 8 for the redone motion test chain (`k1` wind-up, `k2` launch, `k3` model-drawn smear, `k4` contact, `k5` two-colour impact frame, `k6` aftermath, `k7` recovery, plus one targeted `k7` fix pass for tunic colour and the bronze drum dais) — all free, 0 credits; one early empty-prompt setup probe submitted and timed out with no file (no ledger row).
- **What Veo should do (phase 2):** run the 9 takes V1–V9 mapped in `shots.json` (each 8 s, 2 cuts, 18 veo cuts total, ≤ 8 s per take), starting from `hero-1.png` for e1s03, `hero-2.png` for e2s02/e2s03 and the brown-eyed `hero-3.png` for e5s02, and make each end frame as a same-chat edit of its start frame showing the result; keep the 6 sakuga shots, 7 stills and 1 card out of Veo; prompt with the LOCK sentence + MOTION wind-up / one directional hit / reaction, physical verbs, "no warping or heat-haze", and cut on 3 fps strips rather than trusting whole clips.
- **Open problems:** (1) style rendering is painterly-soft rather than flat two-tone cel — if approved look wants harder cel, one style-ref edit pass is needed before keyframes; (2) `shots.json` marks 32 shot keyframes under `shots/` that are phase-2 planned, only the 3 hero frames exist; (3) Mỵ Nương has no sheet because she appears in one shot only (p01) — make `look/my-nuong.png` if her role grows; (4) the new motion-test chain holds continuity well through `k5` but the `k6` aftermath key drifted slightly from the chain (Thủy Tinh's tunic reads muted green, the left drum dais became stilt houses) before the `k7` key restores teal-black cloth and the bronze drum — acceptable for a 0.75 s aftermath beat, not for final shots; (5) the `k3` smear is a model-drawn limb/cloth smear-trail frame rather than an extreme full-body elongated smear, and the sprite grid from the first pass is now unused (archived).
- **Film shape:** 32 shots, 77.50 s @ 24 fps (set-up 11.50 s ≤ 12; fight 56.00 s ≥ 50; closing 10.00 s), 9 veo takes / 18 cuts, 6 sakuga, 7 still, 1 card; 3 captions set in code (`Phong Châu — đời Hùng Vương thứ mười tám`, `Nước dâng bao nhiêu,`, `…núi cao bấy nhiêu.`); `lint_shots.py` passes.
- **Motion test:** `test/sakuga.mp4` — 5.000 s, 1920×1080, 24 fps, 120 frames, H.264 yuv420p, free; redone as a chain of 7 full-scene NB3 key drawings of ONE exchange with BOTH fighters in frame (`test/chain/k1-windup.png` … `k7-recovery.png`, edited via `banana.py image --continue` from `look/hero-1.png`'s chat), every pixel of fighter/water/rock/debris/smear/impact painted by the model; code in `src/chain_test.py` does only timing on threes/twos/ones, short holds, small stepped push-ins and decaying hit shake with a hard overscan guard.
- **Board & prompts:** `look/board.jpg` is a 1920×2010 code-labelled contact sheet (style, location, both sheets, three brown-eyed heroes), rebuilt after the fix; every prompt is saved in `prompts/`; the misnamed brief phrase was stripped from STORY.md, shots.json, lint_shots.py, NOTES.md, activeContext.md, `src/make_board.py` and the rebuilt board, and a text grep over the package finds no remaining occurrence.
- **Phase 1 + fix round status:** complete — story, shot list + lint, look (style, 2 sheets, location, 3 hero frames at 1920×1080, hero-3 dark-brown eyes), redone chain motion test (opened as 3 fps strips, improved twice), board all exist and were opened; phase 2 (shot keyframes, Veo takes, music, captions typeset, assembly) awaits user approval of the look and a credit budget.

## Scores (1–5, reason; nothing below 4, so no redo was required)

| Dimension | Score | Reason |
|---|---:|---|
| Silhouette | 5 | Sơn Tinh = topknot + two worn feathers, broad shoulders, ochre pullover tunic, staff; Thủy Tinh = lean frame, long wet loose hair, teal-black soaked cloth, empty hands, no armour/weapon. They read by silhouette alone in both sheets, hero-1, hero-2 and every motion-test key, and stay opposed left/right in all seven keys. |
| Anatomy | 4.5 | Natural ~7.5-head proportions, ordinary shoulders and 5-fingered hands in all sheet views and hero frames; joints and weight read in hero-1's braced two-hand staff drive and hero-2's leaping/surfing strides; the chain keys keep consistent faces/hands through the wind-up, launch, contact, aftermath and recovery drawings. Small deduction: hero-3's staff grip is cropped at the frame edge, Thủy Tinh's trailing hand in hero-2 is slightly simplified. |
| Vietnamese setting | 4.5 | Bronze-Age Văn Lang markers are clear: thatched stilt houses, karst towers, flooded rice terraces, Đông Sơn bronze drum on a timber dais (restored in the final recovery key after the `k6` drift), lashed bamboo fence stakes, lac-bird flock, pullover tunics, wrapped cloth, bronze belt buckles/armlets, bare wrapped feet. Small deduction: the tunic's diagonal left-shoulder fastening reads slightly cross-collar in the flat front views. |
| Style fidelity | 4 | Gouache skies and the amber-left → storm-teal-right → white-out colour script are strong in style.png, location.png, all three heroes and the chain keys; rim lighting, speed/scale compositions, two-colour ink-and-amber impact frame (`k5`), model-drawn smear frame (`k3`) and voluminous water/rock debris carry the action grammar. Deduction: the generated rendering leans rich painterly anime with soft gradient shading rather than strictly flat two-tone cel shadow + hard variable line, so the "crisp cel" half of the brief is only ~80% there. |
| Impact | 4.5 | Hero-1 shows both fighters in direct contact (staff + karst slab vs a trunk-thick water spear bursting at the centre); hero-2's barrel-wave crossing has real velocity and scale; the redone motion test shows the full wind-up → water-spear launch → smear → slab contact → hand-inked two-colour impact frame → spray-and-debris aftermath → guard recovery with both fighters painted in every key, stepped push-ins and decaying hit shake. Not 5 only because the film's fighting is still keyframed proof, not yet motion-tested with Veo. |
| Consistency | 4.5 | Faces, feathers, tattoos, costumes, palette and props match across sheets, heroes and the chain keys `k1`–`k5` and `k7`; amber/teal axis is consistent everywhere. Minor drift: hero frames are slightly more saturated than style.png; motion-test `k6` shifts Thủy Tinh's tunic toward green and swaps the left drum dais for stilt houses for 0.75 s before `k7` restores both. |

Per-asset judgement (all opened by me at full size):

| Asset | Score | Notes |
|---|---:|---|
| `look/style-cand-a.png` (kept as `look/style.png`) | 4.5 | Storm-teal gouache sky, curl wave with voluminous foam ribbons, lightning fork, amber dusk band at left, karst spires, flooded terraces, stilt roofs, bamboo fence stakes, Đông Sơn drum at left. Anchors both palettes and the ST-L/TT-R colour axis; action energy high. |
| `look/style-cand-b.png` (runner-up, kept) | 4 | Beautiful amber-dusk delta with karst, stilt houses, bronze drum dais, terraces and lac-bird flock; loses on colour scripting (amber only, one small teal cloud), no storm/rain/white-out hook, and a static composition. |
| `look/son-tinh.png` | 4.5 | 5 views: front, 3/4, profile, dynamic fighting pose with raised open hand + staff, large 3/4 face close-up. Hands natural, staff plain with bronze bands, small book at belt, moss/dust flecks, bronze buckle/armlets, two feathers. No edit needed. |
| `look/thuy-tinh.png` | 4.5 | 5 views same layout: long wet black hair, wave-spiral forearm/neck tattoos, teal-black soaked wrap tunic with riverweed at the sash, one bronze armlet, bare feet, empty open hands, no armour, no weapon, water ribbons only in the fighting pose. Hands natural. No edit needed. |
| `look/location.png` | 4.5 | 16:9 battlefield master, no people: amber-lit karst tiers left, storm-teal river and lightning right, central timber dais with bronze drum, stilt houses, bamboo fences, flooded terraces, mist. Clean stage for action. |
| `look/hero-1.png` | 4.5 | Opening clash in amber dusk: both fighters in contact around a karst slab shield and a bursting water spear with hard amber/white impact burst; drum dais and stilt house left, teal storm + lightning right. Doubles as the anchor of the motion-test `--continue` chain. |
| `look/hero-2.png` | 5 | The biggest moment: barrel wave overhead, Sơn Tinh up tumbling rock cubes left, Thủy Tinh crouched on the inner water wall right, tiny amber delta through the opening, cubic debris and ribbon spray; strongest image of the package. |
| `look/hero-3.png` (fixed) | 4.5 | Extreme close-up of Sơn Tinh in rain: feathers + bronze ring topknot, wet strands, short beard, ochre collar, hand on bronze-banded staff, cool lightning rim from right, warm fill left. **Fix applied:** irises edited from blue to deep warm dark brown via `--continue`; face, rain, feathers, hand, staff, clouds, lightning, framing and lighting stayed identical (before/after kept in `prompts/fix-hero3-eyes.txt` and `test/legacy-sprite/hero-3-blue-eyes.png`). |
| `look/sprite-grid-son-tinh.png` (unused after fix) | 4.5 | 4×3 chroma-green grid, 11 distinct full-body poses; clean keying; **no longer used** — the motion test was rebuilt as a full-scene NB3 `--continue` chain per the caller's rule; sprite-grid builder archived in `src/legacy/` and `test/legacy-sprite/`. |

## Style candidates and choice

Both candidates were generated from `prompts/style-a.txt` and `prompts/style-b.txt` (1920×1080, no characters), opened, and scored on line/cel craft, gouache sky, colour script, Vietnamese setting and action energy. **A won** and was copied to `look/style.png`; **B stays on disk** as `look/style-cand-b.png` (not a reject). Reason in one line: A locks the lane's colour script (amber dusk ↔ storm teal with a white lightning hook) and the dynamic water-everywhere look, while B is a single golden-hour mood that would pull every exchange toward the same sunset.

## Sheet checks (hands, dress, colour, silhouette) and edit decisions

- **Sơn Tinh:** hands (front staff grip, relaxed left hand, profile hand, fighting-pose raised hand and staff grip) all correct finger count and natural; dress reads Văn Lang pullover with left-shoulder bronze clasp, wrapped dark cloth, bronze buckle, two armlets, wrapped ankles/bare feet, small book at belt; colours ochre #d9a55b/#e8d9c3 with umber shadows, moss flecks, bronze; silhouette unique. **No edit used.**
- **Thủy Tinh:** hands (front/3-4/profile) natural, empty and long-fingered; fighting-pose hands open with water ribbons; dress is cloth only — soaked teal-black tunic, wrapped cloth with tied sash and riverweed, one bronze armlet on the left upper arm, small earring; colours teal-black #12262e/#1d3a42/#5f7471 with pale wet highlights; silhouette leaner and taller-haired than Sơn Tinh. **No edit used.**
- **Mỵ Nương:** appears in exactly one shot (p01, on the palanquin in the establishing wide) — the brief only asks for `look/my-nuong.png` when she appears in more than one shot, so no sheet was generated. `lint_shots.py` enforces the one-shot rule so this stays visible.
- **Hero-3 eye fix:** `prompts/fix-hero3-eyes.txt` sent with `banana.py image --continue` on the hero-3 chat; result opened: both irises now dark warm brown, the rest of the image unchanged; `look/board.jpg` rebuilt from the fixed file.

## Motion test — `test/sakuga.mp4` (redone as a full-scene NB3 `--continue` key chain)

**Method (caller's rule).** No cut-outs, no code-made background, no vector effects. Starting from `look/hero-1.png` in its Flow chat (`--continue`), the model edited the clash into a consecutive chain of full-scene key drawings of ONE exchange (the E1 amber-dusk clash: Thủy Tinh's thrown river vs Sơn Tinh's staff and karst slab), both fighters in frame in every key, same camera, framing and amber-dusk-left / storm-teal-right lighting, with water, rock, debris, smear and impact frame all painted by the model:

| Key | File (`test/chain/`) | Prompt (`prompts/`) | Moment painted by NB3 |
|---|---|---|---|
| k1 | `k1-windup.png` | `chain-k1-windup.txt` | Wind-up: Sơn Tinh braced on the intact causeway, staff low across his body; Thủy Tinh leaning back, both arms sweeping up a tall coiling ribbon of river water over his head. |
| k2 | `k2-launch.png` | `chain-k2-launch.txt` | Launch: Thủy Tinh snaps both arms forward, the ribbon becomes a thick glassy water spear streaking right-to-left; Sơn Tinh slams his staff down, the karst slab heaves up out of the ground with flying rock chips. |
| k3 | `k3-smear.png` | `chain-k3-smear.txt` | Model-drawn smear frame: in-between drawing with smeared ochre/cream limb, cloth and staff streaks around Sơn Tinh and smeared teal/white arm and spear streaks around Thủy Tinh, hand-painted motion smears (not clean poses). |
| k4 | `k4-contact.png` | `chain-k4-contact.txt` | Contact: clean painted clash again — tall karst slab upright as a shield, the water spear bursting on its face, spray and stone splinters between both straining fighters. |
| k5 | `k5-impact.png` | `chain-k5-impact.txt` | Impact frame painted by the model: flat deep ink-black field, both fighters as flat blazing white ink silhouettes, the slab, burst and splash masses in flat amber #f0a13c and white with rough brush speed streaks. |
| k6 | `k6-aftermath.png` | `chain-k6-aftermath.txt` | Aftermath: slab cracked into tumbling chunks and stone cubes, the spear burst into a huge spray of droplets and mist, Sơn Tinh stepping forward, Thủy Tinh thrown back on the recoiling wave. (Slight drift: tunic reads muted green, left drum dais became stilt houses.) |
| k7 | `k7-recovery.png` (from the 8th image, `k7b-recovery` copy; original before fix archived as `test/legacy-sprite/chain-scratch/k7-recovery-orig.png`) | `chain-k7-recovery.txt` + `chain-k7-fix.txt` | Recovery guard: Sơn Tinh upright, staff planted vertically, broken slab chunks settled around his feet; Thủy Tinh crouched low on the calm flood, open hands curled, thin water ribbons at his forearms. Targeted fix pass restored deep teal-black cloth and the round bronze Đông Sơn drum on its timber platform at far left. |

All seven keys were opened and inspected individually; the chain produced 8 NB3 images (7 keys + 1 fix), within the caller's allowance of up to 8 extra images for the motion test. `test/chain/timing.json` records the frame map and source files.

**Code role (`src/chain_test.py` — only timing, holds, push-ins, shake, overscan).** 120 frames at 24 fps = 5.000 s, 1920×1080, piped to ffmpeg (H.264 yuv420p, CRF 15). Every frame is an affine transform of one full 1920×1080 key; `safe_camera()` clamps zoom/focus/shake so the sampled source rectangle stays inside the key, and the render loop raises an error if any frame would sample outside the key (no black edge ever shows; the guard passed for all 120 frames). Camera moves advance in steps tied to the animation cadence (threes = every 3 frames, twos = every 2, ones = every frame).

| Frames | Time (s) | Frames @24 | Key | Timing | Camera (stepped, with overscan) |
|---:|---:|---:|---|---|---|
| 0–23 | 0.00–1.00 | 24 | k1 wind-up | threes (8 × 3 f) | slow tense push-in 1.06→1.125, tiny tremble on the last 9 f (last 3 threes) |
| 24–35 | 1.00–1.50 | 12 | k2 launch | twos (6 × 2 f) | quicker push-in 1.13→1.195, shake rising to 3 px |
| 36–37 | 1.50–1.58 | 2 | k3 model smear | **ones** (1 f each) | punch zoom 1.20→1.225 with hard lateral jolt (+13/−11 px) |
| 38–43 | 1.58–1.83 | 6 | k4 contact | **ones** hit shake + short hold | zoom 1.26; decaying hit shake 16→3 px over 6 f |
| 44–45 | 1.83–1.88 | 2 | k5 impact frame | twos (2-frame flash) | zoom 1.30; jolt (+10/−9 px) |
| 46–63 | 1.88–2.67 | 18 | k6 aftermath | threes (6 × 3 f) | push-in 1.10→1.18 closing toward the fighters, settling shake first 8 f |
| 64–119 | 2.67–5.00 | 56 | k7 recovery | threes (10 × 3 f push) then clean hold | slow push-in 1.10→1.20 on threes for 30 f, then static hold to the end |

**3 fps strip checks and improvements:**
- **Chain strip 1 (`test/chain/strip-v1.png`).** Opened after the first 7-key render (holds 30/12/2/6/2/24/44 f). Read: the exchange is clear and both fighters are in frame throughout, but (a) the final recovery key still had muted green cloth and stilt houses at left instead of the drum dais, and (b) the wind-up and aftermath holds were longer than needed relative to the recovery hold.
- **Fix pass 1 (image + timing; final-looking strip `test/strip-chain.png` opened again after re-render).** Sent `prompts/chain-k7-fix.txt` with `--continue` (8th motion-test image) to restore Thủy Tinh's deep teal-black tunic and the bronze drum dais on its timber platform in the recovery key, and re-timed the holds from 30/24/44 f to 24/18/56 f so the wind-up tightens to 1.0 s, the greener `k6` aftermath is shortened to 0.75 s, and the corrected recovery guard holds for 2.33 s.
- **Fix pass 2 (camera framing).** Re-rendered after tightening the `k6` push-in (1.10→1.18 toward the fighters) and adding a 30-frame stepped push-in on `k7` (1.10→1.20) so the recovered guard matches the earlier keys' figure scale and crops away part of `k6`'s changed background edge, with the overscan guard re-verified for every frame; final `test/strip-chain.png` opened and checked.

**Proof:** `ffprobe test/sakuga.mp4` → `codec_name=h264, width=1920, height=1080, pix_fmt=yuv420p, r_frame_rate=24/1, nb_frames=120, duration=5.000000` (7,048,137 bytes). The pre-fix sprite-cut-out motion test and its strips/plate/scripts are archived under `test/legacy-sprite/` and `src/legacy/` and are not referenced by the final MP4.

## What Veo should do in phase 2

1. Use `hero-1.png` as the start-frame anchor for the E1 clash (e1s02/e1s03), `hero-2.png` for the E2 barrel crossing (e2s02/e2s03), and the fixed brown-eyed `hero-3.png` for the E5 white-out breath (e5s02); generate every other start frame from `look/style.png` + the two character sheets + `look/location.png` in the same role order used for the heroes.
2. For each `veo` cut pair (V1–V9 in `shots.json`, each ≤ 8 s) make one 8 s Veo 3.1 take: start frame, an end frame created with `--continue` in the same chat showing the RESULT, and a prompt of the form `LOCK: <style sentence>. MOTION: 0-2 s wind-up. 2-4 s one main hit with its screen direction (Thủy Tinh right→left, Sơn Tinh left→right). 4-8 s what falls, settles, reacts.` Keep camera and design; give cloth/hair/water something to do; add "no warping or heat-haze".
3. Judge each take on its 3 fps `.strip.png`; keep only usable seconds and re-cut to the 2 planned shots; never exceed 10 takes (9 planned = 90 credits at 10 cr/take, budget still to be approved).
4. For the 6 sakuga shots (e1s02, e1s03, e2s04, e4s03, e4s05, e5s04), reuse the chain method proven in `src/chain_test.py`: edit a hero/start frame with `--continue` into consecutive full-scene key drawings (anticipation, launch, smear, contact, impact, aftermath, recovery) and time them on threes/twos/ones with stepped push-ins, shake and overscan. Reuse the 7 stills with camera/effect layers and the code card c03; typeset the 3 Vietnamese captions in code with fonts as tested in `src/make_board.py`; no dialogue.

## Verification log (commands and results)

- `python -X utf8 lint_shots.py` → `LINT PASSED: 32 shots, 77.50 s, 9 veo takes, 3 captions, max dur 4.50 s`. Negative self-test (temp copy with planted gap, direction flip in E3, 6 s shot, over-8 s take, 33 shots, 4th caption) failed with all expected errors, then the temp folder was removed.
- `ffprobe` on `test/sakuga.mp4` → 5.000 s, 1920×1080, 24/1 fps, 120 frames, H.264 yuv420p (output in Motion test section). `src/chain_test.py` overscan guard passed for all 120 frames.
- `look/board.jpg` → rebuilt 1920×2010, opened and read; header now `SƠN TINH vs THỦY TINH — lane a-anime`, hero-3 thumbnail shows the dark-brown eyes; labels drawn in code with Segoe UI (Vietnamese diacritics render correctly).
- `look/hero-3.png` → opened after `--continue` eye edit: both irises dark warm brown, every other detail unchanged.
- Phrase removal: `rg` over text files in the lane finds zero occurrences of the misnamed brief phrase (stripped from `STORY.md`, `shots.json` meta, `lint_shots.py` docstring, `NOTES.md`, `activeContext.md`, `src/make_board.py` and the rebuilt board).
- Every image in `look/` (style-cand-a/b, style, son-tinh, thuy-tinh, location, hero-1, hero-2, hero-3), every motion-test key in `test/chain/` (k1–k7) and both chain strips was opened and inspected before use.
- Code files under 1000 lines (`lint_shots.py` 182, `src/chain_test.py` ~190, `src/make_board.py` 148; legacy scripts archived in `src/legacy/`); no commits made; all outputs live inside `productions/son-thuy/a-anime/`.

## Images generated (Nano Banana 3, free, `--project son-thuy`; 0 credits; total 18)

| # | Output | Prompt file | Model / size | Outcome & chat |
|---:|---|---|---|---|
| – | (none) | (none) | NB3 | Early setup probe with empty-ish prompt "x": submitted, then `image_wait` timed out; no file saved, no ledger row. |
| 1 | `look/style-cand-a.png` → copied to `look/style.png` | `prompts/style-a.txt` | NB3 2K → 1920×1080 | Kept as style anchor. chat `b1aecc9e-e888-434f-9757-17d941443512` |
| 2 | `look/style-cand-b.png` | `prompts/style-b.txt` | NB3 2K → 1920×1080 | Runner-up, kept. chat `9fbb4ac9-fb2e-4ebc-ac03-deb157db7ac0` |
| 3 | `look/son-tinh.png` | `prompts/son-tinh.txt` | NB3 2K → 1920×1080 | Accepted, no edit. chat `913db250-390f-44c9-b520-966672832cff` |
| 4 | `look/thuy-tinh.png` | `prompts/thuy-tinh.txt` | NB3 2K → 1920×1080 | Accepted, no edit. chat `4e46fc48-8478-40b1-9965-a833d586a1ba` |
| 5 | `look/location.png` | `prompts/location.txt` | NB3 2K → 1920×1080 | Accepted. chat `4faeba6b-17dd-4704-a104-85bea6ed9285` |
| 6 | `look/hero-1.png` | `prompts/hero-1.txt` | NB3 2K → 1920×1080 | Accepted; anchor chat for the motion-test chain. chat `4e4fd19f-fd5a-4dc9-9635-b6c698379d02` |
| 7 | `look/hero-2.png` | `prompts/hero-2.txt` | NB3 2K → 1920×1080 | Accepted. chat `b5a01c61-0236-4474-9c03-80dd8b925a9a` |
| 8 | `look/hero-3.png` (blue-eye version archived in `test/legacy-sprite/hero-3-blue-eyes.png`) | `prompts/hero-3.txt` | NB3 2K → 1920×1080 | Accepted, later eye-fixed in row 10. chat `0e0c0f5e-1d09-4a61-a071-84b216df839f` |
| 9 | `look/sprite-grid-son-tinh.png` (unused after motion-test redo) | `prompts/sprite-e1.txt` | NB3 2K → 3840×2160 | Kept as extra; no longer used. chat `99b4aad3-56ea-49e3-8ac8-2d2ad5681fea` |
| 10 | `look/hero-3.png` (replaced in place) | `prompts/fix-hero3-eyes.txt` | `--continue` on hero-3 chat → 1920×1080 | **Fix:** irises blue → dark warm brown, everything else identical. chat `0e0c0f5e-1d09-4a61-a071-84b216df839f` |
| 11 | `test/chain/k1-windup.png` | `prompts/chain-k1-windup.txt` | `--continue` on hero-1 chat → 1920×1080 | Wind-up key, accepted. chat `4e4fd19f-fd5a-4dc9-9635-b6c698379d02` |
| 12 | `test/chain/k2-launch.png` | `prompts/chain-k2-launch.txt` | `--continue` → 1920×1080 | Launch key, accepted. same chat |
| 13 | `test/chain/k3-smear.png` | `prompts/chain-k3-smear.txt` | `--continue` → 1920×1080 | Model-drawn smear key, accepted. same chat |
| 14 | `test/chain/k4-contact.png` | `prompts/chain-k4-contact.txt` | `--continue` → 1920×1080 | Contact key, accepted. same chat |
| 15 | `test/chain/k5-impact.png` | `prompts/chain-k5-impact.txt` | `--continue` → 1920×1080 | Two-colour impact frame key, accepted. same chat |
| 16 | `test/chain/k6-aftermath.png` | `prompts/chain-k6-aftermath.txt` | `--continue` → 1920×1080 | Aftermath key, accepted with noted minor drift. same chat |
| 17 | `test/chain/k7-recovery.png` (first version archived in `test/legacy-sprite/chain-scratch/k7-recovery-orig.png`) | `prompts/chain-k7-recovery.txt` | `--continue` → 1920×1080 | Recovery key first pass; superseded by row 18. same chat |
| 18 | `k7b-recovery.png` → copied over `test/chain/k7-recovery.png` | `prompts/chain-k7-fix.txt` | `--continue` → 1920×1080 | **Fix:** teal-black cloth + bronze drum dais restored; accepted as final k7. same chat |

Full chat URLs are `https://flow.google.com/u/1/project/<id>` for the IDs above. Motion-test extra images used: 8 of the allowed 8 (rows 11–18); hero-3 fix: 1.

## Open problems / honest weaknesses

- **Softness vs "crisp cel":** the generated look is a lush painted-anime finish (gouache gradients, rich texture) rather than hard flat two-tone cel with razor ink. It matches the style anchor and reads high-end, but if the user wants the harder cel edge the style reference needs one targeted edit before phase-2 keyframes.
- **Only three hero keyframes exist.** `shots.json`'s `shots/*.png` and `sprites/*.png` paths are planned names for phase 2; the real files today are the style/sheets/location, three heroes, board, and the motion-test chain keys.
- **Motion-test continuity:** `k1`–`k5` lock tightly (same background, cloth colours, positions); `k6` drifted for 0.75 s (Thủy Tinh's tunic reads muted green; left drum dais became stilt houses) and `k7` was fixed back to teal-black cloth + the bronze drum dais. The `k6` push-in crops part of the drift, but it remains the weak link of the chain; the `k3` smear is a limb/cloth smear-trail frame, less extreme than a full-body stretched smear.
- **Continuity between p03 and hero-1 (phase 2):** p03 (Thủy Tinh arriving late on a swell at the river gate) and e1s01 (he sweeps the river up) sit at the river; hero-1 stages the clash on the causeway by the drum dais in the same light. Veo start-frame prompts must keep the causeway/dais background or move the action in e1s01's wind-up.
- **Mỵ Nương** exists only as a planned figure in p01; no sheet or generated frame of her exists yet. If the user wants her more present, add `look/my-nuong.png` (amber-gold silk tunic, high bun, lotus-petal necklace, serene) and extend p01–p02.
- **Motion test scope:** 5.0 s, 7 full-scene keys, no audio, no lip-sync; it proves the NB3 `--continue` chain + threes/twos/ones timing + stepped camera/shake with overscan, not a finished shot. The earlier sprite-grid test and code-drawn plate are retired to `test/legacy-sprite/` and `src/legacy/`.
- **Veo risk:** hero-1/2/3 are more detailed and saturated than style.png; Veo start/end frames should be generated from the same reference pack in the same order to limit drift. Budget for phase 2 is not yet approved; 9 takes = 90 credits planned, 0 spent now.
- **No music/SFX/captions typeset yet** — sfx/music notes live per shot in `shots.json`; captions exist only as strings there and as sample text on the board.

## Phase-2 checklist (not started)

- [ ] User approves credit budget (team/account per `banana.py video` rules)
- [ ] Generate end frames for every veo cut via `--continue` edits of their start frames; generate the 6 sakuga key chains with the same `--continue` method (anticipation, launch, smear, contact, impact, aftermath, recovery); generate the 7 still keyframes (+ effect layers) and reference art for villagers/creatures
- [ ] Run Veo takes V1–V9 (≤ 10 takes, 90 cr), judge 3 fps strips, re-cut to 2 shots each
- [ ] Time and render the 6 sakuga chains with `src/chain_test.py`-style stepped push-ins/shake and overscan
- [ ] Score (Flow Music, instrumental) + SFX pack; typeset 3 captions in code; assemble 77.5 s 1080p24 master and review on phone
