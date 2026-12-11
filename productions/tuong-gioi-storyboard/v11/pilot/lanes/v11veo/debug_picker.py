"""Diagnostic: open TG review album picker, dump checkbox aria-labels + home recent labels."""
import json, re, subprocess, sys, time
from pathlib import Path

LANE = Path(__file__).resolve().parent
ALBUM = "https://photos.google.com/u/1/album/AF1QipPsji3IJKB2jcpv0DUYAV2met9T5ER24UjzzyBK"


def run(args, timeout=120):
    p = subprocess.run(["browse", *args], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
    if p.returncode != 0:
        raise RuntimeError(f"browse {' '.join(args[:3])} failed: {(p.stderr or p.stdout).strip()[:400]}")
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


def wait_ms(tab, ms):
    run(["wait_for", "--tab", str(tab), "--ms", str(ms)], 60)


tab = run_json(["tabs", "--action", "new", "--browser", "helium", "--url", "https://photos.google.com/u/1/"])["tab"]
try:
    print("tab", tab)
    run_json(["navigate", "--tab", str(tab), "--url", ALBUM, "--waitUntil", "settle"], 90)
    wait_ms(tab, 3000)
    labels = ev(tab, "() => [...document.querySelectorAll('a')].filter(x=>(x.getAttribute('href')||'').includes('/photo/')).map(x=>x.getAttribute('aria-label')||x.innerText||'')")
    print("ALBUM items:", len(labels or []))
    for l in (labels or [])[:35]:
        print("ALBUM:", repr(l)[:220])
    # open picker via snapshot label click (Add photos)
    snap = run(["snapshot", "--tab", str(tab), "--maxItems", "300"], 60)
    ref = None
    for line in snap.splitlines():
        if "Add photos" in line and (m := re.search(r"\[ref=(e\d+)\b", line)):
            ref = m.group(1); break
    print("Add photos ref:", ref)
    if ref:
        run(["click", ref, "--tab", str(tab)], 60)
    for _ in range(20):
        n = ev(tab, "() => document.querySelectorAll('[role=dialog] [role=checkbox]').length")
        if n:
            break
        wait_ms(tab, 1000)
    wait_ms(tab, 3000)
    boxes = ev(tab, "() => [...document.querySelectorAll('[role=dialog] [role=checkbox]')].map(c=>c.getAttribute('aria-label')||'')")
    print("PICKER checkboxes:", len(boxes or []))
    for b in (boxes or [])[:60]:
        print("PICKER:", repr(b)[:260])
    (LANE / "debug_picker_labels.json").write_text(json.dumps({"album": labels, "picker": boxes}, indent=1, ensure_ascii=False), encoding="utf-8")
    run(["pressed", "Escape", "--tab", str(tab)], 30) if False else None
finally:
    for _ in range(3):
        try:
            run(["tabs", "close", "--tab", str(tab)], 30); break
        except RuntimeError:
            time.sleep(2)
print("done")
