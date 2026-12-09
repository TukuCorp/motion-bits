import json
BASE = r"C:\Users\tukum\Downloads\motion-bits\productions\tuong-gioi-storyboard"

# b03 round2: wider smears on arm transitions
p = f"{BASE}/runs/ink/shots/b03.v5.config.json"
cfg = json.load(open(p, encoding="utf-8"))
for pose in cfg["poses"]:
    if pose["img"].endswith(("b03_p1b.png", "b03_p2.png")):
        pose["blend_frames"] = 5
json.dump(cfg, open(p, "w", encoding="utf-8"), indent=2)
print("b03:", [(x["img"].split("/")[-1], x["blend"], x.get("blend_frames")) for x in cfg["poses"]])

# b07 round2: drop f18, f19 clean span 0-2.2s, f20 whole
p = f"{BASE}/runs/ink/shots/b07.v5.config.json"
cfg = json.load(open(p, encoding="utf-8"))
cfg["strip_1s_center"] = 100
cfg["poses"] = [
    {"img": "panels/ink/poses/b07_p1.png", "hold_frames": 18, "blend": "tween",
     "tween_frames": 12, "overshoot": 0.02},
    {"img": "panels/ink/poses/b07_p2.png", "hold_frames": 20, "blend": "tween",
     "tween_frames": 10, "overshoot": 0.02},
    {"img": "panels/ink/poses/b07_p2a.png", "hold_frames": 20, "blend": "smear",
     "blend_frames": 3},
    {"img": "panels/ink/poses/b07_p2b.png", "hold_frames": 26, "blend": "cut"},
    {"img": "panels/ink/poses/b07_p3.png", "hold_frames": 30, "blend": "cut"},
]
cfg["clips"] = [
    {"src": "runs/ink/flow/f19_t1.mp4", "start": 56/30, "dur": 28/30,
     "speed": 2.357, "src_start": 0.0, "fade_in_frames": 2, "fade_out_frames": 2},
    {"src": "runs/ink/flow/f20_t1.mp4", "start": 88/30, "dur": 26/30,
     "speed": 4.615, "src_start": 0.0, "fade_in_frames": 2, "fade_out_frames": 2},
]
cfg["camera_shake"] = [{"at_frame": 114, "frames": 4, "amp_px": 2.0, "dx": 1.0, "dy": 0.6}]
json.dump(cfg, open(p, "w", encoding="utf-8"), indent=2)
print("b07 total:", cfg["panel_hold_frames"] + sum(x["hold_frames"] for x in cfg["poses"]))
print("b07 clips:", [(c["src"].split("/")[-1], round(c["start"]*30), round(c["dur"]*30), c["speed"]) for c in cfg["clips"]])
