"""Extract spot frames from b09 t1 (superseded) and t2 (current)."""
import shutil, subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
TAKES = HERE.parents[1] / "takes"
OUT = HERE / "b09spot"; OUT.mkdir(exist_ok=True)
srcs = {"t1": HERE / "b09_superseded_t1_20261212001512.mp4", "t2": TAKES / "b09.mp4"}
ff = shutil.which("ffmpeg")
for tag, src in srcs.items():
    for t in [1.0, 3.0, 5.0, 7.6]:
        out = OUT / f"{tag}_{t:.1f}s.png"
        subprocess.run([ff, "-y", "-v", "error", "-ss", str(t), "-i", str(src), "-frames:v", "1", str(out)], check=True)
        print(out)
