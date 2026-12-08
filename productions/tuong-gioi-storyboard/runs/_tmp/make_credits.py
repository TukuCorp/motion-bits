import csv

rows_out = []
for name in ["inst", "voice"]:
    path = "C:/Users/tukum/Downloads/motion-bits/_mb/sb-audio/%s/LICENSES.tsv" % name
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if "CC BY" in (r.get("licence") or ""):
                rows_out.append(r)

lines = [
    "Tưởng Giới teaser — audio credits (CC-BY rows, verbatim from LICENSES.tsv)",
    "Source files: _mb/sb-audio/inst/LICENSES.tsv and _mb/sb-audio/voice/LICENSES.tsv",
    "",
]
for r in rows_out:
    lines.append("Title (file): %s" % r["file"])
    lines.append("Author: %s" % r["credit"])
    lines.append("Licence: %s" % r["licence"])
    lines.append("URL: %s" % r["source_url"])
    lines.append("")
with open("runs/credits.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("credits rows:", len(rows_out))
