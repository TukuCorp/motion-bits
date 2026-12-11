"""List v11keys NB driver steps/functions (read-only)."""
import re
from pathlib import Path

lane = Path(__file__).resolve().parent.parent / "v11keys"
t = (lane / "run_nb3.py").read_text(encoding="utf-8")
print("run_nb3 defs:", re.findall(r"def (\w+)", t))
for line in t.splitlines():
    if "step(" in line or "download_gen" in line or "wait_gen" in line or "edit_" in line:
        print("PY:", line.strip()[:200])
j = (lane / "nb3_drive.js").read_text(encoding="utf-8")
print("JS steps:", sorted(set(re.findall(r'step === "(\w+)"', j))))
for m in re.finditer(r'quota_choose.{0,80}', j):
    print("JSQUOTA:", m.group(0)[:200])
    break
