"""Recover true 720p for a clip already downloaded at 360p: reopen its Flow
project, run flow_drive.js download step (720p Upscaled), replace file if 720p."""
import json, shutil, subprocess, sys, time
from pathlib import Path

SB = Path(r"C:\Users\tukum\Downloads\motion-bits\productions\tuong-gioi-storyboard")
TEMP = Path("C:/Users/tukum/AppData/Local/Temp")
DL = Path.home() / "Downloads"
EXE = str(Path.home() / ".local/bin/browse.exe")

clip_id, proj_url, dest_rel = sys.argv[1], sys.argv[2], sys.argv[3]
dest = SB / dest_rel

def probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0",
                        "-show_entries", "stream=width,height", "-of", "json", str(p)],
                       capture_output=True, text=True)
    s = json.loads(r.stdout)["streams"][0]
    return int(s["width"]), int(s["height"])

def cli(args, timeout=120):
    r = subprocess.run([EXE] + args, capture_output=True, text=True, timeout=timeout)
    return r.returncode, (r.stdout or "") + (r.stderr or "")

before = {(p.stat().st_mtime, p.stat().st_size) for p in DL.glob("*.mp4")}
rc, out = cli(["tabs", "--action", "new", "--browser", "helium", "--url", proj_url])
print(out[-800:], flush=True)
tab = json.loads(out[out.find("{"):])["tab"]
print("tab", tab, flush=True)
try:
    job = {"step": "download", "id": clip_id,
           "startTemp": str(TEMP / f"flow_{clip_id}_start.png"),
           "endTemp": str(TEMP / f"flow_{clip_id}_end.png"),
           "dryRun": False, "noEnd": True,
           "downloadLabels": ["720p Upscaled", "360p Original size"],
           "downloadTimeoutMs": 300000}
    (TEMP / "flow_job.json").write_text(json.dumps(job), encoding="utf-8")
    rc, out = cli(["execute", "--tab", str(tab), "--file", str(SB / "runs/tools/flow_drive.js"),
                   "--timeoutMs", "420000"], timeout=600)
    print(out[-2500:], flush=True)
    mp4 = None
    for _ in range(60):
        cands = [p for p in DL.glob("*.mp4")
                 if (p.stat().st_mtime, p.stat().st_size) not in before]
        if cands:
            mp4 = max(cands, key=lambda p: p.stat().st_mtime)
            break
        time.sleep(5)
    if not mp4:
        print("RESULT no new mp4", flush=True); sys.exit(1)
    print("downloaded", mp4, probe(mp4), flush=True)
    if probe(mp4)[1] >= 720:
        shutil.copy2(dest, str(dest) + ".360backup.mp4")
        shutil.move(str(mp4), str(dest))
        print("RESULT replaced ->", dest, probe(dest), flush=True)
    else:
        mp4.unlink(missing_ok=True)
        print("RESULT still 360p; kept original", dest, probe(dest), flush=True)
finally:
    cli(["tabs", "--action", "close", "--tab", str(tab)])
