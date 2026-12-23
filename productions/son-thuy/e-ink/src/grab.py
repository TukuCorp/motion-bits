"""Collect an image Flow finished after the tool stopped waiting: python grab.py TAB OUT.png (the tab shows the wanted image in the editor)"""
import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path.home() / ".claude/skills/banana/scripts"))
import assets, flow
before = flow.listing(".png", ".jpg", ".jpeg", ".webp")
code = flow.JS.joinpath("lib.js").read_text(encoding="utf-8") + '\nreturn {label: await downloadFromEditor(["2K Original size", "2K Upscaled", "1K Original size"])};'
f = Path(tempfile.mkdtemp(prefix="banana-")) / "grab.js"; f.write_text("const job = {};\n" + code, encoding="utf-8")
print(flow.browse("execute", "--tab", sys.argv[1], "--file", f, "--timeoutMs", 200000, timeout=260)[1])
assets.save_image(flow.new_file(before, ".png", ".jpg", ".jpeg", ".webp"), sys.argv[2], (1920, 1080)); print("saved", sys.argv[2])
