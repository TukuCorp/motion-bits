# a-anime — activeContext (lane sta, 2026-12-19)

Goal: phase 1 of the theatrical anime lane for Sơn Tinh vs Thủy Tinh (brief-sta.md + brief-common.md) + caller fix round. Folder-local plan (hard rule 4 keeps this lane inside `a-anime/`).

## Phase 1 (approved by caller: board, sheets, hero frames)
- [x] STORY.md (one page, 5 escalating exchanges + prologue + yearly return)
- [x] shots.json (32 shots, 0–77.5 s) + lint_shots.py passing (LINT PASSED; negative self-test caught 6 planted faults)
- [x] Style candidates A + B in prompts/, judged, A kept as `look/style.png` (B kept as `look/style-cand-b.png`)
- [x] Sheets: `look/son-tinh.png` + `look/thuy-tinh.png` (opened, checked, no edit needed); Mỵ Nương in 1 shot only → no sheet
- [x] `look/location.png` battlefield master, no people
- [x] Hero frames 1920×1080: `look/hero-1.png`, `look/hero-2.png`, `look/hero-3.png`
- [x] Self-review scores (all ≥ 4) + NOTES.md
- [x] First report-back sent (9 images used at that point)

## Fix round (2026-12-19, caller t1y2)
- [x] 1) Redo `test/sakuga.mp4` as a full-scene NB3 `--continue` chain (no cut-outs, no code background, no vector effects): start from `look/hero-1.png`, edit into 7 keys k1 wind-up, k2 launch, k3 model-drawn smear, k4 contact, k5 model-painted two-colour impact frame, k6 aftermath, k7 recovery; both fighters in every key, same camera/light; 8 NB3 images used (7 keys + 1 k7 fix), within the 8-image allowance. Code `src/chain_test.py` only times on threes/twos/ones with short holds, stepped push-ins, decaying hit shake and a hard overscan guard; 5.000 s, 1920×1080, 24 fps, 120 frames. 3 fps strips opened (chain strip v1 + final) and improved twice (image/timing pass + framing pass). Old sprite-grid test/plate archived to `test/legacy-sprite/` + `src/legacy/`.
- [x] 2) `look/hero-3.png`: irises edited blue → dark warm brown via `--continue` (`prompts/fix-hero3-eyes.txt`), everything else identical; before image kept in `test/legacy-sprite/hero-3-blue-eyes.png`; opened and verified.
- [x] 3) Stripped the misnamed brief phrase from STORY.md, shots.json, lint_shots.py, NOTES.md, activeContext.md, `src/make_board.py` and rebuilt `look/board.jpg` (opened: header now "SƠN TINH vs THỦY TINH — lane a-anime", hero-3 thumbnail brown-eyed).
- [x] NOTES.md updated (starts with 10 summary lines: look, strongest, weakest, images used = 18, what Veo should do, open problems; followed by scores/proof).
- [x] Second report-back sent: `hc send t1y2 "sta finished: complete, 18 images used, notes productions/son-thuy/a-anime/NOTES.md"`

## Results
- Motion test: `test/sakuga.mp4` 5.000 s / 1920×1080 / 24 fps / 120 frames H.264 yuv420p; keys `test/chain/k1-windup.png` … `k7-recovery.png`, timing manifest `test/chain/timing.json`, 3 fps strip `test/strip-chain.png` (first strip `test/chain/strip-v1.png`).
- Images: 18 NB3 generations total (9 original + 1 hero-3 edit + 8 chain keys/fix), 0 credits; 1 early probe timed out with no file.
- Scores unchanged: silhouette 5, anatomy 4.5, Vietnamese setting 4.5, style fidelity 4, impact 4.5, consistency 4.5. Strongest `look/hero-2.png`; weakest `look/style.png`.
- Honest gaps: k6 aftermath key still shows muted-green tunic and stilt houses instead of the drum dais for 0.75 s (k7 fixed); k3 smear is limb/cloth smear trails; only 3 hero keyframes exist; Mỵ Nương ungenerated; Veo/music/captions are phase 2.
