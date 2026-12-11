"""Final verification: every take ffprobe 1280x720 ~8s, strip exists, sizes, credits seed."""
import json, shutil, subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
TAKES = HERE.parents[1] / "takes"
ORDER = ["b09", "b10", "b11r", "b07", "b08", "b01", "b02", "b03", "b04", "b05", "b06", "b12", "b11"]
ok_all = True
for b in ORDER:
    mp4 = TAKES / f"{b}.mp4"
    strip = HERE / f"strip_{b}.png"
    if not mp4.exists():
        print(b, "MISSING take"); ok_all = False; continue
    r = subprocess.run([shutil.which("ffprobe"), "-v", "error", "-show_entries",
                        "format=duration,size:stream=codec_name,width,height,nb_frames", "-of", "json", str(mp4)],
                       capture_output=True, text=True, timeout=60)
    d = json.loads(r.stdout)
    v = [s for s in d["streams"] if s.get("width")][0]
    dur = float(d["format"]["duration"])
    good = (v["width"] == 1280 and v["height"] == 720 and 7.5 <= dur <= 8.5 and mp4.stat().st_size <= 50 * 1024 * 1024)
    ok_all = ok_all and good and strip.exists()
    print(f"{b}: {v['codec_name']} {v['width']}x{v['height']} frames={v.get('nb_frames')} dur={dur:.3f} size={mp4.stat().st_size} strip={'Y' if strip.exists() else 'N'} {'OK' if good else 'BAD'}")
print("running_spent:", (HERE / "running_spent.txt").read_text().strip())
print("ALL_OK" if ok_all else "PROBLEMS")
