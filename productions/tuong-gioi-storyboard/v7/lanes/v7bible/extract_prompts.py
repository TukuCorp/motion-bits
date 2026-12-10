import json
from pathlib import Path
LANE = Path(__file__).resolve().parent
beats = json.loads((LANE.parent.parent / "beats-v7.json").read_text(encoding="utf-8"))
style = beats["style"]
for b in beats["beats"]:
    if b["id"] in ("v7_03", "v7_05", "v7_06"):
        for kind in ("start", "end"):
            key = f"nb3_{kind}_prompt"
            prefix = (
                "Use Nano Banana 3 to create ONE single image only, native 2K, 16:9. Tell me the credit cost before generating. "
                "Style (attach b12.png as the ink style reference; attach linh_sheet.png as Linh's locked character sheet where the prompt refers to it): "
                + style["ink"] + ". " + style["ink_negative"] + ". "
            )
            txt = prefix + b[key]
            p = LANE / f"prompt_{b['id']}_{kind}.txt"
            p.write_text(txt, encoding="utf-8")
            print(p.name, len(txt))
