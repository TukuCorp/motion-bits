import re
from pathlib import Path
p = Path(__file__).resolve().parent / "final_checks.txt"
t = p.read_text(encoding="utf-8", errors="replace")
t = re.sub(r"[^\x20-\x7E\n]", "", t)
Path(p.parent / "final_checks.ascii.txt").write_text(t, encoding="ascii", errors="ignore")
print("wrote", len(t))
