"""Final gate re-check before report-back: ffprobe, ebur128, blackdetect,
contact sheet presence. Prints PASS/FAIL per Task-4 item."""
import json
import os
import re
import subprocess

SB = r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard"
F = os.path.join(SB, "runs/ink/tuong-gioi-ink-v4.mp4")
C = os.path.join(SB, "runs/ink/contact.png")

print("file exists:", os.path.exists(F), os.path.getsize(F) if os.path.exists(F) else "-")
print("contact exists:", os.path.exists(C), os.path.getsize(C) if os.path.exists(C) else "-")

p = subprocess.run(["ffprobe", "-v", "error",
                    "-show_entries", "stream=codec_type,codec_name,width,height,r_frame_rate,pix_fmt,channels,sample_rate",
                    "-show_entries", "format=duration,size",
                    "-of", "json", F], capture_output=True, text=True)
d = json.loads(p.stdout)
print("ffprobe:", json.dumps(d))
dur = float(d["format"]["duration"])
print("DURATION OK:", abs(dur - 60.0) <= 0.1)

p = subprocess.run(["ffmpeg", "-hide_banner", "-i", F, "-map", "0:a",
                    "-af", "ebur128=peak=true", "-f", "null", "-"],
                   capture_output=True, text=True)
tail = p.stderr.splitlines()[-14:]
print("\n".join(l for l in tail if l.strip()))
mi = re.search(r"I:\s+(-?\d+\.\d+) LUFS", p.stderr[-2000:])
mt = re.search(r"Peak:\s+(-?\d+\.\d+) dBFS", p.stderr[-2000:])
print("I LUFS:", mi.group(1) if mi else "?", "TP dBFS:", mt.group(1) if mt else "?")

p = subprocess.run(["ffmpeg", "-hide_banner", "-i", F, "-map", "0:v",
                    "-vf", "blackdetect=d=0.1:pix_th=0.10", "-f", "null", "-"],
                   capture_output=True, text=True)
hits = [l.strip() for l in p.stderr.splitlines() if "black_" in l]
print("blackdetect lines:", len(hits))
print("\n".join(hits))
