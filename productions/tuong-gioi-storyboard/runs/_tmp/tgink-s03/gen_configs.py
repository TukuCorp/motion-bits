import cv2, json, os, numpy as np
SB = "C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard"
SHOTS = os.path.join(SB, "runs/ink/shots")

# ---------- b09a crop-cover helper (builder has no crop-cover) ----------
im = cv2.imread(os.path.join(SB, "panels/ink/b09a.png"))
h, w = im.shape[:2]
gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
rows = gray.mean(axis=1)
content = np.where(rows >= 8)[0]
y0, y1 = int(content.min()), int(content.max()) + 1  # content band
ch = y1 - y0
cw = int(round(ch * 16 / 9))
x0 = (w - cw) // 2
crop = im[y0:y1, x0:x0 + cw]
cropped_path = os.path.join(SHOTS, "b09a_crop.png")
cv2.imwrite(cropped_path, crop)
chh, cww = crop.shape[:2]
print(f"b09a crop box x0={x0} x1={x0+cw} y0={y0} y1={y1} -> {cww}x{chh} ar={cww/chh:.4f}")

def tx(x):
    return round((x * w - x0) / cww, 4)

def ty(y):
    return round((y * h - y0) / chh, 4)

def tpoly(poly):
    return [[tx(x), ty(y)] for x, y in poly]

# ---------- shared base (intact panel: amendment method) ----------
def base(panel, seed, cam, vignette=0.16):
    return {
        "root_rel_to_config": "../../..",
        "panel": panel,
        "width": 1920, "height": 1080, "fps": 30, "duration": 4.0,
        "seed": seed, "vignette": vignette,
        "parallax": {"dx_px": 0.0, "dy_px": 0.0},
        "camera": cam,
        "layers": [],
        "plate_blur_sigma": 0.01,
        "plate_dilate_px": 1,
        "mask_priority_subtract": True,
        "mask_subtract_dilate_px": 12,
        "particles": {"count": 60},
        "mist_bands": [],
        "mist_layers": [],
        "eye_glows": [],
    }

def clampcheck(name, cam):
    for zc_key, cc_key in [("zoom0", "center0"), ("zoom1", "center1")]:
        z = cam[zc_key]; cx, cy = cam[cc_key]
        lo = 0.5 / z
        ok = lo <= cx <= 1 - lo and lo <= cy <= 1 - lo
        print(name, zc_key, z, (cx, cy), "clamp lo/hi", round(lo, 3), "OK" if ok else "FAIL")

# ---------- b08 ----------
cfg = base("panels/ink/b08.png", 8, {
    "zoom0": 1.12, "zoom1": 1.12,
    "center0": [0.46, 0.52], "center1": [0.54, 0.52]})
cfg["accent_glow"] = {
    "depth": 0.0, "feather_px": 12, "color_bgr": [185, 205, 70],
    "peak_alpha": 0.20, "start": 0.15, "end": 0.70,
    "polygons": [
        [[0.504, 0.530], [0.526, 0.518], [0.544, 0.528], [0.548, 0.575],
         [0.540, 0.630], [0.526, 0.638], [0.511, 0.632], [0.504, 0.585]],
        [[0.513, 0.635], [0.524, 0.635], [0.521, 0.690], [0.514, 0.685]],
    ]}
cfg["mist_bands"] = [
    {"y": 0.72, "height_px": 180, "alpha": 0.10, "depth": 0.8, "drift_x_px": 60.0, "drift_y_px": 0.0},
    {"y": 0.88, "height_px": 160, "alpha": 0.14, "depth": 0.9, "drift_x_px": -50.0, "drift_y_px": 0.0},
]
cfg["mist_layers"] = [
    {"y": 0.80, "height_px": 150, "alpha": 0.30, "depth": 0.8, "drift_x_px": 220.0, "drift_y_px": -4.0,
     "tint_bgr": [205, 212, 218], "seed": 41, "puffs": 24},
    {"y": 0.92, "height_px": 130, "alpha": 0.34, "depth": 1.0, "drift_x_px": -200.0, "drift_y_px": 3.0,
     "tint_bgr": [198, 206, 214], "seed": 43, "puffs": 22},
]
clampcheck("b08", cfg["camera"])
json.dump(cfg, open(os.path.join(SHOTS, "b08.config.json"), "w", encoding="utf-8"), indent=2)

# ---------- b09a ----------
cfg = base("runs/ink/shots/b09a_crop.png", 9, {
    "zoom0": 1.05, "zoom1": 1.30,
    "center0": [0.50, 0.50], "center1": [0.48, 0.47]}, vignette=0.18)
cfg["particles"] = {"count": 90}
slash_full = [[0.530, 0.140], [0.565, 0.170], [0.470, 0.520], [0.430, 0.490]]
cfg["accent_glow"] = {
    "depth": 0.0, "feather_px": 20, "color_bgr": [55, 55, 175],
    "peak_alpha": 0.22, "start": 0.04, "end": 0.40,
    "polygons": [tpoly(slash_full)]}
cfg["mist_bands"] = [
    {"y": 0.80, "height_px": 170, "alpha": 0.12, "depth": 0.8, "drift_x_px": 80.0, "drift_y_px": 0.0},
    {"y": 0.60, "height_px": 140, "alpha": 0.06, "depth": 0.7, "drift_x_px": -60.0, "drift_y_px": 0.0},
]
cfg["mist_layers"] = [
    {"y": 0.86, "height_px": 150, "alpha": 0.32, "depth": 0.9, "drift_x_px": 240.0, "drift_y_px": -4.0,
     "tint_bgr": [200, 206, 212], "seed": 53, "puffs": 24},
    {"y": 0.68, "height_px": 120, "alpha": 0.16, "depth": 0.7, "drift_x_px": -180.0, "drift_y_px": 3.0,
     "tint_bgr": [208, 214, 220], "seed": 57, "puffs": 20},
]
clampcheck("b09a", cfg["camera"])
print("b09a slash cropped poly:", cfg["accent_glow"]["polygons"][0])
json.dump(cfg, open(os.path.join(SHOTS, "b09a.config.json"), "w", encoding="utf-8"), indent=2)

# ---------- b09b ----------
cfg = base("panels/ink/b09b.png", 10, {
    "zoom0": 1.05, "zoom1": 1.25,
    "center0": [0.50, 0.50], "center1": [0.50, 0.50]}, vignette=0.15)
cfg["particles"] = {"count": 70}
def eye(x, y, s, e):
    return {"x": x, "y": y, "radius_px": 20, "depth": 0.0,
            "color_bgr": [200, 220, 60], "core_color_bgr": [230, 255, 180],
            "base_alpha": 0.06, "peak_alpha": 0.92, "dim_alpha": 0.45,
            "halo_scale": 1.9, "halo_alpha": 0.40,
            "ignite_start": s, "ignite_end": e}
cfg["eye_glows"] = [
    eye(0.819, 0.118, 0.30, 0.65),
    eye(0.887, 0.334, 0.35, 0.70),
    eye(0.660, 0.711, 0.50, 0.85),
    eye(0.849, 0.705, 0.55, 0.88),
]
cfg["accent_glow"] = {
    "depth": 0.0, "feather_px": 16, "color_bgr": [190, 205, 70],
    "peak_alpha": 0.15, "start": 0.30, "end": 0.90,
    "polygons": [[[0.615, 0.540], [0.660, 0.490], [0.720, 0.470], [0.760, 0.520],
                  [0.780, 0.620], [0.760, 0.740], [0.710, 0.840], [0.660, 0.860],
                  [0.615, 0.780], [0.600, 0.650]]]}
cfg["mist_bands"] = [
    {"y": 0.62, "height_px": 150, "alpha": 0.08, "depth": 0.7, "drift_x_px": 70.0, "drift_y_px": 0.0},
    {"y": 0.88, "height_px": 170, "alpha": 0.12, "depth": 0.9, "drift_x_px": -60.0, "drift_y_px": 0.0},
]
cfg["mist_layers"] = [
    {"y": 0.84, "height_px": 150, "alpha": 0.30, "depth": 0.9, "drift_x_px": 230.0, "drift_y_px": -4.0,
     "tint_bgr": [202, 208, 214], "seed": 61, "puffs": 24},
    {"y": 0.58, "height_px": 120, "alpha": 0.14, "depth": 0.7, "drift_x_px": -170.0, "drift_y_px": 3.0,
     "tint_bgr": [210, 216, 222], "seed": 67, "puffs": 20},
]
clampcheck("b09b", cfg["camera"])
json.dump(cfg, open(os.path.join(SHOTS, "b09b.config.json"), "w", encoding="utf-8"), indent=2)
print("configs written")
