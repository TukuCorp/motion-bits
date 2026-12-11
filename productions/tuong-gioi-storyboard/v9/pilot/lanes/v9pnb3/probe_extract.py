import subprocess, sys
from pathlib import Path
lane = Path(__file__).resolve().parent
exe = str(Path.home() / ".local/bin/browse.exe")
tab = sys.argv[1]
r = subprocess.run([exe, "execute", "--tab", str(tab), "--file", str(lane / "probe_extract.js"), "--timeoutMs", "180000"],
                   capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=240)
out = (r.stdout or "") + (r.stderr or "")
(lane / "editor_probe_extract.txt").write_text(out, encoding="utf-8")
print(out[-9500:])
