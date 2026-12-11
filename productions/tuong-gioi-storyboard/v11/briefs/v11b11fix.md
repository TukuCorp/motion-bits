# Brief v11b11fix: three follow-up edits on the b11 pair (NB3, 0 cr), then send to phone review

Project root: `C:/Users/tukum/Downloads/motion-bits`. Previous lane: `productions/tuong-gioi-storyboard/v11/pilot/lanes/v11sheets/` (driver, NOTES.md with the Flow project id `0004a008-c1cb-4870-afc1-5d3ef6b119c7` and the chat tiles). Rules: `plans/2026-12-11-tg-v11-workflow.md` §1b T1a/T2 and §3b N4.

## Goal
New `v11/pilot/frames/b11_start.png` and `b11_end.png` (keep the current pair as `lanes/v11b11fix/b11_*_v0.png`) made as short follow-up edits in the SAME Flow chat, with keep-clauses for both gods' identity, costumes, layout and the rock wall:
1. **Darker, muted grade (T2):** near-black shadows dominate (about 70 % of the frame dark), one cold key light from the lightning, desaturated teal-grey water and sky, less gloss; skin and ochre stay warm but muted. Matte oil-painting finish, not glossy illustration.
2. **Huge serpent (T1a):** the thuồng luồng must dwarf Thủy Tinh: its head alone at least as tall as his whole body, neck arching from the top-right corner over him, coils in the flood behind; still a real river-serpent (no rider, no legs, no armour).
3. **Linh in 3/4 front view:** her face readable (turned toward camera-left of the clash), same left-third position and size, shell raised in both hands.
Start first; then the end as a follow-up of the fixed start with the same aftermath as now (rock wall split the wave, debris arc, gods and serpent recoiling, Linh advanced).

## Gates
- pose_check (`productions/tuong-gioi-storyboard/runs/tools/pose_check.py`, full paths) OK, changed in [0.15, 0.35].
- Mean luma of each new frame at least 15 % below the v0 frame (ffmpeg signalstats or PIL); report both numbers.
- Upload both new frames plus a side-by-side `lanes/v11b11fix/compare.png` (v0 vs new, labelled) to the phone album: `python -X utf8 productions/tuong-gioi-storyboard/review/gphotos_upload.py --album "TG review" <3 files>`.

## Constraints
0 credits, Personal Pro `/u/1`; any quote > 0 → Reject and stop. NB3 calls ≤ 8. One Helium tab, closed in a finally (the upload tool opens its own after you close yours). Never sign in or switch accounts. Write only in `v11/pilot/frames/` (b11 pair) and `v11/pilot/lanes/v11b11fix/`.

## Done when
New pair + compare.png exist and you opened them; gates pass; NOTES.md ≤ 8 summary lines first.

## Report-back (mandatory last action)
`hc send t1m0 "v11b11fix finished: changed=<x>, luma <old>→<new>, uploaded to TG review"`
