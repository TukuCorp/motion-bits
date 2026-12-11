import argparse, json, pathlib, re, subprocess, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import run_nb3
import cv2
import numpy as np

LANE = pathlib.Path(__file__).resolve().parent
EXE = str(pathlib.Path.home() / ".local/bin/browse.exe")
DOWNLOADS = pathlib.Path.home() / "Downloads"

def cli(args, timeout=120):
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
    return r.returncode, (r.stdout or "") + (r.stderr or "")

ap = argparse.ArgumentParser()
ap.add_argument("--name", required=True)
ap.add_argument("--tile", type=int, default=0)
ap.add_argument("--project-url", required=True)
ap.add_argument("--dest-dir", default=str(LANE))
args = ap.parse_args()

rc, out = cli([EXE, "tabs", "--action", "new", "--browser", "helium", "--url", args.project_url], timeout=120)
print("OPEN rc", rc, out[-500:], flush=True)
m = re.search(r'"(?:tab|id)"\s*:\s*"?(\d{5,})', out) or re.search(r'\b(\d{9,})\b', out) or re.search(r'\b(\d{5,})\b', out)
tab = m.group(1)
before = {(p.stat().st_mtime, p.stat().st_size) for p in DOWNLOADS.glob("*.png")}
try:
    dl = run_nb3.step(tab, "download_gen", 300000, tileIndex=args.tile, projectUrl=args.project_url)
    print("DL:", json.dumps({k: dl.get(k) for k in ("downloadLabel", "tileInfo", "url")}, ensure_ascii=False), flush=True)
    if run_nb3.dig(dl, "downloadLabel") is None:
        print("RESULT download_failed", flush=True)
        sys.exit(2)
    raw = None
    for _ in range(60):
        raw = run_nb3.newest_png(before)
        if raw:
            break
        time.sleep(5)
    if not raw:
        print("RESULT no_download_file", flush=True)
        sys.exit(2)
    img = cv2.imdecode(np.fromfile(str(raw), dtype=np.uint8), cv2.IMREAD_COLOR)
    print("RAW:", raw.name, None if img is None else list(img.shape), flush=True)
    if img is None:
        sys.exit(2)
    resized = cv2.resize(img, (1920, 1080), interpolation=cv2.INTER_LANCZOS4)
    dest = pathlib.Path(args.dest_dir) / f"{args.name}.png"
    ok = cv2.imwrite(str(dest), resized)
    print("RESULT", json.dumps({"name": args.name, "dest": str(dest), "ok": ok, "raw_shape": list(img.shape)}), flush=True)
    if ok:
        try:
            raw.unlink()
        except OSError:
            pass
finally:
    rc2, out2 = cli([EXE, "tabs", "--action", "close", "--tab", str(tab)], timeout=60)
    print("CLOSE rc", rc2, out2[-300:], flush=True)
