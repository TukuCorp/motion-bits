"""Retry b02 portrait edit in the SAME Flow project after NB3 quota switch.

Sequence (v11keys-proven driver run_nb3 + nb3_drive.js, Personal /u/1):
quota_choose(Nano Banana 2.1, free) -> followup(same prompt) -> wait_gen ->
download_gen(tileIndex tried 1,2,0 until image differs from source) ->
Lanczos 1920x1080 to lane b02_start_ba_edit2.png. Balance logged before/after.
One Helium tab, closed in finally. No spend expected (NB2.1 free; wait_gen
Rejects on positive cost per v11keys driver). Project is the edit project
created by nb_edit_b02.py (source ingredient attached there).
"""
import json, re, subprocess, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "v11keys"))
import run_nb3  # noqa: E402
import cv2  # noqa: E402
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
URL = "https://flow.google.com/u/1/project/05421d4c-bf5f-4ed1-870a-20fe74dc7b94"
EXE = str(Path.home() / ".local/bin/browse.exe")
DOWNLOADS = Path.home() / "Downloads"
PROMPT = ("Edit this painting: keep everything exactly the same except the dim framed portrait "
          "hanging on the wall behind the ancestor altar. Replace only that portrait with a "
          "black-and-white memorial photograph of the elderly Vietnamese grandmother: grey hair "
          "tied in a neat bun, dark traditional ao ba ba clothing, wrinkled gentle stern face, "
          "head-and-shoulders portrait inside the same frame at the same position and size, dim "
          "and slightly faded like an old ancestral memorial photo on the wall. Keep the same "
          "warm altar light, ink-wash painting style and every other element unchanged; no other "
          "changes, no text, no watermark.")


def cli(args, timeout=120):
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def main():
    src_bytes = (HERE.parent.parent / "frames" / "b02_start.png").read_bytes()
    import hashlib
    src_hash = hashlib.sha256(src_bytes).hexdigest()[:16]
    rc, out = cli([EXE, "tabs", "--action", "new", "--browser", "helium", "--url", URL], timeout=120)
    m = re.search(r'"(?:tab|id)"\s*:\s*"?(\d{5,})', out) or re.search(r"\b(\d{5,})\b", out)
    tab = m.group(1)
    print(f"OPEN tab={tab} rc={rc}", flush=True)
    result = {}
    try:
        bal = run_nb3.step(tab, "balance", 90000)
        print("BALANCE_BEFORE", run_nb3.dig(bal, "balance"), flush=True)
        q = run_nb3.step(tab, "quota_choose", 240000, projectUrl=URL, quotaModel="Nano Banana 2.1")
        print("QUOTA_CHOOSE", json.dumps(q, ensure_ascii=False)[:1500], flush=True)
        prep = run_nb3.step(tab, "followup", 300000, promptText=PROMPT, projectUrl=URL)
        print("FOLLOWUP", json.dumps(prep, ensure_ascii=False)[:1500], flush=True)
        wait = run_nb3.step(tab, "wait_gen", 720000, waitTimeoutMs=600000)
        print("WAIT", json.dumps(wait, ensure_ascii=False)[:2500], flush=True)
        result["wait"] = wait
        if not (run_nb3.dig(wait, "ready") or run_nb3.dig(wait, "generated") or "ready" in str(wait)[:0]):
            # v11keys wait_gen returns status fields; dump keys for diagnosis
            print("WAIT_KEYS", list(wait.keys()) if isinstance(wait, dict) else type(wait), flush=True)
        # try tiles until downloaded image differs from the source frame
        chosen = None
        for tile in (1, 2, 0, 3):
            before = {(p.stat().st_mtime, p.stat().st_size) for p in DOWNLOADS.glob("*.png")}
            dl = run_nb3.step(tab, "download_gen", 300000, tileIndex=tile, projectUrl=URL)
            print(f"TILE{tile} DL", json.dumps(dl, ensure_ascii=False)[:1200], flush=True)
            if run_nb3.dig(dl, "downloadLabel") is None:
                continue
            raw = None
            for _ in range(24):
                raw = run_nb3.newest_png(before)
                if raw:
                    break
                time.sleep(5)
            if not raw:
                continue
            img = cv2.imdecode(np.fromfile(str(raw), dtype=np.uint8), cv2.IMREAD_COLOR)
            if img is None:
                continue
            h = hashlib.sha256(cv2.imencode(".png", img)[1].tobytes()).hexdigest()[:16]
            print(f"TILE{tile} raw={raw.name} shape={list(img.shape)} hash16={h} src_hash16={src_hash}", flush=True)
            # compare resized-vs-source pixel difference quickly
            src = cv2.imdecode(np.frombuffer(src_bytes, dtype=np.uint8), cv2.IMREAD_COLOR)
            small_a = cv2.resize(img, (320, 180)); small_b = cv2.resize(src, (320, 180))
            diff = float(np.abs(small_a.astype(int) - small_b.astype(int)).mean())
            print(f"TILE{tile} meanAbsDiff_vs_source={diff:.2f}", flush=True)
            resized = cv2.resize(img, (1920, 1080), interpolation=cv2.INTER_LANCZOS4)
            dest = HERE / f"b02_start_ba_edit2_tile{tile}.png"
            cv2.imwrite(str(dest), resized)
            print(f"TILE{tile} SAVED {dest}", flush=True)
            if diff > 1.0:
                chosen = tile
                break
            print(f"TILE{tile} looks like source (diff<=1.0), trying next tile", flush=True)
        print("CHOSEN_TILE", chosen, flush=True)
        bal2 = run_nb3.step(tab, "balance", 90000)
        print("BALANCE_AFTER", run_nb3.dig(bal2, "balance"), flush=True)
        return 0 if chosen is not None else 2
    finally:
        rc2, out2 = cli([EXE, "tabs", "--action", "close", "--tab", str(tab)], timeout=60)
        print("CLOSE", rc2, out2[-200:], flush=True)


if __name__ == "__main__":
    sys.exit(main())
