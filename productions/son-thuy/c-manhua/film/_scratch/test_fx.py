"""Exercise assemble.py code effects on the pilot take: panel_slam, ink_splash, panel_shatter, speedlines,
red-and-black impact frames (IF1-IF4), captions 1-3. Writes _scratch/fx_test.mp4 + fx_test_sheet.jpg."""
import copy
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILM = HERE.parent
sys.path.insert(0, str(FILM))
import assemble as A  # noqa: E402

edl = json.loads((FILM / "edl.json").read_text(encoding="utf-8"))
takes = json.loads((FILM / "takes.json").read_text(encoding="utf-8"))
src_cut = {c["id"]: c for c in edl["cuts"]}
src_if = {f["cut"]: f for f in edl["impact_frames"]}

spec = [
    # (new id, source cut to copy fx from, src_in, frames)
    ("t_slam", "c01", 0.0, 40),
    ("t_if1", "c14", 0.5, 60),
    ("t_if2", "c17", 5.333, 36),
    ("t_if3", "c20", 0.167, 50),
    ("t_if4", "c23", 3.0, 41),
    ("t_cap3", "c27", 4.5, 62),
]
new_cuts, new_ifs, meta = [], [], []
pos = 0
for nid, src_id, sin, n in spec:
    c = copy.deepcopy(src_cut[src_id])
    c.update({"id": nid, "take": "P", "exchange": "x1", "direction": "R→L", "src_in": sin,
              "src_out": round(sin + n / 24, 3), "frames": n, "sec": round(n / 24, 4)})
    c["_start"] = pos / 24
    pos += n
    new_cuts.append(c)
    if src_id in src_if:
        f = copy.deepcopy(src_if[src_id])
        f["cut"] = nid
        af = f["at_frame"]
        f["at_frame"] = min(af, n - f["frames"])
        new_ifs.append(f)
        meta.append((nid, f["at_frame"] + 1))
    meta.append((nid, 0))

test_edl = {"cuts": new_cuts, "captions": edl["captions"], "impact_frames": new_ifs}
takes2 = copy.deepcopy(takes)
takes2["takes"] = [t for t in takes2["takes"] if t["id"] == "P"]
P = takes2["takes"][0]
P["src_inset"] = 0.0
out = HERE / "fx_test.mp4"
vtmp, nf = A.render_video(test_edl, takes2, new_cuts, out)
A.shutil.copy2(vtmp, out)
# collect frames of interest
want = []
for nid, _, _, _ in [(s[0], s[1], s[2], s[3]) for s in spec]:
    pass
# frame indices (absolute): panel_slam j=0,2; ink j=2; caption mid; IF at contact; shatter j=1,5
abs0 = 0
for (nid, src_id, sin, n) in spec:
    picks = {"t_slam": [0, 2, 4, 30], "t_if1": [19, 40], "t_if2": [0, 1, 2, 4, 9, 20],
             "t_if3": [7, 30], "t_if4": [9, 10, 14, 30], "t_cap3": [10, 55]}[nid]
    for j in picks:
        want.append((nid, abs0 + j, j))
    abs0 += n
sheet = HERE / "fx_pick"
sheet.mkdir(exist_ok=True)
for f in sheet.glob("*.png"):
    f.unlink()
for nid, absf, j in want:
    A.run(["ffmpeg", "-y", "-v", "error", "-i", str(out), "-vf", f"select=eq(n\\,{absf})", "-frames:v", "1", str(sheet / f"{absf:04d}_{nid}_j{j}.png")])
from PIL import Image, ImageDraw  # noqa: E402
files = sorted(sheet.glob("*.png"))
cols, tw, th = 4, 400, 225
rows = (len(files) + cols - 1) // cols
sh = Image.new("RGB", (cols * tw, rows * (th + 22)), (16, 12, 10))
d = ImageDraw.Draw(sh)
for i, f in enumerate(files):
    im = Image.open(f).convert("RGB").resize((tw, th), Image.LANCZOS)
    x, y = (i % cols) * tw, (i // cols) * (th + 22)
    sh.paste(im, (x, y))
    d.text((x + 4, y + th + 4), f.stem, fill=(240, 230, 210))
sh.save(HERE / "fx_test_sheet.jpg", quality=88)
print("wrote", HERE / "fx_test_sheet.jpg", sh.size, "frames", nf)
