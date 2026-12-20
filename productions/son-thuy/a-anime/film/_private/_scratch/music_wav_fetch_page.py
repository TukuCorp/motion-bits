"""Fetch a Flow Music track's WAV export through the page (browser download into Downloads no longer lands),
saving the bytes first in the browse temp dir via files.write, then moving to film/music/<out>.

Usage: python -X utf8 _scratch/music_wav_fetch_page.py "<title>" <match-index> <out.wav>
"""
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import flow  # noqa: E402

URL = "https://www.flowmusic.app/session/326e9f6b-e905-4a11-8523-dda2c46a393e?t=true"

STEP_JS = r"""
await page.keyboard.press("Escape");
await page.waitForTimeout(400);
let labels = [];
let buttons = [];
for (let attempt = 0; attempt < 15; attempt++) {
  labels = []; buttons = [];
  for (const b of await page.locator("button").all()) {
    const l = (await b.getAttribute("aria-label").catch(() => "")) || "";
    if (l.startsWith("More options for ")) { labels.push(l); buttons.push(b); }
  }
  if (labels.some((l) => l.includes(job.title))) break;
  await page.waitForTimeout(2000);
}
const matches = [];
for (let i = 0; i < labels.length; i++) if (labels[i].includes(job.title)) matches.push(i);
if (job.k >= matches.length) return { error: "no match", labels, matches };
const b = buttons[matches[job.k]];
await b.scrollIntoViewIfNeeded().catch(() => {});
await b.click({ force: true, timeout: 8000 }).catch(() => {});
await page.waitForTimeout(1400);
const d = page.getByRole("menuitem", { name: /^Download/ });
await d.first().hover().catch(() => {});
await page.waitForTimeout(1000);
let w = page.getByRole("menuitem", { name: /^WAV/ });
if (!(await visible(w))) { await d.first().click().catch(() => {}); await page.waitForTimeout(1200); }
w = page.getByRole("menuitem", { name: /^WAV/ });
if (!(await visible(w))) return { error: "no WAV menu", labels, matches };
const before = await page.evaluate(() => performance.getEntriesByType("resource").map((e) => e.name).length);
await w.first().click({ timeout: 6000 }).catch(() => {});
let url = null;
for (let i = 0; i < 20 && !url; i++) {
  await page.waitForTimeout(1000);
  const fresh = await page.evaluate((n) => performance.getEntriesByType("resource").map((e) => e.name).slice(n), before);
  url = fresh.find((u) => /\/__api\/download\/audio\//.test(u)) || (fresh.find((u) => /format=wav/.test(u)) || null);
}
if (!url) {
  const all = await page.evaluate(() => performance.getEntriesByType("resource").map((e) => e.name).filter((u) => /download\/audio|format=wav/.test(u)).slice(-3));
  url = all[all.length - 1] || null;
}
if (!url) return { error: "no download url", labels, matches };
const res = await page.evaluate(async (u) => {
  const r = await fetch(u, { credentials: "include" });
  const buf = await r.arrayBuffer();
  const bytes = new Uint8Array(buf);
  let s = "";
  const CH = 0x8000;
  for (let i = 0; i < bytes.length; i += CH) s += String.fromCharCode.apply(null, bytes.subarray(i, i + CH));
  return { status: r.status, ct: r.headers.get("content-type"), len: bytes.length, b64: btoa(s) };
}, url);
if (res.status !== 200 || res.len < 10000) return { error: "bad fetch", url, status: res.status, len: res.len };
const bin = atob(res.b64);
const u8 = new Uint8Array(bin.length);
for (let i = 0; i < bin.length; i++) u8[i] = bin.charCodeAt(i);
await files.write(job.outName, u8);
return { ok: true, url, status: res.status, ct: res.ct, len: res.len, tempPath: files.path(job.outName), label: labels[matches[job.k]], index: matches[job.k] };
"""


def main():
    title = sys.argv[1]
    k = int(sys.argv[2])
    out = Path(sys.argv[3]).resolve()
    temp_name = f"flowmusic-{os.getpid()}.wav"
    with flow.one_tab(URL, wait_s=300) as tab:
        with tempfile.TemporaryDirectory(prefix="mwavf-") as d:
            f = Path(d) / "step.js"
            f.write_text("const job = " + json.dumps({"title": title, "k": k, "outName": temp_name}) + ";\n"
                         + (flow.JS / "lib.js").read_text(encoding="utf-8") + STEP_JS, encoding="utf-8")
            _, raw = flow.browse("execute", "--tab", tab, "--file", f, "--timeoutMs", "300000", timeout=420)
    body = raw.split("\n", 1)[1] if raw.startswith("tab:") else raw
    res = flow.first_json(body) if body.lstrip().startswith("{") else None
    if not res:
        print("FAILED", body[:1200])
        return 2
    if res.get("error"):
        print(json.dumps(res, ensure_ascii=False)[:1200])
        return 2
    tp = res["tempPath"]
    if tp.startswith("\\\\?\\"):
        tp = tp[4:]
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(tp, str(out))
    print(json.dumps({**res, "out": str(out), "bytes": out.stat().st_size}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
