"""Restore b09 take2 as winner (take3 not clearly better); keep rejected t3 in lane."""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
TAKES = HERE.parents[1] / "takes"
cands = sorted(HERE.glob("b09_superseded_t2_*.mp4"))
assert len(cands) == 1, cands
t2 = cands[0]
dest = TAKES / "b09.mp4"
rej = HERE / "b09_retake_t3_rejected.mp4"
shutil.move(str(dest), str(rej))
shutil.move(str(t2), str(dest))
print("restored", t2.name, "-> takes/b09.mp4", dest.stat().st_size)
print("rejected t3 ->", rej.name, rej.stat().st_size)
print("strip_b09.png is t2:", (HERE / "strip_b09.png").stat().st_size)
