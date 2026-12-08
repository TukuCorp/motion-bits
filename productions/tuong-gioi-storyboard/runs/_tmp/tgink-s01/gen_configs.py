import json

# Amendment (t1ck): panel INTACT as one layer, no cutouts/inpainted plates.
# One full-frame layer, depth 0 (never parallax-shifted), feather 0, covers the
# blurred plate with the sharp panel pixels everywhere. Camera + overlays only.
def base(panel, dur, seed, camera, parallax):
    return {
        "root_rel_to_config": "../../..", "panel": panel, "width": 1920, "height": 1080,
        "fps": 30, "duration": dur, "seed": seed, "vignette": 0.16,
        "parallax": parallax, "camera": camera,
        "plate_blur_sigma": 4.0, "plate_dilate_px": 45,
        "mask_priority_subtract": True, "mask_subtract_dilate_px": 12,
        "layers": [{"name": "panel_intact", "depth": 0.0, "feather_px": 0,
                    "polygons": [[[0.0,0.0],[1.0,0.0],[1.0,1.0],[0.0,1.0]]]}],
        "eye_glows": [], "mist_bands": [], "mist_layers": [],
        "particles": {"count": 70},
    }

# b01: Low push-in (tightens on the scream), purple smoke dissolve + ink splatter
b01 = base("panels/ink/b01.png", 4.0, 1,
           {"zoom0": 1.12, "zoom1": 1.36, "center0": [0.52, 0.49], "center1": [0.55, 0.40]},
           {"dx_px": -12.0, "dy_px": 14.0})
b01["accent_glow"] = {"depth": 0.62, "feather_px": 18, "color_bgr": [185, 115, 185],
    "peak_alpha": 0.15, "start": 0.25, "end": 0.85,
    "polygons": [[[0.56,0.58],[0.70,0.56],[0.79,0.66],[0.79,0.82],[0.70,0.94],[0.58,0.92],[0.53,0.76]]]}
b01["mist_bands"] = [
    {"y": 0.84, "height_px": 200, "alpha": 0.10, "depth": 0.9, "drift_x_px": -60.0, "drift_y_px": 0.0},
]
b01["mist_layers"] = [
    {"y": 0.78, "height_px": 170, "alpha": 0.30, "depth": 0.8, "drift_x_px": 220.0, "drift_y_px": -6.0, "tint_bgr": [185, 150, 195], "seed": 11, "puffs": 25},
    {"y": 0.62, "height_px": 150, "alpha": 0.20, "depth": 0.55, "drift_x_px": -180.0, "drift_y_px": 4.0, "tint_bgr": [195, 165, 205], "seed": 17, "puffs": 24},
]
b01["particles"] = {"count": 80}

# b02: Slow dolly through the net (net side -> centre), shadow-play shifts on net.
# Zoom/centres keep the crop inside content y 0.030..0.962 (letterbox bars cropped out).
b02 = base("panels/ink/b02.png", 5.0, 2,
           {"zoom0": 1.28, "zoom1": 1.12, "center0": [0.59, 0.46], "center1": [0.47, 0.50]},
           {"dx_px": 12.0, "dy_px": 10.0})
b02["accent_glow"] = {"depth": 0.85, "feather_px": 14, "color_bgr": [80, 180, 240],
    "peak_alpha": 0.15, "start": 0.15, "end": 0.80,
    "polygons": [[[0.537,0.605],[0.555,0.605],[0.563,0.65],[0.563,0.70],[0.537,0.70],[0.534,0.65]]]}
b02["mist_bands"] = [
    {"y": 0.90, "height_px": 160, "alpha": 0.08, "depth": 0.9, "drift_x_px": 60.0, "drift_y_px": 0.0},
]
b02["mist_layers"] = [
    {"y": 0.48, "height_px": 150, "alpha": 0.18, "depth": 0.5, "drift_x_px": 230.0, "drift_y_px": -4.0, "tint_bgr": [95, 95, 105], "seed": 23, "puffs": 22},
    {"y": 0.84, "height_px": 150, "alpha": 0.28, "depth": 0.95, "drift_x_px": -200.0, "drift_y_px": 4.0, "tint_bgr": [205, 212, 218], "seed": 29, "puffs": 24},
]
b02["particles"] = {"count": 55}

# b03: Rack-focus approximation classmates -> Linh (camera pan+push from boy/teacher
# side to Linh; builder has no DOF), chalk dust, paper caught-light flutter sprite.
b03 = base("panels/ink/b03.png", 4.0, 3,
           {"zoom0": 1.25, "zoom1": 1.55, "center0": [0.54, 0.46], "center1": [0.335, 0.44]},
           {"dx_px": 12.0, "dy_px": 10.0})
b03["accent_glow"] = {"depth": 0.95, "feather_px": 12, "color_bgr": [150, 185, 60],
    "peak_alpha": 0.15, "start": 0.55, "end": 0.92,
    "polygons": [[[0.302,0.555],[0.33,0.558],[0.333,0.59],[0.322,0.615],[0.30,0.61],[0.297,0.582]]]}
b03["eye_glows"] = [
    {"x": 0.745, "y": 0.372, "radius_px": 20, "depth": 0.45, "color_bgr": [235,235,240],
     "core_color_bgr": [245,245,248], "base_alpha": 0.05, "peak_alpha": 0.35,
     "dim_alpha": 0.0, "halo_scale": 1.6, "halo_alpha": 0.20, "ignite_start": 0.30, "ignite_end": 0.70},
]
b03["mist_bands"] = [
    {"y": 0.32, "height_px": 180, "alpha": 0.07, "depth": 0.5, "drift_x_px": 70.0, "drift_y_px": 6.0},
]
b03["mist_layers"] = [
    {"y": 0.38, "height_px": 150, "alpha": 0.14, "depth": 0.5, "drift_x_px": 200.0, "drift_y_px": 10.0, "tint_bgr": [225,228,230], "seed": 31, "puffs": 24},
    {"y": 0.74, "height_px": 150, "alpha": 0.15, "depth": 0.85, "drift_x_px": -170.0, "drift_y_px": -4.0, "tint_bgr": [218,222,226], "seed": 37, "puffs": 24},
]
b03["particles"] = {"count": 55}

def check(name, cfg):
    cam = cfg["camera"]; bad = []
    for i in range(101):
        t = i/100.0; p = t*t*(3-2*t)
        z = cam["zoom0"] + (cam["zoom1"]-cam["zoom0"])*p
        cx = cam["center0"][0] + (cam["center1"][0]-cam["center0"][0])*p
        cy = cam["center0"][1] + (cam["center1"][1]-cam["center0"][1])*p
        lo = 0.5/z; hi = 1-lo
        if not (lo-1e-9 <= cx <= hi+1e-9 and lo-1e-9 <= cy <= hi+1e-9):
            bad.append((round(p,2), round(z,3), round(cx,3), round(cy,3), round(lo,3)))
    print(name, "clamp violations:", len(bad), bad[:3])
    if name == "b02":
        worst = []
        for i in range(101):
            t=i/100.0; p=t*t*(3-2*t)
            z = cam["zoom0"]+(cam["zoom1"]-cam["zoom0"])*p
            cy = cam["center0"][1]+(cam["center1"][1]-cam["center0"][1])*p
            worst.append((cy-0.5/z, cy+0.5/z))
        print("b02 crop y range overall: top_min", round(min(w[0] for w in worst),3), "bottom_max", round(max(w[1] for w in worst),3), "(content 0.030..0.962)")

for beat, cfg in [("b01",b01),("b02",b02),("b03",b03)]:
    check(beat, cfg)
    with open(f"runs/ink/shots/{beat}.config.json","w",encoding="utf-8") as f:
        json.dump(cfg,f,indent=2)
    print("wrote", beat)
