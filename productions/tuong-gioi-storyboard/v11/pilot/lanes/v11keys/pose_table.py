import subprocess, sys, pathlib
frames = pathlib.Path("C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/v11/pilot/frames")
beats = ["b01","b02","b03","b04","b05","b06","b07","b08","b09","b10","b11","b11r","b12"]
for b in beats:
    s = frames / f"{b}_start.png"
    e = frames / f"{b}_end.png"
    r = subprocess.run([sys.executable, "-X", "utf8", "C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/runs/tools/pose_check.py", str(s), str(e)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(f"{b}: {r.stdout.strip()} (exit {r.returncode})", flush=True)
