"""Paint one free still per previs shot. python -X utf8 keys.py [shot ...]  (keys.json holds the frame time and the picture text; existing stills are skipped)"""
import json, subprocess, sys
from pathlib import Path
F = Path(__file__).resolve().parents[1]
BAN = Path.home() / ".claude/skills/banana/scripts/banana.py"
J = json.loads((F / "src/keys.json").read_text(encoding="utf-8"))
K = F / "keys"; K.mkdir(exist_ok=True)
for k in sys.argv[1:] or J["shots"]:
    s = J["shots"][k]; out = K / f"{k}.png"
    if out.exists():
        print(k, "exists", flush=True); continue
    src = K / f"{k}.src.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s["t"]), "-i", str(F / f"previs/out/{k[:3]}.mp4"), "-frames:v", "1", str(src)], check=True)
    p = K / f"{k}.txt"; p.write_text(J["head"] + "\n" + s["pic"] + "\n" + J["look"], encoding="utf-8")
    refs = [src] + [F / "look" / n for n in ("sheet-son-crop.png", "sheet-thuy.png", "A-face.png")]
    for attempt in range(2):
        r = subprocess.run([sys.executable, "-X", "utf8", str(BAN), "image", "--prompt", f"@{p}", "--ref", *map(str, refs), "--out", str(out), "--size", "1920x1080", "--project", "son-thuy"], capture_output=True, text=True, encoding="utf-8")
        if out.exists():
            print(k, "ok", flush=True); break
        print(k, "failed", (r.stdout + r.stderr)[-250:].replace("\n", " "), flush=True)
print("done", flush=True)
