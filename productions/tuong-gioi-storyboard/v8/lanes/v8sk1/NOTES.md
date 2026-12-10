# v8sk1 NOTES — Ink SVG Sketches b01, b02, b03

## Deliverables

| File | Lines | PNG | PNG size |
| --- | ---: | --- | ---: |
| `v8/sketches/b01.svg` | 156 | `v8/lanes/v8sk1/b01.png` | 1600x900 |
| `v8/sketches/b02.svg` | 174 | `v8/lanes/v8sk1/b02.png` | 1600x900 |
| `v8/sketches/b03.svg` | 149 | `v8/lanes/v8sk1/b03.png` | 1600x900 |

All PNGs rendered only via:
`python -X utf8 C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/v8/tools/svg2png.py <in.svg> <out.png>`

## Checks (scripted, final run)

- Valid XML: yes, all 3 SVGs parse (`xml.etree.ElementTree`).
- Line counts: 156 / 174 / 149 — all ≤ 600 (hard cap 1000).
- `<text>` tags: 0 in b01, b02, b03.
- Palette (exact hex values present):
  - b01: `#1a1a1a`, `#bdb6a8`, `#f3efe6` — zero `#2fbfa5` (count 0).
  - b02: `#1a1a1a`, `#2fbfa5` (count 6), `#bdb6a8`, `#f3efe6`.
  - b03: `#1a1a1a`, `#2fbfa5` (count 8), `#bdb6a8`, `#f3efe6`.
- Stroke widths in every file: only `1.2`, `2.5`, `4.5`.
- ViewBox `0 0 1600 900`, paper rect `#f3efe6` first in each file.

## Visual check of every PNG (inspected after render)

- **b01 — OK.** Grandmother (grey bun, thin, profile) and 5-year-old Linh (bob, white
  shirt, cross-legged on the mat, right hand raised open in a promise, no bag/shell)
  read clearly inside the net; oil lamp between them. Right net wall carries crisp ink
  shadow-play: Mỵ Châu in a long dress dropping white goose feathers, An Dương Vương
  aiming the crossbow (bow arc + bolt pointing left). No teal anywhere.
- **b02 — OK.** 15-year-old Linh large in the right foreground (chin-length bob parted
  left, white T-shirt, dark jeans, kneeling, NO bag, NO shell) holds Bà's jade bead
  necklace glowing teal at her chest, face set and looking toward the open doorway.
  Background left: wooden ancestor altar, framed portrait of Bà, incense smoke curling
  toward the doorway and thinning into two faint goose feathers. Cracked offering
  plate on the floor center. Doorway shows the dark night lake, moon and stars.
- **b03 — OK.** Low-angle scale contrast: small Linh (bob, white T-shirt, dark jeans,
  empty crossbody bag on her hip) on tiptoe on a bank rock, both hands up receiving
  the glowing teal carved turtle shell. Colossal mossy Turtle Elder center/right
  lowers its head over her hands (teal glint in its eye); two more giant turtle
  silhouettes loom in the mist behind (left dome + top-right dome). Linh and the
  shell token are clear and unobstructed.
- Lingering stylization note: the Turtle Elder's head is a simplified profile
  (domed skull, blunt beak, heavy brow); it reads in context of the hill-like shell
  dome and flippers, but is the least detailed figure of the set.

## Self-fixes made after first inspection

1. **White forehead bands removed (all three).** A paper-filled "bangs" shape read as
   a headband/white stripe on Linh's black bob in b01–b03; deleted. Hair-strand lines
   in paper remain.
2. **b01 raised hand moved.** Linh's promise hand was hidden behind her hair; the arm
   was redrawn clear to the right of her head with an open palm and finger lines.
3. **b01 net drapes moved off faces.** The left foreground drape crossed the
   grandmother's face (vertical split effect); it was narrowed to the canvas edge,
   the translucent fill polygons over the figures were removed, and the thick
   40px/44px ribbon strokes were converted to filled ribbons so only the
   1.2/2.5/4.5 stroke hierarchy remains.
4. **b01 shadow figures redrawn.** Mỵ Châu's arms/dress were blobby triangles with a
   detached bun dot; redrawn as a single long-dress silhouette with a separated
   extended arm, connected bun, and feathers falling from her hand clear of the
   dress. An Dương Vương's floating crown was replaced with a cap on his head, the
   crossbow was enlarged (bow arc, string, bolt), and a sash triangle that merged
   the princess's dress into the bow was deleted. Feathers shifted +28px so none
   cross the screen frame.
5. **b02 beads enlarged and hands lowered.** The teal bead loop was too small and was
   buried under the cupped-hands shapes; beads were enlarged (r13–14, deeper loop,
   pendant ring) and the hands redrawn smaller, supporting the loop from below, so
   the glowing necklace reads at her chest. The chin-glow disc was shrunk and faded
   (r86 at 0.55 → r30 at 0.35) so it no longer smudges her neck.
6. **b02 kneeling jeans.** White knee-ring ellipses that read as "eyes" on the dark
   kneeling mass were removed, keeping fold seams/cuff lines. The cracked plate was
   shrunk so it no longer reads as a wide UFO/eye disc on the floor line. The lake
   wash in the doorway was lightened (0.35 → 0.18 opacity), and the long smoke line
   that read as a wire stringing the feathers was broken into drifting segments.
7. **b03 elder head rebuilt (twice).** First version read as a fish head; second had
   a fin-like spike. Final version: domed skull flowing into a thick neck that merges
   into the shell, blunt beaked snout lowered toward the shell token, heavy brow,
   teal eye glint, nostril and beak mouth lines.
8. **b03 shell/mist cleanup.** Dangling vertical plate lines that ended mid-air were
   trimmed to end on the plate arcs; the solid moss band across the crest (read as a
   cloud) was replaced with two small scalloped tufts plus hatch strokes; the second
   background turtle was raised so its dome peeks above the elder's shell at top
   right (previously almost invisible at the edge); foreground rocks were darkened
   from paper-white to wash so they read as stones, not plates; Linh's empty bag was
   enlarged so it reads on her hip.
