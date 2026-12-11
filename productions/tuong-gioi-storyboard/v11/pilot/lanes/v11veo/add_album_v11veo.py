"""Fallback album-adder for v11veo (adapted from v11keys/add_album.py).

Use ONLY if the stock gphotos_upload.py picker tick fails: uploads are already
done by the stock script; this clicks the picker [role=checkbox] directly for
the 12 final takes + 12 strips that are not yet in the album. Personal /u/1
only, never work, never share.
"""
import json, re, subprocess, sys, time
from datetime import datetime
from pathlib import Path

ALBUM_URL = "https://photos.google.com/u/1/album/AF1QipPsji3IJKB2jcpv0DUYAV2met9T5ER24UjzzyBK"
LANE = Path(__file__).resolve().parent
TAKES = LANE.parents[1] / "takes"
ORDER = ["b09", "b10", "b11r", "b07", "b08", "b01", "b02", "b03", "b04", "b05", "b06", "b12"]
FILES = []
for b in ORDER:
    FILES.append(TAKES / f"{b}.mp4")
    FILES.append(LANE / f"strip_{b}.png")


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
            # Virtual-list safe paging (debug_picker.py 2026-12-12): our files are
            # the newest (top of picker) and scroll-away unmounts them. Poll the
            # visible window WITHOUT scrolling first, click matches, then page
            # down half a viewport at a time re-checking after each step.
            added, missing = [], []
            remaining = {f.name: f for f in todo}
            ts_by_name = {f.name: ts_of(f) for f in todo}
            for round_no in range(60):
                if not remaining:
                    break
                boxes = ev(tab, "() => [...document.querySelectorAll('[role=dialog] [role=checkbox]')].map(c=>[c.getAttribute('aria-label')||'', c.getAttribute('aria-checked')])") or []
                hit = False
                for name, f in list(remaining.items()):
                    ts = ts_by_name[name]
                    match = [s for (lab, s) in boxes if lab and ts in lab]
                    if not match:
                        continue
                    hit = True
                    if match[0] == "true":
                        print(f"already checked: {f.name}", flush=True)
                        added.append(name); remaining.pop(name); continue
                    r = click_checkbox(tab, ts)
                    ok = False
                    for _ in range(10):
                        if checkbox_state(tab, ts) == "true":
                            ok = True; break
                        wait_ms(tab, 500)
                    print(f"{'OK' if ok else 'FAIL'}: {f.name} (click={r} round={round_no})", flush=True)
                    if ok:
                        added.append(name); remaining.pop(name)
                if not remaining:
                    break
                if hit:
                    continue  # items still loading in this window; poll again before scrolling
                # nothing new visible: page down half a viewport
                ev(tab, "() => { const d=document.querySelector('[role=dialog]'); if(!d) return -1; const sc=[d,...d.querySelectorAll('*')].find(el=>el.scrollHeight>el.clientHeight+50); if(sc) sc.scrollTop+=sc.clientHeight/2; return sc?sc.scrollTop:-1; }")
                wait_ms(tab, 1500)
            missing = sorted(remaining.keys())
            for name in missing:
                print(f"MISSING in picker after paging: {name} ts={ts_by_name[name]}", flush=True)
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
        # Album page virtualizes: scroll + collect labels across windows.
        labels = []
        seen = set()
        for _ in range(25):
            for l in album_labels(tab):
                if l not in seen:
                    seen.add(l); labels.append(l)
            run(["scroll", "--tab", str(tab), "--to", "bottom"], 60)
            wait_ms(tab, 1200)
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
