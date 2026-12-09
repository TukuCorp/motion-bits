import json, subprocess, sys
sys.path.insert(0, r"C:\Users\tukum\Downloads\motion-bits\productions\tuong-gioi-storyboard\runs\ink\tools")
import assemble_v5
edl, path = assemble_v5.load_edl("runs/ink/edl-v5ab.json")
entries = assemble_v5.validate_edl(edl)
total = sum(s["_tl_dur"] for s in entries)
print("VALID total", total, "entries", len(entries))
for s in entries:
    print(s["beat"], s["src"], s["_tl_start"], s["_tl_dur"], s["transition"], s["transition_dur"])
# probe sources
import os
SB = r"C:\Users\tukum\Downloads\motion-bits\productions\tuong-gioi-storyboard"
for s in entries:
    p = os.path.join(SB, s["src"])
    r = subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height","-show_entries","format=duration","-of","json",p],capture_output=True,text=True)
    d=json.loads(r.stdout); st=d["streams"][0]
    print("SRC", s["beat"], os.path.basename(p), st["width"], st["height"], round(float(d["format"]["duration"]),2), "exists", os.path.exists(p))
