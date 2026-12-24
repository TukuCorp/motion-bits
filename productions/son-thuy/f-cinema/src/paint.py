"""Paint free stills from a job file, in order. python -X utf8 paint.py look.json [job ...]
Job: {"out": path, "refs": [paths], "pic": text, "style": bool}. Paths are relative to f-cinema. Finished files are skipped."""
import json, shutil, subprocess, sys, time
from pathlib import Path
F = Path(__file__).resolve().parents[1]
BAN = Path.home() / ".claude/skills/banana/scripts/banana.py"
def browser_ready(minutes=45):
    """Wait for the paired browser: a busy computer drops the connection for a while."""
    end = time.time() + minutes * 60
    while time.time() < end:
        r = subprocess.run([shutil.which("browse"), "status", "--json"], capture_output=True, text=True, encoding="utf-8")
        if '"connected": true' in r.stdout: return
        time.sleep(20)
    sys.exit("browser not connected for %d minutes" % minutes)
def clear_dead_lock():
    """A killed run leaves its tab lock behind; drop it only if its owner is no longer running."""
    lock = Path.home() / ".banana/tab.lock"
    pid = lock.read_text().strip() if lock.exists() else ""
    if pid.isdigit() and f'"{pid}"' not in subprocess.run(["tasklist", "/FI", f"PID eq {pid}", "/FO", "CSV", "/NH"], capture_output=True, text=True).stdout:
        lock.unlink(); print("cleared dead lock", pid, flush=True)
J = json.loads((F / "src" / sys.argv[1]).read_text(encoding="utf-8")); bad = []
for k in sys.argv[2:] or J["jobs"]:
    j = J["jobs"][k]; out = F / j["out"]; out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        print(k, "exists", flush=True); continue
    refs = [F / r for r in j["refs"]]; miss = [str(r) for r in refs if not r.exists()]
    if miss:
        print(k, "missing refs", miss, flush=True); bad.append(k); continue
    p = out.with_suffix(".txt"); p.write_text(j["pic"] + ("\n" + J["style"] if j.get("style", True) else "") + "\n" + J["tail"], encoding="utf-8")
    for _ in range(3):
        browser_ready(); clear_dead_lock()
        r = subprocess.run([sys.executable, "-X", "utf8", str(BAN), "image", "--prompt", f"@{p}", "--ref", *map(str, refs), "--out", str(out), "--size", "1920x1080", "--project", "son-thuy"], capture_output=True, text=True, encoding="utf-8")
        if out.exists():
            print(k, "ok", flush=True); break
        print(k, "failed", (r.stdout + r.stderr)[-250:].replace("\n", " "), flush=True)
    else:
        bad.append(k)
print("done, failed:", bad, flush=True)
sys.exit(1 if bad else 0)
