"""Check shard-03 deliverables: log rows, ffprobe specs, keyframes, no bars.

Reads _tgink/shard-03.tsv for the expected ids and tgink-s03.tsv for the
claims, then verifies each VERIFIED row for real:
  - mp4 exists, h264, 1920x1080, 30/1, yuv420p, no audio
  - duration = beat length from beats.json +/- 0.05 s, frame count = dur*30
  - 5 keyframes <beat>_k1..k5.png at 1920x1080
  - no letterbox bar in any keyframe (outer 6 px band must not be ~all black)
  - no duplicated edge-column streaks outside the panel's own values is not
    auto-checkable, so it reports the darkest edge luma for a human glance
Prints a short table plus PASS/FAIL. No image data printed.
"""
import io
import json
import os
import re
import subprocess

import cv2
import numpy as np

SB = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "format=duration:stream=codec_name,width,height,r_frame_rate,pix_fmt,"
         "nb_frames,codec_type", "-of", "json", path],
        capture_output=True, text=True).stdout
    j = json.loads(out or "{}")
    streams = j.get("streams", [])
    v = [s for s in streams if s.get("codec_type") == "video"]
    a = [s for s in streams if s.get("codec_type") == "audio"]
    d = float(j.get("format", {}).get("duration", 0.0))
    return (v[0] if v else {}), a, d


def bar_fraction(img, band=6):
    """Max share of near-black pixels in any outer band (bar detector)."""
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cand = [g[:band, :], g[-band:, :], g[:, :band], g[:, -band:]]
    return max(float((c < 12).mean()) for c in cand)


def main():
    with io.open(os.path.join(SB, "beats.json"), encoding="utf-8") as f:
        beats = {b["id"]: b for b in json.load(f)["beats"]}
    with io.open(os.path.join(SB, "_tgink", "shard-03.tsv"),
                 encoding="utf-8") as f:
        shard = [l.rstrip("\n").split("\t") for l in f if l.strip()][1:]
    rows = {}
    logpath = os.path.join(SB, "tgink-s03.tsv")
    if os.path.exists(logpath):
        with io.open(logpath, encoding="utf-8") as f:
            lines = [l.rstrip("\n").split("\t") for l in f if l.strip()]
        hdr = lines[0]
        for r in lines[1:]:
            rows.setdefault(r[0], []).append(dict(zip(hdr, r)))

    ok_all = True
    print("ids in shard:", ", ".join(r[0] for r in shard))
    for sid, style, beat, _time, _name, _panel, _cam, _fx, _ref in shard:
        got = rows.get(sid, [])
        if not got:
            print("%-10s MISSING from tgink-s03.tsv" % sid)
            ok_all = False
            continue
        for r in got:
            label = r.get("label", "")
            mp4 = os.path.join(SB, r.get("url", ""))
            if not os.path.exists(mp4):
                print("%-10s %-9s mp4 missing: %s" % (sid, label, r.get("url")))
                ok_all = False
                continue
            v, a, dur = probe(mp4)
            m = re.match(r"(\d+)", beat.lstrip("b"))  # not used, beats has t
            t = beats[beat]["t"]                        # e.g. "33–37s"
            w0, w1 = [float(x) for x in re.findall(r"[\d.]+", t)[:2]]
            want = round(w1 - w0, 3)
            checks = {
                "codec": v.get("codec_name") == "h264",
                "size": (v.get("width"), v.get("height")) == (1920, 1080),
                "fps": v.get("r_frame_rate") == "30/1",
                "pix": v.get("pix_fmt") == "yuv420p",
                "dur": abs(dur - want) <= 0.05,
                "frames": int(v.get("nb_frames", 0)) == int(round(want * 30)),
                "noaudio": len(a) == 0,
            }
            keys = [os.path.join(SB, "runs/ink/shots", "%s_k%d.png" % (beat, i))
                    for i in range(1, 6)]
            kexist = all(os.path.exists(k) for k in keys)
            kbar = 0.0
            kdim = []
            for k in keys:
                if not os.path.exists(k):
                    continue
                im = cv2.imread(k)
                kdim.append((im.shape[1], im.shape[0]))
                kbar = max(kbar, bar_fraction(im))
            checks["keys"] = kexist and all(d == (1920, 1080) for d in kdim)
            checks["nobars"] = kbar < 0.60
            good = all(checks.values())
            ok_all = ok_all and good
            print("%-10s %-9s %s dur=%.3f (want %.3f) frames=%s keys=%d "
                  "edge_black=%.2f %s"
                  % (sid, label, "/".join(k for k, x in checks.items() if x),
                     dur, want, v.get("nb_frames"), len(kdim), kbar,
                     "PASS" if good else "FAIL " + str([k for k, x in
                                                       checks.items() if not x])))
    print("rows in log:", sum(len(v) for v in rows.values()),
          "| distinct ids:", len(rows))
    print("OVERALL", "PASS" if ok_all else "FAIL")


if __name__ == "__main__":
    main()
