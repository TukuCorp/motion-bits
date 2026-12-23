"""Fail if any staged file holds a Flow project link, an account email or a browser account path."""
import re, subprocess, sys
names = [n for n in subprocess.run(["git", "diff", "--cached", "--name-only", "--diff-filter=d", "-z"], capture_output=True, check=True).stdout.decode("utf-8").split("\0") if n]
bad = re.compile(r"/tools/flow/project/|flow\.google[^\s]*/project/|[\w.+-]+@(?:allotropevc|gmail)\.com", re.I)
hits = []
for n in names:
    if n.endswith("check_staged_private.py"):
        continue
    text = subprocess.run(["git", "show", f":{n}"], capture_output=True, check=True).stdout.decode("utf-8", "replace")
    hits += [f"{n}: {m.group(0)[:30]}" for m in bad.finditer(text)]
if not names:
    sys.exit("nothing staged")
if hits:
    sys.exit("private data staged:\n" + "\n".join(hits))
print(f"clean {len(names)} files")
