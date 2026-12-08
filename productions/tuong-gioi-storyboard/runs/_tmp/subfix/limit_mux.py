"""Same loudness pass tg-assemble used (limit_mux.py), re-measured on
the new _raw render: pass1 loudnorm measurement, then pass2
loudnorm I=-14 TP=-1.5 LRA=11 linear=false with measured values plus
alimiter ceiling -1.2 dB (limit=0.871), -t 60, video copied, AAC
192k 48kHz stereo. Writes loudnorm_v4.mp4 in this folder."""
import json
import os
import subprocess
import sys

SB = r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard"
SRC = os.path.join(SB, "runs/ink/tuong-gioi-ink-v4_raw.mp4")
HERE = os.path.dirname(os.path.abspath(__file__))
P1OUT = os.path.join(HERE, "pass1.json")
DST = os.path.join(HERE, "loudnorm_v4.mp4")

p1 = subprocess.run(
    ["ffmpeg", "-hide_banner", "-i", SRC, "-map", "0:a", "-vn",
     "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
     "-f", "null", "-"],
    capture_output=True, text=True)
err = p1.stderr
start = err.rindex("{", 0, err.rindex("}"))
meas = json.loads(err[start:err.rindex("}") + 1])
with open(P1OUT, "w", encoding="utf-8") as f:
    json.dump(meas, f, indent=2)
print("PASS1 measured:", json.dumps(meas))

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
    sys.exit("limit pass failed rc=%d" % p2.returncode)
print("wrote", DST, os.path.getsize(DST))
