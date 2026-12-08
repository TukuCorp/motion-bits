import datetime, os
start = datetime.datetime.fromisoformat("2026-12-08T23:50:00+07:00")
now = datetime.datetime.now().astimezone()
mins = round((now - start).total_seconds() / 60)
md = f"""# ink-b07 — Gold-money mine

- Beat: b07, 25-29 s (4.0 s), panel `panels/ink/b07.png` (1376x768), ref `bn-007`
- Cam (shard): Whip pan -> chain snap - FX: Chain whip motion-smear, dust
- Output: `b07.mp4` (1920x1080, 30 fps, H.264 yuv420p, no audio, 120 frames / 4.000 s) + `b07_k1..k5.png`
- Method: intact-panel (amendment). Builder base (gentle push + dust mist layers + teal shell-bag glow over the whole panel), then helper `runs/_tmp/tgink-s02/shot_helper.py` mode `whip` because build_shot.py camera easing cannot express a whip-then-snap: fast pan right (0.06-0.34 of shot) with overscan push-in, directional motion smear proportional to pan velocity, small overshoot/settle and decaying jitter at the snap. Config `b07.config.json`. Renders: 2 (1 builder base + 1 helper pass).
- Minutes: {mins} min (from 2026-12-08 23:50 ICT).

## What was done

1. Panel grid-inspected; cart centre, Linh ducking at the big wheel left (0.25,0.65), chain arc whipping from the cage to the bandits right (chain loop ~(0.62-0.86, 0.31-0.88)), teal shell bag at (0.20,0.64).
2. Builder base: zoom 1.06 to 1.16, dust mist layers (low band drifting -240 px, upper haze +150 px), low mist band, 80 ink/dust particles, teal accent glow on the shell bag (peak 0.16, ramp 0.30-0.80).
3. Helper whip: pan -240 px with +22 px overshoot settle, scale 1.16 to 1.36 overscan so no edge streaks, horizontal smear blur blended by per-frame pan velocity during the whip, snap jitter after 0.50 decaying. Ends tight on cart cage + chain arc + bandits.

## Fixes found by looking at keyframes

- None needed beyond design checks: k1 shows the full wide ambush (Linh, cart, drum, towers, bandits), k2 is mid-whip, k4-k5 settle on the chain snap with Linh's face still at the left edge. No replicate streaks (overscan scale covers the pan), no black bars.

## Self-score (rubric, pass = every item >= 4)

| Item | Score | Why |
|---|---|---|
| Art fidelity | 5 | Panel intact as one layer; faces, chain links and brushwork sharp, no seams or warping. |
| Camera | 4 | Wide-to-chain whip pan and snap settle read clearly k1 to k5; Linh crops to the left edge by design at the end. |
| FX | 4 | Velocity-proportional directional smear through the whip (between keyframes), dust mist drifts low; settle frames are sharp like the panel's own chain arc. |
| Style match | 5 | Monochrome ink with red cloth accent matches panel and ref bn-007. |
| Story read | 5 | Money cart ambush, chain whipping out, girl ducking at the wheel: clear in < 2 s, sound off. |

Verdict: VERIFIED (all scores >= 4).
"""
with open("runs/ink/shots/b07.md", "w", encoding="utf-8") as f:
    f.write(md)
row = ["ink-b07", "VERIFIED", "runs/ink/shots/b07.mp4", now.isoformat(timespec="seconds"),
       str(mins), "2", "5/4/4/5/5",
       "intact-panel; builder easing cannot whip so helper shot_helper.py whip mode adds fast pan with overshoot, motion smear and snap jitter; dust mist layers drift"]
with open("tgink-s02.tsv", "a", encoding="utf-8", newline="") as f:
    f.write("\t".join(row) + "\n")
print("b07 mins", mins, "now", now.isoformat())
