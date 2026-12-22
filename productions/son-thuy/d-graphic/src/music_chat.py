"""Drive the NEW Flow Music chat UI (Dec 2026 redesign) to make a free instrumental score candidate.

banana.py music's music_start.js expects the old compose panel, which flowmusic.app no longer renders
(it is an ongoing shared chat: textarea "Chat message" + "Send message", tracks titled automatically).
This local driver uses the same browser session/lock as banana (flow.one_tab) and the same WAV download
route (More options for <title> -> Download -> WAV), logs to the banana ledger as kind=music, credits=0.
The shared chat also receives other lanes' prompts, so the track title is parsed from the reply that
directly follows THIS prompt's marker (e.g. "lane stfc, score candidate A").

Usage: python -X utf8 film/_scratch/music_chat.py <prompt.txt> <out-prefix> <marker>
Writes <out-prefix>-1.wav (take 1), <out-prefix>-2.wav (take 2) ... and prints one JSON line.
"""
import hashlib
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import flow  # noqa: E402

URL = "https://www.flowmusic.app/"  # opens on a new chat; paste your own session address to continue one

SEND_JS = r"""
await page.waitForTimeout(5000);
const box = page.locator('textarea[aria-label="Chat message"]').first();
await waitFor(async () => (await box.isVisible().catch(() => false)), 90000, 1500, "chat box");
await box.click();
await box.fill(job.prompt);
await page.waitForTimeout(1500);
await page.getByRole("button", { name: "Send message" }).last().click({ timeout: 10000 }).catch(() => {});
await page.waitForTimeout(3000);
if ((await box.inputValue().catch(() => "")).length > 20) { await box.focus(); await page.keyboard.press("Enter"); await page.waitForTimeout(4000); }
const left = (await box.inputValue().catch(() => "")).length;
if (left > 20) return { sent: false, left, tail: (await bodyText()).slice(-600) };
await page.waitForTimeout(4000);
return { sent: true, url: page.url() };
"""

WAIT_JS = r"""
await page.waitForTimeout(3000);
const t0 = Date.now(); let last = "", stable = 0, title = null, hits = [];
while (Date.now() - t0 < job.waitMs) {
  await wall();
  const text = await bodyText();
  const i = text.lastIndexOf(job.marker);
  title = null;
  if (i >= 0) {
    const after = text.slice(i, i + 4000);
    const m = after.match(/\n([^\n]{2,70})\n\s*\n\s*(\d+:\d\d) • /);
    if (m) title = m[1].trim();
    const opts = Array.from(text.matchAll(/\n([^\n]{2,70})\n\s*\n\s*(\d+:\d\d) • /g)).map((x) => x[1]);
    hits = opts.slice(-4);
  }
  const busy = await page.getByRole("button", { name: /^(Stop|Cancel)$/ }).count().catch(() => 0);
  const sig = text.length + "|" + (title || "") + "|" + busy;
  if (sig === last) stable += 1; else { stable = 0; last = sig; }
  if (title && busy === 0 && stable >= 4) return { title, hits, waited: Date.now() - t0, tail: text.slice(-500) };
  await page.waitForTimeout(4000);
}
return { title, hits, timeout: true, tail: (await bodyText()).slice(-1000) };
"""

GET_JS = r"""
await page.keyboard.press("Escape");
await page.waitForTimeout(600);
const more = page.getByRole("button", { name: "More options for " + job.title });
await waitFor(async () => (await more.count()) > 0, 45000, 1500, "track buttons");
const n = await more.count();
if (job.index >= n) return { error: "only " + n + " buttons for " + job.title, count: n };
await page.evaluate((title, idx) => {
  const bs = Array.from(document.querySelectorAll("button")).filter((b) => (b.getAttribute("aria-label") || "") === "More options for " + title);
  const el = bs[idx];
  if (el) { el.scrollIntoView({ block: "center" }); el.click(); }
}, job.title, job.index);
await page.waitForTimeout(2000);
await waitFor(async () => {
  const d = page.getByRole("menuitem", { name: /^Download/ });
  if (!(await visible(d)) || (await d.first().getAttribute("aria-disabled")) === "true") return null;
  await d.first().hover().catch(() => {});
  await page.waitForTimeout(700);
  if (!(await visible(page.getByRole("menuitem", { name: /WAV/ })))) { await d.first().click({ timeout: 5000 }).catch(() => {}); await page.waitForTimeout(1000); }
  if (await visible(page.getByRole("menuitem", { name: /WAV/ }))) { await page.getByRole("menuitem", { name: /WAV/ }).first().click({ timeout: 8000 }); return true; }
  return null;
}, 300000, 6000, "the WAV download");
await page.waitForTimeout(5000);
return { ok: true, count: n, index: job.index };
"""


def step(tab, code, timeout_s, **job):
    with tempfile.TemporaryDirectory(prefix="mchat-") as d:
        f = Path(d) / "step.js"
        f.write_text("const job = " + json.dumps(job) + ";\n" + (flow.JS / "lib.js").read_text(encoding="utf-8") + code, encoding="utf-8")
        _, out = flow.browse("execute", "--tab", tab, "--file", f, "--timeoutMs", str(timeout_s * 1000), timeout=timeout_s + 120)
    body = out.split("\n", 1)[1] if out.startswith("tab:") else out
    res = flow.first_json(body) if body.lstrip().startswith("{") else None
    if res is None:
        raise RuntimeError("step failed: " + body.strip()[:900])
    print("[music_chat] " + json.dumps({k: v for k, v in res.items() if k != "tail"})[:400], flush=True)
    return res


def main():
    prompt = Path(sys.argv[1]).read_text(encoding="utf-8").strip()
    prefix = Path(sys.argv[2])
    marker = sys.argv[3]
    tracks = []
    with flow.one_tab(URL, wait_s=1800) as tab:
        r = step(tab, SEND_JS, 150, prompt=prompt)
        if not r.get("sent"): print(json.dumps(r)); return 2
        w = step(tab, WAIT_JS, 900, marker=marker, waitMs=780000)
        title = w.get("title")
        if not title:
            print(json.dumps({"stopped": "no track title parsed after marker", "tail": (w.get("tail") or "")[-500:]}, ensure_ascii=False))
            return 2
        if len(sys.argv) > 4 and sys.argv[4] == "send-only":
            print(json.dumps({"title": title, "prompt": str(sys.argv[1]), "marker": marker}, ensure_ascii=False))
            return 0
        seen = set()
        for idx in range(3):
            before = flow.listing(".wav")
            try:
                g = step(tab, GET_JS, 420, title=title, index=idx)
            except Exception as e:
                print("get index", idx, "failed:", str(e)[:200])
                break
            if g.get("error"):
                break
            try:
                raw = flow.new_file(before, ".wav", timeout_s=90)
            except Exception as e:
                print("download index", idx, "failed:", e)
                continue
            digest = hashlib.sha256(raw.read_bytes()).hexdigest()
            if digest in seen:
                raw.unlink(missing_ok=True)
                print(f"index {idx}: same audio as an earlier take, skipped")
                continue
            seen.add(digest)
            dest = prefix.parent / f"{prefix.stem}-{len(tracks) + 1}.wav"
            dest.parent.mkdir(parents=True, exist_ok=True)
            raw.replace(dest)
            tracks.append({"take": len(tracks) + 1, "index": idx, "title": title, "out": str(dest), "bytes": dest.stat().st_size, "sha": digest[:12]})
            flow.log(kind="music", project="son-thuy", out=str(dest), credits=0, title=title, chat=URL)
            print(json.dumps(tracks[-1]))
    print(json.dumps({"tracks": tracks, "prompt": str(sys.argv[1]), "marker": marker}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
