"""Poll every 5 min for b09a+b09b readiness per brief-assemble task 2.

Ready = both mp4s exist and probe to ~4.0 s, AND tgink-s03.tsv has
ink-b09a and ink-b09b rows dated after 2026-12-09T00:41+07:00.
Exits 0 when ready, 2 at the 04:30 ICT deadline if still missing.
"""
import os
import subprocess
import sys
import time
from datetime import datetime, timezone, timedelta

SB = r"C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard"
TSV = os.path.join(SB, "tgink-s03.tsv")
ICT = timezone(timedelta(hours=7))
CUTOFF = datetime(2026, 12, 9, 0, 41, tzinfo=ICT)
DEADLINE = datetime(2026, 12, 9, 4, 30, tzinfo=ICT)
INTERVAL = 300  # 5 min


def log(msg):
    ts = datetime.now(ICT).strftime("%Y-%m-%dT%H:%M:%S+07:00")
    line = "%s %s" % (ts, msg)
    print(line, flush=True)


def mp4_ok(path):
    if not os.path.exists(path) or os.path.getsize(path) < 200000:
        return False
    try:
        out = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", path],
            capture_output=True, text=True, timeout=30)
        dur = float(out.stdout.strip().splitlines()[-1])
        return 3.9 <= dur <= 4.1
    except Exception:
        return False


def parse_date(s):
    s = s.strip()
    try:
        dt = datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=ICT)
    return dt


def tsv_ok():
    if not os.path.exists(TSV):
        return False, []
    found = {}
    with open(TSV, encoding="utf-8") as f:
        for row in f:
            cols = row.rstrip("\n").split("\t")
            if len(cols) >= 4 and cols[0].strip() in ("ink-b09a", "ink-b09b"):
                dt = parse_date(cols[3])
                if dt is not None and dt > CUTOFF:
                    found[cols[0].strip()] = cols[3].strip()
    return ("ink-b09a" in found and "ink-b09b" in found), sorted(found)


def main():
    log("wait_b09 start; cutoff=%s deadline=%s poll=%ds" % (
        CUTOFF.isoformat(), DEADLINE.isoformat(), INTERVAL))
    while True:
        a = mp4_ok(os.path.join(SB, "runs/ink/shots/b09a.mp4"))
        b = mp4_ok(os.path.join(SB, "runs/ink/shots/b09b.mp4"))
        t, rows = tsv_ok()
        log("check b09a.mp4=%s b09b.mp4=%s tsv_rows=%s ready=%s" % (
            a, b, ",".join(rows) or "none", (a and b and t)))
        if a and b and t:
            log("READY")
            return 0
        if datetime.now(ICT) >= DEADLINE:
            log("DEADLINE-MISSING b09a.mp4=%s b09b.mp4=%s tsv=%s" % (a, b, t))
            return 2
        time.sleep(INTERVAL)


if __name__ == "__main__":
    sys.exit(main())
