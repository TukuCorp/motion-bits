import re
import subprocess
import sys
import time
from pathlib import Path

S = Path(__file__).resolve().parent
# wait until no assemble.py / verify process is running (max 4 min)
deadline = time.time() + 240
while time.time() < deadline:
    r = subprocess.run(["powershell", "-NoProfile", "-Command",
                        "(Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*assemble.py*' -or $_.CommandLine -like '*verify_final*' } | Measure-Object).Count"],
                       capture_output=True, text=True)
    try:
        if int(r.stdout.strip() or "0") == 0:
            break
    except ValueError:
        break
    time.sleep(3)
time.sleep(2)
subprocess.run([sys.executable, "-X", "utf8", str(S / "verify_final.py")])
out = []
for name in ("t1_test", "pilot_test", "opening_test"):
    p = S / f"{name}.mp4"
    if not p.is_file():
        out.append(f"{name}: missing"); continue
    r = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                        "stream=nb_read_frames,duration,r_frame_rate,width,height", "-of", "default=nw=1", str(p)], capture_output=True, text=True)
    rr = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-filter_complex", "ebur128=peak=true", "-f", "null", "-"],
                        capture_output=True, text=True, encoding="utf-8", errors="replace")
    t = rr.stderr
    tail = t[t.rfind("Summary:"):] if "Summary:" in t else ""
    vals = " ".join(l.strip() for l in tail.splitlines() if l.strip().startswith(("I:", "LRA:", "Peak:")))
    out.append(f"{name}: {p.stat().st_size} B  {r.stdout.replace(chr(10), ' ').strip()}  || {vals}  mtime={time.strftime('%H:%M:%S', time.localtime(p.stat().st_mtime))}")
(S / "audit.txt").write_text("\n".join(out) + "\n", encoding="ascii", errors="replace")
print("\n".join(out))
