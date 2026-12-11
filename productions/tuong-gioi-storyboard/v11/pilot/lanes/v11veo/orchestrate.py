"""Orchestrate v11veo runner per beat, work first then personal.

Rules (brief v11veo):
- Order is the --beats order given (first takes: b09,b10,b11r,b07,b08,b01..b06,b12).
- Per beat: try work; rc3 (balance<10 / probe not Lite-10) -> try personal same beat.
  rc0 -> done. rc1 pre-approve failure (running_spent unchanged, no take file) -> retry
  the same account once, then record FAIL and move on (stall rule: fail twice = note + move on).
  rc1 after approve (running_spent increased, no file) -> do NOT retry blindly (would
  double-spend); record FAIL_AFTER_APPROVE and move on for manual adjudication.
- BLOCK (captcha/2FA/sign-in words) -> stop everything (brief: stop, close tab, report).
- Project cap enforced in lane.py decide guard (running+10 <= 150); orchestrator also
  refuses to start a beat if running+10 > 150.
- After a successful take, make the 3 fps strip with ffmpeg and record ffprobe.
Usage: python -X utf8 orchestrate.py --take 1 [--beats b09,b10,...]
"""
import argparse, json, re, shutil, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNNER = HERE / "run_v11veo.py"
TAKES = HERE.parents[1] / "takes"
ORDER = ["b09", "b10", "b11r", "b07", "b08", "b01", "b02", "b03", "b04", "b05", "b06", "b12"]
LOG = HERE / "orchestrate_log.jsonl"


def log(obj):
    obj["ts"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")
    print(json.dumps(obj, ensure_ascii=False), flush=True)


def running():
    try:
        return int((HERE / "running_spent.txt").read_text().strip())
    except Exception:
        return 0


def make_strip(beat, take):
    mp4 = TAKES / f"{beat}.mp4"
    if not mp4.exists():
        return None
    out = HERE / (f"strip_{beat}.png" if take == 1 else f"strip_{beat}_t{take}.png")
    ff = shutil.which("ffmpeg")
    r = subprocess.run([ff, "-y", "-v", "error", "-i", str(mp4), "-vf", "fps=3,scale=320:-2,tile=6x4", "-frames:v", "1", str(out)],
                       capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        log({"event": "strip_fail", "beat": beat, "stderr": (r.stderr or "")[-400:]})
        return None
    # also keep a take-tagged copy for retake comparisons
    if take == 1:
        shutil.copy2(out, HERE / f"strip_{beat}_t1.png")
    log({"event": "strip_ok", "beat": beat, "take": take, "strip": str(out), "bytes": out.stat().st_size})
    return str(out)


def ffprobe(beat):
    mp4 = TAKES / f"{beat}.mp4"
    if not mp4.exists():
        return None
    r = subprocess.run([shutil.which("ffprobe"), "-v", "error", "-show_entries",
                        "format=duration,size:stream=width,height,codec_name,nb_frames", "-of", "json", str(mp4)],
                       capture_output=True, text=True, timeout=60)
    try:
        return json.loads(r.stdout)
    except Exception:
        return {"raw": (r.stdout or "")[-500:]}


def run_one(beat, take, account):
    before = running()
    log({"event": "attempt_start", "beat": beat, "take": take, "account": account, "running_before": before})
    cmd = [sys.executable, "-X", "utf8", str(RUNNER), "--account", account, "--beats", beat, "--take", str(take)]
    t0 = time.time()
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=2400)
    out = (r.stdout or "") + (r.stderr or "")
    tail = out[-6000:]
    logpath = HERE / f"runner_{beat}_t{take}_{account}_{int(t0)}.log"
    logpath.write_text(out, encoding="utf-8", errors="replace")
    after = running()
    blocked = "BLOCK_DETECTED" in out
    res = {"event": "attempt_end", "beat": beat, "take": take, "account": account, "rc": r.returncode,
           "running_before": before, "running_after": after, "secs": round(time.time() - t0, 1),
           "blocked": blocked, "log": str(logpath), "tail": tail[-1500:]}
    log(res)
    return r.returncode, before, after, blocked, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--beats", default=",".join(ORDER))
    ap.add_argument("--take", type=int, default=1)
    args = ap.parse_args()
    beats = [b.strip() for b in args.beats.split(",") if b.strip()]
    take = args.take
    summary = {}
    for beat in beats:
        dest = TAKES / f"{beat}.mp4"
        if take == 1 and dest.exists():
            log({"event": "skip_exists", "beat": beat, "take": take, "bytes": dest.stat().st_size})
            summary[beat] = "exists"
            continue
        if running() + 10 > 200:  # EXTENSION 2026-12-12: cap raised 150 -> 200 (t1m0/user)
            log({"event": "cap_stop", "beat": beat, "running": running()})
            summary[beat] = "cap"
            break
        outcome = None
        # account loop: work, then personal on rc3; one pre-approve retry per account
        for account in ("work", "personal"):
            if outcome:
                break
            for attempt in (1, 2):
                rc, before, after, blocked, out = run_one(beat, take, account)
                if blocked:
                    log({"event": "BLOCK_STOP_ALL", "beat": beat, "account": account})
                    summary[beat] = "blocked"
                    summary["_blocked"] = True
                    return summary
                if rc == 0 and dest.exists():
                    make_strip(beat, take)
                    summary[beat] = {"ok": True, "account": account, "ffprobe": ffprobe(beat)}
                    outcome = "ok"
                    break
                if rc == 3:
                    log({"event": "switch_account", "beat": beat, "from": account})
                    break  # try next account (no retry same account)
                # rc==1 or other failure
                if after > before:
                    if dest.exists():
                        make_strip(beat, take)
                        summary[beat] = {"ok_partial_file": True, "account": account}
                        outcome = "ok"
                        break
                    log({"event": "fail_after_approve_no_retry", "beat": beat, "account": account,
                         "running_before": before, "running_after": after})
                    summary[beat] = "fail_after_approve"
                    outcome = "fail_after_approve"
                    break
                # pre-approve failure: retry once on same account, then give up on this account
                if attempt == 2:
                    log({"event": "fail_twice_give_up_account", "beat": beat, "account": account})
                    break
                log({"event": "retry_once_preapprove", "beat": beat, "account": account, "attempt": attempt})
            # end attempts
        if not outcome:
            summary.setdefault(beat, "failed_both_accounts")
        log({"event": "beat_done", "beat": beat, "take": take, "outcome": summary.get(beat), "running": running()})
    log({"event": "orchestrate_complete", "take": take, "summary": {k: (v if isinstance(v, str) else "ok") for k, v in summary.items()}, "running": running()})
    (HERE / f"orchestrate_summary_t{take}.json").write_text(json.dumps(summary, indent=1, default=str), encoding="utf-8")
    return summary


if __name__ == "__main__":
    main()
