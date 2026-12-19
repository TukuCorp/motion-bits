"""Verify test/sakuga.mp4 and the 8-drawing key chain; prints one JSON summary line."""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height,r_frame_rate,avg_frame_rate,nb_frames,codec_name,pix_fmt:format=duration,size",
                        "-of", "json", str(path)], capture_output=True, text=True, check=True)
    d = json.loads(r.stdout)
    s = d["streams"][0]
    return {"file": str(path), "duration_s": round(float(d["format"]["duration"]), 3),
            "width": s["width"], "height": s["height"], "fps": s["r_frame_rate"],
            "frames": int(s.get("nb_frames", 0)), "codec": s["codec_name"], "pix_fmt": s["pix_fmt"],
            "bytes": int(d["format"]["size"])}


def main():
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "sakuga.mp4"
    out = {"video": probe(target)}
    err = []
    v = out["video"]
    if not (4.0 <= v["duration_s"] <= 6.0):
        err.append(f"duration {v['duration_s']} outside 4..6 s")
    if (v["width"], v["height"]) != (1920, 1080):
        err.append(f"size {v['width']}x{v['height']} != 1920x1080")
    if v["fps"] != "24/1":
        err.append(f"fps {v['fps']} != 24/1")
    keys = [ROOT / "look" / "hero-1.png"] + [HERE / "frames" / f"k{i}.png" for i in range(1, 8)]
    missing = [str(k.relative_to(ROOT)) for k in keys if not k.exists()]
    out["keys_present"] = len(keys) - len(missing)
    if missing:
        err.append("missing key drawings: " + ", ".join(missing))
    else:
        arrs = [np.asarray(Image.open(k).convert("RGB").resize((160, 90), Image.Resampling.BILINEAR)).astype(np.float32) for k in keys]
        mad = [[round(float(np.abs(arrs[i] - arrs[j]).mean()), 1) for j in range(len(keys))] for i in range(len(keys))]
        out["key_mad_matrix"] = mad
        out["key_vs_prev_mad"] = [mad[i][i - 1] for i in range(1, len(keys))]
        out["hero1_vs_k3_smear_mad"] = mad[0][3]
        if max(out["key_vs_prev_mad"]) < 8.0:
            err.append("key drawings barely differ (max consecutive MAD < 8)")
    # border check on a rendered frame from the final video (first, middle, last)
    bmeans = []
    for t in (0.2, 2.0, 2.15, 4.5):
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", str(target), "-frames:v", "1", "-f", "rawvideo",
                            "-pix_fmt", "rgb24", "-"], capture_output=True)
        if r.returncode == 0 and len(r.stdout) == 1920 * 1080 * 3:
            a = np.frombuffer(r.stdout, dtype=np.uint8).reshape(1080, 1920, 3)
            bmeans.append(round(float(min(a[0].mean(), a[-1].mean(), a[:, 0].mean(), a[:, -1].mean())), 1))
    out["sampled_edge_mean_luma"] = bmeans
    if bmeans and min(bmeans) < 12:
        err.append(f"possible black edge: min sampled edge luma {min(bmeans)}")
    out["errors"] = err
    out["ok"] = not err
    print(json.dumps(out, ensure_ascii=False))
    sys.exit(0 if not err else 1)


if __name__ == "__main__":
    main()
