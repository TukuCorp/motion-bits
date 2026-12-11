"""QA for Tuong Gioi v11 finals (brief v11asm gates).

Gates: ffprobe 90.000 s +-0.05; 0 black runs >0.3 s (b13 card window excluded, listed);
0 freeze runs >1.0 s outside planned holds (b10 tail 61.3-63.0, b11 hold 69.0-71.0,
b12 tail 81.3-83.0, b13 card 83-90); -14 LUFS +-1; TP <= -1 dBTP.
Writes qa/qa.json + qa/qa_report.json (1080) + qa/qa_1440p.json and strips.
Usage: python -X utf8 qa_v11.py [--video-only PATH]  (default: both finals)
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

REPO = Path("C:/Users/tukum/Downloads/motion-bits")
V = REPO / "productions/tuong-gioi-storyboard/v11"
FINAL = V / "final"
QA = FINAL / "qa"
DUR = 90.0
PLANNED_HOLDS = [(61.3, 63.0), (69.0, 71.0), (81.3, 83.0), (83.0, 90.0)]
B13_WINDOW = (83.0, 90.0)


def run(cmd, capture=True):
    return subprocess.run([str(c) for c in cmd], capture_output=capture, text=True,
                          encoding="utf-8", errors="replace", check=True)


def probe(path):
    return json.loads(run(["ffprobe", "-v", "error", "-show_entries",
                           "format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels",
                           "-of", "json", path]).stdout)


def measure_audio(path):
    r1 = run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"])
    m_i = re.findall(r"I:\s*(-?[0-9.]+)\s*LUFS", r1.stderr)
    m_lra = re.findall(r"LRA:\s*(-?[0-9.]+)\s*LU", r1.stderr)
    m_tp = re.findall(r"Peak:\s*(-?[0-9.]+)\s*dBFS", r1.stderr)
    r2 = run(["ffmpeg", "-v", "info", "-i", str(path),
              "-af", "loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json", "-f", "null", "-"])
    tail = r2.stderr[r2.stderr.rfind("[Parsed_loudnorm"):]
    ln = json.loads(tail[tail.find("{"):tail.rfind("}") + 1])
    return {
        "ebur128_I_lufs": float(m_i[-1]) if m_i else None,
        "ebur128_LRA_lu": float(m_lra[-1]) if m_lra else None,
        "ebur128_peak_dbfs": float(m_tp[-1]) if m_tp else None,
        "loudnorm_I_lufs": float(ln["input_i"]),
        "loudnorm_TP_dbtp": float(ln["input_tp"]),
        "loudnorm_LRA_lu": float(ln["input_lra"]),
    }


def black_runs(path):
    out = run(["ffmpeg", "-hide_banner", "-i", str(path),
               "-vf", "blackdetect=d=0.3:pix_th=0.10", "-an", "-f", "null", "-"]).stderr
    return [{"start": float(a), "end": float(b), "dur": float(c)}
            for a, b, c in re.findall(r"black_start:([0-9.]+)\s+black_end:([0-9.]+)\s+black_duration:([0-9.]+)", out)]


def freeze_runs(path):
    out = run(["ffmpeg", "-hide_banner", "-i", str(path),
               "-vf", "freezedetect=n=-60dB:d=1.0", "-an", "-f", "null", "-"]).stderr
    starts = [float(x) for x in re.findall(r"freeze_start:\s*([0-9.]+)", out)]
    durs = [float(x) for x in re.findall(r"freeze_duration:\s*([0-9.]+)", out)]
    ends = [float(x) for x in re.findall(r"freeze_end:\s*([0-9.]+)", out)]
    runs = []
    for s, d, e in zip(starts, durs, ends):
        runs.append({"start": s, "end": e, "dur": d,
                     "planned_hold": any(s >= a - 0.05 and e <= b + 0.05 for a, b in PLANNED_HOLDS)})
    return runs


def in_window(run_, window):
    return run_["start"] >= window[0] - 0.05 and run_["end"] <= window[1] + 0.05


def strip_3fps(path, out):
    # 270 frames @3fps -> 10x27 tile of 288x162
    run(["ffmpeg", "-y", "-v", "error", "-i", str(path),
         "-vf", "fps=3,scale=288:162:flags=lanczos,tile=10x27", "-frames:v", "1", str(out)])


def strip_3s(path, out):
    vf = ("fps=1/3,scale=480:270:flags=lanczos,"
          "drawbox=x=0:y=0:w=110:h=26:color=black@0.72:t=fill,"
          "drawtext=fontfile='C\\:/Windows/Fonts/NotoSans-Bold.ttf':"
          "text='%{pts\\:hms}':x=8:y=5:fontsize=16:fontcolor=white,"
          "tile=5x6")
    run(["ffmpeg", "-y", "-v", "error", "-i", str(path), "-vf", vf, "-frames:v", "1", str(out)])


def check_file(path, expect_w, expect_h):
    fp = probe(path)
    v = next(s for s in fp["streams"] if s["codec_type"] == "video")
    a = next((s for s in fp["streams"] if s["codec_type"] == "audio"), {})
    dur = float(fp["format"]["duration"])
    blacks = black_runs(path)
    freezes = freeze_runs(path)
    audio = measure_audio(path) if a else None
    bad_black = [b for b in blacks if not in_window(b, B13_WINDOW)]
    bad_freeze = [f for f in freezes if not f["planned_hold"]]
    gates = {
        "dur_90s_pm005": abs(dur - DUR) <= 0.05,
        "res": v.get("width") == expect_w and v.get("height") == expect_h,
        "fps_24": v.get("r_frame_rate") == "24/1",
        "no_black_gt_03s_outside_b13": len(bad_black) == 0,
        "no_freeze_gt_1s_outside_planned_holds": len(bad_freeze) == 0,
    }
    if audio:
        gates["lufs_minus14_pm1"] = abs(audio["loudnorm_I_lufs"] - (-14.0)) <= 1.0
        gates["tp_le_minus1"] = audio["loudnorm_TP_dbtp"] <= -1.0
    rep = {
        "file": str(path), "duration_s": dur, "size_bytes": int(fp["format"]["size"]),
        "video": v, "audio_stream": a, "audio": audio,
        "black_runs_gt_03s": blacks, "black_runs_unplanned": bad_black,
        "freeze_runs_gt_1s": freezes, "freeze_runs_unplanned": bad_freeze,
        "gates": gates, "pass": all(gates.values()),
    }
    return rep


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video-only", default=None, help="check a single picture file (no audio gates)")
    args = ap.parse_args()
    QA.mkdir(parents=True, exist_ok=True)
    if args.video_only:
        p = Path(args.video_only)
        rep = check_file(p, 1920, 1080)
        out = QA / "qa_picture_nosubs.json"
        out.write_text(json.dumps(rep, indent=2), encoding="utf-8")
        print(json.dumps({"gates": rep["gates"], "pass": rep["pass"],
                          "black_unplanned": rep["black_runs_unplanned"],
                          "freeze_unplanned": rep["freeze_runs_unplanned"]}, indent=2))
        return 0
    f1080 = FINAL / "tuong-gioi-v11.mp4"
    f1440 = FINAL / "tuong-gioi-v11-1440p.mp4"
    wav = FINAL / "work/music-final-master.wav"
    r1080 = check_file(f1080, 1920, 1080)
    r1440 = check_file(f1440, 2560, 1440)
    strip_3fps(f1080, QA / "strip.png")
    strip_3s(f1080, QA / "strip_3s.png")
    wav_audio = measure_audio(wav) if wav.exists() else None
    master = {
        "pass": r1080["pass"] and r1440["pass"],
        "gates_1080": r1080["gates"], "gates_1440": r1440["gates"],
        "planned_holds_s": PLANNED_HOLDS,
        "mastered_wav_audio": wav_audio,
        "strip_png": str(QA / "strip.png"), "strip_3s_png": str(QA / "strip_3s.png"),
        "files": {"1080p": r1080["file"], "1440p": r1440["file"]},
    }
    (QA / "qa.json").write_text(json.dumps(master, indent=2), encoding="utf-8")
    (QA / "qa_report.json").write_text(json.dumps(r1080, indent=2), encoding="utf-8")
    (QA / "qa_1440p.json").write_text(json.dumps(r1440, indent=2), encoding="utf-8")
    print(json.dumps(master, indent=2))
    return 0 if master["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
