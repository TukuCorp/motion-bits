import json

p = "runs/ink/shots/b06.config.json"
c = json.load(open(p, encoding="utf-8"))
for md in c["mist_layers"]:
    if abs(md["y"] - 0.64) < 0.01:
        md["y"] = 0.67
        md["alpha"] = 0.32
    if abs(md["y"] - 0.85) < 0.01:
        md["y"] = 0.87
        md["alpha"] = 0.40
json.dump(c, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("mist layers softened/lowered")
