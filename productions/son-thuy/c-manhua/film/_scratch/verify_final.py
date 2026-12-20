import re
import subprocess
from pathlib import Path

S = Path(__file__).resolve().parent
out = []


def loud(p):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-filter_complex", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    t = r.stderr
    tail = t[t.rfind("Summary:"):] if "Summary:" in t else t[-400:]
    return " ".join(l.strip() for l in tail.splitlines() if l.strip().startswith(("I:", "LRA:", "Peak:")))


for name in ("t1_test.mp4", "pilot_test.mp4", "opening_test.mp4"):
    p = S / name
    if not p.is_file():
        out.append(name + " missing"); continue
    r = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                        "stream=nb_read_frames,duration,r_frame_rate,width,height", "-of", "default=nw=1", str(p)], capture_output=True, text=True)
    out.append(f"{name} size={p.stat().st_size} " + r.stdout.replace("\n", " ").strip() + " || " + loud(p))
(S / "final_checks.txt").write_text("\n".join(out) + "\n", encoding="ascii", errors="replace")
