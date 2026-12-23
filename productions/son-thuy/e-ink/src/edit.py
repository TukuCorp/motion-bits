"""Cut film E: takes -> film/picture.mp4 (1080p24, silent) and film/cuts.json (where each piece lands)."""
import json, subprocess
from pathlib import Path
E = Path(__file__).resolve().parents[1]; out = E / "film"; out.mkdir(exist_ok=True)
# clip, in, out (seconds in the take). s14 skips the stretch where the fists hang still.
EDL = [("s01", 0, 4), ("s02", 0.25, 3.75), ("s03", 0.5, 4), ("s04", 0.75, 4), ("s05", 0.5, 4), ("s06", 0.5, 4), ("s07", 0.75, 4), ("s08", 0.25, 3.5), ("s09", 0.25, 5),
       ("s10", 1, 5), ("s11", 0.25, 3), ("s12", 0.25, 4), ("s13a", 0.375, 3), ("s13b", 0, 2.875), ("s14", 0.25, 1.5), ("s14", 2.083, 4), ("s15", 0.625, 3), ("s16", 0, 3), ("s17", 0, 5), ("s18", 0, 4), ("s19", 0, 6)]
f, cues, n = [], [], 0
for i, (c, a, b) in enumerate(EDL):
    A, B = round(a * 24), round(b * 24)
    f.append(f"[{i}:v]fps=24,trim=start_frame={A}:end_frame={B},setpts=PTS-STARTPTS,scale=1920:1080:flags=lanczos,unsharp=5:5:0.4:5:5:0,format=yuv420p,setsar=1[v{i}]")
    cues.append({"clip": c, "in": A / 24, "at": n / 24, "len": (B - A) / 24}); n += B - A
f.append("".join(f"[v{i}]" for i in range(len(EDL))) + f"concat=n={len(EDL)}:v=1[x];[x]fade=t=in:st=0:d=0.5,fade=t=out:st={n / 24 - 1.2}:d=1.2[o]")
subprocess.run(["ffmpeg", "-y", "-v", "error"] + sum([["-i", str(E / f"takes/{c}.mp4")] for c, *_ in EDL], []) + ["-filter_complex", ";".join(f), "-map", "[o]", "-c:v", "libx264", "-crf", "18", "-preset", "medium", str(out / "picture.mp4")], check=True)
json.dump({"dur": n / 24, "cuts": cues}, open(out / "cuts.json", "w"), indent=1); print(n / 24, [(c["clip"], round(c["at"], 2)) for c in cues])
