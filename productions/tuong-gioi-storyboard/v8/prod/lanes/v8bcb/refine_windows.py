"""Re-score sliding 60s windows by ebur128 short-term medians per 5s (brief criterion)."""
import json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = np.array([0.25, 0.35, 0.45, 0.60, 0.80, 0.95, 1.00, 1.00, 0.95, 0.90, 0.60, 0.35])


def score(b):
    b = np.array(b, dtype=np.float64)
    rng = b.max() - b.min()
    if rng < 1:
        return None
    norm = (b - b.min()) / rng
    rmse = float(np.sqrt(np.mean((norm - TARGET) ** 2)))
    corr = float(np.corrcoef(norm, TARGET)[0, 1])
    return round(corr - rmse, 3), round(corr, 3), round(rmse, 3), round(float(rng), 2), \
        round(float(b[5:9].mean() - b[0:3].mean()), 2), round(float(b[5:9].mean() - b[11]), 2)


def main():
    with open(os.path.join(HERE, "candidates.json"), encoding="utf-8") as f:
        data = json.load(f)
    for slug, rec in data.items():
        nfull = int(rec["duration_s"] // 5)
        ebur = rec["ebur128_shorterm_median_5s"][:nfull]
        rms = rec["rms_5s_blocks_dbfs"][:nfull]
        rows = []
        for s in range(0, nfull - 11):
            se = score(ebur[s:s + 12]); sr = score(rms[s:s + 12])
            if se and sr:
                rows.append((s * 5, se, sr))
        rows_e = sorted(rows, key=lambda r: r[1][0], reverse=True)[:3]
        print(f"== {slug} by EBUR short-term:")
        for st, se, sr in rows_e:
            print(f"  @{st}s ebur composite {se[0]} corr {se[1]} rmse {se[2]} range {se[3]}dB lift {se[4]} drop {se[5]} | rms composite {sr[0]}")
            print(f"    ebur blocks: {ebur[st//5:st//5+12]}")
        # chosen cand2 fine check in main script output
    # cand2 window detail
    rec = data["cand2"]
    ebur = rec["ebur128_shorterm_median_5s"]
    for st in (60, 65, 70):
        print(f"cand2 @{st}s ebur: {ebur[st//5:st//5+12]} score {score(ebur[st//5:st//5+12])}")


if __name__ == "__main__":
    main()
