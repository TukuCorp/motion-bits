import json
import re
import subprocess
from pathlib import Path

S = Path(__file__).resolve().parent
F = S.parent
for p in (S / "t1_test.mp4", S / "pilot_test.mp4", S / "opening_test.mp4"):
    r = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                        "stream=nb_read_frames,nb_frames,duration,r_frame_rate", "-of", "default=nw=1", str(p)], capture_output=True, text=True)
    print(p.name, r.stdout.replace("\n", " | "), r.stderr[:200])
src = (F / "assemble.py").read_text(encoding="utf-8").splitlines()
print("assemble lines:", len(src), "defs:", [i + 1 for i, l in enumerate(src) if l.startswith("def ")])
