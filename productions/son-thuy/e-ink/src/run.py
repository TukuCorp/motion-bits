"""Make key paintings (free) and takes (1 credit/s), one after another; anything already on disk is skipped.
python run.py keys|takes s01 s02 ...   Progress goes to run.log; a stopped take is never sent again by itself."""
import json, subprocess, sys, time
from pathlib import Path
E = Path(__file__).resolve().parents[1]; ST = E.parent; BAN = Path.home() / ".claude/skills/banana/scripts/banana.py"
ANCHOR = E.parents[1] / "tuong-gioi-storyboard/v11/design/style_anchor_B.png"; JOBS = {j["s"]: j for j in json.loads((E / "src/jobs.json").read_text())}
def log(m):
    with open(E / "src/run.log", "a", encoding="utf-8") as f: f.write(time.strftime("%H:%M:%S ") + m + "\n")
def go(cmd):
  while True:
    r = subprocess.run([sys.executable, "-X", "utf8", *map(str, cmd)], capture_output=True, text=True, encoding="utf-8"); o = (r.stdout + r.stderr)[-500:].replace("\n", " ")
    if "holds the browser" not in o: return r.returncode, o
def same(a, b):  # True when a "take" is only the upload handed back
    g = [subprocess.check_output(["ffmpeg", "-v", "error", "-ss", "1", "-i", str(x), "-frames:v", "1", "-s", "64x36", "-pix_fmt", "gray", "-f", "rawvideo", "-"]) for x in (a, b)]
    return sum(abs(x - y) for x, y in zip(*g)) / len(g[0]) < 4
def ff(*a): subprocess.run(["ffmpeg", "-y", "-v", "error", *map(str, a)], check=True)
mode, ids = sys.argv[1], sys.argv[2:]; (E / "takes").mkdir(exist_ok=True); (E / "keys").mkdir(exist_ok=True); bad = 0
for s in ids:
    j = JOBS[s]; prev = E / f"previs/out/{j.get('prev', s)}.mp4"; key = E / f"keys/{s}.png"
    if mode == "keys":
        if key.exists(): continue
        src = E / f"keys/{s}.src.png"; ff("-ss", j["kt"], "-i", prev, "-frames:v", 1, src)
        for n in range(2):
            c, o = go([BAN, "image", "--prompt", f"@{E}/prompts/key-{s}.txt", "--ref", src, ANCHOR, E / "look/K3.png", *j["sheets"], "--out", key, "--size", "1920x1080", "--project", "son-thuy"])
            log(f"key {s} exit {c} {o if c else ''}")
            if c == 0: break
    else:
        out = E / f"takes/{s}.mp4"
        if out.exists(): continue
        pad = E / f"takes/{s}.src.mp4"; ff("-ss", j.get("ss", 0), "-i", prev, "-vf", "tpad=stop_mode=clone:stop_duration=2", "-r", 24, "-frames:v", j["sec"] * 24, "-c:v", "libx264", "-crf", 14, "-pix_fmt", "yuv420p", pad)
        ref = E / f"keys/{s}.crop.png"; ff("-i", key, "-vf", "crop=iw*0.93:ih*0.93,scale=1920:1080", ref)  # drop any paper margin
        cmd = [E.parents[2] / "scripts/omni.py", "--video", pad, "--ref", ref, *j["sheets"], "--prompt", f"@{E}/prompts/{s}.txt", "--seconds", j["sec"], "--out", out]; c, o = go(cmd); log(f"take {s} exit {c} {o if c else ''}")
        for n in range(2):  # Flow never asked for the price, so nothing was approved or spent: safe to send again
            if c == 0 or "waiting for the price question" not in o or "[decide]" in o: break
            c, o = go(cmd); log(f"take {s} again exit {c} {o if c else ''}")
        rows = [json.loads(x) for x in open(Path.home() / ".banana/ledger.jsonl", encoding="utf-8") if x.strip()]
        paid = [r for r in rows if r.get("kind") == "video" and Path(r.get("out", "x")) == out]
        if paid and "no credits were charged" in o:  # a refused job: take the price back out of the ledger, nothing to fetch
            with open(Path.home() / ".banana/ledger.jsonl", "a", encoding="utf-8") as f: f.write(json.dumps({**paid[-1], "kind": "refund", "credits": -paid[-1]["credits"]}) + "\n")
            log(f"take {s} refused by Flow, not charged"); paid = []
        def upload_only():  # the editor can hand back my own upload while the painted version is still loading
            if not (out.exists() and same(out, pad)): return False
            out.replace(out.with_suffix(".upload.mp4")); log(f"take {s} is only the upload, set aside"); return True
        if upload_only(): c = 1
        for n in range(4 if c and paid else 0):  # paid but not collected: fetch it, never buy it again
            time.sleep(45); c, o = go([BAN, "fetch", "--chat", paid[-1]["chat"], "--out", out]); log(f"fetch {s} exit {c} {o if c else ''}")
            if upload_only(): c = 1
            if c == 0: break
    bad = bad + 1 if c else 0
    if bad >= 3: log("three failures in a row, stopping"); break
log(f"done {mode} {' '.join(ids)}")
