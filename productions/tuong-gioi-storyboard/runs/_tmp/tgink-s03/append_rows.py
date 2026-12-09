"""Append finished shard-03 rows to tgink-s03.tsv (UTF-8, one row per id)."""
import io
import os

SB = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
LOG = os.path.join(SB, "tgink-s03.tsv")

ROWS = [
    ["ink-b09a", "VERIFIED", "runs/ink/shots/b09a.mp4", "2026-12-09T09:15+07:00",
     "25", "2", "5/4/4/5/5",
     "intact panel; 36px letterbox stripped with cover-crop helper then 16:9; "
     "push 1.12-1.28 over frozen leap; red speedline quads plus ink slash wipe "
     "post-pass helper; no eye glows (no eye-sized teal clusters)"],
    ["ink-b09b", "VERIFIED", "runs/ink/shots/b09b.mp4", "2026-12-09T09:37+07:00",
     "22", "2", "5/4/4/5/5",
     "intact panel; 16:9 cover crop; push 1.04-1.24 into the clash seam; teal "
     "wave-crest wash; rising mist band for mountains; dragon eye ignite; mist "
     "strata drift opposite ways"],
]


def main():
    existing = set()
    if os.path.exists(LOG):
        with io.open(LOG, encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    existing.add(line.split("\t")[0])
    added = 0
    with io.open(LOG, "a", encoding="utf-8", newline="\n") as f:
        for r in ROWS:
            if r[0] in existing:
                print("skip", r[0])
                continue
            f.write("\t".join(r) + "\n")
            added += 1
    print("appended", added)


if __name__ == "__main__":
    main()
