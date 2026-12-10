from pathlib import Path
LANE = Path(__file__).resolve().parent
for p in LANE.glob("prompt_v7_*_end.txt"):
    t = p.read_text(encoding="utf-8")
    t = t.replace(
        "Use Nano Banana 3 to create ONE single image only, native 2K, 16:9.",
        "Use Nano Banana 3 to EDIT the first attached image (the approved start frame) and create ONE edited image only, native 2K, 16:9, same framing and size.",
        1,
    )
    p.write_text(t, encoding="utf-8")
    print(p.name, t[:120])
