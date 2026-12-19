"""Negative self-test for lint_shots.py: each mutation must be caught."""
import copy
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BASE = json.loads((ROOT / "shots.json").read_text(encoding="utf-8"))
LINT = ROOT / "lint_shots.py"


def run(data):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
        p = Path(f.name)
    r = subprocess.run([sys.executable, "-X", "utf8", str(LINT), str(p)], capture_output=True, text=True, encoding="utf-8")
    p.unlink()
    return r.returncode, r.stdout


cases = {}

# 1 bad screen direction flip inside an exchange
d = copy.deepcopy(BASE)
d["shots"][5]["screen_direction"] = "L→R" if d["shots"][5]["screen_direction"] == "R→L" else "R→L"
cases["direction flip in x1"] = d
# 2 gap in timeline
d = copy.deepcopy(BASE)
d["shots"][10]["start"] += 0.5
cases["timeline gap"] = d
# 3 take over 8 s
d = copy.deepcopy(BASE)
d["shots"][10]["dur"] += 2.0
cases["take over 8 s"] = d
# 4 two non-hold shots over 5 s
d = copy.deepcopy(BASE)
d["shots"][0]["dur"] = 6.0
cases["non-hold > 5 s"] = d
# 5 more than 10 takes
d = copy.deepcopy(BASE)
for i, s in enumerate(d["shots"]):
    if s["method"] == "still" or s["method"] == "sakuga":
        s["method"] = "veo"
        s["take"] = f"TX{i}"
cases["more than 10 takes"] = d
# 6 bad method
d = copy.deepcopy(BASE)
d["shots"][0]["method"] = "video"
cases["bad method"] = d
# 7 too few shots
d = copy.deepcopy(BASE)
d["shots"] = d["shots"][:20]
cases["<22 shots"] = d
# 8 more than 3 captions
d = copy.deepcopy(BASE)
for s in d["shots"][:4]:
    s["caption"] = "x"
cases["4 captions"] = d

fails = []
for name, data in cases.items():
    rc, out = run(data)
    ok = rc == 1
    print(("CAUGHT " if ok else "MISSED ") + name + " :: " + out.splitlines()[1] if len(out.splitlines()) > 1 else ("CAUGHT " if ok else "MISSED ") + name)
    if not ok:
        fails.append(name)
rc, out = run(BASE)
print(("PASS base :: " if rc == 0 else "FAIL base :: ") + out.splitlines()[0])
sys.exit(1 if fails or rc != 0 else 0)
