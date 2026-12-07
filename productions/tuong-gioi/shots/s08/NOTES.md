# Shot 08 NOTES — "Mở Cũi Trên Xe Tiền / Opening the Cage on the Money Cart"

Date: 2026-12-07. Row 8 of the set-piece list in `productions/tuong-gioi/research.md` (place:
forest road beside the royal money cart; characters: Linh, the bound topknot boy, the bearded
man in the cage, soldiers and the Vàng Đen bandits in the background; single visual action:
Linh inserts the key and opens the cage while soldiers and bandits fight behind the cart;
camera push-in; palette cage wood brown / iron-chain grey / money-sack gold / torch red /
forest green; 6 s).

## What was built

A 6 s pop-up papercraft film shot (three.js via the papercraft skill, no AI video, no image
generation): night forest road. The royal money cart stands side-on centre — plank panel with
a Đông Sơn medallion, four spoked wheels, tow poles, a sun-star banner, and a deck stacked
with money sacks, vàng mã bundles and gold ingots. On the deck, the barred prison cage
(part-tarped, as in the chapter) holds the bearded man gripping the front bars, a chain from
his cuff. Standing on a money chest at the cage door (hc fix pass, below), Linh reaches the
big brass key into the raised padlock (3.4–4.25 s she turns it, the padlock flips open,
4.5–5.6 s the barred door hinge-pops toward camera, 5.05–5.9 s the man leans out). Beside the wheel the bound boy sits on the road — topknot, gag,
rope wraps, looking up. Behind the cart two soldier-vs-bandit pairs fight with spear/sword/
knife lunges, plus a third bandit at the right torch; a checkpoint bronze drum and fence
barriers stand left-back. Torches ring the clearing (one front-right lights the lock), the
road runs east-west with wheel ruts, and spilled bills/coins litter the hero clearing.
Camera: one push-in (dist 54 → 17.5 exponential, pitch 43° → 41°, azimuth swinging east at the
end, target travelling from the wide ambush to Linh + key + lock + the man's face, focus
travelling with it). Opens already risen (autoOpen + t=0 handle snap, s07 pattern); only
key/padlock/door/man animate on the clock. Life: fireflies, torch embers and moths, low mist,
flame flicker, banner/canopy sway. Paper flaps recorded on the key turn (3.85 s), the door
(4.95 s) and the man's step (5.5 s).

## Files

- `productions/tuong-gioi/shots/s08/index.html` — page; import map `papercraft/` →
  `../../../../.claude/skills/papercraft/assets/` (serve from the motion-bits root).
- `productions/tuong-gioi/shots/s08/harness.js` — copied verbatim from s01 (hash-identical:
  `BC5973F8…C0CFDD` for both files).
- `productions/tuong-gioi/shots/s08/scene.js` — ground print, cart/cage build, money chest,
  heroes, fighters, beats, push-in camera, cues, life.
- `productions/tuong-gioi/shots/s08/local-pieces.js` (491 lines) — new pieces (below). Shared
  `productions/tuong-gioi/shared/pieces.js` untouched (imported `C`, `bannerPiece`,
  `drumPiece`, `jarPiece`, `spearPiece`, `swordPiece`, `makeFigure`, `moonPiece`, `sunStar`,
  `bird`, `ell`/`trap`/`rectPts`). Linh imported from `../s04/local-pieces.js`
  (`makeModernFigure`, seed 41, bob, `#f4efe2` top, `#4a5f8a` trousers, `worried` mood);
  torches/bamboo/areca imported from `../s07/local-pieces.js`.
- `productions/tuong-gioi/shots/s08/s08.mp4` — final clip (copy of `frames/clip.mp4`).
- Stills: `frames/start.png` (t=1.2), `frames/mid.png` (t=3.0), `frames/end.png` (t=5.8),
  plus `frames/test.png` (?test) and `frames/key.png` (?diag=key); `frames/clip_verify/`
  from `--verify-frames 4`.

## Commands used (run from the motion-bits root)

```
python -X utf8 .claude/skills/papercraft/scripts/capture.py . --page productions/tuong-gioi/shots/s08/index.html --out productions/tuong-gioi/shots/s08/frames --size 1920x1080 test start:time=1.2 mid:time=3.0 end:time=5.8 key
python -X utf8 .claude/skills/papercraft/scripts/capture.py . --page productions/tuong-gioi/shots/s08/index.html --out productions/tuong-gioi/shots/s08/frames --size 1920x1080 clip:timeline=6,60 --audio --verify-frames 4
Copy-Item productions/tuong-gioi/shots/s08/frames/clip.mp4 productions/tuong-gioi/shots/s08/s08.mp4 -Force
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,duration -show_entries format=duration -of default=noprint_wrappers=1 productions/tuong-gioi/shots/s08/s08.mp4
python -X utf8 .claude/skills/papercraft/scripts/measure.py productions/tuong-gioi/shots/s08/frames/start.png productions/tuong-gioi/shots/s08/frames/mid.png productions/tuong-gioi/shots/s08/frames/end.png --profile night --compact
python -X utf8 .claude/skills/papercraft/scripts/measure.py productions/tuong-gioi/shots/s08/frames/mid.png --profile night --target teardown/frames/shot_008.jpg --compact
```

## Check results

- **Clip (ffprobe):** `s08.mp4` — H.264 video 1920×1080, r_frame_rate and avg_frame_rate 60/1,
  duration 6.000000 s; AAC audio 48 kHz stereo, 6.000 s; container 6.000 s. PASS on every
  "Done when" item (6 s, 1920×1080, 60 fps, audio stream; start/mid/end stills exist;
  this NOTES.md).
- **Audio warmth (capture.py --audio):** paper stem peak −24.1 dBFS, RMS −51.7 dBFS,
  **82.6 % of energy under 1.5 kHz** (gate ≥ ~80 %: PASS), 96.4 % under 2.5 kHz. No music
  (paper only, per brief).
- **Build/capture:** build ≈8–17 s (478 prints at 1920×1080, print ×1.65), 52 pieces;
  standing cards in frame 413 (start) / 375 (mid) / 276 (end); no page errors; camera
  `checkContinuity` reported no jumps. `?diag=key` captured (shadows checked in stills:
  sideways cast shadows present, contact shadows at wheels/feet). Verify frames looked at:
  v_02 (2.16 s, key turn — Linh's arm raised to the lock, fight pair left visible) and
  v_03 (3.84 s, door mid-swing toward camera with the flipped padlock hanging) both read.
- **measure.py --profile night (after the hc fix pass below):** start 7 WARN, **barePct 83.9**;
  mid 2 WARN, **barePct 69.2 (PASS <72)**; end 4 WARN, **barePct 66.3 (PASS <72)**. Other
  metrics: focusHeight 1.0 (the widened focus band reads sharp edge-to-edge at pitch 41–43°),
  tiltShift 1.19–1.61 (target 3.86 — weaker tilt-shift separation than the source, the cost of
  the sharper background), toothRms 0.0094–0.0137, flatPct 53.4–63.9, printDetail 0.027–0.043,
  localContrast 0.042–0.057, satMean 0.62–0.73, shadowHex near-black (#030302/#060102/#080001)
  in the dark forest corners. Before the fix pass mid/end barePct were 74.6/76.1 (see fix pass).
- **vs target `teardown/frames/shot_008.jpg`** (the harbour-disc push-in frame, closest
  wide-to-close composition): mid paletteDE 12.6 / worst 23.9; end DE 10.9 / worst 23.5;
  target barePct 52.8 and satMean 0.407 (ours much darker/more saturated, a night forest
  vs its sunlit town — palette distance is expected; density is the real gap).
- **Fix rounds used: 3 + 1 targeted prop fix** (the brief's cap, s06 precedent for the last).
  R1 (first build): tarp hid the man's head, Linh's hand missed the lock, end framing cropped
  the heroes. R2: shortened/moved the tarp, lowered the lock plate to hand height, re-derived
  Linh's origin and raised her arm, widened the end camera (dist 21.5, pitch 40), moved the
  fight pairs out from behind the cart, softer sack patches, smoother bush canopies.
  R3: flipped the key geometry (bow at hand, bit at lock), shifted Linh onto the lock line,
  de-boxed the boy's ropes (waist wrap + diagonal), removed wheel cross-planes that read as a
  black disc, tapered bush silhouettes. Targeted fix: crossed key cards at longer length +
  Linh shifted closer (the key itself was edge-on/small in stills). Remaining misses below.

## Fix pass — hc review (key action staging), 2026-12-07

Requested: Linh never visibly reaches the cage from the ground — stage her climbing on a money
chest/cart step at the cage door, arm reaching a big brass key into the padlock; door swings
open on its hinge in the last 1.5 s (paper hinge pop) and the man leans out; end push-in close
on Linh + key + lock + man's face; keep the boy, keep background fighters a little sharper.
Re-render clip + stills, update NOTES, report back again.

What changed:
- **Chest staging:** new `buildMoneyChest` (plank chest with Đông Sơn medallion front, hasp
  plate, bundle/ingot on the lid) stands at the cage door; Linh is wrapped at lid height
  (y +1.6) on it, yaw 2.85 facing the door, head turned back to camera. The lock plate and
  padlock moved UP the door (plate centre ≈ deck +2.1) to her raised hand height; origin
  re-derived so hand + key cross the plate. Key enlarged (len 0.9, crossed cards).
- **Timing:** key turn 3.4–4.25 s, padlock flip 4.3 s, door hinge-pops open 4.5–5.6 s
  (swing −1.08 rad with a decaying quiver), man leans/steps out 5.05–5.9 s; flaps re-cued
  (3.85 / 4.95 / 5.5 s). Verify frames: v_03 (3.84 s) shows her raised arm at the lock plate
  mid-turn; v_04 (5.52 s) shows the open door with the man's face leaning out over her shoulder.
- **Camera:** end dist 21.5 → 17.5, end target (1.0, 4.55, 0.7), end azimuth −0.2→0.3 swing so
  the lock clears her head; focus ends on key/lock/man. End frame groups Linh (big, centre),
  man's grim face behind/above her, open door, boy bottom-left.
- **Sharper background:** lens focus band widened (focusBand 0.62, maxBlur 9), fighters scaled
  1.34→1.42 and moved ~1.5 units closer to the cart/camera plane — faces and swords now read
  on both sides in start/mid/end stills. Side effect reported honestly: tilt-shift separation
  weakened (tiltShift 1.2–1.6 vs target 3.86) and barePct mid/end dropped to 69.2/66.3 (PASS).
- **Clip re-rendered:** `s08.mp4` — ffprobe 1920×1080, 60/1 fps, 6.000 s, AAC stereo.
  Audio: peak −24.1 dBFS, **82.6 % under 1.5 kHz** (PASS), 96.4 % under 2.5 kHz.
- Remaining caveat: in the *end* still her arm has lowered after the door opens, so the key
  itself is small there; the key-into-lock contact moment is the mid/key-turn frames
  (v_03), where the raised arm reaches the plate directly. The boy and fighters are unchanged
  in role/position (boy nudged to (−1.05, 3.35)).

## Honest comparison against the quality bar

1. **Story beat / hero size / faces — PARTIAL.** End frame: the man's grim printed face and
   beard fill the cage centre behind the open door's bars; Linh's worried face (turned back
   over her shoulder to camera) and the boy's wide-eyed gagged face are both readable, and
   Linh + cage fill the middle band at the closest point. Misses: Linh is staged back
   three-quarter to camera (needed to reach the lock), so her torso reads as a turned figure;
   and the key, pointing away from camera into the lock, is foreshortened to a small brass
   tick in stills — hand-to-lock contact is implied by the reach + the padlock flip + the
   door swing (clear in verify frames v_02/v_03 and in motion), not crisp in a still. The
   boy's topknot reads slightly hat-like at distance.
2. **Density — FAIL by metric.** barePct 84.2 / 74.6 / 76.1 vs gate <72 on mid/end. The sharp
   band is dressed (cart, cage, load clusters, torches, rutted road, dense bill/leaf scatter)
   but the dark forest corners and the low-contrast gold scatter count as bare. A 4th round
   (brighter mid-ground fill inside the close band / less dark tree-line) was not taken (cap).
3. **Camera move — PASS.** Real exponential push-in dist 54 → 21.5 with target/focus travel;
   start (wide ambush: checkpoint drum, cart, fights, moon) vs end (close on cage door, Linh,
   boy) are clearly different framings; continuity check clean.
4. **Vietnamese identity — PASS.** Đông Sơn sun-star/bird motifs (cart panel medallion,
   banner, ground medallions, sack stamps, checkpoint drum), bamboo/areca/banana planting,
   vàng mã bundles + ingots + sacks, ancient clothes (topknot boy, headscarf bandits, bronze
   soldiers), square-holed coin prints. No pines, no stone lanterns. The cage tarp follows
   the chapter's "cũi phủ bạt".
5. **Layered printed heroes — PASS with caveats.** Cage door (frame, bars, brace, lock plate,
   padlock, hanging chain), spoked wheels, plank panels and the man's beard/hair are layered
   prints with several value steps. Caveats: sack sun-star patches read a little eye-like at
   distance, and the background tree canopies are flat dark plates at the frame corners.
6. **Linh canonical — PASS.** Built with exactly the brief's s04 call (seed 41, bob,
   `#f4efe2` top, `#4a5f8a` trousers, `worried` mood) — same Linh as shots 4–7.
7. **Opens risen / mood — PASS.** `autoOpen:true` with the t=0 handle snap: no rise-from-flat
   (start still at t=1.2 and verify v_01 at 0.48 s are fully risen); only key/padlock/door/
   man move. Night mood with the row palette (cage browns, iron greys, sack golds, torch
   reds, forest greens); shared palette constants reused where they fit.

Also off vs the teardown target: our frames are darker and more saturated (night forest vs
the sunlit harbour disc), the tilt-shift band is taller/weaker (focusHeight ~0.9–1.0 vs the
source's 0.675), and the background fight pairs are small and partly blurred behind the cart
— they read as fighters at the torches in the start frame, but their faces do not survive at
this size. The left pair (by the drum) reads better than the right pair behind the cage.

## New pieces in local-pieces.js worth sharing

- `makeAncientFigure` — parameterised ancient T-cross figure (tunic/trim/skin, moods
  plain/fierce/pain/worried/grim, hair topknot/scarf/loose, optional beard) with printed
  front **and** profile faces; built the boy, the caged man and both bandits here.
- `beardPiece`, `ropeWrapPiece`, `gagPiece` — prisoner dressing (ragged beard, rope wraps,
  mouth gag).
- `keyPiece` (bow-at-hand brass key), `lockPlatePiece`, `padlockBodyPiece` + `shacklePiece`,
  `chainPiece` — the cage-lock story props; shot 9's seal-door beat can reuse the lock set.
- `wheelPiece` (spoked, iron-shod cart wheel), `plankPanelPiece` (planks + Đông Sơn
  medallion), `barPiece`, `tarpPiece` (scalloped canvas with patches/eyelets).
- `sackPiece` (tied money sack with Đông Sơn stamp and coin spill), `bundlePiece` (red-banded
  vàng mã bundle), `ingotPiece`, `ropeCoilPiece` — the money-load set for shots 6/8.
- `bushPiece` (domed layered bush), `bananaLeafPiece`, `treeTrunkPiece` — forest dressing.
- `knifePiece` — bandit short blade.
