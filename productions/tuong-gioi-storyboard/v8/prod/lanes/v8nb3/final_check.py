import pathlib, json, subprocess, sys
import cv2
root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits")
frames = root/"productions/tuong-gioi-storyboard/v8/prod/frames"
lane = root/"productions/tuong-gioi-storyboard/v8/prod/lanes/v8nb3"
expected = ["s01_start","s01_end","s04_start","s04_end","s06_start","s06_end","s07_start","s07_end","s08_start","s08_end","s09a_start","s09a_end","s09b_start","s09b_end","s10_start"]
for n in expected:
    p = frames/f"{n}.png"; im = cv2.imread(str(p))
    print(n, "exists" if p.exists() else "MISSING", list(im.shape) if im is not None else None)
print("extra frames:", sorted(p.name for p in frames.glob("*") if p.stem not in expected))
print("--- pose_check ---")
for s in ["s01","s04","s06","s07","s08","s09a","s09b"]:
    r = subprocess.run([sys.executable,"-X","utf8",str(root/"productions/tuong-gioi-storyboard/runs/tools/pose_check.py"),str(frames/f"{s}_start.png"),str(frames/f"{s}_end.png")],capture_output=True,text=True,encoding="utf-8")
    print(r.stdout.strip() or r.stderr.strip(), "exit", r.returncode)
lines = (lane/"run_log.jsonl").read_text(encoding="utf-8").strip().splitlines()
print("run_log lines (NB3 invocations):", len(lines))
for ln in lines:
    try:
        o=json.loads(ln); print(o.get("ts"), o.get("name"), o.get("outcome"), "freeSeen=", (o.get("wait") or {}).get("freeSeen"), "cost=", (o.get("wait") or {}).get("creditCost"))
    except Exception as e: print("parse err", e)
print("lane retries:", sorted(p.name for p in lane.glob("*_v*.png")))
print("balance_log:", (lane/"balance_log.jsonl").read_text(encoding="utf-8"))
