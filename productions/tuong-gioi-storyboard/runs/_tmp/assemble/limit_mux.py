"""Apply loudnorm (measured pass1) + alimiter ceiling -1.2 dB to the
HyperFrames render's audio, video copied. Writes loudnorm_v4.mp4."""
import json
import os
import subprocess
import sys

SB = r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard"
SRC = os.path.join(SB, "runs/ink/tuong-gioi-ink-v4_raw.mp4")
P1OUT = os.path.join(SB, "runs/_tmp/assemble/pass1.json")
DST = os.path.join(SB, "runs/_tmp/assemble/loudnorm_v4.mp4")
MEAS = {"input_i": "-15.68", "input_tp": "-2.37", "input_lra": "19.70",
        "input_thresh": "-27.40", "target_offset": "0.87"}
with open(P1OUT, "w", encoding="utf-8") as f:
    json.dump(MEAS, f, indent=2)

chain = (
    "loudnorm=I=-14:TP=-1.5:LRA=11:"
    "measured_I={input_i}:measured_TP={input_tp}:"
    "measured_LRA={input_lra}:measured_thresh={input_thresh}:"
    "offset={target_offset}:linear=false,"
    "alimiter=limit=0.871:attack=5:release=50:level=false"
).format(**MEAS)
print("chain:", chain)
p2 = subprocess.run(
    ["ffmpeg", "-y", "-v", "error", "-i", SRC, "-map", "0:v", "-map", "0:a",
     "-c:v", "copy", "-t", "60", "-af", chain, "-c:a", "aac", "-b:a", "192k",
     "-ar", "48000", "-ac", "2", "-movflags", "+faststart", DST])
if p2.returncode != 0:
    sys.exit("limit pass failed rc=%d" % p2.returncode)
print("wrote", DST, os.path.getsize(DST))
