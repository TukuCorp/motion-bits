import json, pathlib, re, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import run_nb3

LANE = pathlib.Path(__file__).resolve().parent
EXE = str(pathlib.Path.home() / ".local/bin/browse.exe")
URL = sys.argv[1] if len(sys.argv) > 1 else "https://flow.google.com/u/1/project/fd61fdb8-a56e-4509-9441-35aab2e5bc78"

def cli(args, timeout=120):
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
    return r.returncode, (r.stdout or "") + (r.stderr or "")

rc, out = cli([EXE, "tabs", "--action", "new", "--browser", "helium", "--url", URL], timeout=120)
print("OPEN rc", rc, out[-800:], flush=True)
m = re.search(r'"(?:tab|id)"\s*:\s*"?(\d{5,})', out) or re.search(r'\b(\d{9,})\b', out) or re.search(r'\b(\d{5,})\b', out)
tab = m.group(1)
try:
    res = run_nb3.step(tab, "quota_snapshot", 180000, projectUrl=URL)
    (LANE / "quota_snapshot.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    snap = str(res.get("snap", ""))
    for kw in ["24-hour", "Nano Banana 2", "remaining", "radio", "Generate 1 image"]:
        for line in snap.splitlines():
            if kw.lower() in line.lower():
                print("HIT:", line.strip()[:300], flush=True)
    print("TEXT_TAIL:", str(res.get("text", ""))[-1800:], flush=True)
finally:
    rc2, out2 = cli([EXE, "tabs", "--action", "close", "--tab", str(tab)], timeout=60)
    print("CLOSE rc", rc2, out2[-300:], flush=True)
