"""Collect a paid Flow clip whose player stalls, from the signed link in its own page: python direct.py V28a V38a"""
import re, subprocess, sys, tempfile, time
from pathlib import Path
sys.path.insert(0, str(Path.home() / ".claude/skills/banana/scripts")); import flow
OUT = Path(__file__).resolve().parents[1] / "takes3"
JS = '''const wake = async (n) => { for (let i = 0; i < n; i++) { await page.screenshot().catch(() => {}); await page.waitForTimeout(800); } };
await wake(6); await page.getByRole("button", { name: "Videos", exact: true }).first().click({ timeout: 20000 }); await wake(3);
const g = await page.evaluate(() => { const e = Array.from(document.querySelectorAll("[role=group]")).find(e => { const r = e.getBoundingClientRect(); return r.width > 180 && r.height > 100; }); if (!e) return null; const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + Math.min(r.height, innerHeight - r.y) / 2]; });
if (!g) return { src: null }; await page.mouse.click(g[0], g[1]); await page.waitForTimeout(6000);
return { src: await page.evaluate(() => { const v = document.querySelector("video"); return v && v.currentSrc; }) };'''
for name in sys.argv[1:]:
    chat = next(r["chat"] for r in reversed(flow.rows()) if r["kind"] == "video" and r["out"].endswith(name + ".mp4"))
    f = Path(tempfile.gettempdir()) / "flow_direct.js"; f.write_text(JS, encoding="utf-8")
    with flow.one_tab(chat) as tab:
        time.sleep(6); _, out = flow.browse("execute", "--tab", tab, "--file", f, "--timeoutMs", 60000, timeout=80)
    m = re.search(r'https://flow-content\.google/video/[^"\s]+', out)
    if not m: print(name, "no link:", out[-300:]); continue
    dst = OUT / f"{name}.mp4"
    subprocess.run(["curl", "-sS", "-L", "--fail", "--max-time", "60", "-o", str(dst), m[0]])
    print(name, dst.stat().st_size if dst.exists() else "no file", flush=True)
