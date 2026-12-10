"""v8veo lane helper: stepwise Flow driving via browse CLI (Helium).

Subcommands (state in state.json: tab, account, beat, take):
  open --account work|personal
  balance --event before|after|check
  prepare --beat v7_03 --take 1 [--prompt-file PATH]
  probe
  decide --approve|--reject
  download
  close
Uses lane-local flow_v8_drive.js (copy of runs/tools/flow_drive.js plus
confirm_probe/confirm_decide). Never clicks "Always approve in project".
"""
import argparse, json, re, shutil, subprocess, sys, time, datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]  # productions/tuong-gioi-storyboard/v7/lanes/v7flow -> motion-bits
PROJ = Path("C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard")
V7 = PROJ / "v8/prod"
JS = HERE / "flow_v8_drive.js"
TEMP = Path("C:/Users/tukum/AppData/Local/Temp")
CREDITS = V7 / "CREDITS.md"
BIBLE = V7 / "frames"
TAKES = V7 / "takes"
URLS = {"work": "https://flow.google.com/u/0/", "personal": "https://flow.google.com/u/1/"}
STATE = HERE / "state.json"
DOWNLOADS = Path.home() / "Downloads"
FRAG = {8: "Veo 3.1 Lite, 8 seconds, Frames to Video"}
SHOTS=["s01","s04","s06","s07","s08","s09a","s09b"]
DUR = {s: 8 for s in SHOTS}
SHORT = {s: f"v8_{s}" for s in SHOTS}


def browse_exe():
    p = Path.home() / ".local/bin/browse.exe"
    return str(p) if p.exists() else (shutil.which("browse") or sys.exit("browse not found"))


def run_cli(args, timeout=120):
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def parse_json_maybe(text):
    try:
        return json.loads(text)
    except Exception:
        pass
    i = text.find("{")
    if i >= 0:
        try:
            return json.JSONDecoder().raw_decode(text[i:])[0]
        except Exception:
            return None
    return None


def dig(obj, keys):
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


def load_state():
    return json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}


def save_state(s):
    STATE.write_text(json.dumps(s, indent=1), encoding="utf-8")


def write_job(state, step, **extra):
    job = {"step": step, "id": state.get("beat", "v8veo"), "dryRun": False, "noEnd": False}
    if state.get("beat"):
        job["startTemp"] = str(TEMP / f"flow_{SHORT[state['beat']]}_start.png")
        job["endTemp"] = str(TEMP / f"flow_{SHORT[state['beat']]}_end.png")
    job.update(extra)
    (TEMP / "flow_job.json").write_text(json.dumps(job), encoding="utf-8")
    return job


def step(state, name, timeout_ms, **extra):
    write_job(state, name, **extra)
    print(f"[lane] step={name} tab={state.get('tab')}", flush=True)
    rc, out = run_cli([browse_exe(), "execute", "--tab", str(state["tab"]), "--file", str(JS),
                       "--timeoutMs", str(timeout_ms)], timeout=int(timeout_ms / 1000) + 180)
    print(out[-4000:], flush=True)
    res = parse_json_maybe(out)
    (HERE / f"last_{name}.txt").write_text(out, encoding="utf-8")
    return res, out


def get_running():
    p=HERE/"running_spent.txt"
    try: return int(p.read_text().strip())
    except Exception: return 0
def set_running(v):
    (HERE/"running_spent.txt").write_text(str(v))
def log_credit(state, event, balance, note="", running_spent=None):
    if not CREDITS.exists():
        CREDITS.write_text(
            "# v8 Credits ledger (v8veo)\n\n"
            "Hard cap: 100 credits total, <=2 takes/shot. Order: /u/0 work first if >=10, then /u/1 personal Pro.\n"
            "Model: Veo 3.1 Lite F2V native 720p, 10 credits flat 8s. Frames-only (no @Linh).\n\n"
            "| time_utc | account | shot_take | event | balance | running_spent | note |\n"
            "|---|---|---|---|---|---|---|\n", encoding="utf-8")
    ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    beat_take = f"{state.get('beat','-')}_t{state.get('take','-')}"
    with CREDITS.open("a", encoding="utf-8") as f:
        rs = get_running() if running_spent is None else running_spent
        f.write(f"| {ts} | {state.get('account','-')} | {beat_take} | {event} | {balance} | {rs} | {note} |\n")
    print(f"[credits] logged {event} balance={balance}", flush=True)


def do_balance(state, event, note=""):
    res, out = step(state, "balance", 90000)
    bal = dig(res, {"balance"})
    if bal is None:
        m = re.search(r"([0-9][0-9,]*)\s*(?:Google Flow credits|AI credits)", out)
        bal = int(m.group(1).replace(",", "")) if m else None
    print(f"BALANCE={bal}", flush=True)
    log_credit(state, event, bal, note)
    return bal


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("open"); p.add_argument("--account", choices=["work", "personal"], required=True)
    p = sub.add_parser("balance"); p.add_argument("--event", default="check"); p.add_argument("--note", default="")
    sub.add_parser("close")
    p = sub.add_parser("prepare"); p.add_argument("--beat", required=True, choices=list(DUR)); p.add_argument("--take", type=int, default=1); p.add_argument("--prompt-file", default=None)
    sub.add_parser("probe")
    p = sub.add_parser("decide"); g = p.add_mutually_exclusive_group(required=True); g.add_argument("--approve", action="store_true"); g.add_argument("--reject", action="store_true")
    sub.add_parser("download")
    args = ap.parse_args()

    if args.cmd == "open":
        rc, out = run_cli([browse_exe(), "tabs", "--action", "new", "--browser", "helium", "--url", URLS[args.account]], timeout=120)
        print(out[-2000:])
        obj = parse_json_maybe(out)
        tab = dig(obj, {"tab", "tabId", "id"}) if obj else None
        if tab is None:
            m = re.search(r'"tab"\s*:\s*"?([A-Za-z0-9_-]+)"?', out); tab = m.group(1) if m else None
        if not tab:
            sys.exit("could not parse tab id")
        save_state({"tab": str(tab), "account": args.account})
        print(f"OPENED tab={tab} account={args.account} url={URLS[args.account]}")
        return 0

    s = load_state()
    if not s.get("tab"):
        sys.exit("no state/tab; run open first")

    if args.cmd == "close":
        rc, out = run_cli([browse_exe(), "tabs", "--action", "close", "--tab", str(s["tab"])], timeout=60)
        print(out[-1000:]); print(f"CLOSED rc={rc}")
        STATE.unlink(missing_ok=True)
        return 0

    if args.cmd == "balance":
        do_balance(s, args.event, args.note); return 0

    if args.cmd == "prepare":
        s["beat"], s["take"] = args.beat, args.take; save_state(s)
        shutil.copy2(BIBLE / f"{args.beat}_start.png", TEMP / f"flow_{SHORT[args.beat]}_start.png")
        shutil.copy2(BIBLE / f"{args.beat}_end.png", TEMP / f"flow_{SHORT[args.beat]}_end.png")
        if args.prompt_file:
            prompt_body = Path(args.prompt_file).read_text(encoding="utf-8")
        else:
            prompt_body = (HERE / "prompts" / f"{args.beat}_prompt.txt").read_text(encoding="utf-8")
        dur = DUR[args.beat]
        prompt = (f"Make ONE video with Veo 3.1 Lite, 8 seconds, Frames to Video: first frame "
                  f"flow_{SHORT[args.beat]}_start.png, last frame flow_{SHORT[args.beat]}_end.png "
                  f"(10 credits). {prompt_body}")
        (HERE / f"prompt_{args.beat}_t{args.take}.txt").write_text(prompt, encoding="utf-8")
        print("PROMPT:\n" + prompt)
        res, out = step(s, "prepare", 300000, promptText=prompt)
        print(f"PREPARE ingredients={dig(res, {'ingredientCount'})} uploaded={dig(res, {'uploaded'})} url={dig(res, {'url'})}")
        return 0

    if args.cmd == "probe":
        res, out = step(s, "confirm_probe", 300000, confirmTimeoutMs=240000)
        (HERE / f"probe_{s.get('beat')}_t{s.get('take')}.json").write_text(json.dumps(res, indent=1), encoding="utf-8", errors="replace") if res else None
        print("PROBE_RESULT:\n" + json.dumps(res, indent=1)[:6000] if res else out[-6000:])
        return 0

    if args.cmd == "decide":
        decision = "Approve" if args.approve else "Reject"
        res, out = step(s, "confirm_decide", 90000, decision=decision)
        print(f"DECIDE clicked={dig(res, {'clickedRadio'})}")
        return 0

    if args.cmd == "download":
        dest = TAKES / f"{s['beat']}_t{s['take']}.mp4"
        before = {(p.stat().st_mtime, p.stat().st_size) for p in DOWNLOADS.glob("*.mp4")}
        res, out = step(s, "download", 600000, downloadTimeoutMs=420000, downloadLabels=["720p Original size"])
        if res and "FLOW_DELETED" in json.dumps(res):
            print("FLOW_DELETED"); return 2
        if dig(res, {"downloadLabel"}) is None:
            print("DOWNLOAD_FAILED no label"); return 1
        mp4 = None
        for _ in range(60):
            cands = [p for p in DOWNLOADS.glob("*.mp4") if (p.stat().st_mtime, p.stat().st_size) not in before]
            if cands:
                mp4 = max(cands, key=lambda p: p.stat().st_mtime); break
            time.sleep(5)
        if not mp4:
            print("DOWNLOAD_FAILED no new mp4"); return 1
        shutil.move(str(mp4), str(dest))
        print(f"MOVED {mp4} -> {dest} size={dest.stat().st_size}")
        r = subprocess.run([shutil.which("ffprobe"), "-v", "error", "-show_entries",
                            "format=duration,size,bit_rate:stream=width,height,codec_name,r_frame_rate,nb_frames",
                            "-of", "json", str(dest)], capture_output=True, text=True, timeout=60)
        print("FFPROBE:\n" + (r.stdout or "") + (r.stderr or ""))
        (HERE / f"{s['beat']}_t{s['take']}_ffprobe.json").write_text(r.stdout or "{}", encoding="utf-8")
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
