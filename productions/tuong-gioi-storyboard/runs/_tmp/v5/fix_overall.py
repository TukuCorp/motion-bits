import json
for b in ("b04", "b10", "b12"):
    p = f"runs/ink/shots/{b}.v5.gate.json"
    d = json.load(open(p))
    d["overall_pass"] = bool(d["normal"]["pass"] and d["no_overlays"]["pass"])
    json.dump(d, open(p, "w"), indent=2)
    print(b, d["overall_pass"])
