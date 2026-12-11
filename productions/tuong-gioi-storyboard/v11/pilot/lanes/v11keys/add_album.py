import json, re, subprocess, sys, time
from datetime import datetime
from pathlib import Path

ALBUM_URL = "https://photos.google.com/u/1/album/AF1QipPsji3IJKB2jcpv0DUYAV2met9T5ER24UjzzyBK"
LANE = Path(__file__).resolve().parent
FRAMES = LANE.parents[1] / "frames"
BEATS = ["b01","b02","b03","b04","b05","b06","b07","b08","b09","b10","b11","b11r","b12"]
FILES = []
for b in BEATS:
    FILES.append(FRAMES / f"{b}_start.png")
    FILES.append(FRAMES / f"{b}_end.png")
FILES.append(FRAMES / "b13_plate.png")
FILES.append(LANE / "contact.png")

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

def snap(tab, find=None):
    return run(["snapshot", "--tab", str(tab), "--maxItems", "300"] + (["--find", find] if find else []), 60)

def ref_for(text, label):
    return next((m.group(1) for line in text.splitlines() if label in line and (m := re.search(r"\[ref=(e\d+)\b", line))), None)

def wait_ms(tab, ms):
    run(["wait_for", "--tab", str(tab), "--ms", str(ms)], 60)

def click_label(tab, label):
    for _ in range(15):
        if (ref := ref_for(snap(tab, label), label)):
            break
        wait_ms(tab, 1000)
    else:
        raise RuntimeError(f"no element labelled {label!r}")
    run(["click", ref, "--tab", str(tab)], 60)

def ts_of(path):
    dt = datetime.fromtimestamp(path.stat().st_mtime)
    return f"{dt.day} {dt.strftime('%b %Y, %H:%M:%S')}"

def checkbox_state(tab, ts):
    return ev(tab, "() => { const c=[...document.querySelectorAll('[role=dialog] [role=checkbox]')]"
              f".find(el=>(el.getAttribute('aria-label')||'').includes({json.dumps(ts)})); "
              "return c?c.getAttribute('aria-checked'):null; }")

def click_checkbox(tab, ts):
    return ev(tab, "() => { const c=[...document.querySelectorAll('[role=dialog] [role=checkbox]')]"
              f".find(el=>(el.getAttribute('aria-label')||'').includes({json.dumps(ts)})); "
              "if(!c) return 'notfound'; c.scrollIntoView({block:'center'}); c.click(); return 'clicked'; }")

def scroll_picker(tab):
    ev(tab, "() => { const d=document.querySelector('[role=dialog]'); if(!d) return -1; const sc=[d,...d.querySelectorAll('*')].find(el=>el.scrollHeight>el.clientHeight+50); if(sc) sc.scrollTop+=sc.clientHeight; return sc?sc.scrollTop:-1; }")
    wait_ms(tab, 1200)

def album_labels(tab):
    return ev(tab, "() => [...document.querySelectorAll('a')].filter(x=>(x.getAttribute('href')||'').includes('/photo/')).map(x=>x.getAttribute('aria-label')||x.innerText||'')") or []

def main():
    tab = run_json(["tabs", "--action", "new", "--browser", "helium", "--url", "https://photos.google.com/u/1/"])["tab"]
    try:
        run_json(["navigate", "--tab", str(tab), "--url", ALBUM_URL, "--waitUntil", "settle"], 90)
        wait_ms(tab, 2500)
        labels = album_labels(tab)
        print(f"album items before: {len(labels)}", flush=True)
        todo = [f for f in FILES if not any(ts_of(f) in l for l in labels)]
        print(f"to add: {len(todo)} of {len(FILES)}", flush=True)
        if todo:
            try:
                click_label(tab, "Add photos")
            except RuntimeError:
                click_label(tab, "Select photos")
            for _ in range(30):
                if ev(tab, "() => !!document.querySelector('[role=dialog]')"):
                    break
                wait_ms(tab, 1000)
            for _ in range(30):
                if ev(tab, "() => document.querySelectorAll('[role=dialog] [role=checkbox]').length"):
                    break
                wait_ms(tab, 1000)
            added, missing = [], []
            for f in todo:
                ts = ts_of(f)
                state = None
                for _ in range(30):
                    state = checkbox_state(tab, ts)
                    if state is not None:
                        break
                    scroll_picker(tab)
                if state is None:
                    print(f"MISSING in picker: {f.name} ts={ts}", flush=True)
                    missing.append(f.name)
                    continue
                if state == "true":
                    print(f"already checked: {f.name}", flush=True)
                    added.append(f.name)
                    continue
                r = click_checkbox(tab, ts)
                ok = False
                for _ in range(15):
                    if checkbox_state(tab, ts) == "true":
                        ok = True
                        break
                    wait_ms(tab, 1000)
                print(f"{'OK' if ok else 'FAIL'}: {f.name} (click={r})", flush=True)
                (added if ok else missing).append(f.name)
            print(f"selected {len(added)}, missing/failed {len(missing)}: {missing}", flush=True)
            if added:
                click_label(tab, "Done")
                wait_ms(tab, 3000)
                body = ev(tab, "() => document.body.innerText") or ""
                for line in body.splitlines():
                    if "added to album" in line or "already" in line.lower():
                        print(f"status: {line}", flush=True)
                try:
                    click_label(tab, "Done")
                    wait_ms(tab, 1500)
                except RuntimeError:
                    pass
        run_json(["navigate", "--tab", str(tab), "--url", ALBUM_URL, "--waitUntil", "settle"], 90)
        wait_ms(tab, 2500)
        labels = album_labels(tab)
        still = [f.name for f in FILES if not any(ts_of(f) in l for l in labels)]
        run(["screenshot", "--tab", str(tab), "--output", str(LANE / "gphotos_album.png")], 60)
        print(f"album items after: {len(labels)}; still missing ({len(still)}): {still}", flush=True)
        print(f"ALBUM_URL {ALBUM_URL}", flush=True)
        return 1 if still else 0
    finally:
        for _ in range(3):
            try:
                run(["tabs", "close", "--tab", str(tab)], 30)
                break
            except RuntimeError:
                time.sleep(2)

if __name__ == "__main__":
    sys.exit(main())
