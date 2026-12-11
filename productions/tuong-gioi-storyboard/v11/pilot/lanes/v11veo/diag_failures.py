"""Diagnose failed first-take beats: probe texts, runner log grep, takes present."""
import json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TAKES = HERE.parents[1] / "takes"
print("takes:", sorted(p.name for p in TAKES.glob("*.mp4")))
print("running:", (HERE / "running_spent.txt").read_text().strip())
for beat in ["b11r", "b08", "b01", "b02"]:
    pp = HERE / f"probe_{beat}_t1.json"
    print(f"\n=== {beat} probe ===")
    if pp.exists():
        d = json.loads(pp.read_text(encoding="utf-8", errors="replace"))
        txt = d.get("confirmation", "")[-900:]
        print(txt)
    else:
        print("NO probe file")
    print(f"--- {beat} runner logs (PROBE/prompt lines) ---")
    for lp in sorted(HERE.glob(f"runner_{beat}_t1_personal_*.log")):
        t = lp.read_text(encoding="utf-8", errors="replace")
        print(lp.name, "len", len(t))
        for pat in [r"PROBE_CHECK[^\n]*", r"PREPARE ingredients[^\n]*", r"modelSelected[^\n]*",
                    r"BALANCE=[^\n]*", r"ingredients=[^\n]*", r"ERROR:[^\n]*", r"probe ok=[^\n]*"]:
            for m in re.findall(pat, t)[:4]:
                print(" ", m[:300])
        # quote snippet if present
        m = re.search(r"I'll generate[^\n]{0,300}", t)
        if m: print("  quote:", m.group(0)[:300])
        m = re.search(r"[^\n]{0,120}costing[^\n]{0,60}", t)
        if m: print("  costing:", m.group(0)[:300])
