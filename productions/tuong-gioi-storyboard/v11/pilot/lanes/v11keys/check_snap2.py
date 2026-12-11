import json
d = json.load(open(r"productions/tuong-gioi-storyboard/v11/pilot/lanes/v11keys/quota_snapshot.json", encoding="utf-8"))
lines = d["snap"].splitlines()
for i, ln in enumerate(lines):
    if "Failed" in ln or "usage limit" in ln or "switch" in ln.lower() or "Nano Banana 2" in ln:
        print(i, ln.strip()[:260])
print("--- last 25 lines ---")
for ln in lines[-25:]:
    print(ln.strip()[:260])
