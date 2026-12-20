import subprocess
import sys
from pathlib import Path

F = Path(__file__).resolve().parent.parent
out = []
for tag, extra in (("no-files", ["--no-files"]), ("with-files", [])):
    r = subprocess.run([sys.executable, "-X", "utf8", str(F / "lint_film.py"), *extra], capture_output=True, text=True, encoding="utf-8", errors="replace")
    lines = r.stdout.splitlines()
    out.append(f"== lint {tag} rc={r.returncode}")
    out += [l for l in lines if l.startswith(("LINT", "  ["))][:40]
    out += lines[-4:-1] if tag == "no-files" else []
(F / "_scratch" / "lint_v3.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
