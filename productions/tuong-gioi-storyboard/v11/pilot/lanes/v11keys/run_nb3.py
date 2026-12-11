"""v9pnb3 lane driver (adapted from v8nb3/v7bible): one NB3 generation per invocation in the existing Helium tab. --rgba preserves alpha (b01_linh).
Usage: python -X utf8 run_nb3.py --tab <id> --name linh_sheet --prompt-file p.txt --inputs <temp pngs...> [--in-project|--tile 0]
Prompt must instruct NB3 + ONE image. Credits: stops/Rejects on any positive cost or Approve radios.
Writes resized 1920x1080 PNG to lane dir, appends to run_log.jsonl.
"""
import argparse, json, re, shutil, subprocess, sys, time
from pathlib import Path
import cv2

LANE = Path(__file__).resolve().parent
TEMP = Path("C:/Users/tukum/AppData/Local/Temp")
DOWNLOADS = Path.home() / "Downloads"
DRIVE = LANE / "nb3_drive.js"
EXE = str(Path.home() / ".local/bin/browse.exe")


def run_cli(args, timeout=120):
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def parse(text):
    i = text.find("{")
    if i >= 0:
        try:
            return json.JSONDecoder().raw_decode(text[i:])[0]
        except Exception:
            pass
    return {"_raw": text[-2000:]}


def dig(obj, key):
    if isinstance(obj, dict):
        if key in obj:
            return obj[key]
        for v in obj.values():
            r = dig(v, key)
            if r is not None:
                return r
    elif isinstance(obj, list):
        for v in obj:
            r = dig(v, key)
            if r is not None:
                return r
    return None


def step(tab, name, timeout_ms, **extra):
    job = {"step": name, **extra}
    (TEMP / "flow_job.json").write_text(json.dumps(job), encoding="utf-8")
    print(f"[nb3] step={name}", flush=True)
    rc, out = run_cli([EXE, "execute", "--tab", str(tab), "--file", str(DRIVE), "--timeoutMs", str(timeout_ms)],
                      timeout=int(timeout_ms / 1000) + 120)
    print(out[-3000:], flush=True)
    return parse(out)


def newest_png(before):
    best = None
    for p in DOWNLOADS.glob("*.png"):
        try:
            st = p.stat()
        except OSError:
            continue
        if (st.st_mtime, st.st_size) in before:
            continue
        if best is None or st.st_mtime > best.stat().st_mtime:
            best = p
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tab", required=True)
    ap.add_argument("--name", required=True, help="output stem, e.g. linh_sheet or v7_03_start")
    ap.add_argument("--prompt-file", required=True)
    ap.add_argument("--inputs", nargs="*", default=[], help="temp png paths to attach")
    ap.add_argument("--in-project", action="store_true", help="reuse current project (first pilot)")
    ap.add_argument("--tile", type=int, default=0)
    ap.add_argument("--dest-dir", default=str(LANE))
    ap.add_argument("--resume", action="store_true", help="skip prepare, only wait+download (generation already submitted)")
    ap.add_argument("--followup", action="store_true", help="same-chat follow-up edit: reopen --project-url, fill prompt, Enter (no new project/inputs)")
    ap.add_argument("--project-url", default="", help="project/chat URL to reopen for --followup")
    ap.add_argument("--rgba", action="store_true", help="preserve 4th channel (transparent download) instead of IMREAD_COLOR")
    args = ap.parse_args()

    prompt = Path(args.prompt_file).read_text(encoding="utf-8").strip()
    before = {(p.stat().st_mtime, p.stat().st_size) for p in DOWNLOADS.glob("*.png")}
    log = {"name": args.name, "inputs": [Path(i).name for i in args.inputs], "ts": time.strftime("%H:%M:%S")}
    if args.followup:
        prep = step(args.tab, "followup", 300000, promptText=prompt, projectUrl=args.project_url)
        log["prepare"] = {"followup": True, "projectUrl": args.project_url, "url": dig(prep, "url")}
    elif args.resume:
        log["prepare"] = {"resumed": True}
    else:
        prep = step(args.tab, "prepare", 300000, promptText=prompt, inputs=args.inputs, inProject=args.in_project)
        log["prepare"] = {"uploaded": dig(prep, "uploaded"), "x1set": dig(prep, "x1set"), "ingredientCount": dig(prep, "ingredientCount"), "url": dig(prep, "url")}
        want = len(args.inputs)
        ic = dig(prep, "ingredientCount")
        if ic is None:
            log["outcome"] = "prepare_error"
            log["prep_raw"] = str(prep)[:800]
            (LANE / "run_log.jsonl").open("a", encoding="utf-8").write(json.dumps(log) + "\n")
            print("RESULT " + json.dumps(log))
            return 2
        if want and ic != want:
            log["outcome"] = f"prepare_failed ingredients={ic} want={want}"
            (LANE / "run_log.jsonl").open("a", encoding="utf-8").write(json.dumps(log) + "\n")
            print(json.dumps(log))
            return 2
    wait = step(args.tab, "wait_gen", 720000, waitTimeoutMs=600000)
    log["wait"] = {"ready": dig(wait, "ready"), "freeSeen": dig(wait, "freeSeen"), "creditCost": dig(wait, "creditCost"), "failed": dig(wait, "failed"), "clickedReject": dig(wait, "clickedReject"), "quotaModel": dig(wait, "quotaModel")}
    if dig(wait, "quotaOnly"):
        log["outcome"] = "quota_switch_only"
        log["snippet"] = dig(wait, "snippet")
        (LANE / "run_log.jsonl").open("a", encoding="utf-8").write(json.dumps(log) + "\n")
        print("RESULT " + json.dumps(log))
        return 4
    if dig(wait, "creditCost") is not None:
        log["outcome"] = "CREDIT_COST_REJECTED"
        log["confirmation"] = dig(wait, "confirmation")
        (LANE / "run_log.jsonl").open("a", encoding="utf-8").write(json.dumps(log) + "\n")
        print("RESULT " + json.dumps(log))
        return 3
    if not dig(wait, "ready"):
        log["outcome"] = "not_ready"
        log["snippet"] = dig(wait, "snippet")
        (LANE / "run_log.jsonl").open("a", encoding="utf-8").write(json.dumps(log) + "\n")
        print("RESULT " + json.dumps(log))
        return 2
    dl = step(args.tab, "download_gen", 300000, tileIndex=args.tile)
    log["download"] = {"label": dig(dl, "downloadLabel"), "tile": dig(dl, "tileInfo"), "url": dig(dl, "url")}
    if dig(dl, "downloadLabel") is None:
        log["outcome"] = "download_failed"
        (LANE / "run_log.jsonl").open("a", encoding="utf-8").write(json.dumps(log) + "\n")
        print("RESULT " + json.dumps(log))
        return 2
    raw = None
    for _ in range(60):
        raw = newest_png(before)
        if raw:
            break
        time.sleep(5)
    if not raw:
        log["outcome"] = "no_download_file"
        (LANE / "run_log.jsonl").open("a", encoding="utf-8").write(json.dumps(log) + "\n")
        print("RESULT " + json.dumps(log))
        return 2
    import numpy as _np
    flags = cv2.IMREAD_UNCHANGED if args.rgba else cv2.IMREAD_COLOR
    img = cv2.imdecode(_np.fromfile(str(raw), dtype=_np.uint8), flags)  # unicode-safe (Flow titles w/ accents)
    if img is None:
        log["outcome"] = f"unreadable {raw}"
        (LANE / "run_log.jsonl").open("a", encoding="utf-8").write(json.dumps(log) + "\n")
        return 2
    if args.rgba:
        if img.ndim == 2:
            img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGRA)
        elif img.shape[2] == 3:
            img = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
        log["alpha"] = {"min": int(img[:, :, 3].min()), "max": int(img[:, :, 3].max()),
                        "transparent_frac": float((img[:, :, 3] < 10).mean())}
    log["raw"] = {"name": raw.name, "shape": list(img.shape)}
    resized = cv2.resize(img, (1920, 1080), interpolation=cv2.INTER_LANCZOS4)
    dest = Path(args.dest_dir) / f"{args.name}.png"
    ok = cv2.imwrite(str(dest), resized)
    log["dest"] = str(dest)
    log["outcome"] = "ok" if ok else "imwrite_failed"
    if ok:
        try:
            raw.unlink()
        except OSError:
            pass
    (LANE / "run_log.jsonl").open("a", encoding="utf-8").write(json.dumps(log) + "\n")
    print("RESULT " + json.dumps(log))
    return 0 if ok else 2


if __name__ == "__main__":
    sys.exit(main())
