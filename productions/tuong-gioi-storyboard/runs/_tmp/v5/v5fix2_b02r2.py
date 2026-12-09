import json
p = r"C:\Users\tukum\Downloads\motion-bits\productions\tuong-gioi-storyboard\runs\ink\shots\b02.v5.config.json"
cfg = json.load(open(p, encoding="utf-8"))
cfg["panel_hold_frames"] = 4
cfg["poses"] = [
    {"img": "panels/ink/poses/b02_g1.png",  "hold_frames": 18, "blend": "tween", "tween_frames": 12, "overshoot": 0.02},
    {"img": "panels/ink/poses/b02_p1.png",  "hold_frames": 16, "blend": "tween", "tween_frames": 10, "overshoot": 0.02},
    {"img": "panels/ink/poses/b02_p1a.png", "hold_frames": 18, "blend": "smear", "blend_frames": 2},
    {"img": "panels/ink/poses/b02_p2.png",  "hold_frames": 22, "blend": "smear", "blend_frames": 2},
    {"img": "panels/ink/poses/b02_p1a.png", "hold_frames": 16, "blend": "smear", "blend_frames": 2},
    {"img": "panels/ink/poses/b02_p2.png",  "hold_frames": 16, "blend": "smear", "blend_frames": 2},
    {"img": "panels/ink/poses/b02_p1a.png", "hold_frames": 16, "blend": "smear", "blend_frames": 2},
    {"img": "panels/ink/poses/b02_p2.png",  "hold_frames": 24, "blend": "smear", "blend_frames": 2},
]
assert cfg["panel_hold_frames"] + sum(x["hold_frames"] for x in cfg["poses"]) == 150
cfg["strip_1s_center"] = 47
json.dump(cfg, open(p, "w", encoding="utf-8"), indent=2)
# print boundaries
s = cfg["panel_hold_frames"]
print("panel 0-%d" % (s-1))
for x in cfg["poses"]:
    print(x["img"].split("/")[-1], x["blend"], s, "-", s+x["hold_frames"]-1)
    s += x["hold_frames"]
print("strip_full samples", [round(i*149/11) for i in range(12)])
print("key frames", [round(f*149) for f in (0.08,0.30,0.50,0.70,0.92)])
