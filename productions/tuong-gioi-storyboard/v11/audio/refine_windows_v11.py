"""v11music window re-score: bed is force-cut at film 79.5 s in the mix, so score
90 s windows on film 0-75 s only (15 x 5 s blocks, peak target at 65-70 s block),
plus a quiet-start requirement. Reads candidates.json rms5 arrays."""
import json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(HERE, "candidates.json"), encoding="utf-8"))
TARGET15 = np.array([0.30, 0.35, 0.40, 0.50, 0.60, 0.65, 0.68, 0.75, 0.80,
                     0.85, 0.88, 0.90, 0.95, 1.00, 0.75])
out = {}
for fn, e in data.items():
    if not fn.startswith("cand"):
        continue
    r5 = np.array(e["rms5_dbfs"])
    rows = []
    for s in range(0, len(r5) - 17):
        w = r5[s:s + 15]
        wn = (w - w.min()) / (w.max() - w.min() + 1e-12)
        corr = float(np.corrcoef(wn, TARGET15)[0, 1])
        nrmse = float(np.sqrt(np.mean((wn - TARGET15) ** 2)))
        rows.append({"start_s": s * 5, "composite15": round(corr - nrmse, 3),
                     "corr": round(corr, 3), "nrmse": round(nrmse, 3),
                     "range_db": round(float(w.max() - w.min()), 1),
                     "start_below_peak_db": round(float(w.max() - w[0]), 1),
                     "peak_film_s": int(np.argmax(w)) * 5,
                     "tail75": [round(float(v), 1) for v in r5[s + 15:s + 18]]})
    rows.sort(key=lambda d: -d["composite15"])
    out[fn] = rows[:4]
    print(f"== {fn} (dur {e['dur_s']}s bpm_med {e['bpm']['median_bpm']})")
    for r in rows[:4]:
        print("  ", r)
    print("   rms5:", [round(float(v), 1) for v in r5])
json.dump(out, open(os.path.join(HERE, "windows15.json"), "w", encoding="utf-8"), indent=2)
