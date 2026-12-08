import json
from pathlib import Path
p = Path("runs/ink/shots/b07.v5.config.json")
cfg = json.loads(p.read_text(encoding="utf-8"))
holds = {"b07_p1.png": 24, "b07_p2.png": 24, "b07_p3.png": 58}
for e in cfg["poses"]:
    e["hold_frames"] = holds[Path(e["img"]).name]
p.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
print("holds shifted so keyframes miss smear windows: transitions at 14/38/62, keys at 10/36/60/83/109")
