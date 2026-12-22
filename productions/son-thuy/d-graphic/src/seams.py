"""Last two and first two frames around every cut in final.mp4, one row per cut."""
import json, subprocess, sys
from pathlib import Path
D = Path(__file__).resolve().parent.parent
cuts = [round(c["at"] * 24) for c in json.load(open(D / "film/cuts.json"))["cuts"]][1:]
want = [f + k for f in cuts for k in (-2, -1, 0, 1)]
sel = "+".join(f"eq(n\\,{f})" for f in want)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(D / "film/final.mp4"), "-vf", f"select='{sel}',scale=380:-1,tile=8x{(len(cuts) + 1) // 2}", "-frames:v", "1", "-fps_mode", "passthrough", sys.argv[1]], check=True)
print("cuts at frames", cuts)
