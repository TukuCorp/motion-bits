import re
import subprocess
from pathlib import Path

S = Path(__file__).resolve().parent
clean = lambda t: re.sub(r"[^\x20-\x7E\n\t]", " ", t)
out = []
for name in ("t1_test.mp4", "pilot_test.mp4", "opening_test.mp4"):
    p = S / name
    if p.is_file():
        r = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-show_entries",
                            "format=duration,size:stream=codec_type,codec_name,width,height,nb_read_frames,r_frame_rate",
                            "-of", "default=nw=1", str(p)], capture_output=True, text=True)
        out.append(f"== {name} {p.stat().st_size} bytes")
        out.append(clean(r.stdout))
for name in ("t1_test.log", "pilot_test.log", "opening_test.log"):
    p = S / name
    if p.is_file():
        out.append("== " + name)
        out.append(clean(p.read_text(encoding="utf-8", errors="replace")[-1500:]))
(S / "summary.txt").write_text("\n".join(out), encoding="ascii", errors="replace")
