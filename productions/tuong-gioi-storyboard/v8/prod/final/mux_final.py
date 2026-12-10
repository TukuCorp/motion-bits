"""Mux any 60 s music WAV onto the burned-subs-A silent v8 master with two-pass loudnorm + QA.

Usage:
    python -X utf8 mux_final.py <input.wav>
    python -X utf8 mux_final.py <input.wav> --out path/to/final.mp4 --target-i -14.0 --target-tp -2.6
    python -X utf8 mux_final.py <input.wav> --skip-loudnorm   # if WAV is already mastered
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

SR = 48000
DUR = 60.0
FINAL_DIR = Path("C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/v8/prod/final")
DEFAULT_VIDEO = FINAL_DIR / "tuong-gioi-v8-subsA-silent.mp4"
DEFAULT_OUT = FINAL_DIR / "tuong-gioi-v8-final.mp4"
QA_DIR = FINAL_DIR / "qa"


def run(cmd: list[str], capture: bool = False) -> subprocess.CompletedProcess:
    if not capture:
        print("CMD:", " ".join(cmd), flush=True)
    return subprocess.run(
        cmd,
        capture_output=capture,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=True,
    )


def loudnorm_two_pass(src_wav: Path, dst_wav: Path, target_i: float, target_tp: float, target_lra: float = 11.0) -> dict:
    # Normalize duration to exact 60.000s 48kHz stereo during pass-1 measurement and pass-2 render
    af_base = f"apad,atrim=0:{DUR:.3f},asetpts=PTS-STARTPTS"
    p1 = run([
        "ffmpeg", "-v", "info", "-i", str(src_wav),
        "-af", f"{af_base},loudnorm=I={target_i}:TP={target_tp}:LRA={target_lra}:print_format=json",
        "-f", "null", "-",
    ], capture=True)
    tail = p1.stderr[p1.stderr.rfind("[Parsed_loudnorm"):]
    m = json.loads(tail[tail.find("{"):tail.rfind("}") + 1])
    linear = "true" if float(m["input_tp"]) <= target_tp else "false"
    params = ":".join([
        f"I={target_i}", f"TP={target_tp}", f"LRA={target_lra}",
        f"measured_I={m['input_i']}",
        f"measured_TP={m['input_tp']}",
        f"measured_LRA={m['input_lra']}",
        f"measured_thresh={m['input_thresh']}",
        f"offset={m['target_offset']}",
        f"linear={linear}",
    ])
    dst_wav.parent.mkdir(parents=True, exist_ok=True)
    run([
        "ffmpeg", "-y", "-v", "error", "-i", str(src_wav),
        "-af", f"{af_base},loudnorm={params}",
        "-c:a", "pcm_s16le", "-ar", str(SR), "-ac", "2",
        "-t", f"{DUR:.3f}", str(dst_wav),
    ])
    return {"pass1": m, "linear": linear, "target_i": target_i, "target_tp": target_tp}


def measure_audio(path: Path) -> dict:
    r1 = run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"], capture=True)
    m_i = re.findall(r"I:\s*(-?[0-9.]+)\s*LUFS", r1.stderr)
    m_lra = re.findall(r"LRA:\s*(-?[0-9.]+)\s*LU", r1.stderr)
    m_tp = re.findall(r"Peak:\s*(-?[0-9.]+)\s*dBFS", r1.stderr)

    r2 = run([
        "ffmpeg", "-v", "info", "-i", str(path),
        "-af", "loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json", "-f", "null", "-",
    ], capture=True)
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


def mux_video(video_in: Path, wav_in: Path, mp4_out: Path) -> None:
    mp4_out.parent.mkdir(parents=True, exist_ok=True)
    run([
        "ffmpeg", "-y", "-v", "error",
        "-i", str(video_in),
        "-i", str(wav_in),
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-c:v", "copy",
        "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2",
        "-af", f"apad,atrim=0:{DUR:.3f},asetpts=PTS-STARTPTS",
        "-t", f"{DUR:.3f}",
        "-movflags", "+faststart",
        str(mp4_out),
    ])


def run_qa(mp4_path: Path, wav_path: Path, qa_dir: Path, make_strip: bool) -> dict:
    qa_dir.mkdir(parents=True, exist_ok=True)
    fp = json.loads(run([
        "ffprobe", "-v", "error", "-show_entries",
        "format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels",
        "-of", "json", str(mp4_path),
    ], capture=True).stdout)

    b_out = run([
        "ffmpeg", "-hide_banner", "-i", str(mp4_path),
        "-vf", "blackdetect=d=0.45:pix_th=0.10", "-an", "-f", "null", "-",
    ], capture=True).stderr
    blacks = [
        {"start": float(a), "end": float(b), "dur": float(c)}
        for a, b, c in re.findall(r"black_start:([0-9.]+)\s+black_end:([0-9.]+)\s+black_duration:([0-9.]+)", b_out)
    ]

    f_out = run([
        "ffmpeg", "-hide_banner", "-i", str(mp4_path),
        "-vf", "freezedetect=n=-60dB:d=2.0", "-an", "-f", "null", "-",
    ], capture=True).stderr
    freezes = [float(x) for x in re.findall(r"freeze_duration:\s*([0-9.]+)", f_out)]

    wav_meas = measure_audio(wav_path)
    mp4_meas = measure_audio(mp4_path)

    strip_png = qa_dir / "final_strip_3s.png"
    if make_strip:
        run([
            "ffmpeg", "-y", "-v", "error", "-i", str(mp4_path),
            "-vf",
            (
                "fps=1/3,scale=480:270:flags=lanczos,"
                "drawbox=x=0:y=0:w=110:h=26:color=black@0.72:t=fill,"
                "drawtext=fontfile='C\\:/Windows/Fonts/NotoSans-Bold.ttf':"
                "text='%{pts\\:hms}':x=8:y=5:fontsize=16:fontcolor=white,"
                "tile=4x5"
            ),
            "-frames:v", "1", str(strip_png),
        ])

    dur_val = float(fp["format"]["duration"])
    v0 = next((s for s in fp["streams"] if s["codec_type"] == "video"), {})
    a0 = next((s for s in fp["streams"] if s["codec_type"] == "audio"), {})
    gates = {
        "dur_60s": abs(dur_val - DUR) <= 0.1,
        "res_1080p": v0.get("width") == 1920 and v0.get("height") == 1080,
        "fps_24": v0.get("r_frame_rate") == "24/1",
        "audio_48k_stereo": a0.get("sample_rate") == str(SR) and a0.get("channels") == 2,
        "lufs_in_range": -14.5 <= mp4_meas["loudnorm_I_lufs"] <= -13.5,
        "tp_le_neg1_5": mp4_meas["loudnorm_TP_dbtp"] <= -1.5,
        "tp_le_neg2_0": mp4_meas["loudnorm_TP_dbtp"] <= -2.0,
        "no_black": len(blacks) == 0,
        "no_freeze": len(freezes) == 0,
    }
    report = {
        "mp4": str(mp4_path),
        "wav": str(wav_path),
        "pass": all(v for k, v in gates.items() if k != "tp_le_neg2_0"),
        "pass_strict_tp2": all(gates.values()),
        "gates": gates,
        "ffprobe": fp,
        "wav_audio": wav_meas,
        "mp4_audio": mp4_meas,
        "black_runs_gt_045s": blacks,
        "freeze_runs_gt_2s": freezes,
        "strip_png": str(strip_png) if make_strip else None,
    }
    (qa_dir / "qa_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report


def main() -> int:
    ap = argparse.ArgumentParser(description="Two-pass loudnorm + instant video-copy mux + QA for v8 final.")
    ap.add_argument("wav", help="Path to 60 s input music WAV")
    ap.add_argument("--video", default=str(DEFAULT_VIDEO), help="Burned-subs-A silent master MP4")
    ap.add_argument("--out", default=str(DEFAULT_OUT), help="Output final MP4 path")
    ap.add_argument("--wav-out", default=str(FINAL_DIR / "music-final-master.wav"), help="Mastered WAV output path")
    ap.add_argument("--qa-dir", default=str(QA_DIR), help="Directory for QA report and contact strip")
    ap.add_argument("--target-i", type=float, default=-14.0, help="Loudnorm target I (LUFS)")
    ap.add_argument("--target-tp", type=float, default=-2.6, help="Loudnorm target TP (dBTP; leaves AAC headroom <= -2.0)")
    ap.add_argument("--skip-loudnorm", action="store_true", help="Skip loudnorm if input WAV is already mastered")
    ap.add_argument("--no-strip", action="store_true", help="Skip 1 frame/3 s contact strip render")
    args = ap.parse_args()

    src_wav = Path(args.wav)
    video_in = Path(args.video)
    mp4_out = Path(args.out)
    wav_out = Path(args.wav_out)
    qa_dir = Path(args.qa_dir)
    if not src_wav.exists():
        raise FileNotFoundError(f"Missing input WAV: {src_wav}")
    if not video_in.exists():
        raise FileNotFoundError(f"Missing silent subs-A video: {video_in}")

    if args.skip_loudnorm:
        master_wav = src_wav
        ln_info = {"skipped": True}
    else:
        ln_info = loudnorm_two_pass(src_wav, wav_out, args.target_i, args.target_tp)
        master_wav = wav_out

    mux_video(video_in, master_wav, mp4_out)
    qa = run_qa(mp4_out, master_wav, qa_dir, make_strip=not args.no_strip)
    qa["loudnorm_run"] = ln_info
    (qa_dir / "qa_report.json").write_text(json.dumps(qa, indent=2), encoding="utf-8")
    print(json.dumps(qa, indent=2))
    return 0 if qa["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
