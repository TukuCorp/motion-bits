import sys, tempfile
from pathlib import Path
sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import flow

with flow.one_tab("https://example.com/", wait_s=120) as tab:
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "s.js"
        f.write_text('return { w: String(files.write), d: String(files.dir), path: String(files.path), roots: files.roots, p: files.path("x.bin") };', encoding="utf-8")
        rc, out = flow.browse("execute", "--tab", tab, "--file", f, "--timeoutMs", "30000", timeout=90)
        print(rc, out[:2000])
