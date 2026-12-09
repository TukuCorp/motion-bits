import json, re, subprocess
from pathlib import Path
exe = str(Path.home() / ".local/bin/browse.exe")
jobp = Path("C:/Users/tukum/AppData/Local/Temp/flow_job.json")
r = subprocess.run([exe, "tabs", "--action", "new", "--browser", "helium",
                    "--url", "https://flow.google.com/u/1/"],
                   capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
out = (r.stdout or "") + (r.stderr or "")
print(out[-800:])
m = re.search(r'"tab"\s*:\s*"?(\d+)"?', out)
tab = m.group(1)
try:
    jobp.write_text(json.dumps({"step": "balance", "id": "v5flow2-final-check"}), encoding="utf-8")
    r = subprocess.run([exe, "execute", "--tab", tab, "--file",
                        "C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/runs/tools/flow_drive.js",
                        "--timeoutMs", "90000"], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=180)
    print(((r.stdout or "") + (r.stderr or ""))[-2000:])
finally:
    subprocess.run([exe, "tabs", "--action", "close", "--tab", tab],
                   capture_output=True, text=True, timeout=60)
    print("tab closed")
