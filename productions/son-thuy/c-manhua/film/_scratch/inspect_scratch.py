import json
import re
import subprocess
from pathlib import Path

S = Path(__file__).resolve().parent
clean = lambda t: re.sub(r"[^\x20-\x7E\n\r\t]", " ", t)
for name in ("pilot_test.mp4", "t1_test.mp4"):
    p = S / name
    if not p.is_file():
        print(name, "missing")
        continue
    r = subprocess.run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(p)], capture_output=True, text=True)
    try:
        j = json.loads(r.stdout)
        streams = [(s.get("codec_type"), s.get("codec_name"), s.get("width"), s.get("height"), s.get("nb_frames"), s.get("duration")) for s in j.get("streams", [])]
        print(name, p.stat().st_size, j.get("format", {}).get("duration"), streams, clean(r.stderr)[:150])
    except Exception as e:
        print(name, "probe failed", e, clean(r.stdout)[:200], clean(r.stderr)[:200])
for name in ("t1_test.log", "pilot_test.log"):
    txt = clean((S / name).read_bytes().decode("utf-8", "replace"))
    print("==", name, len(txt))
    print(txt[-1100:])
