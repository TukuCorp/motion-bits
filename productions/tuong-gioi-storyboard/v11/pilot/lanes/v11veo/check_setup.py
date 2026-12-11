"""Setup verification for v11veo: syntax, prompts, frames, seed. No spend."""
import json, py_compile, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for f in ["lane.py", "run_v11veo.py", "build_prompts.py"]:
    py_compile.compile(str(HERE / f), doraise=True)
    print("compile OK", f)

ORDER = ["b09","b10","b11r","b07","b08","b01","b02","b03","b04","b05","b06","b12"]
FRAMES = HERE.parents[1] / "frames"
for b in ORDER:
    for kind in (["start"] if b in ("b02","b08") else ["start","end"]):
        p = FRAMES / f"{b}_{kind}.png"
        assert p.exists() and p.stat().st_size > 100000, p
    txt = (HERE / "prompts" / f"{b}.txt").read_text(encoding="utf-8")
    assert "@Linh" not in txt, b
    assert txt.startswith("LOCK: "), b
    assert "\nMOTION: " in txt, b
    assert "no warp or" in txt and "heat-haze" in txt, b
    if b in ("b02","b08"):
        assert "End state to reach:" in txt, b
    if b in ("b04","b06","b11r"):
        assert "continuous motion" in txt and "do not return to the start pose" in txt, b
    print(b, "prompt", len(txt), "chars OK")
print("running_spent seed:", (HERE / "running_spent.txt").read_text().strip())
assert (HERE / "running_spent.txt").read_text().strip() == "10"
# guard logic import check without executing main
import importlib.util
spec = importlib.util.spec_from_file_location("lane_v11veo", HERE / "lane.py")
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
assert mod.CAP == 150 and mod.START_ONLY == {"b02","b08"} and set(mod.SHOTS) == set(ORDER)
print("lane CAP/modes OK; SHOTS order:", mod.SHOTS)
print("ALL SETUP CHECKS PASS")
