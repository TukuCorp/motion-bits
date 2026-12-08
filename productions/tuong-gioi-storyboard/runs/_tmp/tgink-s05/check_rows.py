import csv, json, os, subprocess, sys
SB = "."
beats = {b["id"]: b for b in json.load(open("beats.json", encoding="utf-8"))["beats"]}
def dur_of(beat):
    t = beats[beat]["t"].replace("s", "")
    a, b = t.split("–") if "–" in t else t.split("-")
    return float(b) - float(a)
ok = True
rows = list(csv.reader(open("tgink-s05.tsv", encoding="utf-8"), delimiter="\t"))
print("header:", rows[0])
assert rows[0] == ["id","label","url","date","minutes","renders","scores","notes"], rows[0]
ids = [r[0] for r in rows[1:]]
shard = list(csv.reader(open("_tgink/shard-05.tsv", encoding="utf-8"), delimiter="\t"))
want = [r[0] for r in shard[1:]]
print("shard ids:", want, "log ids:", ids)
assert sorted(ids) == sorted(want) and len(ids) == len(set(ids)), "id mismatch"
for r in rows[1:]:
    _id, label, url, date, minutes, renders, scores, notes = r
    assert len(r) == 8, r
    assert label in ("VERIFIED", "PARTIAL", "NOT FOUND"), r
    beat = url.replace("runs/ink/shots/", "").replace(".mp4", "")
    assert beat in beats, beat
    if label == "VERIFIED":
        assert os.path.exists(url), url
        out = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration",
                              "-show_entries","stream=codec_name,width,height,r_frame_rate,pix_fmt,nb_frames",
                              "-of","default=noprint_wrappers=1", url], capture_output=True, text=True).stdout
        print("---", _id); print(out.strip())
        kv = dict(l.split("=",1) for l in out.strip().splitlines() if "=" in l)
        exp = dur_of(beat)
        assert kv.get("codec_name") == "h264" and kv.get("width") == "1920" and kv.get("height") == "1080", kv
        assert kv.get("r_frame_rate") == "30/1" and kv.get("pix_fmt") == "yuv420p", kv
        assert abs(float(kv["duration"]) - exp) <= 0.05, (kv["duration"], exp)
        assert int(kv["nb_frames"]) == int(round(exp*30)), kv
        for k in range(1,6):
            kp = f"runs/ink/shots/{beat}_k{k}.png"
            assert os.path.exists(kp) and os.path.getsize(kp) > 10000, kp
        # black-bar check on keyframes: top/bottom 2% rows near-black?
        import cv2
        for k in range(1,6):
            im = cv2.imread(f"runs/ink/shots/{beat}_k{k}.png", cv2.IMREAD_GRAYSCALE)
            h = im.shape[0]
            topm = float(im[:int(h*0.015)].mean()); botm = float(im[int(h*0.985):].mean())
            print(f" {beat}_k{k} top2%mean={topm:.1f} bot2%mean={botm:.1f}")
            assert topm > 8 and botm > 8, (beat,k,topm,botm,"possible black bar")
    sc = scores.split("/")
    assert len(sc)==5 and all(s.isdigit() and 1<=int(s)<=5 for s in sc), scores
    print(_id, label, url, date, minutes, renders, scores, "OK")
print("ALL CHECKS PASS")
