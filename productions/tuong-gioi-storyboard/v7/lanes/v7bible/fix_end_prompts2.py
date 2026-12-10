from pathlib import Path
LANE = Path(__file__).resolve().parent
for p in LANE.glob("prompt_v7_*_end.txt"):
    t = p.read_text(encoding="utf-8")
    t = t.replace(
        "Style (attach b12.png as the ink style reference; attach linh_sheet.png as Linh's locked character sheet where the prompt refers to it):",
        "Keep the exact style of the first attached image:",
    )
    p.write_text(t, encoding="utf-8")
    print(p.name, "ok")
