"""Recover the already-generated style_a image from its Flow project page (no new generation)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import assets  # noqa: E402
import flow  # noqa: E402

URL = "https://flow.google.com/u/1/project/7548c731-0868-4105-a3bc-0c0e3de1e4fa"
OUT = Path(__file__).resolve().parent.parent / "look" / "style_a.png"


def main():
    with flow.one_tab(URL) as tab:
        before = flow.listing(".png", ".jpg", ".jpeg", ".webp")
        g = flow.step(tab, "image_get", 480, labels=["2K Original size", "2K Upscaled", "1K Original size"])
        raw = flow.new_file(before, ".png", ".jpg", ".jpeg", ".webp")
    assets.save_image(raw, OUT, (1920, 1080))
    raw.unlink(missing_ok=True)
    print(json.dumps({"out": str(OUT), **assets.check(OUT), "source": g["label"], "chat": URL}, ensure_ascii=False))


if __name__ == "__main__":
    main()
