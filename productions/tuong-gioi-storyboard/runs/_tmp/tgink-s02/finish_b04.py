import datetime, os
start = datetime.datetime.fromisoformat("2026-12-08T23:22:24+07:00")
now = datetime.datetime.now().astimezone()
mins = round((now - start).total_seconds() / 60)
md = f"""# ink-b04 — Death-anniversary feast

- Beat: b04, 13-17 s (4.0 s), panel `panels/ink/b04.png` (1376x768), ref `bn-005`
- Cam (shard): Static wide -> tilt to beads - FX: Incense smoke, teal glow on beads
- Output: `b04.mp4` (1920x1080, 30 fps, H.264 yuv420p, no audio, 120 frames / 4.000 s) + `b04_k1..k5.png`
- Method: intact-panel (amendment: no cutout layers, no inpainted plate). One full-frame panel layer, camera on the whole panel, drift only in mist/particle overlays. Builder `runs/ink/tools/build_shot.py`, config `b04.config.json`.
- Minutes: {mins} min (2026-12-08 23:22 ICT start to accepted render), 2 renders.

## What was done

1. Panel grid-inspected (5% grid in runs/_tmp/tgink-s02/b04_grid.png); teal bead loop auto-detected: bbox x 0.592-0.627, y 0.469-0.659, hanging from Linh's hands at (0.61, 0.55).
2. Camera: eased static-wide to tilt/push to beads - zoom 1.04 to 1.38, centre (0.50,0.50) to (0.615,0.53), both ends clamp-checked. Slow ease start holds the wide altar+Linh framing, then tilts down-right onto the beads/hands.
3. FX: teal accent glow on the bead loop (peak alpha 0.13, ramp 0.35-0.85 of shot); two incense mist puff layers drifting opposite ways below the faces (upper thin layer y 0.20 alpha 0.18 drift +120/-30, lower y 0.68 alpha 0.32 drift -180/-15) plus one low mist band; 60 rising ash particles; vignette 0.16, built-in grain. No characters redrawn.

## Fixes found by looking at keyframes

- r1: upper mist layer (y 0.30, alpha 0.30) put a pale puff smudge across Linh's hair in k1/k3/k5, and the 1.50 end zoom clipped her hair dome at the top edge and cut the portrait to a chin sliver. Fixed: upper layer raised to y 0.20 and thinned to alpha 0.18, end zoom 1.38 centre (0.615,0.53) so hair dome and grandmother's full face stay in frame at k5; bead glow peak 0.16 to 0.13 so hands keep their tone.

## Self-score (rubric, pass = every item >= 4)

| Item | Score | Why |
|---|---|---|
| Art fidelity | 5 | Panel intact as one layer; faces, portrait and brushwork unchanged, no seams or smearing. |
| Camera | 4 | Held wide then smooth tilt/push to the beads reads clearly k1 to k5; portrait frame top crops at k5, minor. |
| FX | 4 | Low incense haze drifts between keyframes and bead glow ramps up; upper smoke is thin. |
| Style match | 5 | Same monochrome ink panel with the single teal accent; matches ref bn-005 palette. |
| Story read | 5 | Kneeling girl clutching glowing beads before the ancestor altar: clear in < 2 s, sound off. |

Verdict: VERIFIED (all scores >= 4). Renders: 2.
"""
with open("runs/ink/shots/b04.md", "w", encoding="utf-8") as f:
    f.write(md)
row = ["ink-b04", "VERIFIED", "runs/ink/shots/b04.mp4", now.isoformat(timespec="seconds"),
       str(mins), "2", "5/4/4/5/5",
       "intact-panel tilt wide to beads; incense mist layers drift; teal bead glow ramp; r1 mist smudge on hair and hair-dome clip fixed in r2"]
path = "tgink-s02.tsv"
new = not os.path.exists(path)
with open(path, "a", encoding="utf-8", newline="") as f:
    if new: f.write("id\tlabel\turl\tdate\tminutes\trenders\tscores\tnotes\n")
    f.write("\t".join(row) + "\n")
print("b04 mins", mins, "now", now.isoformat())
