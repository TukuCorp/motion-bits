"""Two-pass loudnorm + alimiter ceiling mux for the final ink teaser.

Pass 1 measures the HyperFrames render's audio, pass 2 applies the
measured loudnorm and an alimiter ceiling at -1.2 dB so true peak lands
<= -1 dBTP. Video is stream-copied; audio becomes AAC 192k 48 kHz stereo.
Writes runs/ink/tuong-gioi-ink-v4.mp4 directly.
"""
import json
import os
import re
import subprocess
import sys

SB = r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard"
SRC = os.path.join(SB, "runs/ink/tuong-gioi-ink-v4_raw.mp4")
DST = os.path.join(SB, "runs/ink/tuong-gioi-ink-v4.mp4")
P1OUT = os.path.join(SB, "runs/_tmp/assemble/pass1_r2.json")

p1 = subprocess.run(
    ["ffmpeg", "-hide_banner", "-i", SRC, "-map", "0:a",
     "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
     "-f", "null", "-"], capture_output=True, text=True)
if p1.returncode != 0:
    sys.exit("pass1 failed rc=%d" % p1.returncode)
m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p1.stderr, re.S)
if not m:
    sys.exit("pass1 json not found")
meas = json.loads(m.group(0))
print("pass1:", json.dumps(meas))
with open(P1OUT, "w", encoding="utf-8") as f:
    json.dump(meas, f, indent=2)

chain = (
    "loudnorm=I=-14:TP=-1.5:LRA=11:"
    "measured_I={input_i}:measured_TP={input_tp}:"
    "measured_LRA={input_lra}:measured_thresh={input_thresh}:"
    "offset={target_offset}:linear=false,"
    "alimiter=limit=0.871:attack=5:release=50:level=false"
).format(**meas)
print("chain:", chain)
p2 = subprocess.run(
    ["ffmpeg", "-y", "-v", "error", "-i", SRC, "-map", "0:v", "-map", "0:a",
     "-c:v", "copy", "-t", "60", "-af", chain, "-c:a", "aac", "-b:a", "192k",
     "-ar", "48000", "-ac", "2", "-movflags", "+faststart", DST])
if p2.returncode != 0:
    sys.exit("pass2 failed rc=%d" % p2.returncode)
print("wrote", DST, os.path.getsize(DST))
