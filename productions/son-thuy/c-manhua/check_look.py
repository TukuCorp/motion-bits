"""Verify look asset files exist, dimensions/modes, and dominant palette; prints a compact report."""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent
EXPECT = {
    "look/style.png": (1920, 1080),
    "look/son-tinh.png": None,
    "look/thuy-tinh.png": None,
    "look/my-nuong.png": None,
    "look/location.png": (1920, 1080),
    "look/hero-1.png": (1920, 1080),
    "look/hero-2.png": (1920, 1080),
    "look/hero-3.png": (1920, 1080),
    "look/board.jpg": (1920, None),
}


def colour_summary(im):
    a = np.asarray(im.convert("RGB").resize((160, 90), Image.Resampling.BILINEAR)).astype(np.float32) / 255.0
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    warm = float(((r > g * 1.08) & (r > b * 1.2)).mean())
    teal = float(((g > r * 1.05) & (b > r * 1.05) & (g + b > 0.35)).mean())
    crimson = float(((r > 0.35) & (r > g * 1.5) & (r > b * 1.5)).mean())
    dark = float((0.2126 * r + 0.7152 * g + 0.0722 * b < 0.22).mean())
    bright = float((0.2126 * r + 0.7152 * g + 0.0722 * b > 0.78).mean())
    return {"warm_ochre_pct": round(warm * 100, 1), "teal_pct": round(teal * 100, 1),
            "crimson_pct": round(crimson * 100, 1), "dark_pct": round(dark * 100, 1), "bright_pct": round(bright * 100, 1)}


def main():
    out, err = {}, []
    for rel, size in EXPECT.items():
        p = ROOT / rel
        if not p.exists():
            err.append(f"missing {rel}")
            continue
        im = Image.open(p)
        im.load()
        item = {"size": list(im.size), "mode": im.mode, "bytes": p.stat().st_size, "colours": colour_summary(im)}
        if size and item["size"][0] != size[0]:
            err.append(f"{rel}: width {item['size'][0]} != {size[0]}")
        if size and size[1] and item["size"][1] != size[1]:
            err.append(f"{rel}: height {item['size'][1]} != {size[1]}")
        out[rel] = item
    print(json.dumps({"files": out, "errors": err, "ok": not err}, indent=1, ensure_ascii=False))
    if err:
        sys.exit(1)


if __name__ == "__main__":
    main()
