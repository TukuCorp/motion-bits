import json, pathlib
root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard")
shots = root / "runs/ink/shots"

# ---------- b09c: Legends assemble, 4.0s ----------
# Camera pull-back reveal (template table 1.35->1.00). FX pop-in realised WITHOUT
# cutting the panel (amendment): staggered noisy mist-bloom puffs at each legend
# torso (~6-frame stagger, frames at 30fps/120f: starts every 0.05) + pull-back
# framing entering outer legends last + phoenix trail sweep sprite.
b09c = {
    "root_rel_to_config": "../../..",
    "panel": "panels/ink/b09c.png",
    "width": 1920, "height": 1080, "fps": 30, "duration": 4.0, "seed": 9,
    "vignette": 0.16,
    "parallax": {"dx_px": -12.0, "dy_px": 10.0},
    "camera": {"zoom0": 1.35, "zoom1": 1.0, "center0": [0.505, 0.615], "center1": [0.50, 0.50]},
    "grade": {"start": 0.0, "end": 0.55, "brightness_from": 0.94, "brightness_to": 1.03,
              "wash_color_bgr": [185, 190, 193], "wash_alpha_from": 0.14, "wash_alpha_to": 0.02},
    "sprites": [
        # staggered assembly puffs at torsos (faces untouched, radius falls off before heads)
        {"mode": "puff", "x": 0.44, "y": 0.64, "radius_px": 110, "color_bgr": [218, 222, 224],
         "peak_alpha": 0.45, "start": 0.10, "end": 0.32, "seed": 41, "depth": 0.0},
        {"mode": "puff", "x": 0.605, "y": 0.60, "radius_px": 120, "color_bgr": [218, 222, 224],
         "peak_alpha": 0.45, "start": 0.15, "end": 0.37, "seed": 42, "depth": 0.0},
        {"mode": "puff", "x": 0.325, "y": 0.65, "radius_px": 105, "color_bgr": [218, 222, 224],
         "peak_alpha": 0.45, "start": 0.20, "end": 0.42, "seed": 43, "depth": 0.0},
        {"mode": "puff", "x": 0.72, "y": 0.62, "radius_px": 120, "color_bgr": [218, 222, 224],
         "peak_alpha": 0.45, "start": 0.25, "end": 0.47, "seed": 44, "depth": 0.0},
        {"mode": "puff", "x": 0.225, "y": 0.57, "radius_px": 135, "color_bgr": [218, 222, 224],
         "peak_alpha": 0.38, "start": 0.30, "end": 0.56, "seed": 45, "depth": 0.0},
        {"mode": "puff", "x": 0.865, "y": 0.64, "radius_px": 115, "color_bgr": [218, 222, 224],
         "peak_alpha": 0.38, "start": 0.35, "end": 0.59, "seed": 46, "depth": 0.0},
        # phoenix entry bloom + moving mist trail sweeping right under the wings
        {"mode": "puff", "x": 0.51, "y": 0.21, "radius_px": 185, "color_bgr": [222, 226, 228],
         "peak_alpha": 0.36, "start": 0.40, "end": 0.64, "seed": 47, "depth": 0.15},
        {"mode": "puff", "x": 0.30, "y": 0.33, "x1": 0.58, "y1": 0.27, "radius_px": 150,
         "color_bgr": [216, 221, 224], "peak_alpha": 0.16, "start": 0.35, "end": 0.85,
         "seed": 48, "depth": 0.2},
        # Linh teal shell ignite (dim at start so ramp reads in keyframes)
        {"mode": "ignite", "x": 0.534, "y": 0.748, "radius_px": 34, "color_bgr": [150, 185, 85],
         "base_alpha": 0.10, "peak_alpha": 0.85,
         "dim_alpha": 0.50, "halo_scale": 2.0, "halo_alpha": 0.22, "start": 0.45, "end": 0.75, "depth": 0.0},
        # sequential feature glints (stay on after ignite; still-visible pop sequence)
        {"mode": "ignite", "x": 0.439, "y": 0.543, "radius_px": 20, "color_bgr": [215, 219, 221],
         "base_alpha": 0.08, "peak_alpha": 0.65, "dim_alpha": 0.20, "halo_scale": 1.6, "halo_alpha": 0.25,
         "start": 0.10, "end": 0.22, "depth": 0.0},
        {"mode": "ignite", "x": 0.622, "y": 0.353, "radius_px": 30, "color_bgr": [210, 216, 220],
         "base_alpha": 0.08, "peak_alpha": 0.70, "dim_alpha": 0.25, "halo_scale": 1.6, "halo_alpha": 0.25,
         "start": 0.15, "end": 0.27, "depth": 0.0},
        {"mode": "ignite", "x": 0.378, "y": 0.478, "radius_px": 24, "color_bgr": [210, 216, 220],
         "base_alpha": 0.08, "peak_alpha": 0.70, "dim_alpha": 0.25, "halo_scale": 1.6, "halo_alpha": 0.25,
         "start": 0.20, "end": 0.32, "depth": 0.0},
        {"mode": "ignite", "x": 0.727, "y": 0.583, "radius_px": 19, "color_bgr": [205, 212, 216],
         "base_alpha": 0.08, "peak_alpha": 0.70, "dim_alpha": 0.20, "halo_scale": 1.6, "halo_alpha": 0.25,
         "start": 0.25, "end": 0.37, "depth": 0.0},
        {"mode": "ignite", "x": 0.912, "y": 0.665, "radius_px": 26, "color_bgr": [198, 208, 214],
         "base_alpha": 0.08, "peak_alpha": 0.65, "dim_alpha": 0.20, "halo_scale": 1.6, "halo_alpha": 0.25,
         "start": 0.35, "end": 0.47, "depth": 0.0},
        # giant turtle eye ignite (b06 precedent: turtle eyes carry the teal accent)
        {"mode": "ignite", "x": 0.179, "y": 0.451, "radius_px": 18, "color_bgr": [165, 195, 90],
         "base_alpha": 0.08, "peak_alpha": 0.80, "dim_alpha": 0.50,
         "halo_scale": 2.2, "halo_alpha": 0.40, "start": 0.50, "end": 0.78, "depth": 0.0},
        # phoenix eye tiny warm-red accent ignite after its bloom
        {"mode": "ignite", "x": 0.537, "y": 0.104, "radius_px": 16, "color_bgr": [70, 95, 205],
         "base_alpha": 0.05, "peak_alpha": 0.65, "halo_scale": 1.8, "halo_alpha": 0.3,
         "start": 0.55, "end": 0.85, "depth": 0.0},
    ],
    "mist_bands": [
        {"y": 0.30, "height_px": 170, "alpha": 0.05, "depth": 0.55, "drift_x_px": -50.0, "drift_y_px": 0.0},
    ],
    "mist_layers": [
        {"y": 0.68, "height_px": 160, "alpha": 0.26, "depth": 0.75, "drift_x_px": 200.0, "drift_y_px": -5.0,
         "tint_bgr": [196, 204, 210], "seed": 51, "puffs": 24},
        {"y": 0.86, "height_px": 170, "alpha": 0.38, "depth": 0.95, "drift_x_px": -240.0, "drift_y_px": 3.0,
         "tint_bgr": [194, 202, 208], "seed": 52, "puffs": 26},
    ],
    "particles": {"count": 60},
}

# ---------- b10: Sealed Kim Quy, 6.0s ----------
# Camera slow push into light circle. FX: talisman gold glows burn off one by
# one (staggered burnoff sprites on the 7 papers), portal light ignites and
# grows, held shell catches teal spill, mist strata peel across the roots
# (roots themselves are intact panel pixels and do not move), grade brightens.
talismans = [
    # x, y, burn start, burn end  (centres read off turtle crop)
    (0.708, 0.290, 0.08, 0.30),
    (0.672, 0.345, 0.16, 0.38),
    (0.773, 0.358, 0.24, 0.46),
    (0.847, 0.374, 0.32, 0.54),
    (0.730, 0.439, 0.28, 0.50),
    (0.809, 0.439, 0.36, 0.58),
    (0.775, 0.495, 0.44, 0.66),
]
sprites10 = []
for i, (tx, ty, s, e) in enumerate(talismans):
    sprites10.append({"mode": "burnoff", "x": tx, "y": ty, "radius_px": 32,
                      "color_bgr": [150, 215, 200], "peak_alpha": 0.55, "start": s, "end": e, "depth": 0.0})
sprites10 += [
    # portal light circle ignite (dim white core at start, opens to teal bloom)
    {"mode": "ignite", "x": 0.372, "y": 0.507, "radius_px": 135, "color_bgr": [185, 225, 165],
     "base_alpha": 0.10, "peak_alpha": 0.80, "dim_alpha": 0.30, "dim_color_bgr": [40, 70, 60],
     "halo_scale": 1.7, "halo_alpha": 0.38, "start": 0.12, "end": 0.62, "depth": 0.0},
    {"mode": "ignite", "x": 0.380, "y": 0.505, "radius_px": 58, "color_bgr": [205, 245, 215],
     "base_alpha": 0.08, "peak_alpha": 0.85, "halo_scale": 1.6, "halo_alpha": 0.35,
     "start": 0.20, "end": 0.70, "depth": 0.0},
    # held shell catches portal light
    {"mode": "ignite", "x": 0.340, "y": 0.398, "radius_px": 42, "color_bgr": [165, 200, 120],
     "base_alpha": 0.06, "peak_alpha": 0.45, "halo_scale": 1.8, "halo_alpha": 0.25,
     "start": 0.05, "end": 0.40, "depth": 0.0},
    # mist peel puffs at root junctions as the seal opens (overlay only)
    {"mode": "puff", "x": 0.46, "y": 0.80, "radius_px": 160, "color_bgr": [212, 218, 221],
     "peak_alpha": 0.45, "start": 0.42, "end": 0.72, "seed": 61, "depth": 0.5},
    {"mode": "puff", "x": 0.74, "y": 0.58, "radius_px": 150, "color_bgr": [212, 218, 221],
     "peak_alpha": 0.22, "start": 0.50, "end": 0.82, "seed": 62, "depth": 0.4},
]
b10 = {
    "root_rel_to_config": "../../..",
    "panel": "panels/ink/b10.png",
    "width": 1920, "height": 1080, "fps": 30, "duration": 6.0, "seed": 10,
    "vignette": 0.16,
    "parallax": {"dx_px": -10.0, "dy_px": 12.0},
    "camera": {"zoom0": 1.03, "zoom1": 1.28, "center0": [0.49, 0.50], "center1": [0.41, 0.52]},
    "grade": {"start": 0.0, "end": 0.65, "brightness_from": 0.95, "brightness_to": 1.06,
              "wash_color_bgr": [175, 190, 185], "wash_alpha_from": 0.12, "wash_alpha_to": 0.01},
    "sprites": sprites10,
    "mist_bands": [
        {"y": 0.56, "height_px": 170, "alpha": 0.06, "depth": 0.6, "drift_x_px": -60.0, "drift_y_px": 0.0},
    ],
    "mist_layers": [
        {"y": 0.72, "height_px": 165, "alpha": 0.28, "depth": 0.8, "drift_x_px": 240.0, "drift_y_px": -6.0,
         "tint_bgr": [206, 213, 219], "seed": 71, "puffs": 26},
        {"y": 0.90, "height_px": 160, "alpha": 0.34, "depth": 1.0, "drift_x_px": -220.0, "drift_y_px": 3.0,
         "tint_bgr": [200, 208, 214], "seed": 72, "puffs": 24},
    ],
    "particles": {"count": 80},
}

for name, cfg in [("b09c", b09c), ("b10", b10)]:
    p = shots / f"{name}.config.json"
    p.write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")
    print("wrote", p)
