"""Upload final winner takes + strips to TG review via stock gphotos_upload.py.
Writes full output to upload_review.log in this lane; prints tail + rc.
Usage: python -X utf8 upload_review.py [--only idx,idx...]  (indices into 24-file list)
"""
import subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TAKES = HERE.parents[1] / "takes"
ORDER = ["b09", "b10", "b11r", "b07", "b08", "b01", "b02", "b03", "b04", "b05", "b06", "b12"]
FILES = [TAKES / f"{b}.mp4" for b in ORDER] + [HERE / f"strip_{b}.png" for b in ORDER]
idx = None
if len(sys.argv) > 1 and sys.argv[1] == "--only":
    idx = [int(x) for x in sys.argv[2].split(",") if x.strip() != ""]
    FILES = [FILES[i] for i in idx]
for f in FILES:
    assert f.exists() and f.stat().st_size <= 50 * 1024 * 1024, f
SCRIPT = HERE.parents[3] / "review" / "gphotos_upload.py"
assert SCRIPT.exists(), SCRIPT
cmd = [sys.executable, "-X", "utf8", str(SCRIPT), "--album", "TG review",
       "--screenshot", str(HERE / "gphotos_album.png")] + [str(f) for f in FILES]
print("CMD files:", len(FILES), flush=True)
r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=3600)
out = (r.stdout or "") + (r.stderr or "")
(HERE / "upload_review.log").write_text(out, encoding="utf-8")
print(out[-8000:], flush=True)
print("RC", r.returncode, flush=True)
sys.exit(r.returncode)
