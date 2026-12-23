"""Collect a clip Flow finished after the tool stopped waiting: python grab.py TAB OUT.png (the tab shows the wanted image in the editor)"""
import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path.home() / ".claude/skills/banana/scripts"))
import assets, flow
before = flow.listing(".mp4")
code = flow.JS.joinpath("lib.js").read_text(encoding="utf-8") + '\nreturn {label: await downloadFromEditor(["1080p Upscaled", "720p Upscaled", "720p Original size", "360p Original size"])};'
f = Path(tempfile.mkdtemp(prefix="banana-")) / "grab.js"; f.write_text("const job = {};\n" + code, encoding="utf-8")
print(flow.browse("execute", "--tab", sys.argv[1], "--file", f, "--timeoutMs", 200000, timeout=260)[1])
import shutil; shutil.move(str(flow.new_file(before, ".mp4")), sys.argv[2]); print("saved", sys.argv[2])
