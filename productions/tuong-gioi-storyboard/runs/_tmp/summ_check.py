import glob
import json
import os
import sys

base = sys.argv[1] if len(sys.argv) > 1 else "runs/ink/.hyperframes/artifacts/checks"
files = sorted(glob.glob(os.path.join(base, "*.json")), key=os.path.getmtime)
d = json.load(open(files[-1], encoding="utf-8"))
print("report", files[-1])
print("ok", d.get("ok"))
for sec in ["lint", "runtime", "layout", "motion", "contrast", "craft", "audio"]:
    s = d.get(sec, {})
    print(sec, "ok", s.get("ok"), "err", s.get("errorCount"), "warn", s.get("warningCount"), "info", s.get("infoCount"))
    for f in s.get("findings", []):
        if f.get("severity") == "error":
            print("  ERR", f.get("code"), f.get("message"))
