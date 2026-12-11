"""Restore b11 pilot take1 (size 7346054) as winner; keep rejected extension t2 in lane."""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
TAKES = HERE.parents[1] / "takes"
cands = [p for p in HERE.glob("b11_superseded_*.mp4") if p.stat().st_size == 7346054]
assert len(cands) == 1, cands
t1 = cands[0]
dest = TAKES / "b11.mp4"
rej = HERE / "b11_retake_t2_rejected.mp4"
shutil.move(str(dest), str(rej))
shutil.move(str(t1), str(dest))
print("restored pilot", t1.name, "-> takes/b11.mp4", dest.stat().st_size)
print("rejected ext t2 ->", rej.name, rej.stat().st_size)
