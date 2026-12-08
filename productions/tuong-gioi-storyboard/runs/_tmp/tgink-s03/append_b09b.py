import datetime
path = "C:/Users/tukum/Downloads/motion-bits/productions/tuong-gioi-storyboard/tgink-s03.tsv"
text = open(path, encoding="utf-8").read()
ids = [l.split("\t")[0] for l in text.strip().splitlines()[1:] if l.strip()]
print("existing ids:", ids)
if "ink-b09b" not in ids:
    ts = datetime.datetime.now().astimezone().isoformat(timespec="minutes")
    row = "\t".join(["ink-b09b", "VERIFIED", "runs/ink/shots/b09b.mp4", ts, "14", "1", "5/4/4/4/5",
                     "intact-panel split push to centre clash; 4 dragon-eye ignites + wave wash; drifting mist layers; overwrote previous partial lane config"])
    with open(path, "a", encoding="utf-8") as f:
        f.write(row + "\n")
    print("appended:", row)
else:
    print("already present, skipped")
print(open(path, encoding="utf-8").read())
