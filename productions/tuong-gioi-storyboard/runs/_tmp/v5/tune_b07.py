import json
from pathlib import Path
p = Path("runs/ink/shots/b07.v5.config.json")
cfg = json.loads(p.read_text(encoding="utf-8"))
cfg["poses"] = [
    {"img": "panels/ink/poses/b07_p1.png", "hold_frames": 22, "blend": "smear"},
    {"img": "panels/ink/poses/b07_p2.png", "hold_frames": 22, "blend": "smear"},
    {"img": "panels/ink/poses/b07_p3.png", "hold_frames": 62, "blend": "smear"},
]
for w in cfg["warps"]:
    k = w["kind"]
    if k == "rotate":
        w["amp_deg"] = 3.0; w["hz"] = 0.55
    elif w["mask"][0][0] == 0.52:  # chain region wave
        w["amp_px"] = 7; w["hz"] = 1.1
    elif w["mask"][0][1] == 0.1:  # tarp wave
        w["amp_px"] = 8; w["hz"] = 0.9
    elif w["mask"][0][1] == 0.72:  # ground dust wave
        w["amp_px"] = 7
    elif k == "sway":
        w["amp_px"] = 6
p.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
print("tuned")
