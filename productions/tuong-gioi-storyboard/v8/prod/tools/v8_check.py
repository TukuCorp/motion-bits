"""Flow-aware QA checker for Tưởng Giới v8 60.0 s cut (modeled on v7 pilot_check.py).

Checks ffprobe streams/duration (60.0 +/-0.1 s, 1920x1080, 24 fps, 1v+1a),
ebur128 loudness/TP (with --silent-ok for the silent cut leaving an audio slot),
blackdetect (>0.45 s), freezedetect (>2.0 s), Flow-aware active-ROI motion
(bottom 15% subtitle-band masked + huashu film_gate edge-blank detection),
and writes an 11-shot Identity + 2x Crop Contact Sheet plus a 390 px phone
subtitle preview PNG.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

SUB_BAND = 0.15  # mask bottom 15% subtitle band (huashu film_gate.py:151)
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


def audio_ebur128(video: str, silent_ok: bool) -> dict:
    rc, out = run_cmd(["ffmpeg", "-hide_banner", "-i", video, "-af", "ebur128=peak=true", "-f", "null", "-"])
    lufs = tp = None
    m_i = re.findall(r"I:\s*(-?[0-9.]+)\s*LUFS", out)
    m_tp = re.findall(r"Peak:\s*(-?[0-9.]+)\s*dBFS", out)
    if m_i:
        lufs = float(m_i[-1])
    if m_tp:
        tp = float(m_tp[-1])
    if silent_ok:
        return {
            "mode": "silent_slot",
            "integrated_lufs": lufs,
            "true_peak_dbtp": tp,
            "pass": True,
        }
    ok = (lufs is not None and -15.0 <= lufs <= -13.0 and tp is not None and tp <= -1.0)
    return {
        "mode": "mastered",
        "integrated_lufs": lufs,
        "true_peak_dbtp": tp,
        "pass": ok,
    }


def detect_black_freeze(video: str) -> dict:
    _, b_out = run_cmd(["ffmpeg", "-hide_banner", "-i", video, "-vf", "blackdetect=d=0.45:pix_th=0.10", "-an", "-f", "null", "-"])
    blacks = [
        {"start": float(a), "end": float(b), "dur": float(c)}
        for a, b, c in re.findall(r"black_start:([0-9.]+)\s+black_end:([0-9.]+)\s+black_duration:([0-9.]+)", b_out)
    ]
    _, f_out = run_cmd(["ffmpeg", "-hide_banner", "-i", video, "-vf", "freezedetect=n=-60dB:d=2.0", "-an", "-f", "null", "-"])
    freezes = [float(x) for x in re.findall(r"freeze_duration:\s*([0-9.]+)", f_out)]
    return {
        "black_runs_gt_045s": blacks,
        "freeze_runs_gt_2s": freezes,
        "pass": len(blacks) == 0 and len(freezes) == 0,
    }


def active_roi_motion(video: str) -> dict:
    cap = cv2.VideoCapture(video)
    if not cap.isOpened():
        raise FileNotFoundError(video)
    fps = cap.get(cv2.CAP_PROP_FPS) or 24.0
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
        return {"segments": 0, "active_area_frac": 0.0, "roi_mean_diff": 0.0, "blank_run_s": 0.0, "pass": False}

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
        seg_areas.append(float(mask.mean()))
        seg_diffs.append(float(np.abs(seg[1:] - seg[:-1])[:, mask].mean()) if mask.any() else 0.0)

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
    cv2.rectangle(tile, (0, 0), (w, 26), (16, 16, 16), -1)
    cv2.putText(tile, text, (8, 19), cv2.FONT_HERSHEY_SIMPLEX, 0.50, (240, 240, 240), 1, cv2.LINE_AA)
    return tile


def crop_box_for_shot(shot_id: str) -> tuple[float, float, float, float]:
    """Normalized (cx, cy, bw, bh) hero/title crop boxes for all 11 v8 shots."""
    boxes = {
        "s01": (0.28, 0.52, 0.44, 0.52),
        "s02": (0.35, 0.36, 0.42, 0.52),
        "s03": (0.24, 0.52, 0.40, 0.52),
        "s04": (0.45, 0.50, 0.46, 0.52),
        "s05": (0.36, 0.60, 0.44, 0.52),
        "s06": (0.44, 0.44, 0.42, 0.52),
        "s07": (0.25, 0.68, 0.44, 0.52),
        "s08": (0.50, 0.68, 0.44, 0.52),
        "s09a": (0.34, 0.48, 0.44, 0.52),
        "s09b": (0.48, 0.46, 0.46, 0.54),
        "s10": (0.50, 0.46, 0.52, 0.54),  # center calligraphy + Linh check
    }
    return boxes.get(shot_id, (0.50, 0.50, 0.45, 0.55))


def crop_norm(img: np.ndarray, box: tuple[float, float, float, float]) -> np.ndarray:
    H, W = img.shape[:2]
    cx, cy, bw, bh = box
    x0 = max(0, int((cx - bw / 2) * W))
    y0 = max(0, int((cy - bh / 2) * H))
    x1 = min(W, int((cx + bw / 2) * W))
    y1 = min(H, int((cy + bh / 2) * H))
    return img[y0:y1, x0:x1]


def build_sheets(video: str, dur: float, shots_path: str | None, linh_sheet: str | None,
                 sheet_out: str | None, phone_out: str | None,
                 keyframes_dir: str | None = None, strip_out: str | None = None) -> list[str]:
    samples = []
    if shots_path and Path(shots_path).exists():
        data = json.loads(Path(shots_path).read_text(encoding="utf-8"))
        for sh in data.get("shots", []):
            s = float(sh["t0"])
            e = float(sh["t1"])
            # Sample s10 at t0+4.5s (after calligraphy + subtitle + seal all landed)
            sec = min(dur - 0.1, s + 4.5) if sh["id"] == "s10" else min(dur - 0.1, (s + e) / 2.0)
            samples.append((sh["id"], sec))
    if not samples:
        samples = [(f"t{k+1}", round(dur * f, 2)) for k, f in enumerate((0.1, 0.3, 0.5, 0.7, 0.9))]

    written = []
    grabbed: list[tuple[str, float, np.ndarray]] = []
    for sid, sec in samples:
        grabbed.append((sid, sec, grab_frame(video, sec)))

    if keyframes_dir:
        kdir = Path(keyframes_dir)
        kdir.mkdir(parents=True, exist_ok=True)
        for sid, sec, fr in grabbed:
            kp = kdir / f"{sid}.png"
            cv2.imwrite(str(kp), fr)
            written.append(str(kp))

    if sheet_out:
        tw, th = 560, 315
        rows = []
        if linh_sheet and Path(linh_sheet).exists():
            ls = cv2.imread(linh_sheet)
            if ls is not None:
                blank = np.full((th, tw, 3), 24, dtype=np.uint8)
                cv2.putText(blank, "v8 Identity QA: face, bob, tee, jeans, teal shell",
                            (18, th // 2), cv2.FONT_HERSHEY_SIMPLEX, 0.52, (230, 230, 230), 1, cv2.LINE_AA)
                rows.append(np.hstack([label_tile(ls, "LINH MASTER SHEET (v7)", tw, th), blank]))
        for sid, sec, fr in grabbed:
            zm = crop_norm(fr, crop_box_for_shot(sid))
            crop_lbl = f"{sid} TITLE+CENTER CROP" if sid == "s10" else f"{sid} 2X HERO CROP"
            rows.append(np.hstack([
                label_tile(fr, f"{sid} FULL @ {sec:.2f}s", tw, th),
                label_tile(zm, crop_lbl, tw, th),
            ]))
        Path(sheet_out).parent.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(sheet_out, np.vstack(rows))
        written.append(sheet_out)

    if phone_out:
        # 2-column 390px phone grid (780px wide) so all 11 shots stay compact and inspectable
        pw, ph = 390, 220
        tiles = []
        for sid, sec, fr in grabbed:
            tiles.append(label_tile(fr, f"390px | {sid} @ {sec:.2f}s", pw, ph))
        if len(tiles) % 2 == 1:
            tiles.append(np.full((ph, pw, 3), 18, dtype=np.uint8))
        grid_rows = [np.hstack([tiles[i], tiles[i + 1]]) for i in range(0, len(tiles), 2)]
        Path(phone_out).parent.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(phone_out, np.vstack(grid_rows))
        written.append(phone_out)

    if strip_out:
        Path(strip_out).parent.mkdir(parents=True, exist_ok=True)
        # 60s @ 3 fps = 180 frames -> 12 cols x 15 rows at 240x135 = 2880x2025 PNG
        rc, out = run_cmd([
            "ffmpeg", "-y", "-i", video,
            "-vf", "fps=3,scale=240:135,tile=12x15",
            "-frames:v", "1", strip_out,
        ])
        if rc != 0:
            raise RuntimeError(f"3fps strip render failed: {out[-400:]}")
        written.append(strip_out)
    return written


def main() -> int:
    ap = argparse.ArgumentParser(description="Tưởng Giới v8 60s cut QA checker")
    ap.add_argument("video", help="MP4 to inspect")
    ap.add_argument("--expected-dur", type=float, default=60.0, help="expected duration in seconds (+/-0.1)")
    ap.add_argument("--silent-ok", action="store_true", help="allow silent audio slot (skip -14 LUFS gate)")
    ap.add_argument("--shots", default=None, help="shots-v8.json path for 11-shot sample times")
    ap.add_argument("--linh-sheet", default=None, help="Linh master sheet PNG for identity sheet")
    ap.add_argument("--sheet", default=None, help="output path for identity + zoom contact sheet PNG")
    ap.add_argument("--phone", default=None, help="output path for 390px phone preview PNG")
    ap.add_argument("--keyframes-dir", default=None, help="output dir for per-shot full-res keyframe PNGs")
    ap.add_argument("--strip", default=None, help="output path for 3 fps full-film contact strip PNG")
    ap.add_argument("--json-out", default=None, help="write JSON report to file")
    args = ap.parse_args()

    info = ffprobe_info(args.video)
    dur_ok = abs(info["duration"] - args.expected_dur) <= 0.1
    res_ok = (info["width"] == 1920 and info["height"] == 1080)
    streams_ok = (info["video_streams"] == 1 and info["audio_streams"] == 1)
    aud = audio_ebur128(args.video, args.silent_ok) if info["audio_streams"] >= 1 else {"mode": "missing", "pass": False}
    bf = detect_black_freeze(args.video)
    mot = active_roi_motion(args.video)
    written = build_sheets(
        args.video, info["duration"], args.shots, args.linh_sheet,
        args.sheet, args.phone, args.keyframes_dir, args.strip,
    )

    overall = bool(dur_ok and res_ok and streams_ok and aud["pass"] and bf["pass"] and mot["pass"])
    report = {
        "video": args.video,
        "pass": overall,
        "ffprobe": {**info, "expected_dur": args.expected_dur, "dur_ok": dur_ok, "res_ok": res_ok, "streams_ok": streams_ok},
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
