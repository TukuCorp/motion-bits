"""Upload extension winner files (b02 t2 take+strip + fixed b02_start frame) via stock script."""
import subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TAKES = HERE.parents[1] / "takes"
FRAMES = HERE.parents[1] / "frames"
FILES = [TAKES / "b02.mp4", HERE / "strip_b02.png", FRAMES / "b02_start.png"]
for f in FILES:
    assert f.exists() and f.stat().st_size <= 50 * 1024 * 1024, f
    print(f, f.stat().st_size)
SCRIPT = HERE.parents[3] / "review" / "gphotos_upload.py"
assert SCRIPT.exists(), SCRIPT
cmd = [sys.executable, "-X", "utf8", str(SCRIPT), "--album", "TG review",
       "--screenshot", str(HERE / "gphotos_album.png")] + [str(f) for f in FILES]
r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=1800)
out = (r.stdout or "") + (r.stderr or "")
(HERE / "upload_new.log").write_text(out, encoding="utf-8")
print(out[-9000:], flush=True)
print("RC", r.returncode, flush=True)
sys.exit(r.returncode)
