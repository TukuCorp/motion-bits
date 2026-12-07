# Shot 03 NOTES — "Lớp Văn Bênh Mỵ Châu / Literature Class Defends Mỵ Châu"

Date: 2026-12-07. Row 3 of the 60 s set-piece list in `productions/tuong-gioi/research.md` (chapter 2):
modern classroom 10D4, THPT An Bình, Hà Nội. Linh (tóc ngắn ngang vai), Cô Hoà, Phong, Hiếu, Lam and
the whole class; Linh stands in the aisle defending Mỵ Châu while her friends laugh. Camera: push-in.
Palette (row 3): board green, chalk white, desk-wood gold, essay red, ink black. Duration exactly 5 s.

## What was built

A 5 s pop-up papercraft shot (three.js via the papercraft skill, free/local only, no image generation,
no narration/captions). Day interior: cream wall with green wainscot and a Đông Sơn sun-star/bird
frieze, a big green chalkboard (chalk writing lines, a chalk sun-star, and a chalk goose-feather trail
— Mỵ Châu's dấu lông ngỗng), the red Vietnamese flag with gold star, a bulletin board of pinned essays
plus a bronze-drum poster, two windows with bamboo silhouettes and teal curtains, a wall clock, and
two book cabinets (one carrying a miniature bronze drum). Cô Hoà stands behind her desk (red grade
book, register, bell, pen cup) holding Linh's essay page. Linh stands mid-aisle, white áo dài,
shoulder-length bob, clutching her red essay folder (goose feather tucked in it) with one arm raised
speaking; her head turns from one side of the class to the other and her raised arm presses each point
home (beats ≈1.9 s, 3.5 s, 4.55 s). Lam (chubby, ponytail, áo dài) sits twisted round on the left,
fist pumping for her friend; Phong (spiky hair) sits right, pointing and wagging at Linh; Hiếu
slaps his desk laughing; eleven more classmates laugh/whisper or face the board; foreground desks
crop the bottom corners. Every desk carries an ink-lined exercise sheet (fluttering), book stack,
water bottle, pencil case and a backpack. Potted areca palms, bamboo and banana plants stand at the
walls. Floor: printed green/cream checker tiles, a woven chiếu aisle runner with a Đông Sơn border,
scuffs and paper scraps. Camera: one push-in down the aisle (dist 58 → 15, pitch 44° → 37°, focus
travelling board → Linh's face; `checkContinuity` clean) — see the reviewer fix pass below. The shot opens already risen (bar 6 wiring
below); life is sun-dust motes, butterflies at the pots, fluttering sheets and plant sway; paper
flaps are cued on the three laugh bursts (1.45 s, 2.8 s, 4.1 s).

## Files

- `productions/tuong-gioi/shots/s03/index.html` — page (import map as s01).
- `productions/tuong-gioi/shots/s03/harness.js` — copied verbatim from s01 (SHA-256 matches s01).
- `productions/tuong-gioi/shots/s03/scene.js` (345 lines) — floor print, layout, poses, camera, beats.
- `productions/tuong-gioi/shots/s03/local-pieces.js` (642 lines) — shot-local pieces (list below);
  `shared/pieces.js` untouched, imported read-only.
- `productions/tuong-gioi/shots/s03/s03.mp4` — final clip (copy of `frames/clip.mp4`).
- Stills in `frames/`: `start.png` (t=1.2), `mid.png` (t=2.5), `end.png` (t=4.9), `test.png`
  (?test), `key.png` (?diag=key), and `frames/clip_verify/v_01…v_04` from the final clip render.

New pieces in `local-pieces.js` worth lifting into `shared/pieces.js` later: `makePerson` (modern
stand/sit T-cross figures — printed front + profile faces per mood: linh/laugh/tease/support/teacher/
whisper/student, glasses, blush, chubby, bob/bun/ponytail/spiky/long hair, seated chair+thighs+shins),
`makeDeskUnit` (desk + flutter sheet + books + bottle + pencil case + backpack), `makeTeacherDesk`,
`classWallPiece` (wainscot + Đông Sơn frieze), `chalkboardPiece` (goose-feather chalk trail),
`windowPiece` (bamboo outside), `flagPiece`, `bulletinPiece`, `makeCabinet` (books + mini drum),
`makePottedPlant` (areca/bamboo/banana in Đông Sơn-banded pots), `essayFolderPiece`, `featherPiece`,
`bottlePiece`, `backpackPiece`, and the exported `addCard` group helper.

## Commands used (run from the motion-bits root)

```
python -X utf8 .claude/skills/papercraft/scripts/capture.py . --page productions/tuong-gioi/shots/s03/index.html --out productions/tuong-gioi/shots/s03/frames --size 1920x1080 test start:time=1.2 mid:time=2.5 end:time=4.9 key
python -X utf8 .claude/skills/papercraft/scripts/capture.py . --page productions/tuong-gioi/shots/s03/index.html --out productions/tuong-gioi/shots/s03/frames --size 1920x1080 clip:timeline=5,60 --audio --verify-frames 4
Copy-Item productions/tuong-gioi/shots/s03/frames/clip.mp4 productions/tuong-gioi/shots/s03/s03.mp4 -Force
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,duration -show_entries format=duration -of default=noprint_wrappers=1 productions/tuong-gioi/shots/s03/s03.mp4
python -X utf8 .claude/skills/papercraft/scripts/measure.py productions/tuong-gioi/shots/s03/frames/start.png productions/tuong-gioi/shots/s03/frames/mid.png productions/tuong-gioi/shots/s03/frames/end.png --profile storybook --compact
python -X utf8 .claude/skills/papercraft/scripts/measure.py productions/tuong-gioi/shots/s03/frames/mid.png --profile storybook --target teardown/frames/shot_011.jpg --compact
```

## Check results

- **Clip (ffprobe):** `s03.mp4` — H.264 video 1920×1080, 60/1 fps (r_frame_rate and avg_frame_rate),
  duration 5.000 s; AAC audio 48 kHz stereo, 5.000 s. PASS on every "Done when" item.
- **Audio warmth (capture.py --audio, final render):** paper peak −24.6 dBFS, RMS −52.5 dBFS,
  **84.9 % of paper-stem energy under 1.5 kHz** (gate ≥ ~80 %: PASS), 96.2 % under 2.5 kHz.
- **Hosts/wiring:** scene opens already risen — the 0.4 s verify frame caught the first render still
  springing up from flat, so the s02 snap-open pattern was adopted (wrap `H.popup`, collect handles,
  `h.reset(1)` on the t=0 cue); the final `v_01_0.40s.png` shows the full risen classroom and
  `v_04` the push-in's end framing. `camera path jumps` continuity check: clean (nothing logged).
- **measure.py --profile storybook (final stills, after the reviewer fix):** 1 WARN each.
  - `barePct` **65.3 / 66.0 / 61.3** (brief gate <72: PASS all three; the profile's own ≤58 gate
    still WARNs on the wide start, whose sharp band is the whole room incl. open tile floor).
  - PASS throughout: luma range, clipPct 0.00 %, saturation 0.62–0.65, warm shadow colour
    (#4E340F–#66310F, never grey), toothRms 0.014–0.015, dofSpread 4.2–5.9, focusHeight 0.51–0.58.
  - Remaining WARN class: end `focusCentre` sits right at its 0.75 gate (sharp band a touch low in
    the close shot); wide-room prints read quiet at distance (`printDetail`/`localContrast` were
    marginal on the pre-fix start still).
- **vs target `teardown/frames/shot_011.jpg`** (warm interior with printed faces; the closest
  teardown frame for a daytime interior): paletteDE 10.0, paletteWorst 30.1 — our frame is brighter
  and paler (lumaP50 0.576 vs target 0.337); target barePct 72.8 vs our 66.0 (ours denser).
- **Fix rounds used: 3 visual rounds** (+ the snap-open wiring fix above, found from the clip verify
  frames). R1: first capture — disc-cap hair read as flat hats, hand-held essay swung into a diamond,
  backpacks read as black boxes with "eyes", floor was confetti, banana leaves were spikes.
  R2: crescent-band hair, essay moved to the body, bigger Linh/named classmates, backpack paint
  (straps removed), banana/areca leaves widened, floor scraps cut, teacher/desk order swapped.
  R3: hair side/back panels shrunk to tuck under the crown band, backpacks moved front-lit to the
  desk fronts and brightened, trousers lightened, floor checker strengthened, Lam turned more to
  camera with fist up; plus a root-cause micro-fix shrinking the profile head card (its crown finned
  above the hairline from the high camera in R1–R3 stills).
- **Reviewer fix pass (hc, after first report-back):** "Linh is still tiny in the end frame."
  Camera end pushed much further in (dist 20 → 15, pitch 39° → 37°, aim shifted slightly left so
  the class stays in frame at the sides; start frame unchanged wide) and Linh's essay folder lowered
  0.22 units so her open mouth is no longer hidden behind its top edge. End frame now: Linh centre
  filling ~a third of frame height, determined printed face (angled brows, eyes, open red mouth)
  clearly visible, Lam sharp in the left foreground, Phong sharp at the right with Hiếu behind him,
  Cô Hoà's desk/figure softly blurred at the top-left edge (her head is cropped by the close
  framing — at a 15-unit push-in from pitch 37° her head sits ~7° above the top ray; incl. it would
  need the wide framing back). Stills + clip re-rendered, ffprobe re-verified (5.000 s, 1920×1080,
  60 fps, AAC; audio warmth 84.9 % <1.5 kHz unchanged), measures above are the new stills'.
- **Lengths:** scene.js ~350 lines, local-pieces.js 642 lines (both ≤1000); harness.js exempt/verbatim.

## Honest comparison against the quality bar

1. **Hero readable, faces printed — PASS after the reviewer fix.** End frame: Linh fills ~a third of
   frame height centre-frame, red essay at her chest (folder lowered so her open mouth shows),
   arm thrown out speaking, determined face (angled brows, wide eyes, open red mouth) legible at
   1080p; Lam sharp in the left foreground (shouting support) and Phong sharp at the right (teasing
   smirk, arm pointing at her) with Hiếu behind him; Cô Hoà's glasses/teacher face reads in the wide
   start frame (in the close end frame only her desk/figure base survives, blurred, at the top-left
   edge — see fix pass). Profile head cards carry a printed eye/brow/mouth/ear. **Remainders:** the
   profile card's crown still peeks as a small loop/fin above the hairline in front-above views
   (reduced by the micro-fix, not eliminated — removing it would need a further round); Linh's raised
   arm reads more "thrown out sideways" than "raised high" because the T-cross profile arm card
   splits beside it.
2. **Density — PASS on the brief gate.** barePct 65.3/66.0/61.3 (<72; improved by the closer end
   framing), desks with full dressing in every row, wall cabinets/flag/bulletin/windows filling the
   back, pots at the corners. The start frame's sharp band is still the loosest (open tile between
   desk columns); the end frame's aisle runner centre-left is the emptiest area.
3. **Camera move — PASS.** One continuous push-in (58 → 15) down the centre aisle; start (whole room:
   flag, board, teacher, 20 desks) and end (close shot on Linh, classmates sharp at the sides,
   teacher's desk blurred top-left) are unmistakably different framings; focus travels with it.
   checkContinuity clean.
4. **Vietnamese identity — PASS.** Modern Hanoi classroom, unmistakably: red flag with gold star,
   Đông Sơn sun-star/bird frieze on the wall, drum poster and miniature drum, chiếu runner with
   sun-star border, white áo dài uniforms with trim, green wainscot school walls, bamboo outside the
   windows, potted areca/bamboo/banana. No pines, no stone lanterns. The chalk goose-feather trail
   ties the board to the Mỵ Châu defence. (Chalk "writing" is wavy lines, not legible text — deliberate.)
5. **Layered hero pieces — PASS with notes.** Figures are T-cross models with front+profile cards,
   printed seams/collars/cuffs/hem bands and a Đông Sơn chest stamp; desks are folded units with
   layered tops, shelves and small props. **Remainder:** turned-around seated students' legs read as
   dark segmented blocks toward camera (thigh+shin cards), and Phong's spiky hair is a touch
   crown-like; banana plants read more agave-like than banana at distance.
6. **Opens risen / mood / palette — PASS.** `autoOpen:true` plus the t=0 snap-open cue (s02 pattern):
   the first clip frame (0.4 s verify) is the full risen room, no rise-from-flat; all beats are pivot
   animation. Mood is day/interior (storybook profile) with the row-3 palette (board green, chalk,
   desk wood, essay red, ink) over the film's warm paper stock and bronze accents reused from
   `shared/pieces.js` (C palette, sunStar/bird/drumPiece).
