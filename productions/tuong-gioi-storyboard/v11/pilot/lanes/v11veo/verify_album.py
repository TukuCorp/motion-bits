"""Verify TG review album contains the 24 v11veo files: scroll inner containers, collect labels."""
import json, subprocess, time
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
TAKES = HERE.parents[1] / "takes"
ORDER = ["b09", "b10", "b11r", "b07", "b08", "b01", "b02", "b03", "b04", "b05", "b06", "b12"]
FILES = [TAKES / f"{b}.mp4" for b in ORDER] + [HERE / f"strip_{b}.png" for b in ORDER] + [HERE.parents[1] / "frames" / "b02_start.png"]
ALBUM = "https://photos.google.com/u/1/album/AF1QipPsji3IJKB2jcpv0DUYAV2met9T5ER24UjzzyBK"


def ts_of(p):
    dt = datetime.fromtimestamp(p.stat().st_mtime)
    return f"{dt.day} {dt.strftime('%b %Y, %H:%M:%S')}"


def run(args, timeout=120):
    p = subprocess.run(["browse", *args], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
    if p.returncode != 0:
        raise RuntimeError(f"browse {' '.join(args[:3])} failed: {(p.stderr or p.stdout).strip()[:300]}")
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


tab = run_json(["tabs", "--action", "new", "--browser", "helium", "--url", ALBUM])["tab"]
try:
    run_json(["navigate", "--tab", str(tab), "--url", ALBUM, "--waitUntil", "settle"], 90)
    run(["wait_for", "--tab", str(tab), "--ms", "2500"], 60)
    labels, seen = [], set()
    # Incremental half-viewport paging from the top (jump-to-bottom skips the
    # middle of the virtual list; see debug_picker.py lesson).
    ev(tab, "() => { document.querySelectorAll('*').forEach(el=>{ if(el.scrollHeight>el.clientHeight+50) el.scrollTop=0; }); window.scrollTo(0,0); return 1; }")
    run(["wait_for", "--tab", str(tab), "--ms", "1000"], 60)
    for i in range(60):
        cur = ev(tab, "() => [...document.querySelectorAll('a')].filter(x=>(x.getAttribute('href')||'').includes('/photo/')).map(x=>x.getAttribute('aria-label')||x.innerText||'')") or []
        new = [l for l in cur if l not in seen]
        for l in new:
            seen.add(l); labels.append(l)
        ev(tab, "() => { let best=null,bh=0; document.querySelectorAll('*').forEach(el=>{ if(el.scrollHeight>el.clientHeight+50 && el.scrollHeight>bh){bh=el.scrollHeight;best=el;} }); if(best) best.scrollTop += best.clientHeight/2; window.scrollBy(0, window.innerHeight/2); return best?best.scrollTop:-1; }")
        run(["wait_for", "--tab", str(tab), "--ms", "900"], 60)
        if i % 10 == 9:
            print(f"round {i}: distinct={len(labels)}", flush=True)
    print("DISTINCT album labels collected:", len(labels))
    missing = []
    for f in FILES:
        if any(ts_of(f) in l for l in labels):
            print("IN ALBUM:", f.name, ts_of(f))
        else:
            print("NOT SEEN:", f.name, ts_of(f)); missing.append(f.name)
    print("missing:", missing)
    run(["screenshot", "--tab", str(tab), "--output", str(HERE / "gphotos_album.png")], 60)
finally:
    for _ in range(3):
        try:
            run(["tabs", "close", "--tab", str(tab)], 30); break
        except RuntimeError:
            time.sleep(2)
