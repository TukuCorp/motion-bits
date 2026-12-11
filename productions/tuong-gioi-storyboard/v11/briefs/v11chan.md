# Brief v11chan: redesign Chằn Tinh in b07 so it no longer reads as a sea serpent (NB3, 0 cr)

Project root: `C:/Users/tukum/Downloads/motion-bits`
Driver: copy `productions/tuong-gioi-storyboard/v11/pilot/lanes/v11lookB/` (nb3_drive.js, run_nb3.py, phase.py, make_sheet.py, compare.py) into `v11/pilot/lanes/v11chan/`. Read its NOTES.md for how fresh and follow-up generations work.
Current frames: `v11/pilot/frames/b07_start.png`, `b07_end.png` (user approved everything except the creature).

## Goal
Same b07 pair (Thạch Sanh wind-up → axe strike, Linh, Lý Thông cowering by the fire, cave), but Chằn Tinh is clearly a LAND python demon, not the b11 water serpent (thuồng luồng):
- thick, heavy, short-necked python body coiled on the cave floor among bones and broken offerings, body as thick as Thạch Sanh is tall; huge by scale (beasts may be huge, rule T1a)
- earthy ochre/umber skin with big dark python blotches, dry scaly texture, dust; NO teal, NO water, NO waves, NO fins, NO dorsal frills, NO S-shaped swan neck
- head: broad blunt demon head with two short curved horns, heavy brow, tusks, small burning amber eyes, a ragged mane of dark hair; folk-tale ogre-serpent (chằn tinh) rather than a sea dragon
- end frame: the axe blade visibly bites into the creature's neck/jaw, sparks and dust, creature recoiling
- Keep look B (image 1 = `v11/design/style_anchor_B.png`, style only), `sheet_thach_sanh.png`, `linh_sheet.png`, and the current b07 frame as composition reference, each role named in the prompt.

## Steps (cap 8 NB3 calls, 0 cr)
1. `v11/design/sheet_chan_tinh.png`: creature sheet in look B (side, 3/4 head, scale bar next to a man silhouette). 1–2 calls.
2. b07_start: fresh gen with refs (anchor, chan sheet, thach sheet, linh sheet, current b07_start for layout), or same-chat edit if that keeps the people better. ≤3 calls.
3. b07_end: follow-up edit of the new start. ≤3 calls. pose_check (`runs/tools/pose_check.py`) changed in [0.15, 0.35].
4. Move old frames to `lanes/v11chan/b07_*_serpent.png`, save new ones as `v11/pilot/frames/b07_start.png`/`b07_end.png` (1920x1080 Lanczos).
5. `lanes/v11chan/sheet.png` labelled (old start | new start | new end | chan sheet), open it. Upload new start, end, chan sheet and sheet.png with `python -X utf8 productions/tuong-gioi-storyboard/review/gphotos_upload.py --album "TG review" <files>`.

## Constraints
- Personal Pro /u/1 in Flow, Nano Banana 3 at 0 credits; any quote > 0 → Reject and stop. Never sign in or switch accounts; sign-in/captcha → stop and report.
- ONE Helium tab, closed in finally. No text/letters in images. No warp distortions.

## Out of scope
Other beats, Veo, editing JSON or workflow docs.

## Done when
Files above exist, pose_check OK, upload verified, NOTES.md starts with ≤10 summary lines (calls, balance before/after, defects).

## Report-back (mandatory last action)
`hc send t1m0 "v11chan finished: changed=<x>, <calls> NB3, 0 cr, uploaded"`
