# v8sk3 NOTES — b07, b08, b09 ink SVG sketches

Render command (only renderer used, per brief / sketch-style.md):

```
python -X utf8 C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/v8/tools/svg2png.py <in.svg> <out.png>
```

## Files

| Beat | SVG | SVG lines | PNG | PNG size |
|---|---|---|---|---|
| b07 Ải hang Chằn Tinh | `v8/sketches/b07.svg` | 174 | `v8/lanes/v8sk3/b07.png` | 1600×900, 209.7 KB |
| b08 Sơn – Thủy chia cõi | `v8/sketches/b08.svg` | 181 | `v8/lanes/v8sk3/b08.png` | 1600×900, 258.3 KB |
| b09 Mở ấn Cây Đa Lớn | `v8/sketches/b09.svg` | 182 | `v8/lanes/v8sk3/b09.png` | 1600×900, 338.6 KB |

All SVGs ≤ 600 lines (hard cap 1000), viewBox `0 0 1600 900`, first element paper rect `#f3efe6`, shared `<defs>` (tealGlow + mistGrad) copied verbatim.

## Verification (run 2026-12-10)

- XML parse (ElementTree): `b07.svg XML OK 174 lines`, `b08.svg XML OK 181 lines`, `b09.svg XML OK 182 lines`.
- `<text>` tags: 0 in all three files.
- Hex colors present (unique per file, identical in all three): `#1a1a1a, #2fbfa5, #bdb6a8, #f3efe6` — exact 4-color palette, nothing else.
- PNGs re-rendered fresh with svg2png.py; outputs above (all 1600×900).
- Every PNG opened and visually checked (see per-beat notes).

## Per-beat visual checks

### b07 — Ải hang Chằn Tinh
- Linh: foreground lower-left, `small` scale, unmistakable — black bob with back-flying strand tips, bright white tee (dark rock backing wash separates her), dark jeans sprint stride toward the rock-framed exit arch at far left, crossbody strap, bag at hip with glowing teal shell peeking out. Head in profile ducking forward, speed lines trailing.
- Thạch Sanh: center-upper bare-chested leaper (skin paper-fill, ink loincloth + flap, headband above the eyes, hair cap), diagonal split-leg leap, axe arm bent with fist on the handle, blade fan swung toward the demon's snout with impact lines in the gap.
- Chằn Tinh: right half as one thick S-coiled python body (double-stroke bands with belly segment ticks + scale arcs), S-neck up to a profile head with dropped jaw wedge mouth, long upper fangs, forked tongue, angry almond eye, swept horn. Four bent tapered arms with ink claw fingers (one reaching for Thạch Sanh's front foot, two raised, one low right) — bases tucked under the coils.
- Lý Thông: lower-right profile face (pointed nose/chin in silhouette, sly narrow eye glancing left, raised brow, smirk, small goatee, headwrap) peeking from behind a solid black stalagmite pillar whose jagged left edge covers his right side; gripping hand over the pillar edge.
- Cave: shallow ink roof with three integrated stalactite points, mist wash back wall, rock ledge drawn before figures so pillar/coils sit on it correctly.
- Teal: only the shell peeking from Linh's bag (+ its glow). Exact.

### b08 — Sơn – Thủy chia cõi
- Linh: lower-center on the narrow cracking stone ridge, `small` but crisp — bob flying back (left), face in profile looking right/up, white tee leaning forward into the run, dark jeans stride (front foot planted on the ridge top, trailing foot kicked up), empty crossbody bag at trailing hip, both arms forward holding the carved shell outstretched. Bold teal beam (solid core + soft halo stroke) from the shell up-right through ink spray droplets toward the wave face. Falling rocks below the ridge.
- Sơn Tinh: left, profile striding right across two mountain apexes (feet planted on the peaks), rock-slab skirt, torso with chest/back plate lines, headband circlet, short pointed beard under the chin, grimace with teeth ticks. Both arms bent raised — far arm offset behind, near arm elbow-bent — hands gripping the irregular underside of a lifted jagged crag floating forward-above his head.
- Thủy Tinh: right, profile facing left standing on a foam mound at his robe hem on the wave face, long robe with fold/sash lines flowing into the wave (tail shape right), water-curl crown, beard flowing left off the chin, thrust arm bent forward with claw fingers toward the clash gap, far arm up gripping a three-prong trident (smooth prong fork, no arrowheads).
- Wave: colossal wash mass right with single outer curl arc + flow lines + paper foam arcs (no closed spiral target), one open fin-crest outline on the top edge, sea-dragon head at the crashing tip (snout, whisker curls, angry eye, fang, swept horn fin) hanging below Thủy Tinh's hand with a clear gap. Mountain spear peak removed so nothing sits behind Linh's head.
- Teal: only held shell + beam (+ glow). Exact.

### b09 — Mở ấn Cây Đa Lớn
- Linh: foreground center-left, `large` scale (~560 px) — three-quarter face with chin-length bob (cap over top/back, hairline curve, paper strand highlights + parting line), expressive raised brows, large eyes with iris highlights looking right-up at Kim Quy, small nose, trembling wavy mouth, one delicate wash-filled tear on her right cheek (not teal), white tee, sleeve caps, diagonal crossbody strap to the hip bag, dark jeans wide stance on the root mound. Both arms bent raised, forearms visible beside her head, hands gripping the raised shell from below with finger lines.
- Shell: large carved teal shell held high overhead (clear gap between shell bottom and bob top), hex carving in teal+ink, tealGlow halo.
- Ring: bold teal ring (solid 10 px core + 24 px halo stroke + thin outer ring) centered just below the shell, expanding right to ignite the talismans at Kim Quy's snout; bottom arc crosses below her chin at chest level.
- Thần Kim Quy: colossal dome head + thick neck to bottom-right, profile facing left — wide-open ancient eye with glowing teal iris/pupil/highlight, heavy lid + wrinkle arcs, scute plate lines on dome and neck bands, beak mouth line + jaw curve (no fill bar), small nostril curve. Paper talismans hang from the dome (two short strips above the eye, never covering it; longer strips back/right; two on the neck wrap), one burning strip at the snout with blackened tip, small ink flame, ash dots/strokes drifting left of the head.
- Bà: inside the upper curve of the ring, delicate wash-only silhouette (bun, closed smiling eyes, blouse) waving with finger strokes, in front of a faint wash house outline (roof/walls/door). No ink outline — deliberately ghostly.
- Banyan: thick aerial-root columns frame both edges (bulged trunk edges, groove lines, knot ovals), one secondary hanging root left, thin hanging strands with leaves across the top, ground root mound with fallen leaves. Palette: teal only on shell, ring, and Kim Quy's iris.

## Self-fixes made during inspection (each found by viewing the rendered PNG)

- **b07**: v1 stick-figure double-stroke limbs → rewritten with filled tapered limbs; sawtooth "crown" cave roof → shallow roof with 3 stalactite points; plate-stack coils → thick S-band serpent body; tag-shaped claws → ink finger strokes; Thạch Sanh group-rotation experiment reverted to a manual diagonal pose; headband moved off the eyes and thinned; axe handle re-aligned through the fist; python arms given outward elbow offsets; Lý Thông moved so the solid pillar (drawn after the ledge fix) truly occludes his right half; Linh's trailing leg raised clear of the bag glow and her strap simplified to a single ink line.
- **b08**: v1 joint-ball mannequin limbs → single-path bent limbs (no joint circles); frontal Atlas pose → profile striding Sơn Tinh and profile Thủy Tinh; crag-on-head → crag held forward-above with hands gripping its underside; dragon head lowered clear of Thủy Tinh's hand; foam "surfboard" ledge → small foam mound under the robe hem; wave spiral target → single curl arc + flow lines; trident arrowheads → smooth three-prong fork; spear peak behind Linh's head removed; clash-burst scribble removed (spray droplets only); Linh re-posed leaning forward with integrated face-under-bob and trailing shin corrected to kick back-left.
- **b09**: shell-on-head → shell raised with visible forearms/hands and a gap above the bob (ring center kept just below shell so the bottom arc stays under her chin); talismans moved off Kim Quy's eye; flame blobs → blackened tips + ash only (one small flame at the burning snout strip); beak fill bar removed (mouth line + jaw curve remain); dome bottom flattened; nostril "second eye" reduced to a single curve; plank-like diagonal branch roots removed; trunk edges bulged so the frame roots read as living banyan roots.

No files outside the deliverables list were edited; no browser or paid tools used; nothing committed.
