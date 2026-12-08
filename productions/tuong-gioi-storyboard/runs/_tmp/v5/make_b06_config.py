import json
from pathlib import Path
src = Path("runs/ink/shots/b06.config.json")
cfg = json.loads(src.read_text(encoding="utf-8"))
cfg["parallax"] = {"dx_px": -24.0, "dy_px": 30.0}
cfg["panel_depth"] = 1.0
cfg["plate"] = {"img": "panels/ink/plates/b06_bg.png", "parallax": 0.4,
                "threshold": 18, "dilate_px": 6, "feather_px": 12}
cfg["warps"] = [
    {"mask": [[0.0, 0.65], [1.0, 0.65], [1.0, 1.0], [0.0, 1.0]],
     "kind": "wave", "amp_px": 8, "hz": 0.8, "waves": 2.0, "pivot": [0.5, 0.65], "feather": 0.03},
    {"mask": [[0.49, 0.40], [0.60, 0.55], [0.55, 0.65], [0.47, 0.55]],
     "exclude": [[[0.40, 0.30], [0.52, 0.30], [0.52, 0.42], [0.40, 0.42]]],
     "kind": "sway", "amp_px": 6, "hz": 0.7, "pivot": [0.54, 0.40], "feather": 0.015},
]
out = Path("runs/ink/shots/b06.v5.config.json")
out.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
print("wrote", out)
