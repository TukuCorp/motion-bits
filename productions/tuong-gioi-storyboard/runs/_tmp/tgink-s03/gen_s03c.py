import cv2, json, os, numpy as np
SB = "C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard"
SHOTS = os.path.join(SB, "runs/ink/shots")

# ---------- b09a crop-cover (no black bars) ----------
im = cv2.imread(os.path.join(SB, "panels/ink/b09a.png"))
h, w = im.shape[:2]
rows = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).mean(axis=1)
content = np.where(rows >= 8)[0]
y0, y1 = int(content.min()), int(content.max()) + 1
ch = y1 - y0
cw = int(round(ch * 16 / 9))
x0 = (w - cw) // 2
crop = im[y0:y1, x0:x0 + cw]
cv2.imwrite(os.path.join(SHOTS, "b09a_crop.png"), crop)
print(f"b09a crop x0={x0} x1={x0+cw} y0={y0} y1={y1} -> {cw}x{ch}")
def tx(x): return round((x * w - x0) / cw, 4)
def ty(y): return round((y * h - y0) / ch, 4)
def tpoly(p): return [[tx(x), ty(y)] for x, y in p]
def clampcheck(name, cam):
    for zk, ck in [("zoom0","center0"),("zoom1","center1")]:
        z=cam[zk]; cx,cy=cam[ck]; lo=0.5/z
        print(name, zk, z, (cx,cy), "lo", round(lo,3), "OK" if lo<=cx<=1-lo and lo<=cy<=1-lo else "FAIL")

def base(panel, seed, cam, vignette):
    return {
        "root_rel_to_config": "../../..",
        "panel": panel, "width": 1920, "height": 1080, "fps": 30, "duration": 4.0,
        "seed": seed, "vignette": vignette,
        "intact_panel": True, "panel_depth": 0.5, "layers": [],
        "parallax": {"dx_px": -10.0, "dy_px": 8.0},
        "camera": cam,
        "particles": {"count": 70},
        "mist_bands": [], "mist_layers": [], "eye_glows": [],
    }

# ---------- b09a: Smash cut leap freeze -> fast-feeling push-in on leap, then hold-ish ease ----------
# zoom 1.04 wide both combatants -> 1.26 tight on hero leap + demon head. Centre clamped.
cfg = base("runs/ink/shots/b09a_crop.png", 9, {
    "zoom0": 1.04, "zoom1": 1.26, "center0": [0.52, 0.50], "center1": [0.55, 0.46]}, 0.18)
cfg["particles"] = {"count": 90}
# red ink slash: diagonal band in the gap between demon claw and hero, early ramp
slash_full = [[0.530, 0.140], [0.565, 0.170], [0.470, 0.520], [0.430, 0.490]]
cfg["accent_glow"] = {
    "depth": 0.5, "feather_px": 22, "color_bgr": [55, 55, 175],
    "peak_alpha": 0.16, "start": 0.05, "end": 0.38,
    "polygons": [tpoly(slash_full)]}
cfg["eye_glows"] = [{
    "x": tx(0.402), "y": ty(0.212), "radius_px": 17, "depth": 0.5,
    "color_bgr": [165, 205, 80], "core_color_bgr": [220, 255, 190],
    "base_alpha": 0.08, "peak_alpha": 0.9, "dim_alpha": 0.55,
    "halo_scale": 2.2, "halo_alpha": 0.45, "ignite_start": 0.25, "ignite_end": 0.65}]
cfg["mist_bands"] = [
    {"y": 0.82, "height_px": 170, "alpha": 0.10, "depth": 0.8, "drift_x_px": 80.0, "drift_y_px": 0.0},
    {"y": 0.62, "height_px": 130, "alpha": 0.05, "depth": 0.7, "drift_x_px": -60.0, "drift_y_px": 0.0},
]
cfg["mist_layers"] = [
    {"y": 0.88, "height_px": 150, "alpha": 0.30, "depth": 0.9, "drift_x_px": 240.0, "drift_y_px": -4.0,
     "tint_bgr": [200, 206, 212], "seed": 53, "puffs": 24},
    {"y": 0.70, "height_px": 110, "alpha": 0.14, "depth": 0.7, "drift_x_px": -180.0, "drift_y_px": 3.0,
     "tint_bgr": [208, 214, 220], "seed": 57, "puffs": 20},
]
clampcheck("b09a", cfg["camera"])
print("b09a slash", cfg["accent_glow"]["polygons"][0], "eye", cfg["eye_glows"][0]["x"], cfg["eye_glows"][0]["y"])
json.dump(cfg, open(os.path.join(SHOTS, "b09a.config.json"), "w", encoding="utf-8"), indent=2)

# ---------- b09b: split push to centre clash ----------
cfg = base("panels/ink/b09b.png", 10, {
    "zoom0": 1.05, "zoom1": 1.24, "center0": [0.50, 0.52], "center1": [0.50, 0.50]}, 0.15)
cfg["parallax"] = {"dx_px": -8.0, "dy_px": 8.0}
cfg["particles"] = {"count": 70}
def eye(x, y, s, e, r=18):
    return {"x": x, "y": y, "radius_px": r, "depth": 0.5,
            "color_bgr": [175, 205, 70], "core_color_bgr": [225, 255, 185],
            "base_alpha": 0.08, "peak_alpha": 0.95, "dim_alpha": 0.55,
            "halo_scale": 2.0, "halo_alpha": 0.42, "ignite_start": s, "ignite_end": e}
cfg["eye_glows"] = [
    eye(0.818, 0.119, 0.28, 0.62),
    eye(0.887, 0.333, 0.34, 0.68),
    eye(0.660, 0.711, 0.50, 0.84, r=16),
    eye(0.849, 0.704, 0.55, 0.88),
]
cfg["accent_glow"] = {
    "depth": 0.5, "feather_px": 18, "color_bgr": [180, 200, 75],
    "peak_alpha": 0.12, "start": 0.30, "end": 0.90,
    "polygons": [[[0.615,0.540],[0.660,0.490],[0.720,0.470],[0.760,0.520],[0.780,0.620],
                  [0.760,0.740],[0.710,0.840],[0.660,0.860],[0.615,0.780],[0.600,0.650]]]}
cfg["mist_bands"] = [
    {"y": 0.62, "height_px": 140, "alpha": 0.07, "depth": 0.7, "drift_x_px": -70.0, "drift_y_px": 0.0},
    {"y": 0.90, "height_px": 160, "alpha": 0.10, "depth": 0.9, "drift_x_px": 60.0, "drift_y_px": 0.0},
]
cfg["mist_layers"] = [
    {"y": 0.86, "height_px": 150, "alpha": 0.28, "depth": 0.9, "drift_x_px": 230.0, "drift_y_px": -4.0,
     "tint_bgr": [202, 208, 214], "seed": 61, "puffs": 24},
    {"y": 0.60, "height_px": 110, "alpha": 0.12, "depth": 0.7, "drift_x_px": -170.0, "drift_y_px": 3.0,
     "tint_bgr": [210, 216, 222], "seed": 67, "puffs": 20},
]
clampcheck("b09b", cfg["camera"])
json.dump(cfg, open(os.path.join(SHOTS, "b09b.config.json"), "w", encoding="utf-8"), indent=2)
print("configs written intact")
