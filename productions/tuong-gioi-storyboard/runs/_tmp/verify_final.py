import datetime
import json
import os
import re
import subprocess


def probe(p):
    o = subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format=duration,size",
                        "-show_entries", "stream=codec_name,width,height,r_frame_rate,pix_fmt,nb_frames,sample_rate,channels",
                        "-of", "json", p], capture_output=True, text=True)
    print(p)
    print(o.stdout)


probe("runs/ink/shots/b06.mp4")
probe("runs/score/score-ink.wav")
print("loudnorm.json:")
print(open("runs/score/loudnorm.json", encoding="utf-8").read())
for i in range(1, 6):
    p = "runs/ink/shots/b06_k%d.png" % i
    print(p, os.path.exists(p), os.path.getsize(p) if os.path.exists(p) else 0)
for p in ["runs/SHOT-TEMPLATE.md", "runs/credits.txt", "runs/ink/index.html",
          "runs/ink/shots/b06.config.json", "runs/ink/tools/build_shot.py",
          "runs/score/build_score.py", "runs/ink/build_spine.py"]:
    print(p, os.path.exists(p))
s = open("runs/_tmp/pilot_start.txt", encoding="utf-8").read()
e = open("runs/_tmp/pilot_done.txt", encoding="utf-8").read()
fmt = "%Y-%m-%dT%H:%M:%S.%f"
d = (datetime.datetime.strptime(e, fmt) - datetime.datetime.strptime(s, fmt)).total_seconds() / 60
print("pilot minutes", round(d, 1), s, e)
idx = open("runs/ink/index.html", encoding="utf-8").read()
pat = r'id="sub-(\d+)" class="clip sub" data-start="([\d.]+)" data-duration="([\d.]+)"'
print("sub cues:", re.findall(pat, idx))
print("video slots:", re.findall(r'<video id="slot-(\w+)"', idx))
print("now", datetime.datetime.now().isoformat())
