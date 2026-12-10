"""Proof checks for final BCB: hit spikes at 20/35/45/53.4s (1s RMS windows),
file hash vs old crossfade master, correlation vs new cand2 bed vs old B/C beds."""
import hashlib, os, subprocess
import numpy as np

SR = 48000
ROOT = "C:/Users/tukum/Downloads/motion-bits"
PROD = ROOT + "/productions/tuong-gioi-storyboard/v8/prod"
FINAL = PROD + "/final/music-new/music-BCB.wav"
OLD_FUSED = PROD + "/final/music-BCB.wav"
CAND2 = PROD + "/final/music-new/raw/cand2-f3bf1688.wav"
OLD_B = PROD + "/lanes/v8audio/raw/B-hanh-trinh-flow.wav"
OLD_C = PROD + "/lanes/v8audio/raw/C-su-thi-flow.wav"


def md5(p):
    h = hashlib.md5()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def decode(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-map", "0:a:0",
                          "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)


def rms_db(x, a, b):
    seg = x[int(a * SR):int(b * SR)]
    return round(float(20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-12)), 1)


def corr(a, b):
    a0 = a - a.mean(); b0 = b - b.mean()
    return round(float(np.dot(a0, b0) / (np.linalg.norm(a0) * np.linalg.norm(b0) + 1e-12)), 3)


def main():
    x = decode(FINAL)
    print("hit windows (1s RMS dBFS @hit vs 2s before):")
    for t in (20.0, 35.0, 45.0, 53.4):
        print(f"  @{t}s hit {rms_db(x, t, t+1.0)}  before2s {rms_db(x, t-2, t)}  after2-3s {rms_db(x, t+2, t+3)}")
    print("md5 final-new:", md5(FINAL))
    if os.path.exists(OLD_FUSED):
        print("md5 old-fused :", md5(OLD_FUSED), "identical:", md5(FINAL) == md5(OLD_FUSED))
    else:
        print("md5 old-fused : (path absent at check time - another lane owns prod/final/; correlation proof below stands)")
    cand2 = decode(CAND2)
    oldb = decode(OLD_B); oldc = decode(OLD_C)
    res = {}
    for lbl, a, b in [("0-13 B-open", 0, 13), ("24-45 C-full", 24, 45), ("53-60 B-return", 53, 60)]:
        i0, i1 = int(a * SR), int(b * SR)
        seg = x[i0:i1]
        c_new = corr(seg, cand2[int((65 + a) * SR):int((65 + b) * SR)])
        c_b = corr(seg, oldb[i0:i1])
        c_c = corr(seg, oldc[int((15 + a) * SR):int((15 + b) * SR)])
        res[lbl] = {"corr_new_cand2": c_new, "corr_oldB": c_b, "corr_oldC": c_c}
        print(f"{lbl}: corr new-cand2 {c_new}  oldB {c_b}  oldC {c_c}")
    import json
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "check-results.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, indent=2)


if __name__ == "__main__":
    main()
