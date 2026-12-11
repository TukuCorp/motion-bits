"""Map upload log + file timestamps; list per-file outcomes recorded by stock script."""
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
TAKES = HERE.parents[1] / "takes"
ORDER = ["b09", "b10", "b11r", "b07", "b08", "b01", "b02", "b03", "b04", "b05", "b06", "b12"]
FILES = [TAKES / f"{b}.mp4" for b in ORDER] + [HERE / f"strip_{b}.png" for b in ORDER]
for i, f in enumerate(FILES):
    dt = datetime.fromtimestamp(f.stat().st_mtime)
    print(i, f.name, f"{dt.day} {dt.strftime('%b %Y, %H:%M:%S')}", f.stat().st_size)
print("\n--- upload_review.log ---")
print((HERE / "upload_review.log").read_text(encoding="utf-8", errors="replace"))
