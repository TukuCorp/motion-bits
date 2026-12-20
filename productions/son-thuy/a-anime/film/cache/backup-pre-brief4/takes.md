# stfa takes log

Credit rule: 8 new takes x 10 credits = 80, plus 2 retakes x 10 = 20; pilot take `t04` already paid (10). Stop at 10 new takes total; if a price other than 10 appears, stop and report.

| take | file | requested | price | status | credits (lane) |
|---|---|---|---:|---|---:|
| pilot A (`t04`) | `../../pilot/A.mp4` | paid phase 1 | 10 | paid pilot, kept | 10 |
| `t01` | `takes/t01.mp4` | 2026-12-19 12:13 | 10 | one take, cut-worthy windows found | 20 |
| `t02` | `takes/t02.mp4` | 2026-12-19 12:16 | 10 | one take, strong impact; use 0.29-6.50 s | 30 |

New takes made: 2 of 8 planned (retake reserve untouched). Project ledger spend after `t02`: 50 credits (includes the three phase-1 pilots A/B/C; lane stfa share = 30).

## `t01` — The Suitors and Mỵ Nương (Opening) — 8.0 s, 1280x720, 24 fps
Strips opened: `takes/t01.strip.png` (3 fps), `takes/t01.strip6.png` (6 fps, 0.00-7.83 s, labelled).

- **Usable windows**
  - **A: source frames 2-50 (0.08-2.08 s, 2.0 s)** — Mỵ Nương sits in the amber-curtained palanquin, leaning out and turning toward the right; Sơn Tinh strides at left with the staff across his back; Thủy Tinh wades in at right with a water ribbon; bearers mid-step, drum dais and amber/teal sky steady. This is the only clean window with all three and the dais in one piece.
  - **B: source frames 112-190 (4.67-7.92 s, 3.25 s)** — Thủy Tinh rises out of the flood at right inside a large curling water swirl, leaning and splashing; Sơn Tinh walks ahead at left toward the dais, staff on his shoulder; palanquin with billowing amber silk stays centre-left, Mỵ Nương not visible. Good for the "late suitor arrives on a swell / Sơn Tinh reaches the dais" beat.
  - Planned cuts: `c01` 2-26 (1.0 s), `c02` 26-50 (1.0 s), `c03` 112-190 (3.25 s) = **5.25 s** (planned 6.96 s; -1.71 s). Caption 1 only over window A.
- **Defects / dropped range (frames 50-112, 2.1-4.7 s)**
  - Amber curtain/silk balloons into a giant orange cloud that swallows the palanquin upper half; Mỵ Nương appears **duplicated** for a short beat (~2.4-3.0 s, one figure risen above the palanquin on the silk, one still seated), Sơn Tinh is partly hidden, the drum dais disappears under the rising water, and hard rain streaks switch on; Mỵ Nương is gone from view by ~4.2 s.
  - Thủy Tinh drops into a low crouch/splash at 1.2-4.3 s; fine as "wading in" in window A, awkward in the middle range.
  - Background palette stays amber-left / teal-right; no costume changes for Sơn Tinh or Thủy Tinh. Veo mark remains bottom right.
- **Script adjustment:** opening take supplies Mỵ Nương + suitors (A) and Thủy Tinh's late arrival on the swell (B); cut away from A before the silk balloons (frame 50) and return at frame 112.

## `t02` — The Thrown River (E1) — 8.0 s, 1280x720, 24 fps
Strips opened: `takes/t02.strip.png` (3 fps), `takes/t02.strip6.png` (6 fps, 0.00-7.83 s, labelled).

- **Usable range: source frames 7-156 (0.29-6.50 s, 6.21 s)**
  - 0.29-1.79 s (`c04`, 36 f = 1.50 s): Thủy Tinh sweeps both arms up, the glassy ribbon whips up off the river and coils overhead; Sơn Tinh braces behind the karst slab, staff planted, rock chips and spray around him.
  - 1.79-4.29 s (`c05`, 60 f = 2.50 s): Thủy Tinh rises tall, both arms up, then spreads his arms as the ribbon coils down into a spinning ring of water above him; Sơn Tinh is knocked low into spray, recovers and holds the slab. Slower beat (a lull, but water, cloth and spray keep moving); it reads as Thủy Tinh gathering the spear while Sơn Tinh rides out the surge.
  - 4.29-6.50 s (`c06`, 53 f = 2.21 s): Thủy Tinh lunges and the ribbon shoots right-to-left as a thick water spear; **impact at source frame 125 (5.208 s, 22 frames into `c06`)** on the slab; the spear bursts into a cloud of glowing amber mirror droplets (125-150 f); spray sheets across the causeway; Thủy Tinh recoils at right while Sơn Tinh stands at left with the staff, slab cracking.
  - Planned cuts: total **6.21 s** (planned 6.96 s; -0.75 s).
- **Defects / dropped range (frames 156-192, 6.5-8.0 s)**
  - After 6.5 s the spray swallows Sơn Tinh (only Thủy Tinh kneels/stands at right in the flood by 7.3 s onward); background storm and boulders stay stable, no costume swap, amber-left/teal-right axis intact.
  - Between 2.8-4.2 s the light-blue ribbon collapses into a small bright water ring over Thủy Tinh's head; slightly stylised, acceptable at 1.5x speed? No speed change (keep 1.0x); four frames of the ring are kept as wind-up.
  - Sơn Tinh's staff and slab stay screen-left; Thủy Tinh stays screen-right; strike travels right-to-left. No warping; Veo mark stays bottom right.

## Cross-lane / prompt lessons from `t01` + `t02`
- Opening prompt: "Mỵ Nương turns to look back, curtains lift" produced a silk blob and a duplicated princess around 2-4 s. Keep her shot short (clean first ~2 s) and do not ask the curtain to billow.
- Fight prompt `t02`: one exchange (ribbon up -> spear throw -> mirror burst on slab) stayed coherent through 6.5 s; the "step forward through the falling droplets" beat did not happen (Sơn Tinh stays behind the slab, then gets buried in spray). Use only to 6.5 s; no retake needed.
- Both takes: strips are visual only, so take audio has not been auditioned; `banana.py video` reported t01 -18.1 LUFS / peak -3.5 dBTP, t02 -17.9 LUFS / peak -0.6 dBTP. Plan is to mute take audio in assembly so no speech or music can leak, and use the licensed SFX pack + selected score (see `audio/sfx_plan.json`).

## Camera brief (brief3-camera.md, evening 2026-12-19)
- **t02 retake `t02b`** (18:36, price 10): old `t02.mp4` backed up as `t02-orig.mp4`; `t02b.mp4` + `t02b.strip.png` + `t02b.strip6.png` opened. Strong close body action: TT charges, grapple, ST lifts/twists TT, body throw, TT flips through air and slams into water (5.0-5.2 s), both rise and clash; no golden drops. Defects: brief radial spray burst at 1.67-1.83 s; background dais drifts to huts by ~2 s; 0-0.9 s wind-up is moderate. Usable best seconds: src 16-136 (0.67-5.67 s) = c04 16-42, c05 42-98, c06 98-136 (5.0 s). Legacy prompt used: `prompts/t02b-video.txt`.
- **Camera frame sort**: kept t01, t02 (for legacy take), t05 (OTS behind ST, serpent+TT deep), t08 (low wide scale, tiny ST/TT), t09 (high crane behind TT); remade side-on/equal-size starts: **t03** -> `t03-chase-start.png` + end frame `t03-chase-end.png` (4 image calls used, 6 of the extra 10 remain), **t06** -> `t06-split-stone-v2.png`, **t07** -> `t07-open-palm-v2.png`; all opened and approved internally. Old `t03-barrel-rises.png`, `t06-split-stone.png`, `t07-open-palm.png` stay on disk as backups.
- **Prompts rewritten** for all takes (pilot t04 legacy exempt): LOCK has no camera wording; MOTION opens with `CAMERA:` (start, path, end, degrees, meters) then `ACTION:`; no camera locks. Lint film now fails on camera-lock wording and on two fight takes sharing a `camera_move`; 17-fault selftest passes. Fight moves: t02 half orbit; t03 rides the wave or flying rock to its target (camera test); t05 spiral up the mountain as it rises; t06 fall beside the falling man; t07 whip from attacker to defender; t08 under-the-leap worm's-eye pass; t04 pilot legacy barrel track.
- **Camera test `t03`** (`camtest.mp4`, 19:32, price 10, start + end frame; dry-run confirmed 10 credits with 2 attached, no refusal): start `frames/t03-chase-start.png` (low behind ST's heels on terraces, TT small/deep on wave), end `frames/t03-chase-end.png` (high over TT's shoulder looking down at ST leaping off rock cubes). 3fps + 6fps strips opened; `camtest.jpg` (1600x318) built and opened: frames at 0.0, 2.0, 4.0, 6.0, 7.5 s show terraces+hut -> barrel wave lifted -> high inside curl -> falling through splash -> over TT's shoulder. Camera clearly moved and turned >90 deg, backgrounds clearly different in each. Worst flaw: 4.7-5.3 s impact dissolves into a white radial spray burst and both bodies merge into foam for ~0.5 s before separating. Report sent to t1y2; waiting for GO.
- **Budget**: new-take calls made: t01, t02, t02b (retake), camtest/t03 = 4 of 10 cap; lane credits 50 (pilot 10 + 4 x 10); remaining cap 6 calls (t05, t06, t07, t08, t09 planned + 1 retake).
