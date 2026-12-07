"""Fill productions/tuong-gioi/shot-brief-template.md into one brief per film shot (2-11).

Film order differs from the research table for shots 9-10 (Cuội before the banyan), see SHOTS.
Usage: python -X utf8 scripts/make_shot_briefs.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROD = ROOT / "productions" / "tuong-gioi"

# film shot -> (research table row, duration s, extra note)
SHOTS = {
    2: (2, 6, ""),
    3: (3, 5, ""),
    4: (4, 6, ""),
    5: (5, 6, ""),
    6: (6, 6, ""),
    7: (7, 5, ""),
    8: (8, 6, ""),
    9: (10, 5, "In the film this comes before the banyan shot: Cuội points the way toward Làng Đa and the Great Banyan."),
    10: (9, 5, "In the film this is the arrival after meeting Cuội; the turtle shell glows at a crack in the banyan's trunk."),
    11: (11, 5, "Final shot: end on the paper village gate sign reading \"TƯỞNG GIỚI\" (Vietnamese diacritics must render correctly), fully legible for the last 1.5 s."),
}


def main():
    tpl = (PROD / "shot-brief-template.md").read_text(encoding="utf-8")
    for n, (row, dur, extra) in SHOTS.items():
        slug = f"s{n:02d}"
        text = (tpl.replace("{{SLUG}}", slug).replace("{{N}}", str(n)).replace("{{ROW}}", str(row))
                .replace("{{DUR}}", str(dur)).replace("{{EXTRA}}", extra))
        assert "{{" not in text, slug
        (PROD / "shots" / slug).mkdir(parents=True, exist_ok=True)
        (ROOT / f"mb-brief-{slug}.md").write_text(text, encoding="utf-8")
    print(f"wrote {len(SHOTS)} briefs")


if __name__ == "__main__":
    main()
