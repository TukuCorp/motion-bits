#!/usr/bin/env python3
"""Step 9 checks for film/final.mp4 + film/final-strip.jpg against edl.json.

Checks: H.264 1920x1080 24 fps, 60-70 s, <= 48 MB, -14 LUFS +-1, true peak <= -1 dBTP,
no black > 0.3 s, no freeze > 0.3 s inside the fight (freezedetect), and every cut's first
and last frames match the source take frames named in edl.json (160x90 gray correlation).
Usage: python -X utf8 film/check_final.py
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

FILM = Path(__file__).resolve().parent
FPS = 24
GW, GH = 160, 90
MAX_BYTES = 48 * 1024 * 1024


def run(cmd):
    p = subprocess.run(cmd, capture_output=True)
    if p.returncode != 0:
        raise RuntimeError(f"cmd failed: {' '.join(map(str, cmd[:8]))}\n{p.stderr.decode('utf-8', 'replace')[-1200:]}")
    return p.stdout, p.stderr.decode("utf-8", "replace")


def probe(path):
    out, _ = run(["ffprobe", "-v", "error", "-show_entries",
                  "format=duration,size,bit_rate:stream=index,codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,nb_frames,pix_fmt,sample_rate,channels",
                  "-of", "json", str(path)])
    return json.loads(out)


def crop_rect(sw, sh, punch_in, focus):
    p = float(punch_in)
    cw = max(2, int(round(sw / p / 2)) * 2)
    ch = max(2, int(round(sh / p / 2)) * 2)
    cx = int(round(focus[0] * sw - cw / 2))
    cy = int(round(focus[1] * sh - ch / 2))
    cx = max(0, min(sw - cw, cx))
    cy = max(0, min(sh - ch, cy))
    return cw, ch, cx - cx % 2, cy - cy % 2


def take_path(tid, takes):
    t = next(x for x in takes["takes"] if x["id"] == tid)
    if t.get("pilot"):
        return (FILM / takes["meta"]["pilot"]["source_video"]).resolve()
    if t.get("video_file"):
        return (FILM / t["video_file"]).resolve()
    return FILM / "takes" / f"{tid}.mp4"


def src_frame_gray(path, frame, cut):
    sw, sh = cut["_size"]
    cw, ch, cx, cy = crop_rect(sw, sh, cut["punch_in"], cut["crop_focus"])
    vf = (f"select=eq(n\\,{int(frame)}),crop={cw}:{ch}:{cx}:{cy},"
          f"scale={GW}:{GH}:flags=bicubic,format=gray")
    raw, _ = run(["ffmpeg", "-v", "error", "-i", str(path), "-vf", vf, "-frames:v", "1", "-f", "rawvideo", "-"])
    return np.frombuffer(raw, dtype=np.uint8).reshape(GH, GW).astype(np.float32)


def corr(a, b):
    a = a.ravel() - a.mean()
    b = b.ravel() - b.mean()
    den = float(np.linalg.norm(a) * np.linalg.norm(b))
    return float(np.dot(a, b) / den) if den > 1e-6 else 0.0


def main():
    final = FILM / "final.mp4"
    strip = FILM / "final-strip.jpg"
    takes = json.loads((FILM / "takes.json").read_text(encoding="utf-8"))
    edl = json.loads((FILM / "edl.json").read_text(encoding="utf-8"))
    ok = True
    report = []

    def chk(cond, msg, detail=""):
        nonlocal ok
        if not cond:
            ok = False
        report.append(("PASS" if cond else "FAIL") + "  " + msg + (f"  [{detail}]" if detail else ""))

    chk(final.is_file(), "final.mp4 exists")
    chk(strip.is_file(), "final-strip.jpg exists")
    if not final.is_file():
        print("\n".join(report))
        return 1
    info = probe(final)
    fmt = info["format"]
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    aud = [s for s in info["streams"] if s["codec_type"] == "audio"]
    dur = float(fmt["duration"])
    size = final.stat().st_size
    cuts = edl["cuts"]
    edl_frames = sum(c["duration_frames"] for c in cuts)
    edl_s = edl_frames / FPS

    chk(v["codec_name"] == "h264", "video codec H.264", v["codec_name"])
    chk(int(v["width"]) == 1920 and int(v["height"]) == 1080, "resolution 1920x1080", f'{v["width"]}x{v["height"]}')
    chk(v["r_frame_rate"] == "24/1", "frame rate 24 fps", f'{v["r_frame_rate"]} avg {v.get("avg_frame_rate")}')
    chk(v.get("pix_fmt") == "yuv420p", "pix_fmt yuv420p", str(v.get("pix_fmt")))
    chk(size <= MAX_BYTES, "file size <= 48 MB", f"{size / 1024 / 1024:.2f} MB")
    chk(60.0 <= dur <= 70.0, "duration 60-70 s", f"{dur:.3f} s")
    chk(abs(dur - edl_s) <= 0.08, "duration matches edl.json", f"edl {edl_s:.3f} s")
    chk(int(v.get("nb_frames", 0)) == edl_frames, "frame count matches edl.json", f'{v.get("nb_frames")} vs {edl_frames}')
    chk(len(aud) == 1 and aud[0]["codec_name"] == "aac", "audio stream AAC", str(aud[0]["codec_name"] if aud else "none"))

    # loudness / true peak
    _, err = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(final), "-filter_complex", "ebur128=peak=true", "-f", "null", "-"])
    tail = err[err.rfind("Summary:"):] if "Summary:" in err else ""
    I = TP = LRA = None
    for line in tail.splitlines():
        s = line.strip()
        if s.startswith("I:") and I is None:
            I = float(s.split()[1])
        if s.startswith("LRA:") and LRA is None:
            LRA = float(s.split()[1])
        if s.startswith("Peak:") and TP is None:
            TP = float(s.split()[1])
    chk(I is not None and abs(I + 14.0) <= 1.0, "integrated loudness -14 LUFS +-1", f"{I} LUFS")
    chk(TP is not None and TP <= -1.0, "true peak <= -1 dBTP", f"{TP} dBTP")
    report.append(f"INFO  LRA {LRA} LU")

    # black > 0.3 s
    _, err = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(final), "-vf", "blackdetect=d=0.3:pix_th=0.10", "-an", "-f", "null", "-"])
    blacks = re.findall(r"black_start:([\d.]+) black_end:([\d.]+) black_duration:([\d.]+)", err)
    long_blacks = [b for b in blacks if float(b[2]) > 0.3]
    chk(not long_blacks, "no black over 0.3 s", f"{len(blacks)} black segments")

    # freeze > 0.3 s inside the fight
    fight = [c for c in cuts if c["kind"] == "fight"]
    pos, bounds = 0, {}
    for c in cuts:
        bounds[c["id"]] = (pos, pos + c["duration_frames"])
        pos += c["duration_frames"]
    f0 = bounds[fight[0]["id"]][0] / FPS
    f1 = bounds[fight[-1]["id"]][1] / FPS
    _, err = run(["ffmpeg", "-hide_banner", "-nostats", "-ss", f"{f0:.4f}", "-t", f"{f1 - f0:.4f}",
                  "-i", str(final), "-vf", "freezedetect=n=-60dB:d=0.3", "-an", "-f", "null", "-"])
    freezes = re.findall(r"freeze_start:\s*([\d.]+).*?freeze_duration:\s*([\d.]+)", err, flags=re.S)
    long_freezes = [f for f in freezes if float(f[1]) > 0.3]
    chk(not long_freezes, "no freeze over 0.3 s in the fight", f"fight {f0:.2f}-{f1:.2f} s, {len(long_freezes)} freezes")

    # every cut matches edl.json (first and last frame correlated against source take)
    raw, _ = run(["ffmpeg", "-v", "error", "-i", str(final), "-vf", f"scale={GW}:{GH}:flags=bicubic,format=gray",
                  "-f", "rawvideo", "-"])
    frames = np.frombuffer(raw, dtype=np.uint8).reshape(-1, GH, GW).astype(np.float32)
    chk(len(frames) == edl_frames, "decoded frame count matches edl.json", f"{len(frames)} vs {edl_frames}")
    sizes = {}
    for c in cuts:
        p = take_path(c["take"], takes)
        if c["take"] not in sizes:
            o, _ = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", str(p)])
            sw, sh = [int(x) for x in o.decode().strip().split(",")[:2]]
            sizes[c["take"]] = (sw, sh)
        c["_size"] = sizes[c["take"]]
    worst = (1.0, "")
    bad = []
    for c in cuts:
        lo, hi = bounds[c["id"]]
        p = take_path(c["take"], takes)
        exp_first = src_frame_gray(p, c["src_in_frame"], c)
        exp_last = src_frame_gray(p, c["src_out_frame"] - 1, c)
        r_first = corr(frames[lo], exp_first)
        r_last = corr(frames[hi - 1], exp_last)
        m = min(r_first, r_last)
        if m < worst[0]:
            worst = (m, c["id"])
        if m < 0.80:
            bad.append(f'{c["id"]}:{m:.2f}')
    chk(not bad, "every cut first/last frame matches edl.json source window", f"min corr {worst[0]:.3f} at {worst[1]}" + (f"; bad {bad}" if bad else ""))

    # captions count/text
    caps = edl["meta"].get("captions", [])
    allowed = {"Phong Châu — đời Hùng Vương thứ mười tám", "Nước dâng bao nhiêu,", "…núi cao bấy nhiêu."}
    chk(len(caps) <= 3 and all(cp.get("text") in allowed for cp in caps), "at most 3 approved Vietnamese captions with diacritics", f"{len(caps)} captions")

    if strip.is_file():
        with Image.open(strip) as im:
            chk(im.width >= 1200 and im.height >= 400, "final-strip.jpg readable strip", f"{im.width}x{im.height}")

    print("\n".join(report))
    print(("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED") + f"  ({len(cuts)} cuts, {edl_frames} f, {edl_s:.3f} s)")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
