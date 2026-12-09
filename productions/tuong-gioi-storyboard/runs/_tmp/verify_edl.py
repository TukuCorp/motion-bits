import subprocess, glob, json, os
print(subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True).stdout)
idx = open("runs/ink/index.html", encoding="utf-8").read()
print("index v4 style:", 'src="assets/shots/b01.mp4"' in idx, "| segments leaked:", "assets/v5/segments" in idx)
print("v5 finals present (want none):", glob.glob("runs/ink/tuong-gioi-ink-v5*.mp4"))
print("segments cached:", len(glob.glob("runs/ink/assets/v5/segments/*.mp4")))
print("assemble_v5 lines:", sum(1 for _ in open("runs/ink/tools/assemble_v5.py", encoding="utf-8")))
d = subprocess.run(["git", "diff", "--stat", "--", "runs/ink/build_spine.py", "runs/ink/tools/build_anim.py", "runs/tools/motion_gate.py", "runs/tools/flow_queue.tsv"], capture_output=True, text=True).stdout.strip()
print("forbidden diffs:", d or "(clean)")

# shot tables for the notes file
for v in ("v5a", "v5b", "v5c"):
    edl = json.load(open("runs/ink/edl-%s.json" % v, encoding="utf-8"))
    print("\n### %s (%d entries)" % (v, len(edl["shots"])))
    t = 0.0
    for i, s in enumerate(edl["shots"]):
        dur = (s["out"] - s["in"]) / s["speed"]
        src = s["src"].replace("runs/ink/shots/", "shots/").replace("runs/ink/flow/", "flow/").replace(".v5.mp4", ".v5").replace(".mp4", "")
        tr = s["transition"] + ("/%.1fs" % s["transition_dur"] if s["transition_dur"] else "")
        print("| %s | %s | %s | %.2f–%.2f | %.2f | %s | %s |" % (
            ("%g" % t), s["beat"], src, s["in"], s["out"], s["speed"], tr, "Y" if s["subtitle"] else "—"))
        t += dur
    print("total %.3f" % t)
