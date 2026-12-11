"""Re-run probe guard against saved probe JSONs (no spend)."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("lane_v11veo", HERE / "lane.py")
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
for beat in ["b09", "b10", "b11r", "b07", "b08", "b01", "b02", "b03", "b04", "b05", "b06", "b12"]:
    ok, why, q = mod.check_probe_quote({"beat": beat, "take": 1})
    print(beat, "ok=", ok, "quote=", q, why)
