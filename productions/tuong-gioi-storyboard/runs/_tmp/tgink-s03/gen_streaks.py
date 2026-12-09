"""Expand speedline segments into thin quad polygons for accent_glow.

build_shot's accent_glow only takes polygons, so a streak has to be given
as a 4-point bar around the segment. This helper prints the polygon list
as compact JSON (no image data) to paste into the shot config.

Usage: python -X utf8 gen_streaks.py "<x0,y0,x1,y1,w>" ...
"""
import json
import sys


def bar(x0, y0, x1, y1, w):
    dx, dy = x1 - x0, y1 - y0
    ln = max((dx * dx + dy * dy) ** 0.5, 1e-6)
    px, py = -dy / ln * w / 2.0, dx / ln * w / 2.0
    return [[round(x0 + px, 4), round(y0 + py, 4)],
            [round(x0 - px, 4), round(y0 - py, 4)],
            [round(x1 - px, 4), round(y1 - py, 4)],
            [round(x1 + px, 4), round(y1 + py, 4)]]


def main(args):
    polys = []
    for a in args:
        v = [float(t) for t in a.split(",")]
        if len(v) == 5:
            v[4] = v[4] / 2.0  # argument is full width
        polys.append(bar(*v))
    print(json.dumps(polys, separators=(",", ":")).replace("],[", "],\n      ["))


if __name__ == "__main__":
    main(sys.argv[1:])
