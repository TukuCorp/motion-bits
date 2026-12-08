import json, subprocess, sys
from pathlib import Path
import cv2
import numpy as np
SB = Path("C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard")
tmp = SB / "runs/_tmp/v5"
im = cv2.imread(str(SB / "panels/ink/b06.png"))
small = cv2.resize(im, (480, 270))
cv2.imwrite(str(tmp / "fake_plate_dark.png"), cv2.convertScaleAbs(small, alpha=0.85))
cv2.imwrite(str(tmp / "fake_plate_black.png"), np.zeros_like(small))
for name, plate in (("dark", "fake_plate_dark.png"), ("black", "fake_plate_black.png")):
    cfg = {
        "root_rel_to_config": "../../..",
        "panel": "panels/ink/b06.png", "width": 480, "height": 270, "fps": 30,
        "duration": 0.5, "seed": 6, "vignette": 0.16,
        "parallax": {"dx_px": -24.0, "dy_px": 30.0},
        "camera": {"zoom0": 1.3, "zoom1": 1.15, "center0": [0.42, 0.6], "center1": [0.49, 0.555]},
        "plate": {"img": f"runs/_tmp/v5/{plate}", "parallax": 0.4,
                  "threshold": 18, "dilate_px": 6, "feather_px": 12},
        "warps": [{"mask": [[0, 0.7], [1, 0.7], [1, 1], [0, 1]], "kind": "wave",
                   "amp_px": 4, "hz": 0.9, "feather_px": 8}],
    }
    cfgp = tmp / f"smoke_plate_{name}.json"
    cfgp.write_text(json.dumps(cfg), encoding="utf-8")
    out = tmp / f"smoke_plate_{name}.mp4"
    r = subprocess.run([sys.executable, "-X", "utf8", str(SB / "runs/ink/tools/build_anim.py"),
                        "--config", str(cfgp), "--out", str(out)],
                       capture_output=True, text=True, encoding="utf-8")
    print(name, "rc", r.returncode, r.stdout.strip().splitlines()[-1:] , r.stderr[-300:])
