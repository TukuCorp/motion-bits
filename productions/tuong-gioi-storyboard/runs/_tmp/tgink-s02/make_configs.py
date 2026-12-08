import json, os
base_layers = [{"name": "panel", "depth": 0.5, "feather_px": 0, "inpaint_plate": False,
                "polygons": [[[0.0, 0.0], [1.0, 0.0], [1.0, 1.0], [0.0, 1.0]]]}]
def common(seed, cam, extra):
    cfg = {
        "root_rel_to_config": "../../..",
        "panel": "panels/ink/PLACEHOLDER.png",
        "width": 1920, "height": 1080, "fps": 30, "duration": 4.0,
        "seed": seed, "vignette": 0.16,
        "parallax": {"dx_px": 0.0, "dy_px": 0.0},
        "camera": cam,
        "layers": base_layers,
        "eye_glows": [],
        "mist_bands": [],
        "particles": {"count": 60},
        "plate_blur_sigma": 4.0, "plate_dilate_px": 45,
        "mask_priority_subtract": True, "mask_subtract_dilate_px": 12,
        "mist_layers": [],
    }
    cfg.update(extra)
    return cfg

# b04: static wide -> tilt/push to beads at (0.61,0.55)
b04 = common(4, {"zoom0": 1.04, "zoom1": 1.38, "center0": [0.50, 0.50], "center1": [0.615, 0.53]}, {
    "accent_glow": {"depth": 0.5, "feather_px": 12, "color_bgr": [140, 195, 70], "peak_alpha": 0.13,
                    "start": 0.35, "end": 0.85,
                    "polygons": [[[0.590,0.465],[0.605,0.460],[0.622,0.470],[0.628,0.520],[0.624,0.600],
                                  [0.612,0.650],[0.600,0.655],[0.592,0.610],[0.590,0.530]]]},
    "mist_bands": [{"y": 0.78, "height_px": 180, "alpha": 0.10, "depth": 0.8, "drift_x_px": -60.0, "drift_y_px": 0.0}],
    "mist_layers": [
        {"y": 0.20, "height_px": 120, "alpha": 0.18, "depth": 0.6, "drift_x_px": 120.0, "drift_y_px": -30.0,
         "tint_bgr": [208,214,220], "seed": 41, "puffs": 24},
        {"y": 0.68, "height_px": 170, "alpha": 0.32, "depth": 0.85, "drift_x_px": -180.0, "drift_y_px": -15.0,
         "tint_bgr": [200,208,214], "seed": 52, "puffs": 26}],
    "particles": {"count": 60},
})

# b05: base push; helper adds spiral rotation + coin stream
b05 = common(5, {"zoom0": 1.08, "zoom1": 1.28, "center0": [0.50, 0.49], "center1": [0.46, 0.42]}, {
    "mist_bands": [{"y": 0.85, "height_px": 150, "alpha": 0.08, "depth": 0.7, "drift_x_px": 60.0, "drift_y_px": 0.0}],
    "mist_layers": [
        {"y": 0.78, "height_px": 160, "alpha": 0.22, "depth": 0.8, "drift_x_px": -220.0, "drift_y_px": 10.0,
         "tint_bgr": [205,212,218], "seed": 61, "puffs": 24}],
    "particles": {"count": 90},
})

# b07: base near-static push; helper adds whip pan + smear. accent on teal shell bag
b07 = common(7, {"zoom0": 1.06, "zoom1": 1.16, "center0": [0.48, 0.50], "center1": [0.52, 0.49]}, {
    "accent_glow": {"depth": 0.5, "feather_px": 12, "color_bgr": [150, 200, 85], "peak_alpha": 0.16,
                    "start": 0.30, "end": 0.80,
                    "polygons": [[[0.168,0.615],[0.200,0.595],[0.235,0.605],[0.245,0.650],[0.230,0.695],
                                  [0.185,0.700],[0.168,0.660]]]},
    "mist_bands": [{"y": 0.82, "height_px": 180, "alpha": 0.10, "depth": 0.8, "drift_x_px": -80.0, "drift_y_px": 0.0}],
    "mist_layers": [
        {"y": 0.80, "height_px": 170, "alpha": 0.34, "depth": 0.85, "drift_x_px": -240.0, "drift_y_px": -10.0,
         "tint_bgr": [198,206,212], "seed": 71, "puffs": 26},
        {"y": 0.55, "height_px": 150, "alpha": 0.16, "depth": 0.6, "drift_x_px": 150.0, "drift_y_px": 0.0,
         "tint_bgr": [210,216,222], "seed": 72, "puffs": 22}],
    "particles": {"count": 80},
})

for beat, cfg in [("b04", b04), ("b05", b05), ("b07", b07)]:
    cfg["panel"] = f"panels/ink/{beat}.png"
    # clamp check
    for z, c in [(cfg["camera"]["zoom0"], cfg["camera"]["center0"]), (cfg["camera"]["zoom1"], cfg["camera"]["center1"])]:
        lo, hi = 0.5 / z, 1 - 0.5 / z
        assert lo <= c[0] <= hi and lo <= c[1] <= hi, (beat, z, c, lo, hi)
    p = f"runs/ink/shots/{beat}.config.json"
    with open(p, "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=2)
    print("wrote", p)
