import json, re, subprocess, sys, time
from pathlib import Path

ALBUM_URL = "https://photos.google.com/u/1/album/AF1QipPsji3IJKB2jcpv0DUYAV2met9T5ER24UjzzyBK"
LANE = Path(__file__).resolve().parent

def run(args, timeout=120):
    p = subprocess.run(["browse", *args], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
    if p.returncode != 0:
        raise RuntimeError(f"browse failed: {(p.stderr or p.stdout).strip()[:300]}")
    return p.stdout

def run_json(args, timeout=120):
    out = run(args, timeout)
    try:
        return json.loads(out)
    except ValueError:
        return json.loads(out[out.find("{"):])

def ev(tab, expr):
    r = run_json(["eval", "--tab", str(tab), "--expression", expr, "--timeout", "30000"])
    return r.get("value") if isinstance(r, dict) and "value" in r else r

tab = run_json(["tabs", "--action", "new", "--browser", "helium", "--url", ALBUM_URL])["tab"]
try:
    run_json(["navigate", "--tab", str(tab), "--url", ALBUM_URL, "--waitUntil", "settle"], 90)
    run(["wait_for", "--tab", str(tab), "--ms", "3000"], 60)
    seen = set()
    for i in range(12):
        hrefs = ev(tab, "() => [...document.querySelectorAll('a')].filter(x=>(x.getAttribute('href')||'').includes('/photo/')).map(x=>x.getAttribute('href'))") or []
        seen.update(hrefs)
        run(["scroll", "--tab", str(tab), "--to", "bottom"], 60)
        run(["wait_for", "--tab", str(tab), "--ms", "1500"], 60)
    body = ev(tab, "() => document.body.innerText") or ""
    hits = [l for l in body.splitlines() if re.search(r"items|photos|videos", l, re.I)][:8]
    print("distinct photo hrefs after scrolls:", len(seen))
    print("count lines:", hits)
    run(["screenshot", "--tab", str(tab), "--output", str(LANE / "gphotos_album.png")], 60)
    print("screenshot saved")
finally:
    for _ in range(3):
        try:
            run(["tabs", "close", "--tab", str(tab)], 30)
            break
        except RuntimeError:
            time.sleep(2)
