# Camtest — lane c-manhua (stfc), brief3-camera

- **Take:** `film/takes/T5.mp4` (+ `T5.strip.png`), 8.0 s, 1280×720, 24 fps, 10 credits, chat <flow-link> (price 10 with end frame on `--dry-run`, then approved; project spent 80).
- **Exchange:** x4 — mid-air Sơn Tinh fist vs Thủy Tinh water-wrapped heel, both blown apart, Sơn Tinh catches a cliff edge, Thủy Tinh plunges into the flooded river.
- **Move:** `half-orbit-clash` — camera opens low on Sơn Tinh's foreshortened fist, swings around the mid-air clash, ends high behind Thủy Tinh's shoulder as he plunges toward the river.
- **Start / end frames:** `film/frames/T5.png` (existing kept start frame) → `film/frames/T5-end.png` (new end frame made with `--continue`, call 8 of the stage-1 budget). End frame accepted by Veo (`--dry-run`: attached 2, price 10).
- **Strip:** `film/camtest.jpg` (1600×264), frames at 0.0 / 2.0 / 4.0 / 6.0 / 7.5 s.

## What the take does (frame numbers @ 24 fps)
- 0.0 s: low side-front view, Sơn Tinh's big fist left, Thủy Tinh leaping in right, storm sky and valley behind.
- 0–~1.4 s: both close; framing nearly unchanged from the start frame (minor push/handheld only).
- 1.5–2.4 s: Veo fires a large white star-burst at the contact that fills the frame (~0.6 s), with the two men locked inside it; the view has swung to a centred, higher clash against the valley floor and paddies.
- 2.4–3.0 s: burst fades, both men locked in mid-air, Sơn Tinh's tunic and Thủy Tinh's tunic/tattoos readable; background paddies/river below.
- 3.0–4.7 s: they break apart; Sơn Tinh tumbles toward the cliff at left and catches the rock lip, Thủy Tinh spins down; camera pulls back/up to show cliff (left), river with a foam ring (below) and forest.
- 4.7–5.4 s: Sơn Tinh clings to the cliff edge upper-left, small; Thủy Tinh small in the water below; wide valley.
- 5.5–8.0 s: Thủy Tinh appears huge in the right foreground seen from behind (wet hair, teal-black tunic, riverweed sash) falling toward the river, Sơn Tinh small on the cliff at left; ends close to the end-frame composition (high behind Thủy Tinh's shoulder, cliff left, river below).

## Judgement
- **Moved:** yes overall — the background is clearly different in each strip tile (sky/low valley → burst over paddies → cliff + river ring → high behind Thủy Tinh with cliff left). The view swings from low in front of the two men to high behind Thủy Tinh's shoulder.
- **Worst flaws:**
  1. The move is stepped, not one smooth orbit: the first ~1.4 s barely moves; the swing happens around/after the contact, and Thủy Tinh jumps from small in the river (~5.3 s) to huge foreground (~5.7 s) like a cut put inside the shot.
  2. A big white star-burst from Veo covers the contact (~1.5–2.4 s) and hides the sweep; the prompt's "white shock ring snaps outward" still produced a starburst — next prompts will describe only a thin ring of flattened rain/water and no burst.
  3. Costumes: Thủy Tinh's tunic reads torn/sleeveless on one shoulder through the take (same as start frame); faces hold at the distances shown.

## Plan under brief3 (for GO)
- Kept start frames: T2 (OTS behind Sơn Tinh, rock overhead, Thủy Tinh deep right), T4 (elevated 3/4 over the ridge with slabs in depth), T5 (start above), T7 (extreme high valley). Remade/new start frames: T0 (opener, crane from palace roof into courtyard with depth), T3 (from behind a flooded stilt roof, wave rising behind Thủy Tinh), T6 (behind Thủy Tinh's throwing arm on the wave, terrace deep across the water), T8 (closer, gliding low past a wet stilt roof toward Tản Viên). End frames for every new take: T0-end, T2-end, T3-end, T4-end, T6-end, T7-end, T8-end (T5-end done).
- Distinct moves: T0 crane-dive-orbit, T2 ride-flying-rock, T3 ride-the-wave, T4 fast-pullback-scale, T5 half-orbit-clash (camtest), T6 whip-attacker-to-defender, T7 crane-dive-sky-to-ground, T8 glide-crane. Pilot used only for 1.83 s (two 0.92 s excerpts). T1 retired (flat camera, 10 credits already spent). 9 new takes used/planned of the 10 cap (T1 retired + T5 + 7 planned), 1 spare.
- All video prompts rewritten (camera move opens MOTION, no camera-lock words, foreground parallax, end position; LOCK covers style/faces/clothes/weather/place only). `lint_film.py` now fails on banned camera words, missing camera-move opening, missing lens/parallax or end-position wording, duplicate moves, missing end frames/prompts, pilot excerpt outside 1–2 s; `--no-files` passes on the new plan; the 9 remaining T08 errors are the frames still to generate (T0, T3, T6, T8 + end frames).
