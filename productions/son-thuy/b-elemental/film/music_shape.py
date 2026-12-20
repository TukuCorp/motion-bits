"""Measure a music candidate's loudness shape against film B's EDL, and pick by numbers.

Run (from productions/son-thuy/b-elemental):
  python -X utf8 film/music_shape.py film/music/cand-a.wav film/music/cand-b.wav

Prints: duration, integrated loudness + LRA (ffmpeg ebur128), per-2 s RMS dBFS bar,
mean RMS per film section, the measured biggest-hit window, and a shape score.
"""
import json
import math
import re
import struct
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FPS = 24
SR = 48000


def ebur128(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    txt = r.stderr
    i = re.findall(r"I:\s+(-?[0-9.]+) LUFS", txt)
    lra = re.findall(r"LRA:\s+([0-9.]+) LU", txt)
    tp = re.findall(r"True peak:\s*\n?\s*Peak:\s+(-?[0-9.]+) dBFS", txt)
    if not tp:
        tp = re.findall(r"Peak:\s+(-?[0-9.]+) dBFS", txt)
    return (float(i[-1]) if i else None, float(lra[-1]) if lra else None, float(tp[-1]) if tp else None)


def decode_rms(path, win_s=2.0):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                       capture_output=True)
    raw = r.stdout
    n = len(raw) // 2
    samples = struct.unpack("<%dh" % n, raw[: n * 2])
    dur = n / SR
    win = int(win_s * SR)
    out = []
    for s in range(0, n, win):
        seg = samples[s:s + win]
        if not seg:
            break
        ms = sum(x * x for x in seg) / len(seg)
        db = 10 * math.log10(ms / (32768.0 ** 2) + 1e-12)
        out.append((s / SR, min(win_s, len(seg) / SR), db))
    return dur, out


def rms_between(samples_db, t0, t1):
    # duration-weighted mean of window RMS values covering [t0, t1]
    tot = w = 0.0
    for ts, d, db in samples_db:
        a, b = max(ts, t0), min(ts + d, t1)
        if b > a:
            tot += db * (b - a)
            w += b - a
    return tot / w if w else None


def analyze(path, edl):
    cuts = edl["cuts"]
    total = edl["duration"]
    dur, wins = decode_rms(path, 2.0)
    integ, lra, tp = ebur128(path)

    def cut_t(cid):
        c = next(c for c in cuts if c["id"] == cid)
        return c["start"], c["end"]

    sections = [
        ("title", 0.0, cut_t("O1")[0]),
        ("open", cut_t("O1")[0], cut_t("F1")[0]),
        ("pilot", cut_t("F1")[0], cut_t("F4")[0]),
        ("ice+funnel", cut_t("F4")[0], cut_t("F10")[0]),
        ("standoff", cut_t("F10")[0], cut_t("F12")[1]),
        ("levee", cut_t("F13")[0], cut_t("F16")[0]),
        ("climb", cut_t("F16")[0], cut_t("F19")[0]),
        ("summit", cut_t("F19")[0], cut_t("C1")[0]),
        ("release", cut_t("C1")[0], cut_t("S2")[0]),
        ("end", cut_t("S2")[0], total),
    ]
    sec_rms = {}
    for name, a, b in sections:
        b = min(b, dur)
        if b > a:
            sec_rms[name] = rms_between(wins, a, b)
    # biggest-hit window: loudest 2 s window between F21 start - 1 s and F21 end + 0.5 s (climax)
    c0, c1 = cut_t("F19")[0], cut_t("C1")[0]
    win_best = max(((ts, db) for ts, d, db in wins if c0 - 0.5 <= ts <= c1 - 1.5), key=lambda x: x[1], default=None)
    # expected shape: climax loudest section; opening and release quieter than summit; release lowest or near lowest after opening
    s_sum = sec_rms.get("summit", -99)
    s_open = sec_rms.get("open", -99)
    s_rel = sec_rms.get("release", -99)
    s_stand = sec_rms.get("standoff", -99)
    eps = 1.0
    fight_best = max(sec_rms.get(k, -99) for k in ("pilot", "ice+funnel", "levee", "climb", "summit"))
    c_f21_0, c_f21_1 = None, None
    f21 = next(c for c in cuts if c["id"] == "F21")
    c_f21_0, c_f21_1 = f21["start"], f21["end"]
    hit_in_climax = bool(win_best and c_f21_0 - 1.0 <= win_best[0] <= c_f21_1)
    checks = {
        "climax_loudest": s_sum >= fight_best - 0.2,
        "hit_window_in_F21": hit_in_climax,
        "opening_softer_than_climax": s_open <= s_sum - 2.0,
        "release_softer_than_climax": s_rel <= s_sum - 2.0,
        "standoff_dips": s_stand <= s_sum - 1.0,
        "duration_60_75": 60.0 <= dur <= 75.0,
    }
    return {"file": str(path), "duration_s": round(dur, 3), "integrated_lufs": integ, "lra_lu": lra,
            "true_peak_dbfs": tp, "sections_rms_dbfs": {k: round(v, 1) for k, v in sec_rms.items()},
            "loudest_2s_in_climax": {"t": round(win_best[0], 2), "db": round(win_best[1], 1)} if win_best else None,
            "shape_checks": checks, "shape_pass": all(checks.values()),
            "windows": [(round(ts, 1), round(db, 1)) for ts, d, db in wins]}


def main():
    edl = json.loads((HERE / "edl.json").read_text(encoding="utf-8"))
    files = [Path(p).resolve() for p in sys.argv[1:]]
    if not files:
        files = sorted((HERE / "music").glob("cand-*.wav"))
    results = []
    for f in files:
        res = analyze(f, edl)
        results.append(res)
        print(f"\n== {f.name} ==")
        print(f"  duration {res['duration_s']} s | integrated {res['integrated_lufs']} LUFS | LRA {res['lra_lu']} LU | true peak {res['true_peak_dbfs']} dBFS")
        print("  section mean RMS (dBFS): " + "  ".join(f"{k}={v}" for k, v in res["sections_rms_dbfs"].items()))
        print(f"  loudest 2 s in summit/climax: {res['loudest_2s_in_climax']}")
        print("  shape checks: " + ", ".join(f"{k}={'ok' if v else 'NO'}" for k, v in res["shape_checks"].items()) + f" -> {'PASS' if res['shape_pass'] else 'FAIL'}")
        # 2 s bar sparkline
        lo = min(db for _, db in res["windows"])
        hi = max(db for _, db in res["windows"])
        for ts, db in res["windows"]:
            n = int(round((db - lo) / max(hi - lo, 1e-6) * 40))
            print(f"  {ts:5.1f}s {db:6.1f} {'#' * n}")
    if len(results) >= 2:
        # most checks passed, then wider loudness range (more contrast between hush and climax),
        # then louder summit section relative to the rest of the fight grid
        best = max(results, key=lambda r: (
            sum(r["shape_checks"].values()),
            r["lra_lu"] or 0.0,
            r["sections_rms_dbfs"].get("summit", -99) - r["sections_rms_dbfs"].get("ice+funnel", -99),
        ))
        print("\nPICK (most checks passed, then wider LRA, then strongest summit lift over mid-fight): "
              + Path(best["file"]).name)
    (HERE / "music" / "shape_report.json").write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
