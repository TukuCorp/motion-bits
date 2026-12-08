import json, subprocess, pathlib, sys
root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard")
beats = {b["id"]: b for b in json.load(open(root / "beats.json", encoding="utf-8"))["beats"]}
dur_expected = {"b09c": 4.0, "b10": 6.0}
ok = True
for beat in ["b09c", "b10"]:
    mp4 = root / f"runs/ink/shots/{beat}.mp4"
    print(beat, "mp4 exists:", mp4.exists())
    if not mp4.exists():
        ok = False; continue
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-show_entries", "stream=codec_name,width,height,r_frame_rate,pix_fmt,nb_frames",
                          "-of", "json", str(mp4)], capture_output=True, text=True)
    info = json.loads(out.stdout)
    st = info["streams"][0]
    dur = float(info["format"]["duration"])
    exp = dur_expected[beat]
    checks = {
        "codec h264": st["codec_name"] == "h264",
        "1920x1080": (st["width"], st["height"]) == (1920, 1080),
        "30fps": st.get("r_frame_rate") == "30/1",
        "yuv420p": st.get("pix_fmt") == "yuv420p",
        "duration ok": abs(dur - exp) <= 0.05,
        "frames ok": int(st.get("nb_frames", -1)) == int(exp * 30),
        "no audio": len(info["streams"]) == 1,
    }
    for k, v in checks.items():
        print(f"  {k}: {v}")
        ok = ok and v
    print(f"  duration={dur:.3f} expected={exp} frames={st.get('nb_frames')}")
    for i in range(1, 6):
        kf = root / f"runs/ink/shots/{beat}_k{i}.png"
        exists = kf.exists() and kf.stat().st_size > 10000
        print(f"  keyframe k{i}: {exists} ({kf.stat().st_size if kf.exists() else 0} bytes)")
        ok = ok and exists
    md = root / f"runs/ink/shots/{beat}.md"
    print(f"  md exists: {md.exists()}")
    ok = ok and md.exists()
    cfg = root / f"runs/ink/shots/{beat}.config.json"
    print(f"  config exists: {cfg.exists()}")
    print("  beat scene:", beats[beat]["name"], beats[beat]["t"])
# TSV check
tsv = root / "tgink-s04.tsv"
print("tsv exists:", tsv.exists())
if tsv.exists():
    lines = tsv.read_text(encoding="utf-8").strip().splitlines()
    print("tsv lines:", len(lines))
    for ln in lines:
        print(" ", ln)
    ok = ok and len(lines) == 3 and lines[0] == "id\tlabel\turl\tdate\tminutes\trenders\tscores\tnotes"
    ids = [ln.split("\t")[0] for ln in lines[1:]]
    ok = ok and sorted(ids) == ["ink-b09c", "ink-b10"]
print("OVERALL:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
