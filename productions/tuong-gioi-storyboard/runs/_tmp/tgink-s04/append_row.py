import pathlib, sys
root = pathlib.Path("C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard")
tsv = root / "tgink-s04.tsv"
header = "id\tlabel\turl\tdate\tminutes\trenders\tscores\tnotes"
rows = [
    "ink-b09c\tVERIFIED\truns/ink/shots/b09c.mp4\t2026-12-08T23:55:22+07:00\t29\t4\t4/4/4/4/5\tintact-panel helper runs/_tmp/tgink-s04/build_intact.py (build_shot.py untouched); pull-back 1.35-1.0 feet in frame; staggered mist puffs + feature glints, shell/turtle-eye ignite; ffprobe 1920x1080 30/1 120f 4.000s; weakest FX puffs subtle in stills",
]
existing = []
if tsv.exists():
    existing = tsv.read_text(encoding="utf-8").strip().splitlines()
done_ids = {ln.split("\t")[0] for ln in existing[1:]} if existing else set()
out = existing if existing else [header]
for r in rows:
    rid = r.split("\t")[0]
    if rid in done_ids:
        print("skip already present", rid); continue
    assert "\t" not in r.split("\t", 7)[7] if len(r.split("\t")) > 8 else True
    parts = r.split("\t")
    assert len(parts) == 8, parts
    out.append(r)
    print("appended", rid)
tsv.write_text("\n".join(out) + "\n", encoding="utf-8")
print(tsv.read_text(encoding="utf-8"))
