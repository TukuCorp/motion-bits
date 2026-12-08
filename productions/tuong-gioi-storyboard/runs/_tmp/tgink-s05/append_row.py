import csv, os, sys
# usage: append_row.py id label url date minutes renders scores notes...
_id, label, url, date, minutes, renders, scores = sys.argv[1:8]
notes = " ".join(sys.argv[8:])
for f in [ _id, label, url, date, minutes, renders, scores, notes]:
    assert "\t" not in f and "\n" not in f, f
path = "tgink-s05.tsv"
new = not os.path.exists(path)
if not new:
    rows = list(csv.reader(open(path, encoding="utf-8"), delimiter="\t"))
    assert _id not in [r[0] for r in rows[1:]], "id already logged"
with open(path, "a", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    if new:
        w.writerow(["id","label","url","date","minutes","renders","scores","notes"])
    w.writerow([_id, label, url, date, minutes, renders, scores, notes])
print("appended", _id)
