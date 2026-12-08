import json, subprocess, sys
from pathlib import Path
SB = Path(__file__).resolve().parents[3]
tmp = SB / "runs/_tmp/v5"
cfg = {
    "root_rel_to_config": str(tmp.relative_to(SB / "runs/ink/shots")) if False else "../../..",
    "panel": "panels/ink/b03.png", "width": 480, "height": 270, "fps": 30,
    "duration": 1.0, "seed": 3, "vignette": 0.16,
    "parallax": {"dx_px": 0.0, "dy_px": 0.0},
    "camera": {"zoom0": 1.1, "zoom1": 1.1, "center0": [0.5, 0.5], "center1": [0.5, 0.5]},
    "poses": [{"img": "panels/ink/poses/b03_p1.png", "hold_frames": 15, "blend": "dissolve", "blend_frames": 5}],
    "panel_hold_frames": 15,
    "warps": [{"mask": [[0, 0.55], [1, 0.55], [1, 1], [0, 1]], "kind": "wave",
               "amp_px": 6, "hz": 0.8, "feather_px": 10}],
    "bleed": {"to": "panels/ink/b04.png", "start": 0.8, "dur": 0.2, "seed": 5},
    "particles": {"count": 20},
}
# root_rel_to_config is relative to the config dir; put config in runs/ink/shots-style depth via tmp link:
# simpler: write config under runs/_tmp/v5 with root_rel = ../../.. (v5 -> _tmp -> runs -> storyboard)
cfg["root_rel_to_config"] = "../../.."
cfgp = tmp / "smoke.config.json"
cfgp.write_text(json.dumps(cfg), encoding="utf-8")
out = tmp / "smoke.mp4"
r = subprocess.run([sys.executable, "-X", "utf8", str(SB / "runs/ink/tools/build_anim.py"),
                    "--config", str(cfgp), "--out", str(out),
                    "--keyframes", str(tmp), "--keyframe-prefix", "smoke",
                    "--strip", str(tmp / "smoke_strip.png")], capture_output=True, text=True, encoding="utf-8")
print(r.stdout[-1500:]); print(r.stderr[-1500:]); print("rc", r.returncode)
r2 = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                     "-show_entries", "stream=width,height,nb_frames", "-of", "default=noprint_wrappers=1", str(out)],
                    capture_output=True, text=True, encoding="utf-8")
print(r2.stdout, r2.stderr)
