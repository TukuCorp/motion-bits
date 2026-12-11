import pathlib, json, subprocess, sys
import cv2
import numpy as np

root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits")
frames = root / "productions/tuong-gioi-storyboard/v9/pilot/frames"
lane = root / "productions/tuong-gioi-storyboard/v9/pilot/lanes/v9pnb3"
expected = ["b05_start", "b05_end", "b10_start", "b10_end", "b01_bg", "b01_linh", "b01_linh_edge200"]
for n in expected:
    p = frames / f"{n}.png"
    im = cv2.imdecode(np.fromfile(str(p), dtype=np.uint8), cv2.IMREAD_UNCHANGED) if p.exists() else None
    print(n, "exists" if p.exists() else "MISSING", list(im.shape) if im is not None else None)
print("extra frames:", sorted(p.name for p in frames.glob("*") if p.stem not in expected))
print("--- pose_check ---")
for s in ["b05", "b10"]:
    r = subprocess.run([sys.executable, "-X", "utf8", str(root / "productions/tuong-gioi-storyboard/runs/tools/pose_check.py"),
                        str(frames / f"{s}_start.png"), str(frames / f"{s}_end.png")],
                       capture_output=True, text=True, encoding="utf-8")
    print(r.stdout.strip() or r.stderr.strip(), "exit", r.returncode)
lines = (lane / "run_log.jsonl").read_text(encoding="utf-8").strip().splitlines()
gens = 0
for ln in lines:
    try:
        o = json.loads(ln)
        is_gen = o.get("outcome") == "ok"
        gens += 1 if is_gen else 0
        print(o.get("ts"), o.get("name"), o.get("outcome"), "freeSeen=", (o.get("wait") or {}).get("freeSeen"), "cost=", (o.get("wait") or {}).get("creditCost"))
    except Exception as e:
        print("parse err", e)
print("run_log lines:", len(lines), "NB3 generations (outcome=ok):", gens)
print("lane retries:", sorted(p.name for p in lane.glob("*_v*.png")))
print("balance_log:", (lane / "balance_log.jsonl").read_text(encoding="utf-8"))
