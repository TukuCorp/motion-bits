"""Recover C3 tile (index 2) from project 69240a27: editor_info goto+tile click, then download_gen. No generation."""
import json, pathlib, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import phase, run_nb3
import cv2, numpy as np

LANE = pathlib.Path(__file__).resolve().parent
DOWNLOADS = pathlib.Path.home() / "Downloads"
PROJECT = "https://flow.google.com/u/1/project/69240a27-8a1c-485f-b209-e66392bc9682"
before = {(p.stat().st_mtime, p.stat().st_size) for p in DOWNLOADS.glob("*.png")}
tab = phase.open_tab()
log = {"name": "b11_start_C3_recovery", "ts": time.strftime("%H:%M:%S")}
try:
    info = run_nb3.step(tab, "editor_info", 300000, projectUrl=PROJECT, tileIndex=2)
    log["editor_info"] = {"tileCount": run_nb3.dig(info, "tileCount"), "idx": run_nb3.dig(info, "idx"), "url": run_nb3.dig(info, "url")}
    print("EDITOR_INFO", json.dumps(log["editor_info"]), flush=True)
    dl = run_nb3.step(tab, "download_gen", 300000, tileIndex=2)
    log["download"] = {"label": run_nb3.dig(dl, "downloadLabel"), "tile": run_nb3.dig(dl, "tileInfo"), "url": run_nb3.dig(dl, "url")}
    print("DOWNLOAD", json.dumps(log["download"]), flush=True)
    raw = None
    for _ in range(60):
        cands = [p for p in DOWNLOADS.glob("*.png") if (p.stat().st_mtime, p.stat().st_size) not in before]
        if cands:
            raw = max(cands, key=lambda p: p.stat().st_mtime)
            break
        time.sleep(5)
    if not raw:
        log["outcome"] = "no_download_file_recovery"
        print("RESULT no_download_file_recovery", flush=True)
    else:
        img = cv2.imdecode(np.fromfile(str(raw), dtype=np.uint8), cv2.IMREAD_COLOR)
        if img is None:
            log["outcome"] = f"unreadable {raw}"
        else:
            resized = cv2.resize(img, (1920, 1080), interpolation=cv2.INTER_LANCZOS4)
            dest = LANE / "b11_start_C3.png"
            ok = cv2.imwrite(str(dest), resized)
            log["raw"] = {"name": raw.name, "shape": list(img.shape)}
            log["dest"] = str(dest)
            log["outcome"] = "ok" if ok else "imwrite_failed"
            if ok:
                raw.unlink()
finally:
    phase.close_tab(tab)
    with open(LANE / "run_log.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(log) + "\n")
    print("RESULT " + json.dumps(log), flush=True)
