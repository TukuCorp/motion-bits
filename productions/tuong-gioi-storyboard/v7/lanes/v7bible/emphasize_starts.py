from pathlib import Path
LANE = Path(__file__).resolve().parent
add = (" IMPORTANT FRAMING FIX: bring Linh much closer to the camera in the foreground so that "
       "her FACE alone (forehead to chin) occupies at least 25% of the frame height and her face is large, sharp and unmistakable; she may be cropped at the knees or waist by the frame edge. Keep the rest of the described scene behind her.")
for name in ("v7_05", "v7_06"):
    p = LANE / f"prompt_{name}_start.txt"
    t = p.read_text(encoding="utf-8")
    if "FRAMING FIX" not in t:
        p.write_text(t.rstrip() + add, encoding="utf-8")
    print(name, "ok")
