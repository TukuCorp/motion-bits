import json
p = r"C:\Users\tukum\Downloads\motion-bits\productions\tuong-gioi-storyboard\runs\ink\shots\b02.v5.config.json"
cfg = json.load(open(p, encoding="utf-8"))
# round3: smear2 steps popped (pop_local 2.44 draft). Princess steps -> short tweens (narrow switch band).
for i, x in enumerate(cfg["poses"]):
    if x.get("blend") == "smear":
        x["blend"] = "tween"
        x.pop("blend_frames", None)
        x["tween_frames"] = 12 if i == 2 else 10
        x["overshoot"] = 0.02
json.dump(cfg, open(p, "w", encoding="utf-8"), indent=2)
s = cfg["panel_hold_frames"]
for x in cfg["poses"]:
    print(x["img"].split("/")[-1], x["blend"], x.get("tween_frames"), s, "-", s+x["hold_frames"]-1)
    s += x["hold_frames"]
print("total", s)
