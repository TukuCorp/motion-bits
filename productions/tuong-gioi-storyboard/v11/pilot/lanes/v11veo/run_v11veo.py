"""v11veo runner: drives lane.py stepwise for given beats on one account.

ONE Helium tab (lane.py open), closed in finally (lane.py close).
Per beat: goto home -> balance before -> prepare (ingredients=2, or =1 for
start-only b02/b08) -> probe (must read Veo 3.1 - Lite, 10 credits; start-only
probe must not claim start+end interpolation) -> decide --approve (plain
Approve only; lane guard checks running+10<=150 project cap) ->
download 720p -> goto home -> balance after.
Stops (no spend beyond an already-approved take) on balance<10, probe fail
(rejects), download fail, or sign-in/captcha detection. Exit codes:
0 ok, 3 switch-account-needed (balance<10 or probe not Lite/10), 1 other error.
Usage: python -X utf8 run_v11veo.py --account work|personal --beats b09,b10 [--take 1]
"""
import argparse, json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LANE = HERE / "lane.py"
URLS = {"work": "https://flow.google.com/u/0/", "personal": "https://flow.google.com/u/1/"}
BLOCK_WORDS = ["captcha", "two-factor", "two factor", "verify it's you", "unusual activity"]
START_ONLY = {"b02", "b08"}


def run(cmd, timeout=900):
    print("\n$ " + " ".join(cmd), flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
    out = (r.stdout or "") + (r.stderr or "")
    print(out[-6000:], flush=True)
    low = out.lower()
    if any(w in low for w in BLOCK_WORDS) and "running_spent" not in low:
        raise RuntimeError(f"BLOCK_DETECTED words={[w for w in BLOCK_WORDS if w in low]}")
    return r.returncode, out


def lane(*args, timeout=900):
    return run([sys.executable, "-X", "utf8", str(LANE), *args], timeout=timeout)


def goto_home(account):
    state = json.loads((HERE / "state.json").read_text(encoding="utf-8"))
    js = HERE / "goto_home.js"
    js.write_text(f'await page.goto("{URLS[account]}", {{ timeout: 60000 }});\nawait page.waitForTimeout(4000);\nreturn {{ url: page.url(), title: await page.title() }};\n', encoding="utf-8")
    exe = str(Path.home() / ".local/bin/browse.exe")
    run([exe, "execute", "--tab", str(state["tab"]), "--file", str(js), "--timeoutMs", "120000"], timeout=240)


def set_beat(beat, take=1):
    p = HERE / "state.json"
    s = json.loads(p.read_text(encoding="utf-8"))
    s["beat"], s["take"] = beat, take
    p.write_text(json.dumps(s, indent=1), encoding="utf-8")


def balance(beat, take, event, note):
    set_beat(beat, take)
    rc, out = lane("balance", "--event", event, "--note", note, timeout=300)
    m = re.search(r"BALANCE=(\S+)", out)
    bal = m.group(1) if m else "?"
    print(f"[runner] balance event={event} -> {bal}", flush=True)
    return bal


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--account", choices=["work", "personal"], required=True)
    ap.add_argument("--beats", required=True, help="comma list, e.g. b09,b10")
    ap.add_argument("--take", type=int, default=1)
    args = ap.parse_args()
    beats = [b.strip() for b in args.beats.split(",") if b.strip()]
    opened = False
    rc_final = 0
    take = args.take
    try:
        rc, out = lane("open", "--account", args.account, timeout=300)
        if rc != 0:
            raise RuntimeError("open failed")
        opened = True
        for beat in beats:
            goto_home(args.account)
            bal_before = balance(beat, take, f"before_{beat}_t{take}", f"{args.account} home read before {beat} (v11veo)")
            if bal_before == "None" or bal_before == "?":
                raise RuntimeError(f"balance before {beat} unreadable ({bal_before}); stopping before spend")
            if int(bal_before) < 10:
                print(f"[runner] SWITCH_ACCOUNT_NEEDED {args.account} balance={bal_before} < 10 before {beat}", flush=True)
                rc_final = 3
                break
            rc, out = lane("prepare", "--beat", beat, "--take", str(take), timeout=600)
            m = re.search(r"ingredients=(\S+)", out)
            ing = m.group(1) if m else "?"
            want = "1" if beat in START_ONLY else "2"
            print(f"[runner] prepare {beat} ingredients={ing} want={want}", flush=True)
            if ing != want:
                print("[runner] ingredients mismatch after prepare; rejecting any confirm and stopping", flush=True)
                lane("decide", "--reject", timeout=300)
                raise RuntimeError(f"ingredients={ing} != {want} for {beat}")
            rc, out = lane("probe", timeout=900)
            ok = ("PROBE_CHECK ok=True" in out)
            print(f"[runner] probe {beat} ok={ok}", flush=True)
            if not ok:
                print("[runner] probe failed (not Lite/10cr/mode?) -> Reject, no spend, stopping (may be peak-blocked)", flush=True)
                lane("decide", "--reject", timeout=300)
                rc_final = 3
                break
            rc, out = lane("decide", "--approve", timeout=300)
            if "clicked=Approve" not in out:
                raise RuntimeError(f"approve click not confirmed for {beat}: {out[-1000:]}")
            rc, out = lane("download", timeout=1200)
            if rc != 0 or "MOVED " not in out:
                raise RuntimeError(f"download failed for {beat} rc={rc}")
            goto_home(args.account)
            bal_after = balance(beat, take, f"after_{beat}_t{take}", f"home re-read after {beat}_t{take} download (v11veo)")
            print(f"[runner] DONE {beat} take={take} before={bal_before} after={bal_after}", flush=True)
    except Exception as e:
        print(f"[runner] ERROR: {e}", flush=True)
        rc_final = 1
    finally:
        if opened:
            try:
                lane("close", timeout=180)
            except Exception as e:
                print(f"[runner] close failed: {e}", flush=True)
                try:
                    s = json.loads((HERE / "state.json").read_text(encoding="utf-8"))
                    exe = str(Path.home() / ".local/bin/browse.exe")
                    run([exe, "tabs", "--action", "close", "--tab", str(s["tab"])], timeout=120)
                    (HERE / "state.json").unlink(missing_ok=True)
                except Exception as e2:
                    print(f"[runner] last-resort close failed: {e2}", flush=True)
    print(f"[runner] EXIT rc={rc_final}", flush=True)
    return rc_final


if __name__ == "__main__":
    sys.exit(main())
