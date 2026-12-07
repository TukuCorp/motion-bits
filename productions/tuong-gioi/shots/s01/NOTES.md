# Shot 01 NOTES — "Đêm Trăng Truy Vấn Sử Tướng / Moonlit Interrogation"

Date: 2026-12-07. Pilot shot only (shots 2–11 out of scope). Papercraft spec is in the header comment of
`scene.js`; the shared palette/pieces header is in `productions/tuong-gioi/shared/pieces.js`.

## What was built

A 5 s pop-up papercraft film shot (three.js via the papercraft skill, no AI video, no image generation):
ancient Vietnamese citadel courtyard at night — merlon stone wall with a gate arch, two octagon gate
towers, side walls, a big silver moon disc rising behind the wall (its lower arc hidden, top cropped by
the frame edge like the source). Centre: a Taoist priest (indigo robe, tall cap, gold sash, cloak) points
at a young man (cream tunic, topknot) who clutches his head with both hands, ringed by six spear/sword
soldiers in conical bronze helmets (front gap left open for the camera), two more guards at the gate.
Purple darkness: a torn-paper purple blotch printed on the courtyard slabs under the young man plus six
dark paper smoke curls circling behind him and slowly orbiting. Đông Sơn bronze-drum motifs (sun star +
bird ring) are printed on wall medallions, three standing drums, shields and the gate lintel. Dressing:
six braziers with flickering flame cards, three stone lanterns, two banners, spear rack, jars, shields,
stone blocks, tiered pines (crosses), embers (glowing motes), moths/fireflies (flyers) and low mist
(paper-life). Camera: one slow push-in on the fixed clock (dist 54 → 36, pitch 41° → 39°, glideSchedule
with checkContinuity — no jumps reported), focus locked on the young man. The world rises from flat on a
cue at 0.3 s (autoOpen false), then idle life: priest pointing bob + cloak sway, the young man's two
flinch pulses (≈2.15 s and ≈3.95 s, with recorded paper flaps), curl orbit, flame flicker, banner/pine sway.

## Files

- `productions/tuong-gioi/shots/s01/index.html` — page; import map points `papercraft/` at the skill's
  `assets/` (serve from the motion-bits root, see commands below).
- `productions/tuong-gioi/shots/s01/harness.js` — copied verbatim from the skill template (fixed harness).
- `productions/tuong-gioi/shots/s01/scene.js` — this shot: ground print, layout, figures' poses, camera
  controller, cues, beats, life.
- `productions/tuong-gioi/shared/pieces.js` — **shared pieces for shots 2–11**: palette `C`, motif helpers
  (`sunStar`, `bird`, `drumMedallion`), `wallPiece`, `moonPiece`, `drumPiece`, `shieldPiece`, `jarPiece`,
  `bannerPiece`, `pinePiece`, `flamePiece`, `brazierBowl`, `curlPiece`, `makeFigure` (priest/young/soldier
  T-cross paper models with arm/head/cloak pivots), `spearPiece`, `swordPiece`.
- `productions/tuong-gioi/shots/s01/s01.mp4` — final clip (copy of `frames/clip.mp4`).
- Stills: `frames/start.png` (t=1.2), `frames/mid.png` (t=2.5), `frames/end.png` (t=4.9), plus
  `frames/test.png` (?test material check) and `frames/key.png` (?diag=key shadow check).

## Commands used (run from the motion-bits root)

```
python -X utf8 .claude/skills/papercraft/scripts/capture.py . --page productions/tuong-gioi/shots/s01/index.html --out productions/tuong-gioi/shots/s01/frames --size 1920x1080 test start:time=1.2 mid:time=2.5 end:time=4.9 key
python -X utf8 .claude/skills/papercraft/scripts/capture.py . --page productions/tuong-gioi/shots/s01/index.html --out productions/tuong-gioi/shots/s01/frames --size 1920x1080 clip:timeline=5,60 --audio --verify-frames 4
Copy-Item productions/tuong-gioi/shots/s01/frames/clip.mp4 productions/tuong-gioi/shots/s01/s01.mp4 -Force
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,duration -show_entries format=duration -of default=noprint_wrappers=1 productions/tuong-gioi/shots/s01/s01.mp4
python -X utf8 .claude/skills/papercraft/scripts/measure.py productions/tuong-gioi/shots/s01/frames/start.png productions/tuong-gioi/shots/s01/frames/mid.png productions/tuong-gioi/shots/s01/frames/end.png --profile night --compact
python -X utf8 .claude/skills/papercraft/scripts/measure.py productions/tuong-gioi/shots/s01/frames/mid.png --profile night --target teardown/frames/shot_001.jpg --compact
```

No `playwright install` was needed (headless Chrome via Playwright worked on first run after one code fix:
`polarCameraPos` returns an `[x,y,z]` array, not a Vector3).

## Check results

- **Clip (ffprobe):** `s01.mp4` — H.264 video 1920×1080, 60/1 fps (r_frame_rate and avg), duration 5.000 s;
  AAC audio 48 kHz stereo, 5.000 s. PASS on every "Done when" item.
- **Audio warmth (capture.py --audio):** paper stem peak −24.0 dBFS, RMS −50.7 dBFS, **86.5 % of energy
  under 1.5 kHz** (gate ≥ ~80 %: PASS), 96.6 % under 2.5 kHz. No music (paper only, per brief's
  "no music for the whole film" scope; a score can be laid over in the final edit).
- **Build/capture:** build ≈3.4 s, 50 pieces, 349 prints, 256–279 standing cards in frame; no page errors
  after the polarCameraPos fix. `?diag=key` frame looked at: every standing piece throws a sideways cast
  shadow; contact shadows present at feet.
- **measure.py --profile night (start/mid/end):** 13 PASS / 6 WARN each. PASS: luma range, clipPct 0.31 %
  (≤1), saturation 0.67, shadow colour navy (#0F0832, never grey/black), focusHeight 0.64–0.74 (sharp
  band present), dofSpread 3.7–5.0. WARNs (same all three stills):
  - `lumaP95` 0.32 (gate ≥0.35) — highlights a touch dim; the moon core is cropped/small in frame.
  - `toothRms` 0.0091 (gate ≥0.01) — paper tooth marginal at night exposure.
  - `flatPct` 81–84 % (gate ≤75) and `barePct` 84–85 % (gate ≤72) — the open slab courtyard dominates the
    sharp band; density is the known weakness (see comparison below).
  - `printDetail` 0.017 (gate ≥0.035), `localContrast` 0.033 (≥0.05) — prints read quiet at night distance.
- **vs target `teardown/frames/shot_001.jpg`** (measure --target): paletteDE 7.29, paletteWorst 9.82
  (close night purples); target barePct is also high (80.8) and its flatPct 59.9 vs ours 83.3.
- **Fix rounds used: 3** (the brief's cap). Round 1: lighter palette, redrawn faces, single-card flames,
  smaller smoke curls, wider push-in, mirrored wall backs, chunkier stone blocks. Round 2: priest moved
  out from behind a soldier, young man's hair/arms no longer cover his face, tunic skirts, priest robe
  extended to the neck, tiered pines, softer slab grid + path, warm wooden gate doors, moon moved behind
  the wall centre. Round 3: profile cards re-layered wholly behind front cards (they had poked through
  faces/torsos as black blobs), moon glow reduced to the core disc, priest closer to the young man,
  curls restricted to a back arc at waist height, warm paper stock. Remaining WARNs above are reported,
  not hidden; no 4th round was taken per the brief.

## Honest comparison against `teardown/frames/shot_001.jpg` (and 003/011)

What already matches the source look: chunky printed cards with dark cut lines and lit-side pale edges;
soft tinted (navy/purple) shadows, never grey; one sharp tilt-shift band with blurred foreground pine and
blurred gate behind; dense layered prints (bronze-drum birds/sun-stars, brick courses, scale armour);
small glowing embers/stars; flat flame and smoke-curl cutouts; figures as small paper models with
readable costume silhouettes (conical helmets, spears, priest's cap/cloak).

What still looks off:
- **Density/open ground (biggest gap).** Shot 001's sharp band is packed edge-to-edge (horse, burning
  houses, cobbles with printed detail everywhere); ours has large bare purple slab areas left/right of
  the ring, hence flatPct/barePct WARNs. Next shots should add mid-ground groups (banner rows, jar
  clusters, weapon stands, wall shields) inside the sharp band, not just at the edges.
- **Faces are minimal.** At this distance the young man's face reads mostly as hair + hands at his
  temples; soldiers' faces simplify to tan + dark hair/chin masses. The priest's stern brow/beard reads
  best. Source figures (shot 011) carry clearer faces at similar size — future shots should enlarge
  heads slightly and simplify to two-eye/mouth marks.
- **Moon is a cropped white arc**, not a full disc: it reads as a bright band behind the merlons at the
  start and leaves the frame during the push-in. Acceptable as a backdrop flat, but a fuller disc needs
  a lower pitch or a nearer/higher backdrop position.
- **Overall bluer/darker than shot 001.** The source night frame keeps warm browns (wood horse, flames)
  at ~half the pixels; ours is ~85 % purple/navy ground. Warm stock helped; more warm wood/bronze area
  (gate, cart, drum wood) in later shots will balance it.
- **Ground slab grid** is still detectable as a regular lattice under the washes; shot 001's cobbles are
  irregular. Jitter cell offsets/sizes more next time.
- Pines read as dark tiered silhouettes (better than round 1) but remain the least "printed" pieces;
  their scale-mark print is subtle at night.

## Fix pass — reviewer feedback (compare.jpg), 2026-12-07, 3 rounds

Requested: heroes 3–4× larger filling the middle third of the end frame; printed faces (no black ovals),
young man visibly clutching his head, priest pointing; barePct < 72 via Cổ Loa spiral rampart rings,
stone steps, weapon racks, bronze drums, bamboo/palms (remove pines + Japanese stone lanterns); a real
push-in (wide citadel → close on the young man's face); Đông Sơn sun-star/bird motifs on drums, banners
and ground; keep palette/tilt-shift/embers. `harness.js` untouched.

What changed:
- **Scale/camera:** young scaleF 1.06→1.38, priest 1.14→1.52, soldiers →1.26; soldier ring radius 5.3.
  Push-in is now dist 59→18, pitch 42°→37°, target travelling gate → young man's head, focus travelling
  with it. Start (wide citadel: wall, towers, moon, rampart rings) and end (young man's face centre-right
  with squeezed eyes/grimace, priest pointing from the left, soldier ring around) are clearly different
  framings; heroes fill the middle band of the end frame.
- **Faces (root cause found):** the hair arc was drawn at angles π·1.12–1.88 in shape space, which is the
  *chin*, not the crown — that dark stroke was the "black oval". Crown arc now π·0.14–0.86. Bold printed
  features per character: priest stern angled brows + narrow eyes + grey beard; young man brows wrenched
  up-inward, eyes squeezed slits, open grimace with teeth, purple temple vein; soldiers round eyes + chin
  strap. Profile head cards shrunk/plain (a filled hair blob read as a second black face); priest-cap and
  soldier-helmet side cards removed (they read as doubled heads at ¾ view). Young man's arms re-posed
  (rotation.z ±2.5, x −0.35: both hands land on the crown of his head) and his head tilted up to camera.
- **Density:** pines and stone lanterns removed. Added: three stepped Cổ Loa earth-rampart rings
  (`rampartPiece` in shared/pieces.js, grassy crest, embedded stones) sweeping round the courtyard, stone
  steps/platform at the gate, five weapon racks (spears + shields), five+ bronze drums (sun-star/bird
  prints), bamboo clumps and areca palms (new builders in scene.js), banner row, jar clusters, and a
  close prop ring (braziers/drums/rack/jars at radius ≈6–8) around the interrogation. Ground print now
  carries Đông Sơn sun-star medallions (centre + path) and denser crack/pebble/bronze-stud detail inside
  the hero ring. Standing cards in frame: ~470 at start (was 279).
- **Measure after fix pass (measure.py --profile night):** start **0 WARN, barePct 70.6** (gate <72 PASS);
  mid 1 WARN, barePct **72.6** (borderline, +0.6 over); end 3 WARN, barePct **79.1** — still above the
  72 gate at the closest framing, where the sharp band includes the smooth purple blotch ground between
  the figures. flatPct improved 83→58 (start/mid), printDetail 0.017→0.040–0.045, toothRms now passes.
  Honest remainder: the end-frame ground blotch is the last bare area; filling it further would need a
  4th round (over the brief's cap) or printed detail *inside* the purple blotch itself. The centre ground
  marks are also a little scratch-like at close framing (thin crack strokes) — toned down once, still busy.
- **Clip re-rendered:** `s01.mp4` — ffprobe 1920×1080, 60 fps, 5.000 s, AAC stereo. Audio: peak −25.4 dBFS,
  **80.0 % of paper-stem energy under 1.5 kHz** (gate ≥80 %: borderline pass), 95.3 % under 2.5 kHz.
- Still slightly off vs shot_001: rampart segments nearest the camera read as dark earth shards at the
  frame edges (backs in shade); palms/bamboo are stylised cards, less lush than the source's foliage;
  the moon is still a cropped arc behind the merlons at the start and leaves frame during the push-in.

## Recipe for shots 2–11 (reuse)

1. **Serve/capture wiring (works, keep):** project root = motion-bits folder; page =
   `productions/tuong-gioi/shots/s01/index.html` style per shot; import map `papercraft/` →
   `../../../../.claude/skills/papercraft/assets/` from the shot folder; copy `harness.js` verbatim into
   each shot folder; import shared pieces via `../../shared/pieces.js`. Capture with the two commands
   above (swap `s01` → shot slug; `--out productions/tuong-gioi/shots/<slug>/frames`).
2. **Palette (keep constants across the film):** `C` in `shared/pieces.js` — night purple slabs
   `#5b5784/#9d99ba/#7f7ba3/#aaa6c2`, stone `#8d8ca3`, moon silver `#e9edf4`, bronze `#9c7a3a` / dark
   `#6e5226`, gold `#d9a441`, purple corruption `#6a4a9c/#4a2f73`, priest indigo `#4e4c9c`, ink `#241a30`.
   Warm paper stock `#f0e8d8`, night mood preset (moon key `#c8d6ff`, navy leak `#26368a`), warm brazier/
   lantern practicals as the only warm notes.
3. **Shared pieces to reuse as-is:** `makeFigure` (styles priest/young/soldier; pose via
   `userData.parts` arm/head/cloak pivots — profile cards must stay wholly behind front cards: head side
   z=−0.3 (small/plain profile; hair arc π·0.14–0.86 in shape space = crown), torso side z=−0.27 relative
   to their fronts), `wallPiece` (merlon wall, `holes` for arches, medallion row), `rampartPiece` (Cổ Loa
   earth segments — arc-loop them as `rampartRing` in scene.js), `drumPiece`/`shieldPiece` (Đông Sơn
   sun-star + bird ring), `moonPiece`, `bannerPiece`, `brazierBowl`+`flamePiece`, `curlPiece`,
   `spearPiece`, `swordPiece`, `jarPiece`. Scene-local builders worth lifting to shared/: `bambooClump`,
   `palmTree`, `weaponRack` (in s01/scene.js).
4. **Camera helper (copy per shot):** film wiring in `scene.js` — `createHarness({ autoOpen:false,
   roam:true, mood:'night', view:{pitch:41, dist:54, fov:26} })`, `glideSchedule` + `polarCameraPos`
   (returns an **array** `[x,y,z]` — use `camera.position.set(...pos)`), `checkContinuity` on the same
   evaluator, `H.cue(0.3, () => H.setOpen(true))` once (only the first shot rises from flat; later shots
   should open already risen per motion.md and rise only their new piece), `H.onStep` beats on the fixed
   clock, `ctx.setFocus` on the subject, `ctx.fitShadow` per step.
5. **Ground:** `H.printGround` with jittered slab cells + `washes` over the grid, a torn-paper leading
   path (`line`/`torn`), region blotches via `torn`, `drifts` for pebbles/glints. Keep prints ≥2–3 value
   steps with `P.layer` lip+shadow; motifs ≥1/6 of the card width (drum birds/sun-stars work).
6. **Life/sound:** paper-life `motes` (glow embers), `flyers` (moths at lights / fireflies), `mist` at
   night; `H.recordFlap` sparingly on action beats. Render clips with `--audio`; warmth gate ≥80 % under
   1.5 kHz (this shot: 86.5 %). Add the film score only at final assembly (brief: paper stems per shot).
7. **Checks per shot:** stills at start/mid/end (`time=`), `test` (?test cards near `testView`), `key`
   (?diag=key), `measure.py --profile night` (expect density WARNs until mid-ground fill is added —
   budget props inside the sharp band), ffprobe on the MP4 (duration/size/fps/audio), and look at
   `--verify-frames` output before calling done.
