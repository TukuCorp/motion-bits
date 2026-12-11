"""Build prompts/<beat>.txt for v11pveo directly from beats-v11.json.

Per brief v11pveo.md: prompt = exactly
  LOCK: <veo_prompt.lock>
  MOTION: <anticipation_0_2s> <impact_2_4s> <follow_through_4_8s>
  Keep the exact ink-wash look of the frames (grey ink on rice paper, thin colour washes); no glossy 3D, no photo realism, no warp or heat-haze distortion.
No hand edits. Usage: python -X utf8 build_prompts.py [b11] [b07 ...]
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BEATS = HERE.parents[2] / "beats-v11.json"
TAIL = ("Keep the exact ink-wash look of the frames (grey ink on rice paper, "
        "thin colour washes); no glossy 3D, no photo realism, no warp or "
        "heat-haze distortion.")

def build(beat):
    data = json.loads(BEATS.read_text(encoding="utf-8"))
    rec = next(b for b in data["beats"] if b["id"] == beat)
    vp = rec["veo_prompt"]
    m = vp["motion"]
    text = (f"LOCK: {vp['lock']}\n"
            f"MOTION: {m['anticipation_0_2s']} {m['impact_2_4s']} {m['follow_through_4_8s']}\n"
            f"{TAIL}\n")
    assert "@Linh" not in text
    out = HERE / "prompts" / f"{beat}.txt"
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out} ({len(text)} chars)")
    return text

if __name__ == "__main__":
    ids = sys.argv[1:] or ["b11", "b07"]
    for bid in ids:
        build(bid)
