"""Dump b02 edit project page: body text tail, buttons, images (diagnostic, no clicks that spend)."""
import json, re, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
URL = "https://flow.google.com/u/1/project/05421d4c-bf5f-4ed1-870a-20fe74dc7b94"
EXE = str(Path.home() / ".local/bin/browse.exe")


def run(args, timeout=120):
    r = subprocess.run([EXE, *args], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
    return (r.stdout or "") + (r.stderr or "")


def jrun(args, timeout=240):
    out = run(args, timeout)
    try:
        return json.loads(out[out.find("{"):])
    except Exception:
        return out


rc_out = jrun(["tabs", "--action", "new", "--browser", "helium", "--url", URL])
tab = rc_out.get("tab") if isinstance(rc_out, dict) else None
print("tab", tab, flush=True)
try:
    js = HERE / "diag_project.js"
    js.write_text(r'''
await page.waitForTimeout(6000);
const text = await page.locator("body").innerText().catch(()=> "");
const imgs = await page.evaluate(() => [...document.querySelectorAll("img")].map((el,i)=>{ const r=el.getBoundingClientRect(); return {i, alt:(el.alt||"").slice(0,80), src:(el.currentSrc||el.src||"").slice(0,160), w:Math.round(r.width), h:Math.round(r.height), x:Math.round(r.x), y:Math.round(r.y)}; }));
const btns = await page.evaluate(() => [...document.querySelectorAll("button")].map(b=>(b.getAttribute("aria-label")||b.innerText||"").trim().replace(/\s+/g," ").slice(0,120)).filter(Boolean));
return { url: page.url(), tail: text.slice(-3500), imgs, btns: btns.slice(0,120) };
''', encoding="utf-8")
    out = run(["execute", "--tab", str(tab), "--file", str(js), "--timeoutMs", "120000"], 240)
    (HERE / "diag_project_out.txt").write_text(out, encoding="utf-8")
    print(out[-12000:], flush=True)
finally:
    run(["tabs", "--action", "close", "--tab", str(tab)], 60)
    print("closed", flush=True)
