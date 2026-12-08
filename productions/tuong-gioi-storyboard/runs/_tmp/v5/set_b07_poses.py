import json
from pathlib import Path
p = Path("runs/ink/shots/b07.v5.config.json")
cfg = json.loads(p.read_text(encoding="utf-8"))
cfg["poses"] = [
    {"img": "panels/ink/poses/b07_p1.png", "hold_frames": 30, "blend": "smear"},
    {"img": "panels/ink/poses/b07_p2.png", "hold_frames": 76, "blend": "smear"},
]
p.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
print("poses set to p1+p2 (p3/p4 pending from gen_poses)")
