"""Flow driver wrapper (TASK-05-03): drive Google Flow in Helium via the browse CLI.

For one flow_queue.tsv row: copies start/end PNGs into the browse file root
(C:/Users/tukum/AppData/Local/Temp), opens a Helium tab on the chosen account
URL (work = u/0, personal = u/1; never switches accounts, never signs in),
reads the credit balance, uploads both frames, fills the prompt, clicks
Approve (real runs) or Reject (--dry-run), downloads the clip from
~/Downloads into runs/ink/flow/<id>_t<take>.mp4, ffprobes it, updates the TSV
row, and closes its tab. Stops before approving when --dry-run or when the
balance is below --min-credits (default 10).

Usage (from this folder's parent, i.e. productions/tuong-gioi-storyboard):
  python -X utf8 runs/tools/flow_run.py --id f05 --account work --dry-run
  python -X utf8 runs/tools/flow_run.py --id f17 --account work
"""
import argparse
import csv
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

import cv2

SB = Path(__file__).resolve().parents[2]          # productions/tuong-gioi-storyboard
TSV = SB / "runs/tools/flow_queue.tsv"
DRIVE_JS = SB / "runs/tools/flow_drive.js"
TEMP = Path("C:/Users/tukum/AppData/Local/Temp")  # browse file root
FLOW_DIR = SB / "runs/ink/flow"
DOWNLOADS = Path.home() / "Downloads"
URLS = {"work": "https://flow.google.com/u/0/", "personal": "https://flow.google.com/u/1/"}
COLS = ["id", "beat", "start_png", "end_png", "model", "prompt", "take",
        "status", "credits", "account", "out"]
MODEL_FRAG = {
    "omni-flash-360p-4s": ("Omni 1.2 Flash, 4 seconds, 360p, 16:9", 4),
    "veo-lite-8s": ("Veo 3.1 Lite, 8 seconds, Frames to Video", 10),
}


def browse_exe() -> str:
    p = Path.home() / ".local/bin/browse.exe"
    if p.exists():
        return str(p)
    w = shutil.which("browse") or shutil.which("browse.exe")
    if not w:
        sys.exit("browse CLI not found (~/.local/bin/browse.exe missing)")
    return w


def run_cli(args, timeout=120):
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", timeout=timeout)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def parse_json_maybe(text):
    try:
        return json.loads(text)
    except Exception:
        pass
    # browse prefixes execute output ("tab: <id>", "Page: moved ..."), so
    # raw-decode the first JSON object instead of parsing the whole text.
    i = text.find("{")
    if i >= 0:
        try:
            obj, _ = json.JSONDecoder().raw_decode(text[i:])
            return obj
        except Exception:
            return None
    return None


def dig(obj, keys):
    """Recursively find first value whose key is in keys."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in keys:
                return v
        for v in obj.values():
            r = dig(v, keys)
            if r is not None:
                return r
    elif isinstance(obj, list):
        for v in obj:
            r = dig(v, keys)
            if r is not None:
                return r
    return None


def tab_id_from(text):
    obj = parse_json_maybe(text)
    if obj is not None:
        v = dig(obj, {"tab", "tabId", "id"})
        if v is not None:
            return str(v)
    m = re.search(r'"tab"\s*:\s*"?([A-Za-z0-9_-]+)"?', text)
    return m.group(1) if m else None


def result_from_output(text, rc):
    """Extract the execute()-returned object (or best-effort fields) from CLI output."""
    obj = parse_json_maybe(text)
    if obj is not None:
        # browse wraps the result: look for our step payload anywhere inside.
        for key in ("balance", "confirmation", "downloadLabel", "clickedRadio"):
            if dig(obj, {key}) is not None:
                return obj
        return obj
    out = {"balance": None, "confirmation": None, "clickedRadio": None}
    m = re.search(r"([0-9][0-9,]*)\s*(?:Google Flow credits|AI credits)", text)
    if m:
        out["balance"] = int(m.group(1).replace(",", ""))
    i = text.find("Approve")
    if i >= 0:
        out["confirmation"] = text[max(0, i - 200): i + 600]
    if "Reject" in text:
        out["clickedRadio"] = "Reject"
    out["_raw_tail"] = text[-1500:]
    return out


class Driver:
    def __init__(self, exe, row, account, dry_run, no_end=False):
        self.exe, self.row, self.account = exe, row, account
        self.dry_run = dry_run
        self.no_end = no_end
        self.tab = None
        self.job = {}

    def write_job(self, step, **extra):
        self.job = {
            "step": step,
            "id": self.row["id"],
            "startTemp": str(TEMP / f"flow_{self.row['id']}_start.png"),
            "endTemp": str(TEMP / f"flow_{self.row['id']}_end.png"),
            "dryRun": self.dry_run,
            "noEnd": self.no_end,
            **extra,
        }
        (TEMP / "flow_job.json").write_text(json.dumps(self.job), encoding="utf-8")

    def step(self, step_name, timeout_ms, **extra):
        self.write_job(step_name, **extra)
        print(f"[flow] step={step_name} tab={self.tab}", flush=True)
        rc, out = run_cli([self.exe, "execute", "--tab", str(self.tab),
                           "--file", str(DRIVE_JS), "--timeoutMs", str(timeout_ms)],
                          timeout=int(timeout_ms / 1000) + 120)
        print(out[-2500:], flush=True)
        if rc != 0 and '"balance"' not in out and "error" in out.lower():
            print(f"[flow] WARN step {step_name} rc={rc}", flush=True)
        return result_from_output(out, rc)

    def balance(self):
        res = self.step("balance", 90000)
        bal = dig(res, {"balance"})
        if bal is None and isinstance(res, dict):
            m = re.search(r"([0-9][0-9,]*)\s*(?:Google Flow credits|AI credits)", json.dumps(res))
            bal = int(m.group(1).replace(",", "")) if m else None
        return bal, res

    def open_tab(self):
        rc, out = run_cli([self.exe, "tabs", "--action", "new", "--browser", "helium",
                           "--url", URLS[self.account]], timeout=120)
        print(out[-1500:], flush=True)
        self.tab = tab_id_from(out)
        if not self.tab:
            raise RuntimeError(f"could not parse tab id from tabs-new output (rc={rc})")
        print(f"[flow] tab={self.tab} url={URLS[self.account]}", flush=True)

    def close_tab(self):
        if self.tab:
            try:
                rc, out = run_cli([self.exe, "tabs", "--action", "close",
                                   "--tab", str(self.tab)], timeout=60)
                print(f"[flow] tab closed (rc={rc})", flush=True)
            except Exception as e:
                print(f"[flow] WARN close tab failed: {e}", flush=True)
            self.tab = None

    def prompt_text(self):
        # Name the temp upload filenames: those are the asset names the
        # agent sees in the picker (flow_<id>_start.png / _end.png).
        frag, credits = MODEL_FRAG.get(self.row["model"], (self.row["model"], ""))
        if self.no_end:
            return (f"Make ONE video with {frag}, Frames to Video: first frame "
                    f"flow_{self.row['id']}_start.png only, no end frame "
                    f"({credits} credits). "
                    f"{self.row['prompt']}")
        return (f"Make ONE video with {frag}, Frames to Video: first frame "
                f"flow_{self.row['id']}_start.png, last frame "
                f"flow_{self.row['id']}_end.png ({credits} credits). "
                f"{self.row['prompt']}")


def ffprobe(path):
    exe = shutil.which("ffprobe")
    if not exe or not path.exists():
        return {}
    try:
        r = subprocess.run([exe, "-v", "error", "-show_entries",
                            "format=duration,size,bit_rate:stream=width,height,codec_name,r_frame_rate",
                            "-of", "json", str(path)],
                           capture_output=True, text=True, timeout=60)
        return json.loads(r.stdout or "{}")
    except Exception as e:
        return {"error": str(e)}


def load_rows():
    with open(TSV, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def save_rows(rows):
    with open(TSV, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, delimiter="\t", fieldnames=COLS)
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in COLS})


def newest_download(before):
    """Newest mp4 in ~/Downloads whose (mtime,size) key is not in `before`."""
    best = None
    for p in DOWNLOADS.glob("*.mp4"):
        try:
            st = p.stat()
        except OSError:
            continue
        key = (st.st_mtime, st.st_size)
        if key in before:
            continue
        if best is None or st.st_mtime > best.stat().st_mtime:
            best = p
    return best


POSE_QUEUE = SB / "runs/tools/pose-queue.tsv"


def delta_for(end_png):
    """Delta text from pose-queue.tsv whose `out` basename matches end_png."""
    base = Path(end_png).name
    with open(POSE_QUEUE, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if Path(r.get("out", "")).name == base:
                return r.get("delta", "").strip()
    return ""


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


def edit_attempt(exe, row, account, prompt, source_temp):
    """One NB3 image-edit attempt in its own tab. Returns an outcome dict.

    outcome: generated | credit_cost | balance_drop | gen_failed
    On generated, the resized frame is already written to row end_png.
    """
    drv = Driver(exe, row, account, False)
    before_png = {(p.stat().st_mtime, p.stat().st_size)
                  for p in DOWNLOADS.glob("*.png")}
    out = {"outcome": "gen_failed", "bal_before": None, "bal_after": None}
    try:
        drv.open_tab()
        bal_before, _ = drv.balance()
        out["bal_before"] = bal_before
        print(f"[flow-edit] balance before: {bal_before}", flush=True)
        prep = drv.step("edit_prepare", 240000, promptText=prompt,
                        sourceTemp=str(source_temp))
        ic = dig(prep, {"ingredientCount"})
        print(f"[flow-edit] prepared: uploaded={dig(prep, {'uploaded'})} "
              f"ingredients={ic}", flush=True)
        if ic != 1:
            out["reason"] = "prepare failed or ingredients != 1"
            return out
        wait = drv.step("edit_wait", 420000, waitTimeoutMs=300000)
        print(f"[flow-edit] wait: ready={dig(wait, {'ready'})} "
              f"freeSeen={dig(wait, {'freeSeen'})} "
              f"creditCost={dig(wait, {'creditCost'})} "
              f"failed={dig(wait, {'failed'})}", flush=True)
        if dig(wait, {"creditCost"}) is not None:
            out["outcome"] = "credit_cost"
            out["creditCost"] = dig(wait, {"creditCost"})
            out["confirmation"] = dig(wait, {"confirmation"})
            return out
        if not dig(wait, {"ready"}):
            out["reason"] = "edit_wait not ready (timeout/refused/deleted)"
            out["snippet"] = dig(wait, {"snippet"}) or json.dumps(wait)[:800]
            return out
        dl = drv.step("edit_download", 300000,
                      downloadLabels=["2K Original size (2K)"])
        print(f"[flow-edit] download clicked: {dig(dl, {'downloadLabel'})} "
              f"tile={dig(dl, {'tileInfo'})}", flush=True)
        if dig(dl, {"downloadLabel"}) is None:
            out["reason"] = "edit_download failed (no label clicked)"
            out["snippet"] = json.dumps(dl)[:1200]
            return out
        raw = None
        for _ in range(60):
            raw = newest_png(before_png)
            if raw:
                break
            time.sleep(5)
        if not raw:
            out["reason"] = "no new png in ~/Downloads after download click"
            return out
        panel_rel = f"panels/ink/{row['beat']}.png"
        panel = cv2.imread(str(SB / panel_rel), cv2.IMREAD_COLOR)
        img = cv2.imread(str(raw), cv2.IMREAD_COLOR)
        if panel is None or img is None:
            out["reason"] = f"cv2 could not read panel/raw ({raw})"
            return out
        h, w = panel.shape[:2]
        resized = cv2.resize(img, (w, h), interpolation=cv2.INTER_LANCZOS4)
        dest = SB / row["end_png"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        if not cv2.imwrite(str(dest), resized):
            out["reason"] = f"cv2.imwrite failed for {dest}"
            return out
        print(f"[flow-edit] raw {raw.name} -> {row['end_png']} ({w}x{h})", flush=True)
        try:
            raw.unlink()
            print("[flow-edit] raw download deleted", flush=True)
        except OSError as e:
            print(f"[flow-edit] WARN raw delete failed: {e}", flush=True)
        try:
            bal_after, _ = drv.balance()
        except Exception as e:
            print(f"[flow-edit] WARN balance-after failed: {e}", flush=True)
            bal_after = None
        out["bal_after"] = bal_after
        print(f"[flow-edit] balance after: {bal_after}", flush=True)
        if bal_before is not None and bal_after is not None and bal_after < bal_before:
            out["outcome"] = "balance_drop"
            return out
        out["outcome"] = "generated"
        return out
    except Exception as e:
        out["reason"] = f"exception: {e}"
        return out
    finally:
        drv.close_tab()


def run_edit_end(row_id, account):
    """v5nb3: NB3 image edit for one needs_end row (personal account only)."""
    if account != "personal":
        sys.exit("--edit-end is personal-account only (/u/1/)")
    rows = load_rows()
    row = next((r for r in rows if r["id"] == row_id), None)
    if row is None:
        sys.exit(f"no TSV row with id {row_id}")
    panel_rel = f"panels/ink/{row['beat']}.png"
    if not (SB / panel_rel).exists():
        sys.exit(f"{row_id}: panel missing ({panel_rel})")
    delta = delta_for(row["end_png"])
    if not delta:
        sys.exit(f"{row_id}: no pose-queue delta for {row['end_png']}")
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from pose_check import pose_check

    TEMP.mkdir(parents=True, exist_ok=True)
    beat = row["beat"]
    source_temp = TEMP / f"flow_{beat}.png"
    shutil.copy2(SB / panel_rel, source_temp)
    prompt = (f"Edit this image (flow_{beat}.png), make ONE image, same size "
              f"and 16:9 framing: {delta} Keep the composition, framing, "
              f"camera, background, line weight, ink-wash texture, lighting "
              f"and every other character pixel-identical; change ONLY what "
              f"is described. Tell me the credit cost before generating.")
    print(f"[flow-edit] {row_id} beat={beat} end={row['end_png']}", flush=True)
    print(f"[flow-edit] delta: {delta}", flush=True)
    exe = browse_exe()
    result = {"id": row_id, "end_png": row["end_png"]}
    for attempt in (1, 2):
        res = edit_attempt(exe, row, account, prompt, source_temp)
        result.update(res)
        result["attempts"] = attempt
        if res["outcome"] == "credit_cost":
            print("[flow-edit] CREDIT COST - stopping whole run (TSV unchanged)",
                  flush=True)
            print("RESULT_JSON " + json.dumps(result), flush=True)
            return 3
        if res["outcome"] == "balance_drop":
            print("[flow-edit] BALANCE DROPPED - stopping whole run", flush=True)
            print("RESULT_JSON " + json.dumps(result), flush=True)
            return 3
        if res["outcome"] != "generated":
            row["status"] = "end_failed"
            save_rows(rows)
            result["status"] = "end_failed"
            print(f"[flow-edit] {row_id} -> end_failed ({res.get('reason')})",
                  flush=True)
            print("RESULT_JSON " + json.dumps(result), flush=True)
            return 0
        pc = pose_check(panel_rel, row["end_png"])
        result.update(pc)
        print(f"[flow-edit] pose_check attempt {attempt}: {pc}", flush=True)
        if pc["ok"]:
            row["status"] = "queued"
            save_rows(rows)
            result["status"] = "queued"
            print(f"[flow-edit] {row_id} -> queued", flush=True)
            print("RESULT_JSON " + json.dumps(result), flush=True)
            return 0
        if attempt == 1:
            print("[flow-edit] pose_check failed; retrying once in a new project",
                  flush=True)
            continue
        end_path = SB / row["end_png"]
        rejected = end_path.with_name(end_path.stem + "_rejected.png")
        if end_path.exists():
            shutil.move(str(end_path), str(rejected))
        row["status"] = "end_failed"
        save_rows(rows)
        result["status"] = "end_failed"
        result["rejected"] = str(rejected.relative_to(SB))
        print(f"[flow-edit] {row_id} -> end_failed (kept {result['rejected']})",
              flush=True)
        print("RESULT_JSON " + json.dumps(result), flush=True)
        return 0
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--id", required=False, default=None)
    ap.add_argument("--edit-end", required=False, default=None, metavar="ID",
                    help="v5nb3: NB3 image-edit the end frame for this "
                         "flow_queue id (personal account only, 0 credits)")
    ap.add_argument("--account", choices=["work", "personal"], required=True)
    ap.add_argument("--dry-run", action="store_true",
                    help="stop at the confirmation and click Reject (spends 0 credits)")
    ap.add_argument("--min-credits", type=int, default=10)
    ap.add_argument("--no-end", action="store_true",
                    help="v5ab: start-frame-only clip (panel, no end frame); "
                         "row end_png may be blank, one ingredient uploaded")
    args = ap.parse_args()

    if args.edit_end:
        return run_edit_end(args.edit_end, args.account)
    if not args.id:
        sys.exit("--id is required (or use --edit-end ID)")

    rows = load_rows()
    row = next((r for r in rows if r["id"] == args.id), None)
    if row is None:
        sys.exit(f"no TSV row with id {args.id}")
    cols = ("start_png",) if args.no_end else ("start_png", "end_png")
    for col in cols:
        if not row[col] or not (SB / row[col]).exists():
            sys.exit(f"{args.id}: {col} missing ({row[col]}) - status={row['status']}; "
                     "run the pose queue first (gen_poses.py), spending nothing here.")
    if row["status"] == "needs_end" and not args.no_end:
        sys.exit(f"{args.id}: status=needs_end but both PNGs exist; fix the TSV status first.")

    TEMP.mkdir(parents=True, exist_ok=True)
    FLOW_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SB / row["start_png"], TEMP / f"flow_{args.id}_start.png")
    if not args.no_end:
        shutil.copy2(SB / row["end_png"], TEMP / f"flow_{args.id}_end.png")

    take = int(row["take"] or 1)
    out_rel = f"runs/ink/flow/{args.id}_t{take}.mp4"
    while (SB / out_rel).exists() and row["status"] == "done":
        take += 1
        out_rel = f"runs/ink/flow/{args.id}_t{take}.mp4"

    exe = browse_exe()
    drv = Driver(exe, row, args.account, args.dry_run, no_end=args.no_end)
    before_keys = {(p.stat().st_mtime, p.stat().st_size) for p in DOWNLOADS.glob("*.mp4")}
    bal_before = bal_after = None
    try:
        drv.open_tab()
        bal_before, _ = drv.balance()
        print(f"[flow] balance before: {bal_before}", flush=True)
        if bal_before is None:
            sys.exit("could not read credit balance; stopping (no spend made)")
        if bal_before < args.min_credits:
            sys.exit(f"balance {bal_before} < --min-credits {args.min_credits}; stopping")

        prep = drv.step("prepare", 240000, promptText=drv.prompt_text())
        print(f"[flow] prepared: uploaded={dig(prep, {'uploaded'})} "
              f"ingredients={dig(prep, {'ingredientCount'})}", flush=True)
        want = 1 if args.no_end else 2
        if dig(prep, {"uploaded"}) is None or dig(prep, {"ingredientCount"}) != want:
            sys.exit(f"prepare step failed or ingredients != {want} (see step output "
                     "above); stopping before confirmation - no credits spent, "
                     "TSV unchanged")

        conf = drv.step("confirm", 240000, confirmTimeoutMs=150000)
        confirmation = dig(conf, {"confirmation"}) or json.dumps(conf)[:1500]
        clicked = dig(conf, {"clickedRadio"})
        print(f"[flow] confirmation text: {confirmation}", flush=True)
        print(f"[flow] clicked radio: {clicked}", flush=True)

        if args.dry_run:
            bal_after, _ = drv.balance()
            print(f"[flow] balance after (dry-run): {bal_after}", flush=True)
            ok = (clicked == "Reject" and bal_before == bal_after)
            print(f"[flow] DRY-RUN {'PASS' if ok else 'FAIL'} credits {bal_before}->{bal_after}; "
                  "TSV row left unchanged (status stays queued)", flush=True)
            return 0 if ok else 1

        labels = (["720p Upscaled", "360p Original size"] if args.account == "personal"
                  and row["model"].startswith("omni")
                  else ["360p Original size", "720p Original size"])
        dl = drv.step("download", 420000, downloadTimeoutMs=300000, downloadLabels=labels)
        print(f"[flow] download clicked: {dig(dl, {'downloadLabel'})}", flush=True)
        # v5flowday fix: filter-deleted clips throw FLOW_DELETED in-page
        # (credits refunded); exit fast instead of polling ~/Downloads.
        if "FLOW_DELETED" in json.dumps(dl):
            sys.exit("FLOW_DELETED: clip deleted by Flow filter (credits refunded); TSV unchanged - mark flow_deleted / retake per brief")
        # v5flowday fix: no in-page download click happened, so polling
        # ~/Downloads for 300 s cannot succeed; exit fast (TSV unchanged).
        if dig(dl, {"downloadLabel"}) is None:
            sys.exit("download step failed (no label clicked; see step output above); TSV unchanged")

        mp4 = None
        for _ in range(60):
            mp4 = newest_download(before_keys)
            if mp4:
                break
            time.sleep(5)
        if not mp4:
            sys.exit("download finished in-page but no new mp4 appeared in ~/Downloads")
        dest = SB / out_rel
        shutil.move(str(mp4), str(dest))
        print(f"[flow] moved {mp4} -> {dest} probe={json.dumps(ffprobe(dest))[:600]}", flush=True)

        bal_after, _ = drv.balance()
        print(f"[flow] balance after: {bal_after}", flush=True)
        row["status"] = "done"
        row["take"] = str(take)
        row["out"] = out_rel
        row["account"] = args.account
        row["credits"] = str(bal_before - bal_after) if bal_before is not None and bal_after is not None else ""
        save_rows(rows)
        print(f"[flow] TSV updated: {row['id']} status=done credits={row['credits']} out={out_rel}", flush=True)
        return 0
    finally:
        drv.close_tab()
        print(f"[flow] balance before={bal_before} after={bal_after}", flush=True)


if __name__ == "__main__":
    sys.exit(main())
