- Look: American-produced Asian-inspired elemental adventure — clean dark ink line, flat two-tone cel shading, soft painted karst/stilt-house backgrounds, warm-left morning light against cool teal storm; Bronze Age Văn Lang dress (ochre/tunic for Sơn Tinh, teal tunic/sash for Thủy Tinh, terracotta/indigo for Mỵ Nương).
- Strongest image: `look/hero-2.png` — the summit over-shoulder vật throw with painted ice spiral, lightning and the valley far below; both fighters in clear contact and on-model.
- Weakest image: `look/hero-3.png` — strong detail and hands, but Sơn Tinh's forearm reads slightly over-muscled and the close-up is the least Vietnamese-specific frame (no karst/stilt context beyond rain and hills).
- Images used: 15 delivered (9 look: 2 style candidates + 3 sheets + 1 location + 3 heroes; 6 chained key drawings 02–07 for the motion test, starting from hero-1 as key 01). 2 extra `image_start` calls timed out with a Flow prompt-box error and produced nothing.
- What Veo should do: use the 6 Veo takes in `shots.json` (V1–V6, 6.0–7.0 s usable each, 12 of 28 shots), with frame pairs made as edits of hero/keys; keep low vật weight shifts and circular whip arcs physical, hair/sash/water always moving, no warping/heat-haze; sakuga shots (6) are drawn pose sequences from the key-drawing chain; 10 stills carry camera drift + code captions.
- Open problems: tunic collars read slightly cross-wrap rather than pure Văn Lang pullover (consistent across all images, so kept); Sơn Tinh's forearm spiral tattoos missing on his sheet (present in hero-3); Mỵ Nương appears only on her sheet, untested in-scene; motion test is 4.25 s (within 4–6 s) with 7 key drawings, no lip-sync/dialogue needed.
- Motion test: `test/sakuga.mp4` 4.25 s 1920x1080 24 fps, 7 chained full-scene Nano Banana 3 key drawings (contact → wind-up grip → launch → model-painted smear → model-painted impact frame → aftermath → recovery with first ice), code does only ones/twos/threes timing, holds, push-ins, whip-pan, zoom-punch and decaying shake inside overscan; 3 improvements v1→v2→v3; min edge luminance 60.86 (no black edges).
- Deliverables: `STORY.md`, `shots.json` + `lint_shots.py` (PASS), `look/style.png`, `look/son-tinh.png`, `look/thuy-tinh.png`, `look/my-nuong.png`, `look/location.png`, `look/hero-1..3.png`, `look/board.jpg` (1920x2744), `test/keys/01..07.png`, `test/sakuga.mp4`, `test/sakuga.strip.png`, `prompts/`.

## Scores (1–5)

| Axis | Score | Reason |
|---|---|---|
| Silhouette | 5 | Wide low ochre square + feather topknot vs tall teal diagonal + trailing hair/sash; readable at thumbnail size on the board and in every hero frame. |
| Anatomy | 4 | Sheets have correct hands (five fingers), consistent faces and ~7-head proportions; hero-2's inverted airborne limbs are slightly condensed and hero-3's forearm is a touch heavy. |
| Vietnamese setting | 4 | Karst peaks, curved-roof stilt houses, bamboo fences, bronze drum on the porch, bronze armlets/torque and Đông Sơn-style geometric skirt hem; collars lean slightly cross-wrap/generic East Asian rather than pure pullover. |
| Style fidelity | 4.5 | Line weight, flat cel shading, soft painted backgrounds and palette hold across style, sheets, location, heroes and all 7 key drawings; hero-2's storm palette is the one deliberate shift. |
| Impact | 4.5 | Hero-1 splash burst, hero-2 throw contact with ice spiral/lightning, hero-3 ice cuff with Thủy Tinh's hand resting on it; motion test has painted smear, 3-frame impact burst and 1+ s holds. |
| Consistency | 4.5 | Sơn Tinh and Thủy Tinh stay on-model across sheets, three heroes and the 7 chained key drawings; Mỵ Nương is sheet-only; small collar variation between sheet and hero-3. |

No axis scored below 4, so no redo was required.

## Style candidates (both opened)
- `look/style_cand_a.png` — kept as `look/style.png`. Cleaner confident contour, ordinary heroic proportions, strongest two-silhouette contrast, soft painted valley with stilt house. 4.5/5.
- `look/style_cand_b.png` — rejected as style master: gorgeous painted stilt house and circular water ribbon, but Sơn Tinh is drawn with off-brief bodybuilder musculature and a distorted oversized thigh. Kept for reference.

## Character sheets (all opened, all accepted without an edit)
- `look/son-tinh.png` — front, 3/4, profile, low rooted vật fighting pose, face close-up; correct hands, consistent face; tunic reads cross-wrap with side knot and forearm spiral tattoo bands are absent.
- `look/thuy-tinh.png` — front, 3/4, profile, circular flowing fighting pose with trailing sash, face close-up; wave-spiral forearm bands present, clean hands.
- `look/my-nuong.png` — front, 3/4, profile, poised pose, face close-up; terracotta wrap top, indigo skirt with Đông Sơn geometric hem, bronze torque/earrings/bracelets, high bun with pin.

## Location and heroes
- `look/location.png` — Phong Châu valley master, no people: karst, broad river, curved-roof stilt houses, bamboo fences, mud bank and rock shelf at left, warm morning haze. Accepted.
- `look/hero-1.png` — opening clash: Sơn Tinh low rooted on the left bank, rock slab flipped up, Thủy Tinh right lashing the water whip that bursts on the slab. Accepted.
- `look/hero-2.png` — biggest moment: summit over-shoulder throw, both in contact, painted ice-shard spiral, lightning, valley and stilt houses far below. Accepted.
- `look/hero-3.png` — close violent detail: Sơn Tinh's fist caged in a jagged ice gauntlet, Thủy Tinh's hand resting lightly on the cuff, rain, readable expressions. Accepted.

## Motion test iterations
- **v1** — 5.0 s / 120 frames: 7 keys chained from hero-1 with `--continue`; 15-frame opening hold, 2-frame impact, 10-frame shake decay; final drawing held ~2.2 s (too static).
- **v2** — 4.5 s / 108 frames: tightened pacing; impact extended to 3 frames on ones; added zoom-punch 1.16→1.10, lateral whip-pan on the smear, pull-out on the aftermath, push-in toward the ice hand; cleared stale frames before re-render (fixed 5.0 s leftover-frame bug).
- **v3 (final)** — 4.25 s / 102 frames: trimmed opening hold to 0.5 s and closing hold to 0.625 s, sharper impact (zoom 1.20→1.12 with decaying 30 px shake), faster smear whip-pan, wider aftermath pull-out to 1.026, slower settle drift; verified 102 frames at 1920x1080 24 fps and minimum border luminance 60.86 (no black edge).
- Key drawings: `test/keys/01.png` (= hero-1, block) → `02.png` (wind-up grip) → `03.png` (launch) → `04.png` (painted smear) → `05.png` (painted impact frame) → `06.png` (aftermath) → `07.png` (recovery, first ice). All in chat 71c248d7-94c9-415e-be97-dbb2ae628d89.

## Files and checks
- `STORY.md` — one-page fight spine: 6 escalating exchanges + setup + closing, each with attacker, counter, consequence, unexpected image; 3 Vietnamese captions.
- `shots.json` + `lint_shots.py` — 28 shots, 89.50 s, 6 Veo takes (V1–V6: 7.0, 7.0, 6.5, 6.0, 6.5, 6.0 s), 8 exchanges with single screen direction each, one hold (`c02`, 5.5 s), 3 captions with correct diacritics. Lint: PASS.
- `look/board.jpg` — 1920x2744 labelled contact sheet (style, 3 sheets, location, 3 heroes); Vietnamese glyphs fixed by switching from Georgia to Segoe UI.

## Prompt files
`prompts/style_a.txt`, `style_b.txt`, `sheet_son_tinh.txt`, `sheet_thuy_tinh.txt`, `sheet_my_nuong.txt`, `location.txt`, `hero_1.txt`, `hero_2.txt`, `hero_3.txt`, `key_02_windup.txt`, `key_03_launch.txt`, `key_04_smear.txt`, `key_05_impact.txt`, `key_06_aftermath.txt`, `key_07_recovery.txt`.
