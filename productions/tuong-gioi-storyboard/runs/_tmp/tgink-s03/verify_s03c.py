import subprocess, json, os
SB = "C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard"
beats = {"b08": 4.0, "b09a": 4.0, "b09b": 4.0}
ok_all = True
for beat, dur in beats.items():
    mp4 = os.path.join(SB, f"runs/ink/shots/{beat}.mp4")
    keys = [os.path.join(SB, f"runs/ink/shots/{beat}_k{i}.png") for i in range(1, 6)]
    md = os.path.join(SB, f"runs/ink/shots/{beat}.md")
    cfgp = os.path.join(SB, f"runs/ink/shots/{beat}.config.json")
    cfg = json.load(open(cfgp, encoding="utf-8"))
    intact = cfg.get("intact_panel") is True and cfg.get("layers") == []
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration:stream=codec_name,width,height,r_frame_rate,pix_fmt,nb_frames",
                          "-of", "json", mp4], capture_output=True, text=True)
    try:
        info = json.loads(out.stdout)
        st = info["streams"][0]
        d = float(info["format"]["duration"])
        good = (st["codec_name"] == "h264" and st["width"] == 1920 and st["height"] == 1080
                and st["r_frame_rate"] == "30/1" and st["pix_fmt"] == "yuv420p"
                and abs(d - dur) <= 0.05 and st.get("nb_frames") == "120")
    except Exception as e:
        print(beat, "ffprobe parse fail:", e, out.stdout[:200], out.stderr[:200])
        good = False
    k_ok = all(os.path.exists(k) and os.path.getsize(k) > 10000 for k in keys)
    print(f"{beat}: mp4_ok={good} keyframes5={k_ok} md={os.path.exists(md)} intact={intact} cfg_campaign={cfg['camera']}")
    ok_all = ok_all and good and k_ok and os.path.exists(md) and intact
# TSV checks
rows = open(os.path.join(SB, "tgink-s03.tsv"), encoding="utf-8").read().strip().splitlines()
hdr = rows[0].split("\t")
ids = [r.split("\t")[0] for r in rows[1:]]
print("tsv header ok:", hdr == ["id", "label", "url", "date", "minutes", "renders", "scores", "notes"])
print("tsv ids:", ids, "unique:", len(ids) == len(set(ids)))
for r in rows[1:]:
    f = r.split("\t")
    print(" row", f[0], f[1], "fields:", len(f), "scores:", f[6] if len(f) > 6 else "?")
print("ALL OK" if ok_all and ids == ["ink-b08", "ink-b09a", "ink-b09b"] else "SOMETHING FAILED")
