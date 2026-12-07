# bn-s10 NOTES — "Cây Đa Lớn Nơi Phong Ấn" (Tưởng Giới Bình Ngô, Shot 10)

Date: 2026-12-07. Canvas 1920×824 (2.33:1 ultrawide), 24 fps, 5.5 s (132 frames).

## Shot execution (per brief)
- **Visual action:** Colossal ancient banyan fills the frame — gnarled pitch-black trunk, buttress root fins, canopy masses crowning the top, dozens of cascading ink aerial roots raining from the limbs (plus rooted pillar roots). Tiny Linh silhouette steps left-to-right through the foreground roots toward the root-gate arch in the trunk foot, stops, and raises the tortoise shell overhead (scarf streaming, teal scute grooves lighting up with charge).
- **Camera / transition:** Fly-through push-in past thick dark foreground aerial roots (they sweep outward past the lens as the camera advances) → dramatic surge scale-up on the seal burst at 3.0s → sting cut at 4.7s slamming to pitch black.
- **Seal burst (3.0–4.7s):** Blinding hero-teal (#10B090 / bright #4AE6C4 core) eruption from the root-gate: white-teal flash core decaying fast, teal wash bloom, fan rays, three expanding seal rings, a rotating glyph ring hugging the gate mouth, 14 radial teal dry-brush slashes, streaming sparks and teal splatter. Before eruption, charge motes spiral from the raised shell into the gate and the gate arch rim leaks teal light.
- **Finale sting (final 0.8s, 4.7–5.5s):** Sharp diagonal slashes (teal, crimson #C21E1E, black ink) tear across the frame while 30 black leaves/feathers (ref #16 homage) spiral outward from the burst centre and one great feather sweeps close across the lens; everything slams to pitch black by 5.36s.

## Mandatory visual rules — how met
1. **High-key pale silver-mist sky + pitch-black silhouettes:** Sky gradient `#B8BCBE → #E6E7E4` with dark ink cloud banks at top; bright mist glow behind the gate/Linh; trunk, roots, canopy and Linh are `#0B0C0D` sumi-e masses with thin white (`#ECECE4`) dry-brush rim-lights. No cartoon faces/eyes/tube arms: Linh is a shadowed rightward profile with windswept bob hair, tattered torn-hem cloak, billowing sleeve and claw hand gripping the shell.
2. **Strict 2-accent palette:** Measured with `_mb/bn-s10/check_palette.py` (saturated-pixel share on downscaled stills): start 0.01% saturated (99.99% monochrome), mid/charge frame 1.82% saturated all teal (98.18% monochrome), end 100% monochrome (pitch black). Comfortably ≥93% monochrome. Accents only: hero teal #10B090 (+ bright/dark shades) for shell/charge/burst/scarf/seal, danger crimson #C21E1E only in one finale slash.
3. **Vietnamese text NFC:** Card strings are NFC precomposed literals (`Cây Đa`, `nơi phong ấn`, seal `ẤN`); rendered in Times italic so the stacked diacritic in `ấn` shapes cleanly (verified in stills round 3). No char-by-char splitting.
4. **Deterministic `window.renderAt(t)`:** No `Math.random` anywhere in `scene.js` (checked); all detail seeded at init with `mulberry32`; `renderAt` is a pure function of `t`.

## Files
- `index.html` — full-bleed `#stage` canvas 1920×824, loads `./scene.js` as ES module.
- `scene.js` — 880 lines (≤900). Imports shared helpers from `../../shared/ink-engine.js` (engine untouched).
- `s10.mp4`, `frames/start.png` (0.08s), `frames/mid.png` (2.75s), `frames/end.png` (5.38s), `sheet.jpg`.

## Render commands
Stills iterations (3 rounds inspected — start/mid/end + sheet each round):
```
python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-binhngo/shots/s10 --width 1920 --height 824 --fps 24 --duration 5.5 --out productions/tuong-gioi-binhngo/shots/s10/s10.mp4 --stills --only-stills
```
Final full render (brief command, verbatim):
```
python -X utf8 scripts/render_html_shot.py productions/tuong-gioi-binhngo/shots/s10 --width 1920 --height 824 --fps 24 --duration 5.5 --out productions/tuong-gioi-binhngo/shots/s10/s10.mp4 --stills
```

## ffprobe (final `s10.mp4`)
```
PENDING_FINAL_RENDER
```

## Honest visual self-check (vs contact.jpg #01/#16 and pilot s01)
Strengths:
- Value key matches the pilot: pale silver-mist sky, razor-sharp black banyan/roots against it, single teal accent family. The aerial-root rain and rooted pillars sell "colossal banyan" at thumbnail size; foreground roots genuinely fly past the lens during the push-in.
- Linh reads as a tiny heroic silhouette (bob hair, tattered cloak, teal scarf) with the raised shell legible; the shell→gate charge line (motes + leaking arch rim) pays off in the teal burst.
- Finale is a true sting: bold teal/crimson/black slashes + swirling feather/leaf swarm, then a hard slam to pitch black (end still is fully black).
- Card diacritics clean after switching to Times italic; seal stamp no longer overlaps the text.

Known weaknesses (honest):
- Trunk is a fairly smooth bell mass — bark detail is mostly hatch/streak texture inside the silhouette; the white rim reads graphic rather than painterly (closer to s01's silhouette language than ref #04's broken-brush combat).
- Canopy leaf clusters are overlapping dark ellipses; up close they read a little like cloud blobs, though at speed/distance they pass as ink canopy.
- Linh's lower robe/legs merge into the dark buttress fin behind her at the charge moment (upper body, head, arm and shell stay clear thanks to the mist halo); her stride is simple scissored cloth wedges.
- Shell scute grooves are a regular plate grid — slightly "globe grid" at full size, though it reads instantly as a patterned tortoise shell in motion.
- Gate glow outline is a clean neon-ish arch line pre-burst; acceptable as seal-light leaking, but more graphic than painterly.
- Ground fan lines still hint at floorboards in the foreground (mist softens them); pillar-root bases sit as dark discs.

Verdict: Meets the brief's shot beats (fly-through → shell raise → teal seal burst → 0.8s sting to black), the s01 value key and palette discipline, and deterministic rendering. Remaining gaps are painterly texture inside the big black masses, consistent with the pilot's graphic-silhouette level.
