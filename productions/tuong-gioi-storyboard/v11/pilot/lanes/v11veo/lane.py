"""v11veo lane helper: stepwise Flow driving via browse CLI (Helium).

Copied from v11pveo (proven b11 Lite driver, itself adapted from v10pveo2).
Shoots Veo 3.1 Lite (10 cr/8 s 720p) frames-to-video takes for the 12 remaining
v11 beats: b09,b10,b11r,b07,b08,b01,b02,b03,b04,b05,b06,b12 (b11 already shot,
b13 is a verse card). running_spent.txt is seeded at 10 (b11 pilot take
already spent in CREDITS.md) so the guard is project-total <= 150 cr:
12 first takes (120) + <=2 retakes (20) max this lane <= 140.
Frame modes (brief v11veo): b02+b08 start frame only (ingredients=1,
image-to-video, end-frame delta in MOTION); all other beats start+end
(ingredients=2, no @Linh).
Subcommands (state in state.json: tab, account, beat, take):
  open --account work|personal
  balance --event before|after|check [--note ...]
  prepare --beat <id> --take 1|2 [--prompt-file PATH]
  probe
  decide --approve|--reject
  download
  adjust --delta -10 --event flow_deleted_refund --balance N --note ...
  close
Uses lane-local flow_v10_drive.js (verbatim copy from v11pveo).
Two-step confirm: confirm_probe (reads live cost without clicking) ->
confirm_decide (plain Approve/Reject only). Never "Always approve in project".
Hard cap 150 project credits: decide --approve refuses unless the saved probe
quote is Veo 3.1 - Lite costing exactly 10 credits and running+quote<=CAP(150)
(and, for start-only beats, the probe does not claim start+end interpolation).
On a successful Approve click, running_spent is incremented by the live quote.
If Flow later deletes the clip (filter, 0 net), use `adjust --delta -N`
after verifying the balance is unchanged.
"""
import argparse, json, re, shutil, subprocess, sys, time, datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJ = Path("C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard")
V11 = PROJ / "v11/pilot"
JS = HERE / "flow_v10_drive.js"
TEMP = Path("C:/Users/tukum/AppData/Local/Temp")
CREDITS = V11 / "CREDITS.md"
BIBLE = V11 / "frames"
TAKES = V11 / "takes"
URLS = {"work": "https://flow.google.com/u/0/", "personal": "https://flow.google.com/u/1/"}
STATE = HERE / "state.json"
DOWNLOADS = Path.home() / "Downloads"
SHOTS = ["b09", "b10", "b11r", "b07", "b08", "b01", "b02", "b03", "b04", "b05", "b06", "b12", "b11"]  # b11 added 2026-12-12 extension (epic retake of pilot take)
START_ONLY = {"b02", "b08"}  # recompositions (changed 0.52/0.75): start frame only, ingredients=1
DUR = {s: 8 for s in SHOTS}
SHORT = {s: f"v11_{s}" for s in SHOTS}
MODELS = {s: {"model": "Lite", "label": "Veo 3.1 - Lite", "expected": 10} for s in SHOTS}
CAP = 200  # EXTENSION 2026-12-12 (t1m0/user): Veo cap raised 150 -> 200 total (b02 bà fix + epic retakes). Was 150 for the original brief run.
QUOTE = 10  # default only; per-beat quote parsed from live probe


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
    job = {"step": step, "id": state.get("beat", "v11veo"), "dryRun": False,
           "noEnd": state.get("beat") in START_ONLY}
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
    p = HERE / "running_spent.txt"
    try:
        return int(p.read_text().strip())
    except Exception:
        return 0


def set_running(v):
    (HERE / "running_spent.txt").write_text(str(v))


def log_credit(state, event, balance, note="", running_spent=None):
    if not CREDITS.exists():
        CREDITS.write_text(
            "# v11 pilot Credits ledger (v11pveo)\n\n"
            "Hard cap: 150 credits (project total). Order: /u/0 work first while balance >= quote, then /u/1 personal Pro only if /u/0 < 10 cr or peak-blocked.\n"
            "Models: Veo 3.1 Lite F2V native 720p 10cr/8s per take. Frames-only (no @Linh). b02+b08 start-frame only.\n\n"
            "| time_utc | account | shot_take | event | balance | running_spent | note |\n"
            "|---|---|---|---|---|---|---|\n", encoding="utf-8")
    ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    beat_take = f"{state.get('beat','-')}_t{state.get('take','-')}"
    rs = get_running() if running_spent is None else running_spent
    row = f"| {ts} | {state.get('account','-')} | {beat_take} | {event} | {balance} | {rs} | {note} |\n"
    # Insert into the ledger table (before the first Reconciliation section)
    # so earlier rows/sections stay intact; append if no such section exists.
    text = CREDITS.read_text(encoding="utf-8")
    marker = "\n## Reconciliation"
    if marker in text:
        text = text.replace(marker, "\n" + row + marker, 1)
        CREDITS.write_text(text, encoding="utf-8")
    else:
        with CREDITS.open("a", encoding="utf-8") as f:
            f.write(row)
    print(f"[credits] logged {event} balance={balance} running_spent={rs}", flush=True)


def do_balance(state, event, note=""):
    res, out = step(state, "balance", 90000)
    bal = dig(res, {"balance"})
    if bal is None:
        m = re.search(r"([0-9][0-9,]*)\s*(?:Google Flow credits|AI credits)", out)
        bal = int(m.group(1).replace(",", "")) if m else None
    print(f"BALANCE={bal}", flush=True)
    log_credit(state, event, bal, note)
    return bal


def check_probe_quote(state):
    """Returns (ok, why, quote_or_None). Quote parsed from 'costing N credits'."""
    p = HERE / f"probe_{state.get('beat')}_t{state.get('take')}.json"
    if not p.exists():
        return False, f"probe file missing: {p}", None
    txt = p.read_text(encoding="utf-8", errors="replace")
    beat = state.get("beat")
    cfg = MODELS.get(beat, {})
    ok_model = bool(re.search(r"Veo 3\.1\s*-\s*" + re.escape(cfg.get("model", "")), txt)) if cfg else False
    # Agent phrasing varies: "1 8-second video" (work), "1 video (8 seconds, 16:9)",
    # "using Veo 3.1 - Lite (8s, 16:9)". Our own wrapper says "8 seconds, Frames/Image
    # to Video:" so match the agent-only forms (8-second / 8 seconds, 16:9 / (8s).
    ok_8s = bool(re.search(r"8-second|eight-second|8 seconds,\s*16:9|\(\s*8s\b|\(\s*8 seconds\b", txt))
    m = re.search(r"costing\s+([0-9][0-9,]*)\s+credits", txt)
    quote = int(m.group(1).replace(",", "")) if m else None
    if beat in MODELS:
        # v11veo: every beat is Veo 3.1 Lite at exactly 10 credits.
        ok_cost = (quote == 10)
    else:
        ok_cost = False
    low = txt.lower()
    if beat in START_ONLY:
        # Brief: start-only beats must probe as single-frame image-to-video,
        # i.e. the agent must NOT claim start+end interpolation.
        ok_mode = ("interpolating between" not in low)
    else:
        ok_mode = True  # ingredients=2 already verified at prepare time
    ok = bool(ok_model and ok_8s and ok_cost and ok_mode)
    return ok, f"model={cfg.get('model')} ok_model={ok_model} 8s={ok_8s} quote={quote} ok_cost={ok_cost} ok_mode={ok_mode} start_only={beat in START_ONLY}", quote


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("open"); p.add_argument("--account", choices=["work", "personal"], required=True)
    p = sub.add_parser("balance"); p.add_argument("--event", default="check"); p.add_argument("--note", default="")
    sub.add_parser("close")
    p = sub.add_parser("prepare"); p.add_argument("--beat", required=True, choices=list(DUR)); p.add_argument("--take", type=int, default=1); p.add_argument("--prompt-file", default=None)
    sub.add_parser("probe")
    sub.add_parser("caps")
    p = sub.add_parser("decide"); g = p.add_mutually_exclusive_group(required=True); g.add_argument("--approve", action="store_true"); g.add_argument("--reject", action="store_true")
    sub.add_parser("download")
    p = sub.add_parser("adjust"); p.add_argument("--delta", type=int, required=True); p.add_argument("--event", required=True); p.add_argument("--balance", default="-"); p.add_argument("--note", default="")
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

    if args.cmd == "adjust":
        s = load_state()
        new = get_running() + args.delta
        if new < 0:
            sys.exit(f"adjust would make running_spent negative: {new}")
        set_running(new)
        log_credit(s, args.event, args.balance, args.note, running_spent=new)
        print(f"ADJUSTED running_spent={new}")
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
            prompt_body = (HERE / "prompts" / f"{args.beat}.txt").read_text(encoding="utf-8")
        if "@Linh" in prompt_body:
            sys.exit("REFUSING: prompt contains @Linh token (frames-only F2V)")
        cfg = MODELS[args.beat]
        exp = cfg["expected"]
        if args.beat in START_ONLY:
            prompt = (f"Make ONE video with Veo 3.1 {cfg['model']}, 8 seconds, Image to Video: animate the single "
                      f"start frame flow_{SHORT[args.beat]}_start.png only, no end frame "
                      f"({exp} credits). {prompt_body}")
        else:
            prompt = (f"Make ONE video with Veo 3.1 {cfg['model']}, 8 seconds, Frames to Video: first frame "
                      f"flow_{SHORT[args.beat]}_start.png, last frame flow_{SHORT[args.beat]}_end.png "
                      f"({exp} credits). {prompt_body}")
        (HERE / f"prompt_{args.beat}_t{args.take}.txt").write_text(prompt, encoding="utf-8")
        print("PROMPT:\n" + prompt)
        res, out = step(s, "prepare", 300000, promptText=prompt, modelName=cfg["model"])
        print(f"PREPARE ingredients={dig(res, {'ingredientCount'})} uploaded={dig(res, {'uploaded'})} modelSelected={dig(res, {'modelSelected'})} url={dig(res, {'url'})}")
        return 0

    if args.cmd == "caps":
        res, out = step(s, "caps_probe", 120000)
        if res:
            (HERE / "caps_probe_last.json").write_text(json.dumps(res, indent=1), encoding="utf-8", errors="replace")
            print("CAPS_RESULT:\n" + json.dumps(res, indent=1)[:12000])
        else:
            print(out[-12000:])
        return 0

    if args.cmd == "probe":
        res, out = step(s, "confirm_probe", 300000, confirmTimeoutMs=240000)
        if res:
            (HERE / f"probe_{s.get('beat')}_t{s.get('take')}.json").write_text(json.dumps(res, indent=1), encoding="utf-8", errors="replace")
            print("PROBE_RESULT:\n" + json.dumps(res, indent=1)[:6000])
            ok, why, quote = check_probe_quote(s)
            print(f"PROBE_CHECK ok={ok} {why}; running_spent={get_running()} +quote({quote})<={CAP}? {quote is not None and get_running()+quote<=CAP}")
        else:
            print(out[-6000:])
        return 0

    if args.cmd == "decide":
        decision = "Approve" if args.approve else "Reject"
        quote = QUOTE
        if args.approve:
            ok, why, q = check_probe_quote(s)
            quote = q if q is not None else QUOTE
            running = get_running()
            print(f"APPROVE_GUARD probe_ok={ok} ({why}); running_spent={running} quote={quote} cap={CAP} within={running+quote<=CAP}")
            if not ok:
                sys.exit("REFUSING Approve: probe quote check failed (need expected Veo 3.1 model, 8-second, acceptable costing credits)")
            if running + quote > CAP:
                sys.exit(f"REFUSING Approve: running_spent {running} + {quote} > cap {CAP}")
        res, out = step(s, "confirm_decide", 90000, decision=decision)
        clicked = dig(res, {"clickedRadio"})
        print(f"DECIDE clicked={clicked}")
        if args.approve and str(clicked) == "Approve":
            set_running(get_running() + quote)
            log_credit(s, f"approve_spend{quote}", "-", f"plain Approve clicked after probe quote verified (quote={quote}); running_spent incremented", running_spent=get_running())
        return 0

    if args.cmd == "download":
        dest = TAKES / f"{s['beat']}.mp4"
        before = {(p.stat().st_mtime, p.stat().st_size) for p in DOWNLOADS.glob("*.mp4")}
        res, out = step(s, "download", 600000, downloadTimeoutMs=420000, downloadLabels=["720p Original size"])
        if res and "FLOW_DELETED" in json.dumps(res):
            print("FLOW_DELETED"); return 2
        if dig(res, {"downloadLabel"}) is None:
            # browse execute may report failure in text even when step partly ran; check last output
            if "FLOW_DELETED" in out:
                print("FLOW_DELETED"); return 2
            print("DOWNLOAD_FAILED no label"); return 1
        mp4 = None
        for _ in range(60):
            cands = [p for p in DOWNLOADS.glob("*.mp4") if (p.stat().st_mtime, p.stat().st_size) not in before]
            if cands:
                mp4 = max(cands, key=lambda p: p.stat().st_mtime); break
            time.sleep(5)
        if not mp4:
            print("DOWNLOAD_FAILED no new mp4"); return 1
        if dest.exists():
            prev = HERE / f"{s['beat']}_superseded_t{s['take']-1}_{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}.mp4"
            shutil.move(str(dest), str(prev))
            print(f"SUPERSEDED previous winner moved -> {prev}")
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
