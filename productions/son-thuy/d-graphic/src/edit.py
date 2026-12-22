"""Cut the film: takes -> film/picture.mp4 (1080p24, silent) and film/cuts.json (where each piece lands)."""
import json, subprocess
from pathlib import Path
D = Path(__file__).resolve().parent.parent
# clip, in, out, frame repeat. Gaps inside a clip skip the few frames where the model drew an impact burst.
EDL = [("e1", 0.375, 3.667, 1), ("a1", 3.459, 5.292, 1), ("a1", 5.334, 6.959, 1), ("a1", 7.0, 9.417, 1), ("b1", 0.792, 9.917, 1), ("c1", 0, 5.417, 1), ("f1", 0, 2.917, 1), ("g1", 0.333, 1.625, 1), ("g1", 1.959, 2.5, 1), ("d1", 0.459, 7.25, 1), ("h1", 0, 2.792, 1), ("h1", 2.792, 3.959, 3)]
out = D / "film"; out.mkdir(exist_ok=True)
f, cues, n = [], [], 0
for i, (c, a, b, rep) in enumerate(EDL):
    A, B = round(a * 24), round(b * 24)
    f.append(f"[{i}:v]trim=start_frame={A}:end_frame={B},setpts={rep}*(PTS-STARTPTS),fps=24,scale=1920:1080:flags=lanczos,unsharp=5:5:0.35:5:5:0,format=yuv420p,setsar=1[v{i}]")
    cues.append({"clip": c, "in": A / 24, "at": n / 24, "len": (B - A) * rep / 24}); n += (B - A) * rep
f.append("".join(f"[v{i}]" for i in range(len(EDL))) + f"concat=n={len(EDL)}:v=1[x];[x]fade=t=in:st=0:d=0.4:color=0xF6E7C8,fade=t=out:st={n / 24 - 0.7}:d=0.7:color=0xF6E7C8[o]")
cmd = ["ffmpeg", "-y", "-loglevel", "error"] + sum([["-i", str(D / f"takes/{c}.mp4")] for c, *_ in EDL], []) + ["-filter_complex", ";".join(f), "-map", "[o]", "-c:v", "libx264", "-crf", "15", "-preset", "slow", str(out / "picture.mp4")]
subprocess.run(cmd, check=True)
json.dump({"dur": n / 24, "cuts": cues}, open(out / "cuts.json", "w"), indent=1); print(n / 24, cues)
