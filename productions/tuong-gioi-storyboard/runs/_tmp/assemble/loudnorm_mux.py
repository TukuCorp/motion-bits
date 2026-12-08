"""Two-pass loudnorm on tuong-gioi-ink-v4.mp4 audio (video copied).

HyperFrames lowered the mix 1.2 dB for its ceiling, leaving the file at
-15.6 LUFS (spec -14 +/- 1). Pass 1 measures, pass 2 applies measured
loudnorm at I=-14, TP=-1.5, LRA=11, linear=false so true peak stays
<= -1 dBTP after the gain. Writes _tmp/loudnorm_v4.mp4, caller swaps in.
"""
import json
import os
import subprocess
import sys

SB = r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard"
SRC = os.path.join(SB, "runs/ink/tuong-gioi-ink-v4.mp4")
P1OUT = os.path.join(SB, "runs/_tmp/assemble/pass1.json")
DST = os.path.join(SB, "runs/_tmp/assemble/loudnorm_v4.mp4")

p1 = subprocess.run(
    ["ffmpeg", "-hide_banner", "-i", SRC, "-map", "0:a", "-vn",
     "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
    capture_output=True, text=True)
err = p1.stderr
start = err.rindex("{", 0, err.rindex("}"))
measured = json.loads(err[start:err.rindex("}") + 1])
with open(P1OUT, "w", encoding="utf-8") as f:
    json.dump(measured, f, indent=2)
print("PASS1 measured:", json.dumps(measured))

chain = (
    "loudnorm=I=-14:TP=-2.0:LRA=11:"
    "measured_I={input_i}:measured_TP={input_tp}:"
    "measured_LRA={input_lra}:measured_thresh={input_thresh}:"
    "offset={target_offset}:linear=false:print_format=summary"
).format(**measured)
print("PASS2 chain:", chain)

p2 = subprocess.run(
    ["ffmpeg", "-y", "-v", "error", "-i", SRC, "-map", "0:v", "-map", "0:a",
     "-c:v", "copy", "-af", chain, "-c:a", "aac", "-b:a", "192k",
     "-ar", "48000", "-ac", "2", "-movflags", "+faststart", DST])
if p2.returncode != 0:
    sys.exit("pass2 failed rc=%d" % p2.returncode)
print("wrote", DST, os.path.getsize(DST))
