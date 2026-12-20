"""Click Download -> WAV on one Flow Music track and wait up to 4 min for the browser download."""
import json
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import flow  # noqa: E402

URL = "https://www.flowmusic.app/session/326e9f6b-e905-4a11-8523-dda2c46a393e?t=true"

FIND_JS = r"""
await page.keyboard.press("Escape");
await page.waitForTimeout(500);
const labels = [];
for (const b of await page.locator("button").all()) {
  const l = (await b.getAttribute("aria-label").catch(() => "")) || "";
  if (l.startsWith("More options for ")) labels.push(l);
}
return { labels };
"""

CLICK_JS = r"""
await page.keyboard.press("Escape");
await page.waitForTimeout(400);
const labels = [];
const buttons = [];
for (const b of await page.locator("button").all()) {
  const l = (await b.getAttribute("aria-label").catch(() => "")) || "";
  if (l.startsWith("More options for ")) { labels.push(l); buttons.push(b); }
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
const wvis = await visible(w);
let clicked = false;
if (wvis) { try { await w.first().click({ timeout: 6000 }); clicked = true; } catch (e) {} }
await page.waitForTimeout(5000);
return { index: matches[job.k], label: labels[matches[job.k]], wvis, clicked, tail: (await bodyText()).slice(-300) };
"""

TAIL_JS = r"""
return { tail: (await bodyText()).slice(-400) };
"""


def step(tab, code, timeout_s, **job):
    with tempfile.TemporaryDirectory(prefix="mwav-") as d:
        f = Path(d) / "step.js"
        f.write_text("const job = " + json.dumps(job) + ";\n" + (flow.JS / "lib.js").read_text(encoding="utf-8") + code, encoding="utf-8")
        _, out = flow.browse("execute", "--tab", tab, "--file", f, "--timeoutMs", str(timeout_s * 1000), timeout=timeout_s + 120)
    body = out.split("\n", 1)[1] if out.startswith("tab:") else out
    res = flow.first_json(body) if body.lstrip().startswith("{") else None
    if res is None:
        print("BODY", body[:1000])
        return {}
    return res


def main():
    title = sys.argv[1]
    k = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    wait_s = int(sys.argv[3]) if len(sys.argv) > 3 else 240
    before = flow.listing(".wav", ".mp3", ".m4a", ".crdownload")
    with flow.one_tab(URL, wait_s=300) as tab:
        info = step(tab, FIND_JS, 120)
        time.sleep(3)
        res = step(tab, CLICK_JS, 120, title=title, k=k)
        print("CLICK", json.dumps({x: res.get(x) for x in ("index", "label", "wvis", "clicked", "error")}, ensure_ascii=False), flush=True)
        t0 = time.time()
        while time.time() - t0 < wait_s:
            time.sleep(6)
            after = flow.listing(".wav", ".mp3", ".m4a", ".crdownload")
            fresh = [str(p) for p, m in after.items() if before.get(p) != m]
            if fresh:
                print("FRESH", json.dumps(fresh), flush=True)
                return 0
            if int(time.time() - t0) % 30 < 6:
                tail = step(tab, TAIL_JS, 60).get("tail", "").replace("\n", " | ")[-260:]
                print(f"t={int(time.time()-t0)}s tail={tail}", flush=True)
    print("NO FILE")
    return 2


if __name__ == "__main__":
    sys.exit(main())
