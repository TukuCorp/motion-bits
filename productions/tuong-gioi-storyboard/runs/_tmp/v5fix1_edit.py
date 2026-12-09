import json, copy

BASE = r"C:\Users\tukum\Downloads\motion-bits\productions\tuong-gioi-storyboard"

# ---------- b03 ----------
p = f"{BASE}/runs/ink/shots/b03.v5.config.json"
cfg = json.load(open(p, encoding="utf-8"))
cfg["panel_hold_frames"] = 12
cfg["strip_1s_center"] = 64
cfg["poses"] = [
    {"img": "panels/ink/poses/b03_p1a.png", "hold_frames": 34, "blend": "tween",
     "tween_frames": 28, "overshoot": 0.02},
    {"img": "panels/ink/poses/b03_p1.png", "hold_frames": 18, "blend": "smear",
     "blend_frames": 3},
    {"img": "panels/ink/poses/b03_p1b.png", "hold_frames": 24, "blend": "smear",
     "blend_frames": 3},
    {"img": "panels/ink/poses/b03_p2.png", "hold_frames": 32, "blend": "smear",
     "blend_frames": 3},
]
json.dump(cfg, open(p, "w", encoding="utf-8"), indent=2)
print("b03 poses:", [(x["img"].split("/")[-1], x["hold_frames"], x["blend"]) for x in cfg["poses"]],
      "total:", cfg["panel_hold_frames"] + sum(x["hold_frames"] for x in cfg["poses"]))

# ---------- b07 ----------
p = f"{BASE}/runs/ink/shots/b07.v5.config.json"
cfg = json.load(open(p, encoding="utf-8"))
cfg["panel_hold_frames"] = 6
cfg["strip_1s_center"] = 92
cfg["poses"] = [
    {"img": "panels/ink/poses/b07_p1.png", "hold_frames": 18, "blend": "tween",
     "tween_frames": 12, "overshoot": 0.02},
    {"img": "panels/ink/poses/b07_p2.png", "hold_frames": 16, "blend": "tween",
     "tween_frames": 10, "overshoot": 0.02},
    {"img": "panels/ink/poses/b07_p2a.png", "hold_frames": 22, "blend": "cut"},
    {"img": "panels/ink/poses/b07_p2b.png", "hold_frames": 28, "blend": "cut"},
    {"img": "panels/ink/poses/b07_p3.png", "hold_frames": 30, "blend": "cut"},
]
cfg["clips"] = [
    {"src": "runs/ink/flow/f18_t1.mp4", "start": 34/30, "dur": 22/30,
     "speed": 5.45, "src_start": 0.0, "fade_in_frames": 2, "fade_out_frames": 2},
    {"src": "runs/ink/flow/f19_t1.mp4", "start": 58/30, "dur": 24/30,
     "speed": 5.0, "src_start": 0.0, "fade_in_frames": 2, "fade_out_frames": 2},
    {"src": "runs/ink/flow/f20_t1.mp4", "start": 86/30, "dur": 24/30,
     "speed": 5.0, "src_start": 0.0, "fade_in_frames": 2, "fade_out_frames": 2},
]
# tower exclusions on warp 0 (cloth/tree top) and warp 2 (right wave)
towers = [
    [[0.015, 0.015], [0.135, 0.015], [0.135, 0.41], [0.015, 0.41]],
    [[0.155, 0.09], [0.23, 0.09], [0.23, 0.34], [0.155, 0.34]],
]
for wi in (0, 2):
    ex = cfg["warps"][wi].get("exclude", [])
    for t in towers:
        if t not in ex:
            ex.append(t)
    cfg["warps"][wi]["exclude"] = ex
cfg["camera_shake"] = [{"at_frame": 110, "frames": 4, "amp_px": 2.0, "dx": 1.0, "dy": 0.6}]
json.dump(cfg, open(p, "w", encoding="utf-8"), indent=2)
print("b07 poses total:", cfg["panel_hold_frames"] + sum(x["hold_frames"] for x in cfg["poses"]))
print("b07 clips:", [(c["src"].split("/")[-1], round(c["start"]*30), round(c["dur"]*30), c["speed"]) for c in cfg["clips"]])
print("b07 warp excludes w0/w2:", len(cfg["warps"][0]["exclude"]), len(cfg["warps"][2]["exclude"]))
