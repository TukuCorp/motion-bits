"""Lint beats-v11.json against the v11 workflow (plans/2026-12-11-tg-v11-workflow.md, rules R2 R4 R5 M1-M5).
Usage: python -X utf8 productions/tuong-gioi-storyboard/v11/tools/lint_beats.py [path]
Exit 0 = pass, 1 = errors printed."""
import json, sys, pathlib

LOCK = ("Vietnamese thủy mặc ink-wash painting on warm rice paper, expressive dry-brush strokes and ink splatter, "
        "grey ink tones with thin muted colour washes on key subjects only (ochre earth, teal-black water, jade #2fbfa5 light), "
        "misty atmospheric depth, big simple readable shapes, no text, no letters, no watermark.")
BANNED = ("smoothly", "dynamic", "epic", "@linh")
IDS = ["b01","b02","b03","b04","b05","b06","b07","b08","b09","b10","b11","b11r","b12","b13"]
NO_VEO = {"b13"}
# User rule 2026-12-11: the 30 s added over v8 goes only to the action scenes, Sơn Tinh–Thủy Tinh first.
DUR = {"b01":6,"b02":7,"b03":7,"b04":4,"b05":5,"b06":6,"b12":8,"b13":7}   # = v8 durations (50 s)
THACH_SANH = ("b07","b08"); SON_THUY = ("b09","b10","b11","b11r")

def main():
    p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).parents[1] / "beats-v11.json")
    d = json.loads(p.read_text(encoding="utf-8"))
    b = d["beats"]; err = []
    ids = [x["id"] for x in b]
    if ids != IDS: err.append(f"ids {ids} != {IDS}")
    tot = round(sum(x["dur"] for x in b), 3)
    if tot != 90.0: err.append(f"total {tot} != 90.0")
    t = 0.0
    for x in b:
        i = x["id"]
        if abs(x["start"] - t) > 1e-6: err.append(f"{i}: start {x['start']} != cumulative {t}")
        t += x["dur"]
        for k in ("title_vi","caption_vi","link","action_verb","staging","others_motion","route","camera","sfx","music_note","elemental"):
            if k not in x or x[k] in (None, "", []): err.append(f"{i}: missing {k}")
        s = x.get("staging") or {}
        h = s.get("linh_height_pct", 0)
        if i in DUR and x["dur"] != DUR[i]: err.append(f"{i}: dur {x['dur']} != v8 {DUR[i]}")
        if i != "b13":
            if s.get("linh_pos") not in ("left third","right third","left-center","right-center"):
                err.append(f"{i}: linh_pos must be a thirds/off-centre position, got {s.get('linh_pos')}")
            if s.get("facing") in (None, "back", "back view"): err.append(f"{i}: facing must show her face (3/4 or profile)")
            lo = 15 if i in ("b09","b10","b11") else 30
            if not (lo <= h <= 70): err.append(f"{i}: linh_height_pct {h} outside [{lo},70]")
        is_veo = i not in NO_VEO
        if is_veo != (x["route"] == "veo"): err.append(f"{i}: route {x['route']} wrong (veo expected={is_veo})")
        if is_veo:
            if not x.get("start_frame_prompt_en","").startswith(LOCK): err.append(f"{i}: start_frame_prompt_en must start with STYLE_LOCK verbatim")
            if len(x.get("end_frame_delta_en","")) < 80: err.append(f"{i}: end_frame_delta_en too short (aftermath, R4)")
            vp = x.get("veo_prompt") or {}
            if vp.get("lock") != LOCK: err.append(f"{i}: veo_prompt.lock != STYLE_LOCK")
            m = vp.get("motion") or {}
            for ph in ("anticipation_0_2s","impact_2_4s","follow_through_4_8s"):
                if len(m.get(ph,"")) < 40: err.append(f"{i}: veo_prompt.motion.{ph} missing or < 40 chars")
            alltxt = " ".join([vp.get("lock",""), *m.values()]).lower()
            for w in BANNED:
                if w in alltxt: err.append(f"{i}: banned word '{w}' in veo_prompt")
            if "linh" not in (m.get("impact_2_4s","") + m.get("follow_through_4_8s","")).lower() and "girl" not in (m.get("impact_2_4s","") + m.get("follow_through_4_8s","")).lower():
                err.append(f"{i}: Linh/girl must act or react in impact or follow-through (R2)")
            if not x.get("use_range_s"): err.append(f"{i}: use_range_s missing (which part of the 8 s take the edit keeps)")
    dd = {x["id"]: x["dur"] for x in b}
    ts = sum(dd.get(i,0) for i in THACH_SANH); st = sum(dd.get(i,0) for i in SON_THUY)
    if ts != 14: err.append(f"Thạch Sanh total {ts} != 14")
    if st != 26: err.append(f"Sơn–Thủy total {st} != 26")
    for i in ("b10","b11"):
        x = next((y for y in b if y["id"] == i), {})
        if not x.get("chain_from"): err.append(f"{i}: chain_from missing (R9)")
    if not any("cut" in str(x.get("music_note","")).lower() and x["id"] == "b12" for x in b): err.append("b12: music_note must say the score cuts out at Kim Quy's eye (M5)")
    if d.get("bpm") != 80: err.append("top-level bpm must be 80")
    if not d.get("lullaby"): err.append("top-level lullaby plan missing")
    print("\n".join(err) if err else f"OK {len(b)} beats {tot} s")
    sys.exit(1 if err else 0)

if __name__ == "__main__":
    main()
