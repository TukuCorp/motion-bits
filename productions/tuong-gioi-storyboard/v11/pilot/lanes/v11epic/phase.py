"""Phase wrapper: open ONE Helium tab (browser=helium, /u/1), run an action, close tab in finally.
Usage:
  python -X utf8 phase.py balance
  python -X utf8 phase.py probe
  python -X utf8 phase.py nb3 --name sheet_son_tinh --prompt-file p.txt --inputs <temp pngs...> --dest-dir <dir>
  python -X utf8 phase.py editor-info --project-url <url> --tile -1
"""
import json, re, subprocess, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import run_nb3

LANE = pathlib.Path(__file__).resolve().parent
EXE = str(pathlib.Path.home() / ".local/bin/browse.exe")
TEMP = pathlib.Path("C:/Users/tukum/AppData/Local/Temp")

def cli(args, timeout=180):
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
    return r.returncode, (r.stdout or "") + (r.stderr or "")

def open_tab():
    rc, out = cli([EXE, "tabs", "--action", "new", "--browser", "helium", "--url", "https://flow.google.com/u/1/"], timeout=120)
    print("OPEN_TAB rc", rc, "out:", out[-1500:], flush=True)
    m = re.search(r'"(?:tab|id)"\s*:\s*"?(\d{5,})', out)
    if not m:
        m = re.search(r'\b(\d{9,})\b', out)
    if not m:
        m = re.search(r'\b(\d{5,})\b', out)
    if not m:
        raise RuntimeError(f"could not parse tab id from: {out[-800:]}")
    return m.group(1)

def close_tab(tab):
    try:
        rc, out = cli([EXE, "tabs", "--action", "close", "--tab", str(tab)], timeout=60)
        print("CLOSE_TAB rc", rc, out[-500:], flush=True)
    except Exception as e:
        print("CLOSE_TAB failed:", e, flush=True)

def do_balance(tab, label):
    res = run_nb3.step(tab, "balance", 180000)
    val = run_nb3.dig(res, "balance")
    print("BALANCE", label, val, flush=True)
    with open(LANE / "balance_log.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"label": label, "balance": val, "snippet": str(run_nb3.dig(res, "snippet"))[:500], "url": run_nb3.dig(res, "url")}) + "\n")
    return val

def main():
    action = sys.argv[1]
    rest = sys.argv[2:]
    tab = open_tab()
    try:
        if action == "balance":
            do_balance(tab, "manual")
            return 0
        if action == "probe":
            do_balance(tab, "before_probe")
            inputs = [str(TEMP / "v11sheets_probe" / f"probe{i:02d}.png") for i in range(1, 13)]
            res = run_nb3.step(tab, "probe_attach", 900000, inputs=inputs)
            (LANE / "probe_result.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
            print("PROBE_RESULTS", json.dumps(run_nb3.dig(res, "results"))[:4000], flush=True)
            print("PROBE_COUNT", run_nb3.dig(res, "ingredientCount"), "URL", run_nb3.dig(res, "url"), flush=True)
            return 0
        if action == "probe-more":
            prev = json.loads((LANE / "probe_result.json").read_text(encoding="utf-8"))
            pu = run_nb3.dig(prev, "url")
            inputs = [str(TEMP / "v11sheets_probe" / f"probe{i:02d}.png") for i in range(13, 17)]
            res = run_nb3.step(tab, "probe_attach", 900000, inputs=inputs, projectUrl=pu)
            (LANE / "probe_more_result.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
            print("PROBE_MORE_RESULTS", json.dumps(run_nb3.dig(res, "results"))[:4000], flush=True)
            print("PROBE_MORE_COUNT", run_nb3.dig(res, "ingredientCount"), "URL", run_nb3.dig(res, "url"), flush=True)
            return 0
        if action == "editor-info":
            # parse --project-url/--tile from rest
            pu, tile = "", -1
            i = 0
            while i < len(rest):
                if rest[i] == "--project-url" and i + 1 < len(rest):
                    pu = rest[i + 1]; i += 2
                elif rest[i] == "--tile" and i + 1 < len(rest):
                    tile = int(rest[i + 1]); i += 2
                else:
                    i += 1
            res = run_nb3.step(tab, "editor_info", 300000, projectUrl=pu, tileIndex=tile)
            (LANE / "editor_info_result.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
            print("EDITOR_INFO", json.dumps(res, ensure_ascii=False)[:6000], flush=True)
            return 0
        if action in ("download-menu-info", "edit-menu-info"):
            pu, tile = "", -1
            i = 0
            while i < len(rest):
                if rest[i] == "--project-url" and i + 1 < len(rest):
                    pu = rest[i + 1]; i += 2
                elif rest[i] == "--tile" and i + 1 < len(rest):
                    tile = int(rest[i + 1]); i += 2
                else:
                    i += 1
            step_name = "download_menu_info" if action == "download-menu-info" else "edit_menu_info"
            res = run_nb3.step(tab, step_name, 300000, projectUrl=pu, tileIndex=tile)
            out_name = "download_menu_result.json" if action == "download-menu-info" else "edit_menu_result.json"
            (LANE / out_name).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
            print("MENU_INFO", action, json.dumps(res, ensure_ascii=False)[:7000], flush=True)
            return 0
        if action == "upscale4k":
            pu, tile, nm, dest_dir = "", -1, "b11_end", str(LANE.parents[1] / "frames")
            i = 0
            while i < len(rest):
                if rest[i] == "--project-url" and i + 1 < len(rest):
                    pu = rest[i + 1]; i += 2
                elif rest[i] == "--tile" and i + 1 < len(rest):
                    tile = int(rest[i + 1]); i += 2
                elif rest[i] == "--name" and i + 1 < len(rest):
                    nm = rest[i + 1]; i += 2
                elif rest[i] == "--dest-dir" and i + 1 < len(rest):
                    dest_dir = rest[i + 1]; i += 2
                else:
                    i += 1
            import time as _t, cv2, numpy as _np
            downloads = pathlib.Path.home() / "Downloads"
            before = {(p.stat().st_mtime, p.stat().st_size) for p in downloads.glob("*.png")}
            res = run_nb3.step(tab, "download_4k", 300000, projectUrl=pu, tileIndex=tile)
            (LANE / f"upscale_result_{nm}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
            print("UPSCALE4K_STEP", json.dumps(res, ensure_ascii=False)[:5000], flush=True)
            raw = None
            for _ in range(36):
                cands = [p for p in downloads.glob("*.png") if (p.stat().st_mtime, p.stat().st_size) not in before]
                if cands:
                    raw = max(cands, key=lambda p: p.stat().st_mtime)
                    break
                _t.sleep(5)
            if not raw:
                print("UPSCALE4K_RESULT no_download_file", flush=True)
                return 4
            img = cv2.imdecode(_np.fromfile(str(raw), dtype=_np.uint8), cv2.IMREAD_COLOR)
            if img is None:
                print("UPSCALE4K_RESULT unreadable", raw, flush=True)
                return 4
            print("UPSCALE4K_RAW", raw.name, list(img.shape), flush=True)
            resized = cv2.resize(img, (1920, 1080), interpolation=cv2.INTER_LANCZOS4)
            dest = pathlib.Path(dest_dir) / f"{nm}.png"
            ok = cv2.imwrite(str(dest), resized)
            print("UPSCALE4K_DEST", str(dest), "ok", ok, flush=True)
            if ok:
                try:
                    raw.unlink()
                except OSError:
                    pass
            return 0 if ok else 4
        if action == "nb3":
            # passthrough to run_nb3.py main in subprocess (it logs to run_log.jsonl)
            cmd = [sys.executable, "-X", "utf8", str(LANE / "run_nb3.py"), "--tab", str(tab)] + rest
            print("RUN", " ".join(cmd), flush=True)
            r = subprocess.run(cmd, text=True, encoding="utf-8", errors="replace")
            return r.returncode
        raise SystemExit(f"unknown action {action}")
    finally:
        close_tab(tab)

if __name__ == "__main__":
    sys.exit(main())
