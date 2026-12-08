import json

p = "runs/ink/shots/b06.config.json"
c = json.load(open(p, encoding="utf-8"))

# --- crane-up camera: start tight/low on Linh+shore, feet in frame ---
c["camera"] = {"zoom0": 1.55, "zoom1": 1.15,
               "center0": [0.37, 0.665], "center1": [0.49, 0.555]}
# --- seam rule: tiny parallax so no seam can open across a face ---
c["parallax"] = {"dx_px": -12.0, "dy_px": 14.0}
c["plate_blur_sigma"] = 4.0
c["plate_dilate_px"] = 45
c["mask_priority_subtract"] = True
c["mask_subtract_dilate_px"] = 12

for layer in c["layers"]:
    if layer["name"] == "far_left_turtle":
        layer["feather_px"] = 9
    elif layer["name"] == "far_right_turtle":
        layer["feather_px"] = 8
        # snout tip (panel ~0.732, 0.42) fully inside; edge runs in the
        # mist below-left of the snout, never through the face
        layer["polygons"][0] = [[0.718, 0.415], [0.762, 0.392], [0.815, 0.28],
                                [0.875, 0.238], [0.955, 0.242], [1.0, 0.275],
                                [1.0, 0.52], [0.955, 0.60], [0.875, 0.615],
                                [0.815, 0.575], [0.795, 0.50], [0.725, 0.455]]
    elif layer["name"] == "hero_elder":
        layer["feather_px"] = 8
        # left rim of shell fully inside (edge in mist at x~0.325);
        # right edge follows the mist gap (~0.71) so it never claims
        # the right elder's snout
        layer["polygons"][0] = [[0.495, 0.0], [0.635, 0.015], [0.735, 0.075],
                                [0.815, 0.175], [0.848, 0.265], [0.79, 0.298],
                                [0.735, 0.278], [0.718, 0.38], [0.712, 0.48],
                                [0.735, 0.555], [0.693, 0.633], [0.60, 0.638],
                                [0.52, 0.588], [0.468, 0.52], [0.40, 0.45],
                                [0.36, 0.43], [0.325, 0.40], [0.325, 0.36],
                                [0.35, 0.285], [0.39, 0.18], [0.43, 0.115]]

# --- mist: drop the face-height band; add two drifting puff layers ---
c["mist_bands"] = [
    {"y": 0.62, "height_px": 260, "alpha": 0.20, "depth": 0.75,
     "drift_x_px": 70.0, "drift_y_px": -8.0},
    {"y": 0.80, "height_px": 200, "alpha": 0.15, "depth": 0.9,
     "drift_x_px": 50.0, "drift_y_px": 0.0},
]
c["mist_layers"] = [
    {"y": 0.64, "height_px": 170, "alpha": 0.40, "depth": 0.8,
     "drift_x_px": 250.0, "drift_y_px": -6.0, "tint_bgr": [214, 220, 224],
     "seed": 21, "puffs": 26},
    {"y": 0.85, "height_px": 150, "alpha": 0.45, "depth": 1.0,
     "drift_x_px": -220.0, "drift_y_px": 4.0, "tint_bgr": [205, 212, 218],
     "seed": 33, "puffs": 24},
]

# --- eyes: dim at start (mute panel-bright teal), ignite with halo ---
eyes = [
    # x, y, radius, depth, ignite window, peak
    (0.485, 0.350, 44, 0.58, (0.25, 0.62), 1.0),
    (0.407, 0.354, 34, 0.58, (0.25, 0.62), 1.0),
    (0.238, 0.397, 34, 0.35, (0.55, 0.88), 0.95),
    (0.771, 0.426, 36, 0.40, (0.55, 0.88), 0.95),
]
c["eye_glows"] = []
for (x, y, r, depth, (a, b), peak) in eyes:
    c["eye_glows"].append({
        "x": x, "y": y, "radius_px": r, "depth": depth,
        "color_bgr": [175, 205, 55], "core_color_bgr": [235, 255, 165],
        "base_alpha": 0.08, "peak_alpha": peak, "dim_alpha": 0.62,
        "halo_scale": 2.4, "halo_alpha": 0.5,
        "ignite_start": a, "ignite_end": b})

c["accent_glow"]["start"] = 0.4
c["accent_glow"]["end"] = 0.85

json.dump(c, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("b06 config patched for fix round")
