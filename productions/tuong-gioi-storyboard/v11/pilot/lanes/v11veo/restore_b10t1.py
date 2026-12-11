"""Restore b10 winner take1 (size 6502910) from lane superseded file; keep rejected t3 in lane."""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
TAKES = HERE.parents[1] / "takes"
cands = [p for p in HERE.glob("b10_superseded_*.mp4") if p.stat().st_size == 6502910]
assert len(cands) == 1, cands
t1 = cands[0]
dest = TAKES / "b10.mp4"
rej = HERE / "b10_retake_t3_rejected.mp4"
shutil.move(str(dest), str(rej))
shutil.move(str(t1), str(dest))
print("restored", t1.name, "-> takes/b10.mp4", dest.stat().st_size)
print("rejected t3 ->", rej.name, rej.stat().st_size)
print("strip_b10.png is t1:", (HERE / "strip_b10.png").stat().st_size)
