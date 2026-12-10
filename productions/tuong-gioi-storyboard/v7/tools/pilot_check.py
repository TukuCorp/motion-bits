"""Flow-aware QA checker for Tưởng Giới v7 pilot (S6).

Checks ffprobe streams/duration, ebur128 loudness/TP, blackdetect, freezedetect,
Flow-aware active-ROI motion (subtitle-band masked + edge-blank detection from
huashu film_gate.py), and outputs an Identity + 2x Zoom Contact Sheet plus a
390 px phone-width subtitle preview PNG.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

SUB_BAND = 0.15  # mask bottom 15% subtitle strip (huashu film_gate.py:151)
HARD_CUT_DIFF = 35.0


def run_cmd(cmd: list[str]) -> tuple[int, str]:
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return p.returncode, (p.stdout or "") + "\n" + (p.stderr or "")


def ffprobe_info(video: str) -> dict:
    rc, out = run_cmd([
        "ffprobe", "-v", "error", "-show_entries",
        "format=duration:stream=codec_type,codec_name,width,height,r_frame_rate",
        "-of", "json", video,
    ])
    if rc != 0:
        raise RuntimeError(f"ffprobe failed: {out.strip()}")
    data = json.loads(out)
    v_streams = [s for s in data.get("streams", []) if s.get("codec_type") == "video"]
    a_streams = [s for s in data.get("streams", []) if s.get("codec_type") == "audio"]
    dur = float(data.get("format", {}).get("duration", 0.0))
    v0 = v_streams[0] if v_streams else {}
    return {
        "duration": round(dur, 3),
        "video_streams": len(v_streams),
        "audio_streams": len(a_streams),
        "width": int(v0.get("width", 0)),
        "height": int(v0.get("height", 0)),
        "fps": v0.get("r_frame_rate", ""),
    }


def audio_ebur128(video: str) -> dict:
    rc, out = run_cmd(["ffmpeg", "-hide_banner", "-i", video, "-af", "ebur128=peak=true", "-f", "null", "-"])
    lufs = tp = None
    m_i = re.findall(r"I:\s*(-?[0-9.]+)\s*LUFS", out)
    m_tp = re.findall(r"Peak:\s*(-?[0-9.]+)\s*dBFS", out)
    if m_i:
        lufs = float(m_i[-1])
    if m_tp:
        tp = float(m_tp[-1])
    ok = (lufs is not None and -15.0 <= lufs <= -13.0 and tp is not None and tp <= -1.0)
    return {"integrated_lufs": lufs, "true_peak_dbtp": tp, "pass": ok}


def detect_black_freeze(video: str) -> dict:
    _, b_out = run_cmd(["ffmpeg", "-hide_banner", "-i", video, "-vf", "blackdetect=d=0.45:pix_th=0.10", "-an", "-f", "null", "-"])
    blacks = [
        {"start": float(a), "end": float(b), "dur": float(c)}
        for a, b, c in re.findall(r"black_start:([0-9.]+)\s+black_end:([0-9.]+)\s+black_duration:([0-9.]+)", b_out)
    ]
    _, f_out = run_cmd(["ffmpeg", "-hide_banner", "-i", video, "-vf", "freezedetect=n=-60dB:d=2.0", "-an", "-f", "null", "-"])
    freezes = [float(x) for x in re.findall(r"freeze_duration:\s*([0-9.]+)", f_out)]
    return {"black_runs_gt_045s": blacks, "freeze_runs_gt_2s": freezes, "pass": len(blacks) == 0 and len(freezes) == 0}


def active_roi_motion(video: str) -> dict:
    cap = cv2.VideoCapture(video)
    if not cap.isOpened():
        raise FileNotFoundError(video)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    step = max(1, round(fps / 8.0))
    frames = []
    i = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        if i % step == 0:
            h = max(2, int(round(480 * fr.shape[0] / fr.shape[1])))
            g = cv2.cvtColor(cv2.resize(fr, (480, h)), cv2.COLOR_BGR2GRAY)
            frames.append(g[: int(round(h * (1.0 - SUB_BAND))), :])
        i += 1
    cap.release()
    if len(frames) < 2:
        return {"active_area_frac": 0.0, "roi_mean_diff": 0.0, "blank_run_s": 0.0, "pass": False}

    arr = np.stack(frames).astype(np.int16)
    step_diffs = np.abs(arr[1:] - arr[:-1]).mean(axis=(1, 2))
    cuts = [0] + [int(idx + 1) for idx, d in enumerate(step_diffs) if d > HARD_CUT_DIFF] + [len(frames)]

    seg_areas, seg_diffs = [], []
    kernel = np.ones((9, 9), np.uint8)
    for a, b in zip(cuts[:-1], cuts[1:]):
        if b - a < 2:
            continue
        seg = arr[a:b]
        span = (seg.max(axis=0) - seg.min(axis=0)) > 18
        mask = cv2.dilate(span.astype(np.uint8) * 255, kernel) > 0
        area = float(mask.mean())
        seg_areas.append(area)
        if mask.any():
            d_roi = float(np.abs(seg[1:] - seg[:-1])[:, mask].mean())
        else:
            d_roi = 0.0
        seg_diffs.append(d_roi)

    # Edge-based blank frame check (film_gate.py:20-24: grad>24 on <0.2% px)
    blank_flags = []
    for g in frames[4:-4] if len(frames) > 10 else frames:
        gx = np.abs(np.diff(g.astype(np.int16), axis=1))
        gy = np.abs(np.diff(g.astype(np.int16), axis=0))
        edge_frac = float(((gx[:-1, :] + gy[:, :-1]) > 24).mean())
        blank_flags.append(edge_frac < 0.002)
    max_blank = cur = 0
    for fl in blank_flags:
        cur = cur + 1 if fl else 0
        max_blank = max(max_blank, cur)
    blank_run_s = round(max_blank / 8.0, 3)

    med_area = round(float(np.median(seg_areas)), 4) if seg_areas else 0.0
    med_diff = round(float(np.median(seg_diffs)), 3) if seg_diffs else 0.0
    ok = (med_area >= 0.03 and med_diff >= 1.2 and blank_run_s < 0.45)
    return {
        "segments": len(seg_areas),
        "active_area_frac": med_area,
        "roi_mean_diff": med_diff,
        "blank_run_s": blank_run_s,
        "pass": ok,
    }


def grab_frame(video: str, sec: float) -> np.ndarray:
    cap = cv2.VideoCapture(video)
    cap.set(cv2.CAP_PROP_POS_MSEC, max(0.0, sec) * 1000.0)
    ok, fr = cap.read()
    cap.release()
    if not ok or fr is None:
        raise RuntimeError(f"cannot read frame at {sec}s from {video}")
    return fr


def label_tile(img: np.ndarray, text: str, w: int, h: int) -> np.ndarray:
    tile = cv2.resize(img, (w, h), interpolation=cv2.INTER_AREA)
    cv2.rectangle(tile, (0, 0), (w, 28), (16, 16, 16), -1)
    cv2.putText(tile, text, (8, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (240, 240, 240), 1, cv2.LINE_AA)
    return tile


def default_crop_box(beat_id: str) -> tuple[float, float, float, float]:
    # Normalized (cx, cy, bw, bh) hero crop boxes for v7 pilot beats (no Haar detector).
    boxes = {
        "v7_03": (0.35, 0.36, 0.42, 0.52),
        "v7_05": (0.24, 0.52, 0.40, 0.52),
        "v7_06": (0.36, 0.60, 0.44, 0.52),
    }
    return boxes.get(beat_id, (0.45, 0.50, 0.45, 0.55))


def crop_norm(img: np.ndarray, box: tuple[float, float, float, float]) -> np.ndarray:
    H, W = img.shape[:2]
    cx, cy, bw, bh = box
    x0 = max(0, int((cx - bw / 2) * W))
    y0 = max(0, int((cy - bh / 2) * H))
    x1 = min(W, int((cx + bw / 2) * W))
    y1 = min(H, int((cy + bh / 2) * H))
    return img[y0:y1, x0:x1]


def build_sheets(video: str, dur: float, beats_path: str | None, linh_sheet: str | None,
                 sheet_out: str | None, phone_out: str | None) -> list[str]:
    samples = []
    if beats_path and Path(beats_path).exists():
        data = json.loads(Path(beats_path).read_text(encoding="utf-8"))
        for b in data.get("beats", []):
            if b.get("pilot"):
                s = float(b.get("pilot_start", 0.0))
                e = float(b.get("pilot_end", s + float(b["dur"])))
                samples.append((b["id"], min(dur - 0.1, (s + e) / 2.0)))
    if not samples:
        samples = [(f"t{k+1}", round(dur * f, 2)) for k, f in enumerate((0.2, 0.5, 0.8))]

    written = []
    if sheet_out:
        tw, th = 640, 360
        rows = []
        if linh_sheet and Path(linh_sheet).exists():
            ls = cv2.imread(linh_sheet)
            if ls is not None:
                blank = np.full((th, tw, 3), 24, dtype=np.uint8)
                cv2.putText(blank, "Identity check: compare face, bob, tee, jeans, bag",
                            (18, th // 2), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (230, 230, 230), 1, cv2.LINE_AA)
                rows.append(np.hstack([label_tile(ls, "LINH MASTER SHEET", tw, th), blank]))
        for bid, sec in samples:
            fr = grab_frame(video, sec)
            zm = crop_norm(fr, default_crop_box(bid))
            rows.append(np.hstack([
                label_tile(fr, f"{bid} FULL @ {sec:.2f}s", tw, th),
                label_tile(zm, f"{bid} 2X HERO CROP", tw, th),
            ]))
        Path(sheet_out).parent.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(sheet_out, np.vstack(rows))
        written.append(sheet_out)

    if phone_out:
        pw, ph = 390, 220
        strips = []
        for bid, sec in samples:
            fr = grab_frame(video, sec)
            strips.append(label_tile(fr, f"390px PHONE | {bid} @ {sec:.2f}s", pw, ph))
        Path(phone_out).parent.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(phone_out, np.vstack(strips))
        written.append(phone_out)
    return written


def main() -> int:
    ap = argparse.ArgumentParser(description="v7 pilot QA checker")
    ap.add_argument("video", help="MP4 to inspect")
    ap.add_argument("--expected-dur", type=float, default=None, help="expected duration in seconds (+/-0.1)")
    ap.add_argument("--no-audio-ok", action="store_true", help="allow silent clip (for raw take self-test)")
    ap.add_argument("--beats", default=None, help="beats-v7.json path for pilot sample times")
    ap.add_argument("--linh-sheet", default=None, help="Linh master sheet PNG for identity sheet")
    ap.add_argument("--sheet", default=None, help="output path for identity + zoom contact sheet PNG")
    ap.add_argument("--phone", default=None, help="output path for 390px phone preview PNG")
    ap.add_argument("--json-out", default=None, help="write JSON report to file")
    args = ap.parse_args()

    info = ffprobe_info(args.video)
    dur_ok = True if args.expected_dur is None else abs(info["duration"] - args.expected_dur) <= 0.1
    streams_ok = info["video_streams"] == 1 and (args.no_audio_ok or info["audio_streams"] == 1)
    aud = audio_ebur128(args.video) if info["audio_streams"] >= 1 else {"integrated_lufs": None, "true_peak_dbtp": None, "pass": args.no_audio_ok}
    if args.no_audio_ok:
        aud["pass"] = True
    bf = detect_black_freeze(args.video)
    mot = active_roi_motion(args.video)
    written = build_sheets(args.video, info["duration"], args.beats, args.linh_sheet, args.sheet, args.phone)

    overall = bool(dur_ok and streams_ok and aud["pass"] and bf["pass"] and mot["pass"])
    report = {
        "video": args.video,
        "pass": overall,
        "ffprobe": {**info, "expected_dur": args.expected_dur, "dur_ok": dur_ok, "streams_ok": streams_ok},
        "audio": aud,
        "black_freeze": bf,
        "motion_roi": mot,
        "artifacts": written,
    }
    txt = json.dumps(report, indent=2)
    print(txt)
    if args.json_out:
        Path(args.json_out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.json_out).write_text(txt, encoding="utf-8")
    return 0 if overall else 1


if __name__ == "__main__":
    sys.exit(main())
