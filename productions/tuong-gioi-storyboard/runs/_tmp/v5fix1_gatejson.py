import json, subprocess, sys
beat, tier = sys.argv[1], sys.argv[2]
root = r"C:\Users\tukum\Downloads\motion-bits\productions\tuong-gioi-storyboard"
out = {}
for key, suffix in (("normal", ".v5.mp4"), ("no_overlays", ".v5_noov.mp4")):
    vid = f"runs/ink/shots/{beat}{suffix}"
    r = subprocess.run([sys.executable, "-X", "utf8", "runs/tools/motion_gate.py", vid,
                        "--tier", tier, "--pop", "--json"],
                       cwd=root, capture_output=True, text=True)
    out[key] = json.loads(r.stdout)
    print(key, "score", round(out[key]["score"], 4), "pass", out[key]["pass"],
          "pop", round(out[key]["pop_score"], 3), "pop_local", round(out[key]["pop_local_score"], 3))
p = f"{root}/runs/ink/shots/{beat}.v5.gate.json"
json.dump(out, open(p, "w", encoding="utf-8"), indent=2)
print("wrote", p)
