import json, math, os
base = r"C:\Users\tukum\Downloads\motion-bits\productions\tuong-gioi-storyboard\runs\ink\shots"

def load(b):
    with open(os.path.join(base, b + ".v5.config.json"), encoding="utf-8") as f:
        return json.load(f)

def save(b, cfg):
    with open(os.path.join(base, b + ".v5.config.json"), "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=2)
    print("wrote", b)

# ---------------- b02 (150f @30, tier A, 5.0s) ----------------
cfg = load("b02")
cfg["panel_hold_frames"] = 8
cfg["poses"] = [
    {"img": "panels/ink/poses/b02_g1.png",  "hold_frames": 24, "blend": "tween", "tween_frames": 16, "overshoot": 0.02},
    {"img": "panels/ink/poses/b02_p1.png",  "hold_frames": 26, "blend": "tween", "tween_frames": 14, "overshoot": 0.02},
    {"img": "panels/ink/poses/b02_p1a.png", "hold_frames": 26, "blend": "tween", "tween_frames": 14, "overshoot": 0.02},
    {"img": "panels/ink/poses/b02_p2.png",  "hold_frames": 24, "blend": "tween", "tween_frames": 14, "overshoot": 0.02},
    {"img": "panels/ink/poses/b02_p1a.png", "hold_frames": 20, "blend": "tween", "tween_frames": 12, "overshoot": 0.02},
    {"img": "panels/ink/poses/b02_p2.png",  "hold_frames": 22, "blend": "tween", "tween_frames": 12, "overshoot": 0.02},
]
assert cfg["panel_hold_frames"] + sum(p["hold_frames"] for p in cfg["poses"]) == 150
# lamp flicker warp: breathe on the flame/glass, small amp
cfg["warps"].append({
    "mask": [[0.537, 0.600], [0.563, 0.600], [0.566, 0.700], [0.534, 0.700]],
    "kind": "breathe", "amp_px": 3, "hz": 2.6, "pivot": [0.550, 0.705],
    "phase": 0.7, "feather": 0.008,
})
cfg["strip_1s_center"] = 88
save("b02", cfg)

# ---------------- b06 (120f @30, tier A+, 4.0s) ----------------
cfg = load("b06")
cfg["panel_hold_frames"] = 6
cfg["poses"] = [
    {"img": "panels/ink/poses/b06_p1.png",  "hold_frames": 36, "blend": "tween", "tween_frames": 18, "overshoot": 0.02},
    {"img": "panels/ink/poses/b06_p1b.png", "hold_frames": 78, "blend": "cut"},
]
assert cfg["panel_hold_frames"] + sum(p["hold_frames"] for p in cfg["poses"]) == 120
cfg["clips"] = [{
    "src": "runs/ink/flow/f35_t1.mp4", "start": 0.9, "dur": 2.5,
    "speed": 1.4, "src_start": 0.2, "fade_in_frames": 3, "fade_out_frames": 6,
}]
cfg["strip_1s_center"] = 60
# soften stationary overlays that sit on the moving turtle head/shell during the clip
for e in cfg.get("eye_glows", []):
    if e["x"] > 0.35 and e["x"] < 0.55:  # central elder eyes (head lowers in clip)
        e["y"] = round(e["y"] + 0.030, 3)
        e["peak_alpha"] = 0.85
if cfg.get("accent_glow"):
    cfg["accent_glow"]["peak_alpha"] = 0.09
save("b06", cfg)

# ---------------- b08 (120f @30, tier A, 4.0s) ----------------
cfg = load("b08")
cfg["panel_hold_frames"] = 108
cfg["poses"] = [
    {"img": "panels/ink/poses/b08_s1.png", "hold_frames": 12, "blend": "cut"},
]
assert cfg["panel_hold_frames"] + sum(p["hold_frames"] for p in cfg["poses"]) == 120
cfg["clips"] = [{
    "src": "runs/ink/flow/f36_t1.mp4", "start": 0.2, "dur": 3.4,
    "speed": 1.15, "src_start": 0.0, "fade_in_frames": 2, "fade_out_frames": 8,
}]
cfg["strip_1s_center"] = 60
# moon disc exclude: ellipse centred on measured disc (0.714,0.323) rx0.128 ry0.238, +margin > feather
cx, cy, rx, ry = 0.714, 0.323, 0.160, 0.292
moon = [[round(cx + rx * math.cos(math.radians(a)), 3), round(cy + ry * math.sin(math.radians(a)), 3)]
        for a in range(0, 360, 15)]
for wi, w in enumerate(cfg["warps"][:3]):  # top roots, hanging roots, bottom wave
    ex = [list(p) for p in w.get("exclude", [])]
    ex.append(moon)
    w["exclude"] = ex
    print("b08 warp", wi, "moon exclude added, verts", len(moon))
save("b08", cfg)
print("done")
