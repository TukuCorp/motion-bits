"""One 0-cr NB image edit: b02_start altar portrait -> B&W memorial photo of bà.

Uses lane-local flow_v10_drive.js steps edit_prepare/edit_wait/edit_download
(the v10 NB edit driver) on Personal /u/1, one Helium tab closed in finally.
edit_wait auto-Rejects and reports if Flow quotes any positive credit cost.
Source must already be staged at Temp/flow_v11_b02_start.png (original frame).
Output saved to lane b02_start_ba_edit_raw.png; frame file NOT overwritten here.
"""
import json, re, shutil, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
JS = HERE / "flow_v10_drive.js"
TEMP = Path("C:/Users/tukum/AppData/Local/Temp")
SRC = TEMP / "flow_v11_b02_start.png"
DOWNLOADS = Path.home() / "Downloads"
PROMPT = ("Edit this painting: keep everything exactly the same except the dim framed portrait "
          "hanging on the wall behind the ancestor altar. Replace only that portrait with a "
          "black-and-white memorial photograph of the elderly Vietnamese grandmother: grey hair "
          "tied in a neat bun, dark traditional ao ba ba clothing, wrinkled gentle stern face, "
          "head-and-shoulders portrait inside the same frame at the same position and size, dim "
          "and slightly faded like an old ancestral memorial photo on the wall. Keep the same "
          "warm altar light, ink-wash painting style and every other element unchanged; no other "
          "changes, no text, no watermark.")


def browse_exe():
    p = Path.home() / ".local/bin/browse.exe"
    return str(p) if p.exists() else shutil.which("browse")


def run_cli(args, timeout=300):
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def parse_json_maybe(text):
    try:
        return json.loads(text)
    except Exception:
        i = text.find("{")
        if i >= 0:
            try:
                return json.JSONDecoder().raw_decode(text[i:])[0]
            except Exception:
                return None
        return None


def dig(obj, keys):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in keys:
                return v
        for v in obj.values():
            r = dig(v, keys)
            if r is not None:
                return r
    elif isinstance(obj, list):
        for v in obj:
            r = dig(v, keys)
            if r is not None:
                return r
    return None


def write_job(tab_step, **extra):
    job = {"step": tab_step, "id": "v11veo_b02edit", "dryRun": False, "noEnd": True}
    job.update(extra)
    (TEMP / "flow_job.json").write_text(json.dumps(job), encoding="utf-8")
    return job


def step(tab, name, timeout_ms, **extra):
    write_job(name, **extra)
    print(f"[nb] step={name}", flush=True)
    rc, out = run_cli([browse_exe(), "execute", "--tab", str(tab), "--file", str(JS),
                       "--timeoutMs", str(timeout_ms)], timeout=int(timeout_ms / 1000) + 180)
    print(out[-3000:], flush=True)
    (HERE / f"last_nb_{name}.txt").write_text(out, encoding="utf-8")
    return parse_json_maybe(out), out


def main():
    assert SRC.exists(), SRC
    before_files = {(p.stat().st_mtime, p.stat().st_size, p.name) for p in DOWNLOADS.glob("*.png")}
    before_files |= {(p.stat().st_mtime, p.stat().st_size, p.name) for p in DOWNLOADS.glob("*.jpg")}
    rc, out = run_cli([browse_exe(), "tabs", "--action", "new", "--browser", "helium",
                       "--url", "https://flow.google.com/u/1/"], timeout=120)
    obj = parse_json_maybe(out)
    tab = dig(obj, {"tab", "tabId", "id"}) if obj else None
    if not tab:
        m = re.search(r'"tab"\s*:\s*"?([A-Za-z0-9_-]+)"?', out); tab = m.group(1) if m else None
    assert tab, f"no tab: {out[-500:]}"
    print(f"OPENED tab={tab}", flush=True)
    try:
        # home + balance before (expect unchanged after)
        goto = HERE / "goto_home.js"
        goto.write_text('await page.goto("https://flow.google.com/u/1/", { timeout: 60000 });\nawait page.waitForTimeout(4000);\nreturn { url: page.url(), title: await page.title() };\n', encoding="utf-8")
        run_cli([browse_exe(), "execute", "--tab", str(tab), "--file", str(goto), "--timeoutMs", "120000"], timeout=240)
        res, _ = step(tab, "balance", 90000)
        print(f"BALANCE_BEFORE={dig(res, {'balance'})}", flush=True)
        res, _ = step(tab, "edit_prepare", 300000, sourceTemp=str(SRC), promptText=PROMPT)
        print(f"PREPARE ingredients={dig(res, {'ingredientCount'})} uploaded={dig(res, {'uploaded'})} url={dig(res, {'url'})}", flush=True)
        if dig(res, {"ingredientCount"}) != 1:
            print("ABORT: ingredients != 1", flush=True); return 1
        res, _ = step(tab, "edit_wait", 360000, waitTimeoutMs=300000)
        print(f"WAIT ready={dig(res, {'ready'})} freeSeen={dig(res, {'freeSeen'})} creditCost={dig(res, {'creditCost'})} clickedReject={dig(res, {'clickedReject'})} failed={dig(res, {'failed'})}", flush=True)
        if dig(res, {"creditCost"}) or dig(res, {"clickedReject"}):
            print("ABORT: positive cost quoted, driver Rejected; no spend", flush=True); return 3
        if dig(res, {"failed"}):
            print("ABORT: generation failed", flush=True); return 1
        res, _ = step(tab, "download", 300000, downloadLabels=["2K Original size", "2K Upscaled", "1K Original size", "1K Original"]) if False else step(tab, "edit_download", 300000, downloadLabels=["2K Original size", "2K Upscaled", "1K Original size", "1K Original"])
        print(f"DOWNLOAD label={dig(res, {'downloadLabel'})}", flush=True)
        img = None
        for _ in range(60):
            cands = [p for p in list(DOWNLOADS.glob("*.png")) + list(DOWNLOADS.glob("*.jpg"))
                     if (p.stat().st_mtime, p.stat().st_size, p.name) not in before_files]
            if cands:
                img = max(cands, key=lambda p: p.stat().st_mtime); break
            time.sleep(5)
        if not img:
            print("ABORT: no new image in Downloads", flush=True); return 1
        dest = HERE / "b02_start_ba_edit_raw.png"
        shutil.copy2(img, dest)
        print(f"EDIT_RAW {img} -> {dest} size={dest.stat().st_size}", flush=True)
        goto.write_text('await page.goto("https://flow.google.com/u/1/", { timeout: 60000 });\nawait page.waitForTimeout(4000);\nreturn { url: page.url(), title: await page.title() };\n', encoding="utf-8")
        run_cli([browse_exe(), "execute", "--tab", str(tab), "--file", str(goto), "--timeoutMs", "120000"], timeout=240)
        res, _ = step(tab, "balance", 90000)
        print(f"BALANCE_AFTER={dig(res, {'balance'})}", flush=True)
        return 0
    finally:
        try:
            run_cli([browse_exe(), "tabs", "--action", "close", "--tab", str(tab)], timeout=60)
            print("CLOSED tab", flush=True)
        except Exception as e:
            print(f"close failed: {e}", flush=True)


if __name__ == "__main__":
    sys.exit(main())
