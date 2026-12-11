"""Winner selection after retake spot-checks:
- b09: keep take 2 (current takes/b09.mp4). Copy strip_b09_t2.png -> strip_b09.png.
- b10: take 2 REJECTED (invented text labels + duplicated spearmen ~1s at full res).
  Restore superseded take 1 to takes/b10.mp4; move rejected t2 into lane as evidence.
  strip_b10.png already is the t1 strip.
"""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
TAKES = HERE.parents[1] / "takes"

# b09 winner t2
shutil.copy2(HERE / "strip_b09_t2.png", HERE / "strip_b09.png")
print("b09 strip_b09.png <- t2 strip; takes/b09.mp4 is t2 (", (TAKES / "b09.mp4").stat().st_size, "bytes)")

# b10 winner t1
t1 = HERE / "b10_superseded_t1_20261212001822.mp4"
dest = TAKES / "b10.mp4"
rejected = HERE / "b10_retake_t2_rejected_textlabels.mp4"
assert t1.exists() and dest.exists()
shutil.move(str(dest), str(rejected))
shutil.move(str(t1), str(dest))
print("b10 restored t1 ->", dest, dest.stat().st_size, "bytes; rejected t2 ->", rejected.name)
print("b10 strip_b10.png is t1 strip:", (HERE / "strip_b10.png").stat().st_size)
