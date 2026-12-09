import csv, collections, pathlib, sys
SB = pathlib.Path(".")
rows = list(csv.reader(open("runs/tools/flow_queue.tsv", encoding="utf-8"), delimiter="\t"))
hdr, data = rows[0], rows[1:]
assert hdr == ["id","beat","start_png","end_png","model","prompt","take","status","credits","account","out"], hdr
assert all(len(r) == 11 for r in data), [len(r) for r in data]
assert len(data) >= 25, len(data)
d = list(csv.DictReader(open("runs/tools/flow_queue.tsv", encoding="utf-8"), delimiter="\t"))
SUF = "Locked camera unless stated. No new objects, no impact effects, keep the exact black-and-white ink-wash style."
for r in d:
    assert r["prompt"].endswith(SUF), r["id"]
    assert (SB/r["start_png"]).exists() or r["status"] == "needs_end", r
    exists = (SB/r["start_png"]).exists() and (SB/r["end_png"]).exists()
    assert (r["status"] == "queued") == exists, (r["id"], r["status"], exists)
pq = open("runs/tools/pose-queue.tsv", encoding="utf-8").read()
pqrows = list(csv.DictReader(open("runs/tools/pose-queue.tsv", encoding="utf-8"), delimiter="\t"))
for r in d:
    if r["status"] == "needs_end":
        assert pathlib.PurePosixPath(r["end_png"]).name in pq, r["id"]
beats = collections.Counter(r["beat"] for r in d)
print("rows:", len(d), "queued:", sum(r["status"]=="queued" for r in d), "needs_end:", sum(r["status"]=="needs_end" for r in d))
print("by beat:", dict(sorted(beats.items())))
print("models:", dict(collections.Counter(r["model"] for r in d)))
print("pose-queue rows:", len(pqrows), "max window:", max(int(r["window"]) for r in pqrows))
print("f05 row:", [r for r in d if r["id"]=="f05"][0]["status"], [r for r in d if r["id"]=="f05"][0]["credits"] or "(blank)")
print("ALL CHECKS PASS")
