import json, math
from pathlib import Path
p = Path("runs/ink/shots/b07.v5.config.json")
cfg = json.loads(p.read_text(encoding="utf-8"))
cx, cy, rx, ry = 0.342, 0.675, 0.087, 0.23
pts = [[round(cx + rx * math.cos(2 * math.pi * i / 24), 4),
        round(cy + ry * math.sin(2 * math.pi * i / 24), 4)] for i in range(24)]
for w in cfg["warps"]:
    if w["kind"] == "rotate":
        w["mask"] = pts
p.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
print("wheel mask", len(pts), "pts")
