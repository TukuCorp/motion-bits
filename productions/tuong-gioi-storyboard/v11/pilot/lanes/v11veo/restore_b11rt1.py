"""Restore b11r winner take1 (size 7734621); keep rejected extension t2 in lane."""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
TAKES = HERE.parents[1] / "takes"
cands = [p for p in HERE.glob("b11r_superseded_*.mp4") if p.stat().st_size == 7734621]
assert len(cands) == 1, cands
t1 = cands[0]
dest = TAKES / "b11r.mp4"
rej = HERE / "b11r_retake_t2_rejected.mp4"
shutil.move(str(dest), str(rej))
shutil.move(str(t1), str(dest))
print("restored", t1.name, "-> takes/b11r.mp4", dest.stat().st_size)
print("rejected t2 ->", rej.name, rej.stat().st_size)
print("strip_b11r.png is t1:", (HERE / "strip_b11r.png").stat().st_size)
