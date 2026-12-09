import json
p = r"C:\Users\tukum\Downloads\motion-bits\productions\tuong-gioi-storyboard\runs\ink\shots\b06.v5.config.json"
cfg = json.load(open(p, encoding="utf-8"))
for e in cfg["eye_glows"]:
    if abs(e["x"] - 0.485) < 0.001:
        e.update(x=0.478, y=0.398); print("main eye ->", e["x"], e["y"])
    elif abs(e["x"] - 0.407) < 0.001:
        e.update(x=0.400, y=0.402); print("far eye ->", e["x"], e["y"])
json.dump(cfg, open(p, "w", encoding="utf-8"), indent=2)
