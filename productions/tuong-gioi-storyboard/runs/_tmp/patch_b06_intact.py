import json

p = "runs/ink/shots/b06.config.json"
c = json.load(open(p, encoding="utf-8"))

# Amendment (judge r2): panel intact as ONE layer — no cutouts, no plate.
c["intact_panel"] = True
c["panel_depth"] = 0.5
c["layers"] = []  # ignored in intact mode; cutout method retired
for k in ["plate_blur_sigma", "plate_dilate_px",
          "mask_priority_subtract", "mask_subtract_dilate_px"]:
    c.pop(k, None)

# Keep iter-2 crane + eye ignite exactly; slightly more foreground mist drift.
assert c["camera"] == {"zoom0": 1.55, "zoom1": 1.15,
                       "center0": [0.37, 0.665], "center1": [0.49, 0.555]}, c["camera"]
for md in c["mist_layers"]:
    if abs(md["y"] - 0.67) < 0.01:
        md["drift_x_px"] = 300.0
    if abs(md["y"] - 0.87) < 0.01:
        md["drift_x_px"] = -320.0
        md["alpha"] = 0.48

json.dump(c, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("b06 config -> intact panel; crane/eyes unchanged; fore mist drift -320")
