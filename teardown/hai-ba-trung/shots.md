# Hai Bà Trưng (vqvXYvF4Yes) — teardown for the 60 s Tưởng Giới teaser remake

Reference: `https://www.youtube.com/watch?v=vqvXYvF4Yes&t=106s`, downloaded to
`source/hai-ba-trung/source.mp4`. Keyframes: `teardown/hai-ba-trung/frames/`
(20 files, `shot_001.jpg`–`shot_020.jpg`) and the labelled grid
`teardown/hai-ba-trung/contact.jpg`.

Labels: **VERIFIED** = observed in the downloaded file/frames/metadata.
**CLAIMED** = creator's description or on-screen credits. **UNVERIFIED** =
inference/hypothesis. **NOT FOUND** = looked for, absent.

## Media facts (VERIFIED, ffprobe of the downloaded file)

| Fact | Value |
|---|---|
| Duration | 440.60 s (7:20.6); YouTube states 7:21 |
| Resolution / aspect | 1920×1080, 16:9, square pixels |
| Frame rate | 60 fps constant (26,433 frames) |
| Video codec | AV1 Main, yuv420p, ~572 kb/s (format 399; the MP4 container holds AV1 — the `-f` filter capped height/ext but YouTube's MP4 AV1 encode won) |
| Audio | AAC-LC stereo 44.1 kHz, ~128 kb/s, single stream, no subtitle/dub/commentary streams |
| File size / overall bitrate | 39,063,747 bytes / ~709 kb/s |
| Detection run | `ffmpeg select='gt(scene,0.3)'` full-res: **33 scene cuts → 34 hard-cut shots, mean 12.96 s**. At 0.2: 39 cuts; at 0.4: 29 cuts. |
| Black intervals (blackdetect, d≥0.3 s) | 43.2–43.7, **93.6–96.5 (2.87 s)**, 114.5–115.0, 119.8–120.4, 140.9–141.8, 160.1–161.8, 191.7–192.4, 315.9–318.5, 330.7–331.2, 334.5–336.9, 369.5–372.6, 404.4–408.1, 438.7–440.5 |

Important measurement caveat (VERIFIED by frame sampling): the 0.3 detector
undercounts this film. The first hard cut it reports is at 58.33 s, yet
frames at 0:05 (logo), 0:12 (poster), 0:20 (map), 0:25–0:45 (montage) are
visibly different set-ups joined by dissolves and a pattern-wipe, not hard
cuts. The 34-shot detector count is therefore a floor for hard edits; the
shot table below segments dissolves editorially and has **23 rows**.

## Audio profile

Measured with `ffmpeg ebur128`, `silencedetect` (−35 dB, ≥0.4 s) and 10 s
`volumedetect` slices (VERIFIED):

- Full film: integrated **−14.3 LUFS**, loudness range 13.0 LU, true peak
  +0.4 dBFS. Focal window 1:20–2:50 (80–170 s): **−14.7 LUFS**, LRA 13.1 LU,
  peak +0.1 dBFS — i.e. the focal window is mixed at the same loudness as
  the whole film; its drama comes from dynamics, not level.
- Silence gaps (VERIFIED): 0.0–0.42 s (head), **95.84–97.38 s (1.54 s —
  inside the 93.6–96.5 s black beat)**, 160.17–161.80 (1.62 s),
  190.98–192.46 (1.47 s), 317.79–318.91, 404.96–406.35 (credits head),
  439.46–440.60 (tail). The pattern is mechanical: ~1.5 s of near-silence
  paired with fade-to-black at act breaks.
- 10 s loudness profile (VERIFIED): quietest narrative slice is
  **100–110 s, mean −25.2 dB** (the sword/tear/focal-grip beats) — about
  9 dB below the surrounding narration bed. Loudest is 300–310 s
  (−12.8 dB mean, elephant-battle climax). The credits tail decays:
  410–440 s means −28.4 / −25.7 / −24.9 dB (low music bed under the scroll).
- Narration/dialogue (VERIFIED from credits + frames): a narrator
  ("Dẫn truyện", Tiến Đạt, CLAIMED in credits) carries the story; several
  shots show characters with mouths open in speech/shout (crowd at ~1:30,
  Trưng Trắc profile at 2:14), so there is limited performed dialogue over
  the narration. No subtitles/captions exist in the file (NOT FOUND).
- Music (CLAIMED in credits, see `source/hai-ba-trung/post.md`): a
  Creative-Commons library bed — "Epic Battle Music", "Dragon Warrior",
  bespoke "Van Tich Opening", "New Dawn", NCM Epic Music (Ender Güney).
  Style inference (UNVERIFIED — no transcription was run): Western epic/
  orchestral library cues (drums, strings, brass swells) under Vietnamese
  narration. Traditional Vietnamese instruments are **not** credited and
  were not identified; do not rebuild this style with a folk ensemble on
  the evidence available.
- SFX (UNVERIFIED inference from visuals + level spikes): war-horn blasts
  synced to the horn ECU at ~1:58, battle noise in the 300–310 s climax.
  The 100–110 s dip is the opposite move — music/VO pulled down to near
  silence for the oath beat.

## Visual Craft Bible

### Art style & rendering (VERIFIED from keyframes)

- **Flat-vector motion comic** — the credits literally say "A Van Tich
  motion comic" (CLAIMED, on-screen at 6:50). Drama shots are clean
  geometric vector shapes: 2–3 flat tones per form, a darker olive/brown
  contour, and a white rim-light edge on hair, shoulders and hands
  separating figures from backgrounds. No outlines on some internal forms;
  shading is cel-flat with soft airbrush gradients only in skies, fire and
  haze.
- **It is not a Đông Hồ/Hàng Trống folk print** (UNVERIFIED negative from
  looking at all 20 frames): drama frames have smooth gradients, DOF blur
  and rim light — digital vector, not print texture. Folk cues live in
  the *content*: longhouses, feather headdresses, and the spiral-meander
  carved on the sisters' gold chestplates.
- **Texture/grain** appears in exactly three places: the paper-grain logo
  card (0:05), the painterly opening poster (0:12 — hatched gold armor,
  more rendered than any drama frame), and the patterned infographic
  fields (map). Drama coverage is grain-free.
- **2.5D layered construction** (VERIFIED): soft-focus foreground frames
  (stalactites at 1:10, crowd heads at 2:04, the sword hand at 1:46),
  crisp midground characters, painted backgrounds. Camera moves are slow
  pans/push-ins across these layers — the classic motion-comic "moving
  slideshow" grammar. Character motion is limited: mouth flaps, arm
  raises, bows, falls; bodies do not walk cycles so much as slide/pose.
- Battles are **layered silhouettes**: readable spearmen in front,
  flat red/green troop masses and pale elephants dissolving into pink
  haze behind (5:00), not continuous anatomised combat.

### Colour palette (VERIFIED — Pillow quantisation of the 20 keyframes)

Focal-window frames (shots 007–014, the 1:38–2:14 sequence), dominant hex:

| Hex | Share | Role in frame |
|---|---|---|
| `#FBF5D9` | 9.5% | parchment highlight / doorway light |
| `#F1BB86` | 10.0% | honey skin light, carpet bounce |
| `#E19463` | 9.0% | warm skin shadow, wood |
| `#841A1C` | 4.5% | Trưng Trắc crimson (robe, carpet is deeper `#4F1D15`, 6.4%) |
| `#446A48` / `#6A9C67` | 5.0% / 4.7% | attendant/army green — the complementary pole to crimson |
| `#484A31` | 6.8% | olive contour/shadow mass |
| `#B97B47` | 6.4% | gold-bronze (hilt, armor midtone) |
| `#CAEBE4` | 5.3% | pale cyan sky (shout shot backdrop) |

Whole-film top colours add the map's navy `#0C1417`-family sea mass and
the saturated field green of the 3:00 buffalo shot. The signature is
**warm parchment/honey vs crimson vs army green**, with cyan reserved for
sky release moments. Red/green is the literal Trưng Trắc/Trưng Nhị colour
code in every two-shot (VERIFIED costume continuity).

### Character design (VERIFIED; identifications UNVERIFIED inference)

- Semi-realistic proportions (~6–7 heads), small features, brows and
  eyelashes carry emotion; the tear ECU (1:44) is pure brow/finger acting.
- Trưng Trắc: crimson robe/armor, red headband or cap, gold angular
  chestplate with engraved spiral meander (poster frame shows the
  clearest version). Trưng Nhị: teal-green counterpart, gold headband,
  spear. Thi Sách (inference from 1:20 doorway + plot): green sleeveless
  tunic, gold sash, upright gold feather headdress. Armour is flat,
  geometric, plate-like — corners, not curves.
- Hands are oversized in ECUs (sword grip, horn grip) — deliberate
  storyboard emphasis, fingers simplified to 3–4 shapes.

### Camera grammar & transitions (VERIFIED)

- **Long takes, short inserts around the pivot.** Detector mean shot is
  13 s, but the focal window inverts it: 93.6 black → 99.3 → 102.3 →
  105.0 hard cuts ≈ every 3 s (wide → sword ECU → tear ECU), then longer
  dissolving moves into the rally (cuts at 130.3 / 133.4 / 136.1).
- Moves: slow push-in on held illustrations; high-angle diagonal (hall
  carpet, 1:38); low-angle heroic (rally platform, 2:04; sky tableau,
  6:35); foreground-framed-through (stalactites, doorway posts).
- **Depth of field is a graphic device**: foreground crowds, horns and
  the focal sword hand are gaussian-soft while the subject plane stays
  crisp. This is the film's most repeated "cinematic" tell.
- Transitions: fade-to-black + near-silence at act breaks (93.6–96.5 s is
  the model); **pattern-wipe** dissolving the poster into the map
  (herringbone + wave fills crawl across the frame, 0:15); blur-dissolves
  between focal inserts; hard cuts reserved for battle climax clusters
  (302–313 s, 327–363 s).

### Typography & framing (VERIFIED)

- 16:9 full-frame as default; two graphic exceptions: letterbox bars for
  the porters shot (~0:30) and blurred pillarbox sides for the forced-
  labour vat (~0:25) — aspect changes used as period "archive footage"
  dressing.
- Teal **VẠN TÍCH** badge, bottom-right, on essentially every frame.
- Map labels in hatched serif capitals (GIAO CHỈ, BIỂN ĐÔNG, MÊ LINH,
  HỢP PHỐ) set into the pattern fields. Credits are plain white
  sans-serif on black — no styling effort spent there.

### Spotlight: what happens at t=106 s (1:46) and why it stands out

VERIFIED sequence (detector times + frames `shot_007`–`shot_014`):

1. **93.6–96.5 s** — fade to black for 2.87 s over 1.54 s of near-silence.
2. **~1:38 (shot_007)** — high wide hall: crimson carpet diagonal, Trưng
   Trắc small at lower-left, eyes closed, hand at her throat; green-clad
   attendant waits far up-right in blown-out doorway light.
3. **~1:42 (shot_008)** — ECU: the attendant's green sleeves present a
   long sword horizontally, gold hilt, cream blade, over the red carpet.
4. **~1:44 (shot_009)** — ECU face: eyes shut, one finger wiping a tear —
   grief, held static.
5. **1:46 exactly (shot_010, the linked frame)** — cut (detector: 105.0 s)
   to a **rack-focus/foreground shot**: the left half of frame is a huge,
   soft-focus crimson sleeve and hand closing on the sword hilt, blade
   running diagonally to lower-right; the background is a bright doorway
   haze where the attendant is just entering frame (fully visible bowing,
   hands clasped, by 1:51 in shot_011).
6. **~1:58 (shot_012)** — soft-focus ECU of hands lifting green war horns.
7. **~2:04 (shot_013)** — low wide rally: Trưng Trắc in full gold armor
   raises the sword overhead on a platform, Trưng Nhị spear-in-hand
   beside her, crowd's raised weapons soft in the foreground.
8. **~2:14 (shot_014)** — profile close-up, mouth open in a shout, arm up.

Why this second stands out (VERIFIED + UNVERIFIED): it is the pivot from
grief to oath, and the only beat in the window built on **shallow depth
of field as the subject** — at 1:46 the hero element (the gripping hand)
is deliberately *out of focus* while the bowing attendant in hazy
background light carries the sharp plane, the cream blade diagonal is
the composition's leading line, and crimson-vs-green splits the frame
into the sisters' colour code. Sonically it is the quietest narrative
moment in the film (100–110 s mean −25.2 dB, right after the
black+silence beat), so the eye is forced onto the grip before the horns
(1:58) and rally (2:04) spend the energy. Any remake that keeps one
grammar rule should keep this: **silence/black → grief ECU → blurred
foreground grip with sharp-background witness → horn ECU → raised-sword
wide**.

## Act structure (whole film, >3 min so summarised; VERIFIED cuts, UNVERIFIED labels)

| Range | Content (inference labels marked) |
|---|---|
| 0:00–0:58 | Logo paint-on → painterly sister poster → pattern-wipe into Giao Chỉ map → oppression montage (forced labour, porters, burning) → birth beat lands on the 58.33 s cut |
| 0:58–1:33 | Twin sisters' birth under spotlight; childhood/cave council (1:10); adult doorway scene with Thi Sách (1:20); crowd anger (1:30) |
| 1:33–2:33 | **Focal oath sequence** (black beat, sword presentation, tear, rack-focus grip at 1:46, horns, rally, shout) into the first campaign — fortress gate at 2:30 |
| 2:33–4:00 | War montage: gate assault, a bright-green peace/farming interlude (buffalo plough, 3:00 — palette whiplash, interpretation UNVERIFIED), hill melee (4:00) |
| 4:00–5:27 | Elephant battle climax (5:00 wide, pink haze; densest cutting 302–313 s) |
| 5:27–6:44 | Defeat: black beats at 330/334/369 s, sisters falling hand-in-hand amid arrows (6:00), memorial sky tableau (6:35) |
| 6:44–7:21 | Credits scroll on black over a decaying low music bed; CC line at 7:18; black tail |

## Shot table — opening, focal window (1:20–2:50 handled in full), and ending

23 editorial shots. Times marked ~ are dissolve boundaries estimated from
frame sampling; unmarked times are detector cuts (VERIFIED). Frame refs
are `frames/shot_NNN.jpg`.

| # | Time | Dur. | On-screen action | Camera | Light / palette | Transition in | Likely technique |
|---|---|---|---|---|---|---|---|
| 1 | 0:00–0:09 | ~9 s | Black head, then orange Vinamation wordmark paints itself on paper grain (shot_001) | Static card | Parchment `#FBF5D9`, orange-red mark | Fade from black | Draw-on logo over texture plate |
| 2 | ~0:09–0:17 | ~8 s | Painterly poster: both sisters in hatched gold armour, battle behind (shot_002) | Slow push | Warm gold/crimson, smoke | Dissolve | Still illustration + Ken Burns push |
| 3 | ~0:17–0:23 | ~6 s | Poster dissolves via herringbone/wave pattern crawl into the Giao Chỉ map (shot_003; mid-wipe at 0:15) | Static map, labels fade | Yellow dotted polity, red herringbone land, navy wave sea | **Pattern-wipe** | Pattern-fill matte dissolve |
| 4 | ~0:23–0:43 | ~20 s | Oppression montage A: red-clad workers drop cakes into a boiling vat (pillarboxed, t=25) and porters carry loads under letterbox bars (t=30) | Static/pan across stills | Saturated reds, harsh | Dissolves | Layered stills, graphic aspect dressing |
| 5 | ~0:43–0:58 | ~15 s | Workers with spears run a wall toward a burning longhouse (t=45) | Lateral pan | Red-black night, fire orange | Flash-black 43.2–43.7 | Cutout run cycle over scrolled bg |
| 6 | 58.33–~1:10 | ~12 s | White-bearded elder cradles twin babies, red/green bundles, single spotlight (shot_004) | Slow push-in | Black bg, top spotlight cone | Hard cut (58.33/58.62 double-hit = dissolve) | Posed stills, light cone graphic |
| 7 | ~1:10–1:20 | ~10 s | Cave council: four figures argue round a stone table, seen through blurred stalactites (shot_005) | Through foreground frame | Orange cave glow, black frame | Dissolve | 2.5D fore/mid layers |
| 8 | ~1:20–1:30 | ~10 s | Doorway: Thi Sách (gold feather headdress) gestures up at the longhouse beam; Trưng Trắc in red watches (shot_006) | Static two-shot, slight pan | Day cyan sky vs dark wood | Dissolve | Limited cutout acting (arm raise) |
| 9 | ~1:30–1:33 | ~3 s | Crowd reaction: open mouths, pointing red sleeve foreground-right (t=90) | Static group | Warm earth, soft bg house | Cut/dissolve | Posed crowd stills |
| 10 | 93.60–99.27 | 5.7 s | **Black for 2.87 s + 1.54 s near-silence**, then hall wide: carpet diagonal, grieving Trưng Trắc lower-left, attendant with sword far right in doorway glare (shot_007) | High wide, slow push | Blown parchment doorway, crimson carpet `#4F1D15` | Fade-to-black (act break) | Held wide still, light-as-entrance |
| 11 | 99.27–102.25 | 3.0 s | ECU: green sleeves present the long sword horizontally (shot_008) | Static ECU | Cream blade, gold hilt, red carpet | Hard cut | Insert still + micro pan |
| 12 | 102.25–105.0 | 2.8 s | ECU face: eyes shut, finger wipes a tear (shot_009) | Static ECU | Honey skin `#F1BB86`, soft bg | Hard cut | Limited facial acting (tear wipe) |
| 13 | **105.0–~1:54** | ~9 s | **FOCAL t=106 s:** soft-focus crimson hand grips hilt in huge foreground; blade diagonal; sharp green attendant bows in hazy doorway (shot_010 → shot_011) | Slow pan right / rack focus | Foreground blur vs parchment bg, red/green split | Hard cut into blur | **Rack-focus pull** (two-plane blur swap) |
| 14 | ~1:54–2:03 | ~9 s | Soft-focus ECU: hands raise two green war horns against pale sky (shot_012) | Static ECU, slight tilt | Pale cream, deep green horns | Blur-dissolve via black 114.5/119.8 flashes | Insert still, DOF blur |
| 15 | ~2:03–2:10 (130.28 s) | ~7 s | Low rally wide: sword raised overhead on platform, spear beside her, crowd weapons up in soft foreground (shot_013) | Low angle, slow push | Cyan-warm sky, thatch roofs | Dissolve | Layered crowd stills + hero pose |
| 16 | 130.28–133.43 | 3.1 s | Rally continuation cut — crowd/weapons energy held (boundary VERIFIED, content UNVERIFIED) | Static | Warm rally palette | Hard cut | Crowd stills |
| 17 | 133.43–136.05 | 2.6 s | Profile CU: Trưng Trắc shouting, arm raised, geometric gold pauldrons (shot_014) | Static CU | Pale cyan `#CAEBE4` backdrop | Hard cut | Mouth-flap limited acting |
| 18 | 136.05–152.77 | 16.7 s | Campaign begins: shout/fortress approach resolves to the great gate at dusk, orange arch glow, troops below (t=150) | Wide push | Blue-grey walls, orange firelight | Black beat 140.9–141.8 inside | Layered wide stills |
| 19 | 152.77–170.0 | 17.2 s | War continues to focal-window end (next detector cut 200.53); act summarised in table above | Wide pans | Battle palette | Cut 152.77 (VERIFIED) | Layered battle stills |
| 20 | ~4:00–5:27 | sequence | Elephant battle climax representative shots: hill melee spear-wall (shot_016) resolving to the wide elephant battle in pink haze (shot_017) | Wide pans/cuts | Pink haze, red troops | Hard-cut clusters 302–313 s | Silhouette masses, parallax |
| 21 | ~355–363 + 369–372 black | ~8 s | Defeat: both sisters fall hand-in-hand through a cream sky full of arrows, cliff at left (shot_018) | High wide, slow drift | Cream void, red/green figures | Cuts 355.1/356.8/359.0/363.0 | Falling posed stills, arrow graphics |
| 22 | ~390–404.4 | ~14 s | Memorial tableau: sisters stand against cyan sun-sky, sword and spear grounded in resolve (shot_019) | Low static | Cyan `#CAEBE4`, white sun | Dissolve via black 369.5–372.6 | Held heroic still |
| 23 | 404.4–440.6 | 36.2 s | Credits scroll, white sans on black: production, cast, music CC credits, closing CC line (shot_020); audio decays to −25 dB mean | Scroll | Black/white | Black 404.4–408.1 | Text scroll |

## Free/local pipeline hypothesis for the 60 s Tưởng Giới teaser (UNVERIFIED recommendation)

**Primary stack: HyperFrames (HTML/CSS/SVG + GSAP timeline, local render)
for picture; human VO + Creative-Commons epic library music mixed with
ffmpeg loudnorm for sound.**

Why this stack matches the reference's DNA, point by point:

- The reference is *vector shapes + camera*, not volume: HyperFrames
  scenes built from inline SVG (crisp flat fills, the exact 2–3-tone cel
  shading, `<pattern>` fills for the herringbone/wave map fields, native
  Vietnamese text for map labels and credits) reproduce its look at
  1080p with zero texture cost. GSAP timelines give the slow push-ins,
  lateral pans and through-foreground moves deterministically.
- The signature **rack-focus at 1:46 is two CSS layers**: foreground SVG
  group with `filter: blur()` + slight scale animated across the cut,
  background group sharp — trivial in HyperFrames, painful in a 3D
  pipeline where you'd be fighting real lights for a fake-focus effect.
- Colour-code discipline (crimson vs army green, gold meander armour) is
  a palette swap in SVG fills; letterbox/pillarbox dressing is a CSS
  mask. Battle crowds are reused silhouette `<use>` stamps at three
  blur/scale depths — exactly how the reference fakes mass.
- **Audio, free/local:** record the narrator locally (or a local TTS
  voice if no booth), duck a CC-licensed epic-orchestral bed (the
  reference itself credits Freesound/Bendsound/NCM-style CC sources —
  CLAIMED in its credits) under VO, and master with ffmpeg `loudnorm`
  to integrated **−14 LUFS** to land on the reference's measured −14.3.
  Copy its act-break rhythm: 1.5 s near-silence + black at beats, and
  pull the bed down ~9 dB for the grief/sword inserts (the measured
  100–110 s dip) so the rally spends the loudness.
- 60 s mapping that mirrors the focal grammar without copying shots:
  0–5 s logo/title paint-on → 5–15 s poster-to-map pattern wipe →
  15–30 s wide grief + tear ECU → 30–38 s sword-grip rack focus →
  38–50 s horns + raised-sword rally wide + shout CU → 50–60 s sky
  tableau into title card. Long held illustrations, ~3 s inserts only
  around the pivot — the reference's own pacing (mean detector shot
  13 s, focal inserts ~3 s).

Contrasts:

- **vs papercraft** (the existing `productions/tuong-gioi/` approach per
  its `research.md`: pop-up paper, hinge folds, music-only, no dialogue):
  papercraft sells tactility — cut edges, cast shadows, macro
  tilt-shift. This reference sells *smoothness*: gradients, rim light,
  gaussian foreground blur, no paper edge anywhere in drama frames.
  Rebuilding it in three.js paper would read as a craft diorama of the
  story, not as this film. Keep papercraft for the silent version;
  HyperFrames/SVG is the motion-comic version.
- **vs conventional frame-by-frame action animation:** the reference
  pointedly avoids continuous full animation — mouth flaps, arm raises,
  falling posed stills, and camera moves over layered art do the acting,
  and ECUs (sword, tear, horns) replace choreography. A remake should
  budget the same way: spend frames on the grip/tear/shout inserts,
  fake the crowds as layered stamps, and let the camera + DOF blur
  supply the cinema. Three.js layered planes are the runner-up if true
  parallax crowd depth is ever needed, but they buy nothing for flat
  cel shapes and risk a 3D sheen the reference never has.

Open unknowns for the remake (NOT FOUND in the reference): animation
software used originally, whether VO was recorded before or after the
picture edit, and the exact music edit points — none are stated in the
description or credits beyond the track list above.
