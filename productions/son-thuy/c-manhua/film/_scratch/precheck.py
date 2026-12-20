import json
import subprocess
import sys
from pathlib import Path

F = Path(__file__).resolve().parent.parent
out = []
r = subprocess.run([sys.executable, "-X", "utf8", str(F / "lint_film.py"), "--no-files"], capture_output=True, text=True, encoding="utf-8", errors="replace")
out.append("lint --no-files rc=%d" % r.returncode)
out.append("\n".join(r.stdout.splitlines()[-4:]))
r = subprocess.run([sys.executable, "-X", "utf8", str(F / "test_lint_film.py")], capture_output=True, text=True, encoding="utf-8", errors="replace")
out.append("selftest rc=%d %s" % (r.returncode, r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-200:]))
r = subprocess.run([sys.executable, "-X", "utf8", r"C:/Users/tukum/.claude/skills/banana/scripts/banana.py", "ledger"], capture_output=True, text=True, encoding="utf-8", errors="replace")
out.append("ledger " + r.stdout.strip())
rows = [json.loads(x) for x in Path.home().joinpath(".banana/ledger.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
mine = [x for x in rows if "c-manhua" in str(x.get("out", "")) and x.get("kind") in ("video", "music", "image")]
out.append("ledger rows for lane c-manhua: " + ", ".join(f"{x['time']} {x['kind']} {x.get('credits', 0)}c {Path(str(x.get('out'))).name}" for x in mine))
for p in sorted((F / "music").iterdir()):
    out.append(f"music: {p.name} {p.stat().st_size}")
(F / "_scratch" / "precheck.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("ok")
