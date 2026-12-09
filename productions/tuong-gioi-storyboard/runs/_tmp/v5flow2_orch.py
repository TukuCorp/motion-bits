"""v5flow2 orchestrator: process ONE listed id fully (run/retry/retake/dims/strip/gate).

Usage: python -X utf8 runs/_tmp/v5flow2_orch.py --id f13
State: runs/_tmp/v5flow2/state.json ; logs: runs/_tmp/v5flow2/<id>_a<N>.log
Rules from v5-brief-v5flow2.md. Personal account only. Stops (state.stopped)
on second non-deleted failure or when known personal drop >= 40 before an attempt.
"""
import argparse, csv, json, re, shutil, subprocess, sys, time
from pathlib import Path

SB = Path(__file__).resolve().parents[2]
TMP = SB / "runs/_tmp/v5flow2"
TSV = SB / "runs/tools/flow_queue.tsv"
COLS = ["id", "beat", "start_png", "end_png", "model", "prompt", "take",
        "status", "credits", "account", "out"]
TARGETS = ["f13", "f14", "f24", "f26", "f27", "f02", "f25", "f30"]
TMP.mkdir(parents=True, exist_ok=True)
STATE_P = TMP / "state.json"
REWORD = {
    "f13": "The student tumbles backward and turns upside down in mid-air, knees tucking and hair streaming upward. Locked camera unless stated. No new objects, no impact effects, keep the exact black-and-white ink-wash style.",
    "f14": "The student completes the tumble head-first with arms stretching down toward the stream of coins below. Locked camera unless stated. No new objects, no impact effects, keep the exact black-and-white ink-wash style.",
    "f24": "The figure swings the axe down diagonally from behind his head toward the serpent. Locked camera unless stated. No new objects, no impact effects, keep the exact black-and-white ink-wash style.",
    "f26": "The mountain peak rises higher above the waves while the curling wave crashes against its base. Locked camera unless stated. No new objects, no impact effects, keep the exact black-and-white ink-wash style.",
    "f27": "The phoenix above the heroes beats its spread wings downward once, wingtips sweeping lower. Locked camera unless stated. No new objects, no impact effects, keep the exact black-and-white ink-wash style.",
    "f02": "The sorcerer thrusts his open hand forward, dark smoke bursting outward from his palm. Locked camera unless stated. No new objects, no impact effects, keep the exact black-and-white ink-wash style.",
    "f25": "The figure raises both arms higher as the great rock peak beside him begins rising upward. Locked camera unless stated. No new objects, no impact effects, keep the exact black-and-white ink-wash style.",
    "f30": "The student's eye blinks shut, the upper lid lowering over the eye while the teal tear stays on the lower lid. Locked camera unless stated. No new objects, no impact effects, keep the exact black-and-white ink-wash style.",
}


def load_state():
    if STATE_P.exists():
        return json.loads(STATE_P.read_text(encoding="utf-8"))
    return {"initial_balance": None, "last_balance": None, "stopped": None, "ids": {}}


def save_state(st):
    STATE_P.write_text(json.dumps(st, indent=2), encoding="utf-8")


def load_rows():
    with open(TSV, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def save_rows(rows):
    with open(TSV, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, delimiter="\t", fieldnames=COLS)
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in COLS})


def get_row(rows, rid):
    return next((r for r in rows if r["id"] == rid), None)


def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "stream=width,height", "-of", "json", str(path)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    try:
        s = json.loads(r.stdout)["streams"][0]
        return int(s["width"]), int(s["height"])
    except Exception:
        return None


def parse_balances(text):
    before = re.findall(r"\[flow\] balance before: (\d+)", text)
    after = re.findall(r"\[flow\] balance after: (\d+)", text)
    fin = re.findall(r"balance before=(\d+) after=(\d+|None)", text)
    b = int(before[-1]) if before else (int(fin[-1][0]) if fin else None)
    a = int(after[-1]) if after else (int(fin[-1][1]) if fin and fin[-1][1] != "None" else None)
    return b, a


def run_flow(rid, st, attempt):
    log = TMP / f"{rid}_a{attempt}.log"
    print(f"[orch] run_flow {rid} attempt {attempt} -> {log}", flush=True)
    r = subprocess.run([sys.executable, "-X", "utf8", "runs/tools/flow_run.py",
                        "--id", rid, "--account", "personal"],
                       cwd=str(SB), capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=1800)
    text = (r.stdout or "") + (r.stderr or "")
    log.write_text(text, encoding="utf-8")
    print(text[-3000:], flush=True)
    b, a = parse_balances(text)
    if st["initial_balance"] is None and b is not None:
        st["initial_balance"] = b
    if a is not None:
        st["last_balance"] = a
    elif b is not None:
        st["last_balance"] = b
    save_state(st)
    rows = load_rows()
    row = get_row(rows, rid)
    deleted = "FLOW_DELETED" in text
    if r.returncode == 0 and row and row["status"] == "done":
        return "done", log, b, a, row
    if deleted:
        return "deleted", log, b, a, row
    return "failed", log, b, a, row


def cap_hit(st):
    if st["initial_balance"] is not None and st["last_balance"] is not None:
        return (st["initial_balance"] - st["last_balance"]) >= 40
    return False


def process(rid, st):
    """Returns (outcome, detail_row, attempts_info). outcome: done|deleted|failed|cap|stopped"""
    info = {"attempts": []}
    for attempt in (1, 2):
        if st.get("stopped"):
            return "stopped", None, info
        if cap_hit(st):
            info["cap_drop"] = st["initial_balance"] - st["last_balance"]
            return "cap", None, info
        outcome, log, b, a, row = run_flow(rid, st, attempt)
        info["attempts"].append({"n": attempt, "outcome": outcome, "log": str(log),
                                 "bal_before": b, "bal_after": a, "rc_log_tail": log.read_text(encoding="utf-8", errors="replace")[-2000:]})
        save_state(st)
        if outcome in ("done", "deleted"):
            return outcome, row, info
        print(f"[orch] {rid} attempt {attempt} failed other; {'rerunning once' if attempt == 1 else 'STOPPING'}", flush=True)
        if attempt == 2:
            tail = "\n".join(log.read_text(encoding="utf-8", errors="replace").splitlines()[-20:])
            st["stopped"] = {"id": rid, "reason": "second failure", "log": str(log), "last20": tail}
            save_state(st)
            return "failed", row, info
    return "failed", None, info


def find_project_url(text):
    m = re.findall(r"https://flow\.google\.com/[^\s\"'\\]+", text)
    m = [x.rstrip(",)") for x in m]
    edits = [x for x in m if "/edit/" in x]
    if edits:
        return edits[-1]
    return m[-1] if m else None


def browse_exe():
    return str(Path.home() / ".local/bin/browse.exe")


def recovery_720(rid, row, dest, st, src_log):
    """Reopen project, retry 720p Upscaled download once. Returns note string."""
    text = src_log.read_text(encoding="utf-8", errors="replace")
    url = find_project_url(text)
    if not url:
        return f"640x360 and no project URL found in {src_log.name}; 720p retry NOT possible from log"
    proj = url.split("/edit/")[0]
    print(f"[orch] recovery720 {rid} project={proj}", flush=True)
    exe = browse_exe()
    downloads = Path.home() / "Downloads"
    before = {(p.stat().st_mtime, p.stat().st_size) for p in downloads.glob("*.mp4")}
    tab = None
    note = ""
    jobp = Path("C:/Users/tukum/AppData/Local/Temp/flow_job.json")
    try:
        r = subprocess.run([exe, "tabs", "--action", "new", "--browser", "helium",
                            "--url", proj], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=120)
        out = (r.stdout or "") + (r.stderr or "")
        print(out[-1200:], flush=True)
        m = re.search(r'"tab"\s*:\s*"?([A-Za-z0-9_-]+)"?', out)
        if not m:
            # first-hex-ish id fallback: last quoted token that looks like tab id
            ids = re.findall(r'[0-9a-fA-F]{8}-[0-9a-fA-F-]{27,}', out)
            if not ids:
                return f"640x360; recovery tab open failed (no tab id): {out[-400:]}"
            tab = ids[0]
        else:
            tab = m.group(1)
        jobp.write_text(json.dumps({"step": "download", "id": rid,
                                    "downloadLabels": ["720p Upscaled"],
                                    "downloadTimeoutMs": 300000}), encoding="utf-8")
        r = subprocess.run([exe, "execute", "--tab", str(tab), "--file",
                            str(SB / "runs/tools/flow_drive.js"), "--timeoutMs", "420000"],
                           capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=540)
        out = (r.stdout or "") + (r.stderr or "")
        (TMP / f"{rid}_recover720.log").write_text(out, encoding="utf-8")
        print(out[-2500:], flush=True)
        if "FLOW_DELETED" in out:
            return "640x360; recovery720 download step reported FLOW_DELETED; kept 360 file"
        if "720p Upscaled" not in out:
            return "640x360; recovery720 step did not click 720p Upscaled (see log); kept 360 file"
        new = None
        for _ in range(60):
            cands = [p for p in downloads.glob("*.mp4")
                     if (p.stat().st_mtime, p.stat().st_size) not in before]
            if cands:
                new = max(cands, key=lambda p: p.stat().st_mtime)
                break
            time.sleep(5)
        if not new:
            return "640x360; recovery720 clicked but no new mp4 in Downloads within 300s; kept 360 file"
        dims = probe(new)
        print(f"[orch] recovery720 download {new.name} dims={dims}", flush=True)
        # balance re-check (upscale should be free)
        try:
            jobp.write_text(json.dumps({"step": "balance", "id": rid}), encoding="utf-8")
            rb = subprocess.run([exe, "execute", "--tab", str(tab), "--file",
                                 str(SB / "runs/tools/flow_drive.js"), "--timeoutMs", "90000"],
                                capture_output=True, text=True, encoding="utf-8",
                                errors="replace", timeout=180)
            bout = (rb.stdout or "") + (rb.stderr or "")
            mb = re.search(r'"balance"\s*:\s*(\d+)', bout)
            if mb:
                st["last_balance"] = int(mb.group(1))
                save_state(st)
        except Exception as e:
            print(f"[orch] recovery balance check failed: {e}", flush=True)
        if dims == (1280, 720):
            backup = TMP / (dest.stem + "_360backup.mp4")
            shutil.copy2(dest, backup)
            shutil.move(str(new), str(dest))
            return f"640x360 first; recovery720 succeeded -> 1280x720 (360 backup {backup.name})"
        try:
            new.unlink()
        except OSError:
            pass
        return f"640x360; recovery720 retry also yielded {dims}; kept original 360 file"
    except Exception as e:
        return f"640x360; recovery720 exception {e}; kept 360 file"
    finally:
        if tab:
            subprocess.run([exe, "tabs", "--action", "close", "--tab", str(tab)],
                           capture_output=True, text=True, timeout=60)


def strip_and_gate(dest):
    strip = dest.with_name(dest.stem + "_strip.png")
    r = subprocess.run(["ffmpeg", "-y", "-i", str(dest), "-vf", "fps=3,scale=320:-1,tile=4x3",
                        "-frames:v", "1", str(strip)], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", cwd=str(SB))
    print(f"[orch] strip rc={r.returncode} {strip}", flush=True)
    g = subprocess.run([sys.executable, "-X", "utf8", "runs/tools/motion_gate.py",
                        str(dest.relative_to(SB)), "--tier", "B", "--pop", "--json"],
                       capture_output=True, text=True, encoding="utf-8",
                       errors="replace", cwd=str(SB))
    gout = (g.stdout or "")
    (TMP / (dest.stem + "_gate.json")).write_text(gout + "\nSTDERR:\n" + (g.stderr or ""),
                                                  encoding="utf-8")
    print(gout[-2500:], flush=True)
    gate = {}
    i = gout.find("{")
    if i >= 0:
        try:
            gate, _ = json.JSONDecoder().raw_decode(gout[i:])
        except Exception:
            m = re.search(r"\{.*\}", gout, re.S)
            if m:
                try:
                    gate = json.loads(m.group(0))
                except Exception:
                    gate = {}
    return {"strip": str(strip.relative_to(SB)), "strip_rc": r.returncode,
            "gate_rc": g.returncode, "gate": gate}


def finish_done(rid, row, st, rec, info):
    dest = SB / row["out"]
    dims = probe(dest) if dest.exists() else None
    rec["dims_initial"] = dims
    rec["out"] = row["out"]
    rec["credits_tsv"] = row["credits"]
    if dims == (640, 360):
        note = recovery_720(rid, row, dest, st, Path(info["attempts"][-1]["log"]))
        rec["recovery720"] = note
        rec["dims_final"] = probe(dest)
    else:
        rec["dims_final"] = dims
    sg = strip_and_gate(dest)
    rec.update(sg)
    rec["status"] = "done"
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--id", required=True)
    args = ap.parse_args()
    rid = args.id
    st = load_state()
    rec = st["ids"].setdefault(rid, {})
    if st.get("stopped"):
        rec["status"] = "skipped"
        rec["reason"] = f"stopped earlier: {st['stopped']}"
        save_state(st)
        print(json.dumps(rec, indent=2))
        return 0
    rows = load_rows()
    row = get_row(rows, rid)
    if row is None:
        rec.update({"status": "skipped", "reason": "no TSV row"})
        save_state(st); print(json.dumps(rec, indent=2)); return 0
    if row["status"] != "queued":
        rec.update({"status": "skipped", "reason": f"status={row['status']} (not queued)"})
        save_state(st); print(json.dumps(rec, indent=2)); return 0
    rec["orig_prompt"] = row["prompt"]
    outcome, drow, info = process(rid, st)
    rec["run"] = {k: v for k, v in info.items() if k != "attempts"}
    rec["attempts"] = [{k: v for k, v in a.items() if k != "rc_log_tail"} for a in info["attempts"]]
    last_log = Path(info["attempts"][-1]["log"]) if info["attempts"] else None
    rec["last_log"] = str(last_log) if last_log else None
    if outcome == "cap":
        rec.update({"status": "skipped", "reason": f"personal drop reached cap before run: {info.get('cap_drop')}"})
    elif outcome == "stopped":
        rec.update({"status": "skipped", "reason": "stopped flag set"})
    elif outcome == "failed":
        rec.update({"status": "failed", "reason": "second failure; see stopped.last20 in state / notes"})
    elif outcome == "done":
        finish_done(rid, drow, st, rec, info)
        rec["run_outcome"] = "done"
    elif outcome == "deleted":
        # mark original flow_deleted, append one retake row, run once
        rows = load_rows()
        orow = get_row(rows, rid)
        take_next = int(orow["take"] or 1) + 1
        new_id = f"{rid}t{take_next}"
        orow["status"] = "flow_deleted"
        rec["retake_id"] = new_id
        prompt = REWORD.get(rid, orow["prompt"])
        if prompt == orow["prompt"] and "Linh" in prompt:
            prompt = prompt.replace("Linh", "The student")
        exists = get_row(rows, new_id)
        if not exists:
            rows.append({"id": new_id, "beat": orow["beat"], "start_png": orow["start_png"],
                         "end_png": orow["end_png"], "model": orow["model"], "prompt": prompt,
                         "take": str(take_next), "status": "queued", "credits": "",
                         "account": "", "out": f"runs/ink/flow/{new_id}_t{take_next}.mp4"})
        save_rows(rows)
        # sub-state for retake attempts of original target
        sub = st["ids"].setdefault(new_id, {})
        sub["orig_prompt"] = prompt
        out2, drow2, info2 = process(new_id, st)
        sub["attempts"] = [{k: v for k, v in a.items() if k != "rc_log_tail"} for a in info2["attempts"]]
        sub["last_log"] = info2["attempts"][-1]["log"] if info2["attempts"] else None
        if out2 == "deleted":
            rows = load_rows()
            r2 = get_row(rows, new_id)
            if r2:
                r2["status"] = "flow_deleted"
            save_rows(rows)
            sub.update({"status": "flow_deleted", "reason": "retake deleted again"})
            rec.update({"status": "flow_deleted", "reason": f"original deleted; retake {new_id} deleted again"})
        elif out2 == "done":
            finish_done(new_id, drow2, st, sub, info2)
            sub["run_outcome"] = "done"
            rec.update({"status": "done_via_retake", "retake_id": new_id,
                        "out": sub.get("out"), "dims_final": sub.get("dims_final"),
                        "credits_tsv": sub.get("credits_tsv")})
            rec["retake_rec"] = sub
        elif out2 == "cap":
            rec.update({"status": "skipped", "reason": "cap reached before retake run"})
            sub.update({"status": "skipped", "reason": "cap before retake"})
        elif out2 == "failed":
            rec.update({"status": "failed", "reason": f"retake {new_id} second failure (see stopped)"})
            sub.update({"status": "failed"})
        else:
            rec.update({"status": "skipped", "reason": f"retake outcome {out2}"})
    save_state(st)
    print("===RESULT===" + rid)
    print(json.dumps(rec, indent=2)[:6000])
    print(f"[orch] balances initial={st['initial_balance']} last={st['last_balance']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
