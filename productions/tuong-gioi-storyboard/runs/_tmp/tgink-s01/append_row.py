import sys, os
# usage: append_row.py <tsv> <id> <label> <url> <date> <minutes> <renders> <scores> <notes>
path, row = sys.argv[1], "\t".join(sys.argv[2:])
if not os.path.exists(path):
    with open(path, "w", encoding="utf-8") as f:
        f.write("id\tlabel\turl\tdate\tminutes\trenders\tscores\tnotes\n")
ids = []
with open(path, encoding="utf-8") as f:
    for line in f.read().splitlines()[1:]:
        if line.strip(): ids.append(line.split("\t")[0])
new_id = row.split("\t")[0]
if new_id in ids:
    print("already present, skipped:", new_id); sys.exit(0)
with open(path, "a", encoding="utf-8") as f:
    f.write(row + "\n")
print("appended:", new_id)
