#!/usr/bin/env python3
"""Upload files to personal Google Photos via browse/Helium, then add them to an album.
Usage: python -X utf8 gphotos_upload.py --album "TG review" <files...>; prints ALBUM_URL last.
Refuses the work account, never signs in. Inputs are copied (mtime kept) into browse's
Temp file root; files over browse's 50 MB per-call limit are refused."""
import argparse, json, re, shutil, subprocess, sys, tempfile, time
import os
from datetime import datetime
from pathlib import Path
WORK_EMAIL = (os.environ.get("TG_WORK_EMAIL") or open(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".work_email"), encoding="utf-8").read()).strip();  # kept out of Git (public repo) MAX_BYTES = 50 * 1024 * 1024; PHOTOS = "https://photos.google.com"
def run(args, timeout=120):
    p = subprocess.run(["browse", *args], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
    if p.returncode != 0: raise RuntimeError(f"browse {' '.join(args[:3])} failed: {(p.stderr or p.stdout).strip()[:400]}")
    return p.stdout
def run_json(args, timeout=120):  # eval returns the raw value; screenshot() prints a path line first
    out = run(args, timeout)
    try: return json.loads(out)
    except ValueError: return json.loads(out[out.find("{"):])
def ev(tab, expr):
    r = run_json(["eval", "--tab", str(tab), "--expression", expr, "--timeout", "30000"]); return r.get("value") if isinstance(r, dict) and "value" in r else r
def snap(tab, find=None): return run(["snapshot", "--tab", str(tab), "--maxItems", "200"] + (["--find", find] if find else []), 60)
def ref_for(text, label):
    return next((m.group(1) for line in text.splitlines() if label in line and (m := re.search(r"\[ref=(e\d+)\b", line))), None)
def click_label(tab, label):  # menus/dialogs render async: poll the snapshot instead of one shot (the old race)
    for _ in range(15):
        if (ref := ref_for(snap(tab, label), label)): break
        wait_ms(tab, 1000)
    else: raise RuntimeError(f"no element labelled {label!r} in snapshot")
    run(["click", ref, "--tab", str(tab)], 60)
def wait_ms(tab, ms): run(["wait_for", "--tab", str(tab), "--ms", str(ms)], 60)
def wait_until(fn, timeout, interval=2.0, desc="condition"):
    end = time.time() + timeout
    while time.time() < end:
        if (v := fn()): return v
        time.sleep(interval)
    raise TimeoutError(f"timed out waiting for {desc}")
def account_email(tab):
    aria = ev(tab, "() => { const b=document.querySelector('[aria-label^=\"Google Account:\"]'); return b ? b.getAttribute('aria-label') : null; }")
    return (m.group(0).lower() if (m := re.search(r"[\w.+-]+@[\w.-]+", aria or "")) else None)
def check_account(tab):
    seen = []  # first personal (non-work) account among /u/1, /u/0, /u/2, by URL only
    for n in (1, 0, 2):
        run_json(["navigate", "--tab", str(tab), "--url", f"{PHOTOS}/u/{n}/", "--waitUntil", "settle"], 90)
        try: email = wait_until(lambda: account_email(tab), 30, 2, "account chip")
        except TimeoutError: email = None
        seen.append(email)
        if email and email != WORK_EMAIL: return n, email
    raise RuntimeError(f"no personal account signed in (seen: {seen}); user must sign in -- refusing")
def ts_of(path): return f"{(dt := datetime.fromtimestamp(path.stat().st_mtime)).day} {dt.strftime('%b %Y, %H:%M:%S')}"  # by local mtime
def toast(tab): return ev(tab, "() => document.body.innerText") or ""
def clear_toast(tab):
    try: wait_until(lambda: "backed up" not in toast(tab), 15, 1, "toast clear")  # so the poll sees this upload's toast
    except TimeoutError: pass
def has_input(tab): return ev(tab, "() => document.querySelectorAll('input[type=file]').length") or 0
def open_import(tab):  # no file input exists until Import is clicked; a plain click creates it (hidden, multiple)
    if has_input(tab): return
    menu_open = lambda: ev(tab, "() => !!document.querySelector('[role=menuitem][aria-label=\"Import photos from your computer\"]')")
    if not menu_open():  # never click Create blindly: if the menu is already open that click toggles it shut
        click_label(tab, "Create and add photos"); wait_until(menu_open, 15, 1, "import menuitem")
    wait_ms(tab, 800)  # menu re-renders/animates after opening; clicking mid-render is what missed the chooser
    click_label(tab, "Import photos from your computer")
    wait_until(lambda: has_input(tab), 20, 1, "file input after Import click")
def do_upload(tab, files, via):
    farg = json.dumps([str(f) for f in files]) if len(files) > 1 else str(files[0])
    if via == "selector":
        run_json(["upload", "--tab", str(tab), "--files", farg, "--selector", 'input[type=file]', "--timeout", "180000"], 240)
    else:  # fallback only: old menu-ref method (browse clicks the menuitem, expects a file chooser)
        click_label(tab, "Create and add photos")
        ref = ref_for(snap(tab, "Import photos from your computer"), "Import photos from your computer")
        if not ref: raise RuntimeError("upload menu item not found")
        run_json(["upload", "--tab", str(tab), "--files", farg, "--ref", ref, "--timeout", "180000"], 240)
def wait_toast(tab, label, timeout=300):
    pat = re.compile(r"backed up|already|duplicate|in your library", re.I)
    try: wait_until(lambda: pat.search(toast(tab)), timeout, 3, f"backup toast {label}"); return True
    except TimeoutError: print(f"warning: no backup toast for {label} (duplicate skipped?); continuing"); return False
def upload_files(tab, staged, base):
    clear_toast(tab); t0 = time.time()
    for attempt in (1, 2):  # one batch call first (input is multiple); menu-ref is the fallback
        try: open_import(tab); do_upload(tab, staged, "selector")
        except Exception as e:
            print(f"warning: batch selector attempt {attempt} failed ({str(e)[:200]}); reset + menu fallback")
            run_json(["navigate", "--tab", str(tab), "--url", base, "--waitUntil", "settle"], 90); wait_ms(tab, 2000)
            try: do_upload(tab, staged, "menu")
            except Exception as e2: print(f"warning: batch menu attempt {attempt} failed ({str(e2)[:200]})"); continue
        if wait_toast(tab, ",".join(p.name for p in staged)): print(f"uploaded batch of {len(staged)} in {time.time() - t0:.1f}s"); return
    for f in staged:  # per-file fallback, up to 2 attempts each
        clear_toast(tab)
        for attempt in (1, 2):
            try: open_import(tab); do_upload(tab, [f], "selector")
            except Exception as e:
                print(f"warning: {f.name} selector attempt {attempt} failed ({str(e)[:200]}); reset + menu fallback")
                run_json(["navigate", "--tab", str(tab), "--url", base, "--waitUntil", "settle"], 90); wait_ms(tab, 2000)
                try: do_upload(tab, [f], "menu")
                except Exception as e2: print(f"warning: {f.name} menu attempt {attempt} failed ({str(e2)[:200]})"); continue
            if wait_toast(tab, f.name): break
        else: print(f"warning: {f.name} not confirmed after retries; album check will verify")
def find_album(tab, name):
    expr = ("() => { const a=[...document.querySelectorAll('a')].find(x=>"
            f"(x.innerText||'').trim().split('\\n')[0].trim()==={json.dumps(name)}); return a?a.href:null; }}")
    for _ in range(15):
        if (href := ev(tab, expr)): return href
        run(["scroll", "--tab", str(tab), "--to", "bottom"], 60); wait_ms(tab, 1500)
    return None
def scroll_picker(tab):
    ev(tab, "() => { const d=document.querySelector('[role=dialog]'); if(!d) return -1; const sc=[d,...d.querySelectorAll('*')].find(el=>el.scrollHeight>el.clientHeight+50); if(sc) sc.scrollTop+=sc.clientHeight; return sc?sc.scrollTop:-1; }")
    wait_ms(tab, 1500)
def checkbox_state(tab, ts):
    return ev(tab, "() => { const c=[...document.querySelectorAll('[role=dialog] [role=checkbox]')]" f".find(el=>(el.getAttribute('aria-label')||'').includes({json.dumps(ts)})); " "return c?c.getAttribute('aria-checked'):null; }")
def select_in_picker(tab, ts):
    try: state = wait_until(lambda: checkbox_state(tab, ts), 25, 1, f"picker item {ts}")  # items load async at the top; don't scroll (virtual list unmounts them)
    except TimeoutError: state = None
    for _ in range(30):
        if state is not None: break
        scroll_picker(tab); state = checkbox_state(tab, ts)
    if state is None: raise RuntimeError(f"photo {ts!r} not found in picker")
    if state == "true": print(f"already selected/in album: {ts}"); return
    click_label(tab, ts); wait_until(lambda: checkbox_state(tab, ts) == "true", 15, 1, "checkbox tick")
def added_status(tab):
    return next((l for l in (ev(tab, "() => document.body.innerText") or "").splitlines() if "added to album" in l or "already" in l.lower()), None)
def album_labels(tab): return ev(tab, "() => [...document.querySelectorAll('a')].filter(x=>(x.getAttribute('href')||'').includes('/photo/')).map(x=>x.getAttribute('aria-label')||x.innerText||'')") or []
def add_to_album(tab, album_url, created, files):
    run_json(["navigate", "--tab", str(tab), "--url", album_url, "--waitUntil", "settle"], 90)
    wait_ms(tab, 2000)
    labels = album_labels(tab)
    files = [f for f in files if not any(ts_of(f) in l for l in labels)]  # skip any already in album
    if not files: print("all inputs already in album; skipping picker"); return
    click_label(tab, "Select photos" if created else "Add photos")
    wait_until(lambda: ev(tab, "() => !!document.querySelector('[role=dialog]')"), 30, 1, "picker dialog")
    wait_until(lambda: ev(tab, "() => document.querySelectorAll('[role=dialog] [role=checkbox]').length"), 30, 1, "picker checkboxes")
    for f in files:
        select_in_picker(tab, ts_of(f))
    click_label(tab, "Done")  # snapshot auto-scopes to the dialog
    try: print(f"album status: {wait_until(lambda: added_status(tab), 20, 1, 'added status')}")
    except TimeoutError: print("warning: no 'added to album' status seen; verifying by contents")
    if created:
        try: click_label(tab, "Done"); wait_ms(tab, 1500)  # leave album edit mode
        except RuntimeError: pass
def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--album", default="TG review")
    ap.add_argument("--screenshot", default=str(Path(__file__).with_name("gphotos_album.png")))
    ap.add_argument("files", nargs="+")
    a = ap.parse_args()
    files = [Path(f).resolve() for f in a.files]
    for f in files:
        if not f.is_file():
            print(f"error: no such file: {f}", file=sys.stderr); return 2
        if f.stat().st_size > MAX_BYTES:
            print(f"error: {f.name} over browse's 50 MB per-call limit; refusing", file=sys.stderr); return 2
    tab = run_json(["tabs", "--action", "new", "--browser", "helium", "--url", f"{PHOTOS}/u/1/"])["tab"]
    tmp = Path(tempfile.mkdtemp(prefix="gphotos_"))
    try:
        n, email = check_account(tab)
        print(f"account: {email[0]}***@{email.split('@')[1]} via /u/{n}/")
        base = f"{PHOTOS}/u/{n}"
        staged = []
        for i, f in enumerate(files):
            dst = tmp / (f.name if i == 0 else f"{i}_{f.name}")
            shutil.copy2(f, dst)  # into browse file roots; copy2 keeps mtime (Photos date)
            staged.append(dst)
        upload_files(tab, staged, base)
        run_json(["navigate", "--tab", str(tab), "--url", f"{base}/albums", "--waitUntil", "settle"], 90)
        wait_ms(tab, 2000)
        album_url, created = find_album(tab, a.album), False
        if album_url is None:
            created = True
            click_label(tab, "Create album")
            album_url = wait_until(lambda: (lambda u: u if "/album/" in u else None)(ev(tab, "() => location.href") or ""), 30, 1, "new album page")
            ref = ref_for(snap(tab, "Edit album name"), "Edit album name")
            if not ref: raise RuntimeError("album title box not found")
            run(["fill", ref, a.album, "--tab", str(tab)], 60)
            wait_ms(tab, 1000)
        else:
            print(f"found existing album: {album_url}")
        add_to_album(tab, album_url, created, files)
        album_url = album_url.split("/photo/")[0]
        run_json(["navigate", "--tab", str(tab), "--url", album_url, "--waitUntil", "settle"], 90)
        wait_ms(tab, 2000)
        labels = album_labels(tab)
        missing = [f.name for f in files if not any(ts_of(f) in l for l in labels)]
        run(["screenshot", "--tab", str(tab), "--output", a.screenshot], 60)
        if missing:
            print(f"error: album missing items for: {missing}", file=sys.stderr); return 1
        print(f"verified {len(labels)} item(s); screenshot {a.screenshot}")
        print(f"ALBUM_URL {album_url}")
        return 0
    finally:  # close confirm can time out even when the tab did close; retry, never mask a completed run
        for _ in range(3):
            try: run(["tabs", "close", "--tab", str(tab)], 30); break
            except RuntimeError: time.sleep(2)
        shutil.rmtree(tmp, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
