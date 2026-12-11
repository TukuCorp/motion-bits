"""Build prompts/<beat>.txt for v11veo directly from beats-v11.json.

Per brief v11veo.md: prompt = LOCK line + MOTION line (three phases) + ink-wash tail.
Frame-mode adaptations (still inside the MOTION line):
- b02, b08 (recompositions, changed 0.52 / 0.75): start frame only in Flow;
  the end-frame description (end_frame_delta_en) is put in MOTION so Veo moves toward it.
- b04, b06, b11r (low-change pairs 0.09 / 0.13 / 0.09): start+end frames kept,
  but MOTION explicitly demands clear continuous body/cloth/hair/FX motion, no static hold.
No hand edits to beat text. Usage: python -X utf8 build_prompts.py [b09 ...]
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BEATS = HERE.parents[2] / "beats-v11.json"
TAIL = ("Keep the exact ink-wash look of the frames (grey ink on rice paper, "
        "thin colour washes); no glossy 3D, no photo realism, no warp or "
        "heat-haze distortion.")
START_ONLY = {"b02", "b08"}
LOW_CHANGE = {"b04", "b06", "b11r"}
LOW_CHANGE_LINE = (
    "Throughout, keep clear continuous motion: Linh's body, arms, legs, hair and "
    "clothes move visibly in every phase and the scene's FX (spray, lantern light, "
    "paper stream, fog, rain) keeps flowing; do not hold any static or frozen pose "
    "and do not return to the start pose at the end."
)

def build(beat):
    data = json.loads(BEATS.read_text(encoding="utf-8"))
    rec = next(b for b in data["beats"] if b["id"] == beat)
    vp = rec["veo_prompt"]
    m = vp["motion"]
    motion = f"{m['anticipation_0_2s']} {m['impact_2_4s']} {m['follow_through_4_8s']}"
    if beat in START_ONLY:
        motion += f" End state to reach: {rec['end_frame_delta_en']}"
    elif beat in LOW_CHANGE:
        motion += f" {LOW_CHANGE_LINE}"
    text = (f"LOCK: {vp['lock']}\n"
            f"MOTION: {motion}\n"
            f"{TAIL}\n")
    assert "@Linh" not in text
    out = HERE / "prompts" / f"{beat}.txt"
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out} ({len(text)} chars) mode={'start-only' if beat in START_ONLY else ('pairs+motion' if beat in LOW_CHANGE else 'pairs')}")
    return text

if __name__ == "__main__":
    ids = sys.argv[1:] or ["b09", "b10", "b11r", "b07", "b08", "b01", "b02", "b03", "b04", "b05", "b06", "b12"]
    for bid in ids:
        build(bid)
