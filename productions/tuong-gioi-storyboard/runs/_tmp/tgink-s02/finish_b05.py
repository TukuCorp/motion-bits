import datetime, os
start = datetime.datetime.fromisoformat("2026-12-08T23:41:00+07:00")
now = datetime.datetime.now().astimezone()
mins = round((now - start).total_seconds() / 60)
md = f"""# ink-b05 — The fall

- Beat: b05, 17-21 s (4.0 s), panel `panels/ink/b05.png` (1376x768), ref `bn-011`
- Cam (shard): Top-down spiral, 2x speed - FX: Coin/joss-paper particle stream
- Output: `b05.mp4` (1920x1080, 30 fps, H.264 yuv420p, no audio, 120 frames / 4.000 s) + `b05_k1..k5.png`
- Method: intact-panel (amendment). Builder base (push-in + mist layers over the whole panel), then helper `runs/_tmp/tgink-s02/shot_helper.py` mode `spiral` because build_shot.py has no rotation: progressive -12 degree rotation + push (scale 1.05 to 1.37) about the midpoint between vortex and Linh, plus a coin/joss-paper particle stream travelling the painted stream spine. Config `b05.config.json`.
- Minutes: {mins} min (from 2026-12-08 23:41 ICT), renders: 3 (1 builder base + 2 helper passes; final keyframes from the last helper pass).

## What was done

1. Panel grid-inspected; vortex centre ~(0.22,0.30), coin stream spine from the vortex curving down-right to (0.80,1.00), Linh falling at centre-right (0.64,0.47).
2. Builder base: zoom 1.08 to 1.28 toward (0.46,0.42), one cloud mist layer drifting -220 px, 90 ink particles, low mist band.
3. Helper spiral: coins/papers (54 seeded particles, tumbling gold ellipses + pale paper chips, growing downstream, travelling the full spine ~1.15x over the shot for the 2x-speed feel) drawn along the stream in panel space, then the whole frame rotates/pushes as one intact panel. No characters redrawn; particles are overlays only.

## Fixes found by looking at keyframes

- Helper r1 (20 degrees about the vortex, scale to 1.30): BORDER_REPLICATE streak bands across the top corners at k3/k5 and Linh swung out of the right edge (only legs in frame at k5). Fixed: pivot moved to the midpoint between vortex and Linh (panel 0.42,0.38), angle reduced to 12 degrees, end scale raised to 1.37 (corner-cover needs cos+sin*16/9 = 1.35 at 12 degrees), paper chips toned darker. r2: no corner streaks, Linh framed through k5 (hair tips touch the right edge at k5 as she falls past camera, accepted).

## Self-score (rubric, pass = every item >= 4)

| Item | Score | Why |
|---|---|---|
| Art fidelity | 4 | Panel intact, face/shell/brushwork survive two warps; slight softness from the extra warp pass. |
| Camera | 4 | Continuous spiral rotation + push reads top-down; Linh's hair crops at the right edge only at k5. |
| FX | 4 | Coin/paper stream visibly travels the vortex spine between keyframes; a few chips spill just outside the painted stream edge. |
| Style match | 4 | Gold coins, teal vortex rim and grey ink match the panel and ref bn-011; overlay coins are flatter than the painted ones. |
| Story read | 5 | Girl falling head-first through a coin vortex: clear in < 2 s, sound off. |

Verdict: VERIFIED (all scores >= 4).
"""
with open("runs/ink/shots/b05.md", "w", encoding="utf-8") as f:
    f.write(md)
row = ["ink-b05", "VERIFIED", "runs/ink/shots/b05.mp4", now.isoformat(timespec="seconds"),
       str(mins), "3", "4/4/4/4/5",
       "intact-panel; builder lacks rotation so helper shot_helper.py spiral mode adds -12deg rotation+push and coin/paper stream; r1 corner streaks and Linh exiting frame fixed in r2"]
path = "tgink-s02.tsv"
with open(path, "a", encoding="utf-8", newline="") as f:
    f.write("\t".join(row) + "\n")
print("b05 mins", mins, "now", now.isoformat())
