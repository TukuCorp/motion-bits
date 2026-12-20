"""Spectrogram + loudness summary of a media file's audio (for take-audio vetting by eye/numbers)."""
import subprocess
import sys
from pathlib import Path

src, out_png = sys.argv[1], sys.argv[2]
r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-lavfi",
                    "showspectrumpic=s=1600x500:legend=1:scale=log:start=40:stop=16000", out_png], capture_output=True)
print("spectrogram:", "ok" if Path(out_png).is_file() else r.stderr.decode("utf-8", "replace")[-400:])
r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", src, "-filter_complex", "ebur128=peak=true", "-f", "null", "-"],
                   capture_output=True, text=True, encoding="utf-8", errors="replace")
t = r.stderr
tail = t[t.rfind("Summary:"):] if "Summary:" in t else t[-600:]
for line in tail.splitlines():
    s = line.strip()
    if s.startswith(("I:", "LRA:", "Peak:")):
        print(s)
