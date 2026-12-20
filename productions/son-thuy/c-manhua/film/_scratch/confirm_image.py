"""Confirm and download the pending Nano Banana 3 image in a Flow chat that is on its last quota unit.

Usage: python -X utf8 film/_scratch/confirm_image.py <chat-url> <out.png>
No new prompt is submitted: it only clicks the page's own "Generate 1 image with Nano Banana 3"
confirmation if the image is still pending, then downloads it through the standard image_get step.
"""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import assets  # noqa: E402
import flow  # noqa: E402

CONFIRM_JS = r"""
await waitPrompt();
const t = () => page.getByRole("button", { name: "Open image in editor" }).count().catch(() => 0);
let tiles = await t();
let clicked = false;
if (tiles === 0) {
  clicked = await page.evaluate(() => {
    const norm = (s) => (s || "").replace(/\s+/g, " ").trim();
    const el = Array.from(document.querySelectorAll("button")).find((b) => /^Generate 1 image with Nano Banana 3/i.test(norm((b.getAttribute("aria-label") || "") + " " + (b.innerText || ""))));
    if (!el) return false;
    el.scrollIntoView({ block: "center" }); el.click(); return true;
  });
  if (!clicked) {
    const btn = page.getByRole("button", { name: /Generate 1 image with Nano Banana 3/i }).first();
    if (await visible(btn)) { await btn.click({ force: true, timeout: 10000 }).catch(() => {}); clicked = true; }
  }
  await page.waitForTimeout(3000);
}
let last = "";
if (tiles === 0) {
  try {
    await waitFor(async () => {
      await wall();
      const b = await bodyText();
      last = b.slice(-700);
      if (/unable to generate|cannot generate|can'?t generate|generation failed|has been deleted|reached your limit|try again (later|tomorrow)/i.test(last.slice(-700))) return { failed: last };
      const n = await t();
      return n > 0 ? { ready: true, tiles: n } : null;
    }, 660000, 3000, "the confirmed image");
  } catch (e) {
    return { clicked, tiles: await t(), error: String(e).slice(0, 200), tail: last };
  }
}
return { clicked, tiles: await t(), url: page.url() };
"""


def main():
    url, out = sys.argv[1], Path(sys.argv[2])
    with flow.one_tab(url, wait_s=3000) as tab:
        with tempfile.TemporaryDirectory(prefix="confirm-") as d:
            f = Path(d) / "confirm.js"
            f.write_text("const job = {};\n" + (flow.JS / "lib.js").read_text(encoding="utf-8") + CONFIRM_JS, encoding="utf-8")
            _, raw = flow.browse("execute", "--tab", tab, "--file", f, "--timeoutMs", "720000", timeout=760)
        body = raw.split("\n", 1)[1] if raw.startswith("tab:") else raw
        res = flow.first_json(body) or {"raw": body[-1200:]}
        print("CONFIRM", json.dumps(res, ensure_ascii=False), flush=True)
        if not res.get("tiles"):
            raise SystemExit("no image tile after confirm")
        before = flow.listing(".png", ".jpg", ".jpeg", ".webp")
        g = flow.step(tab, "image_get", 480, labels=["2K Original size", "2K Upscaled", "1K Original size"])
        rawf = flow.new_file(before, ".png", ".jpg", ".jpeg", ".webp")
    digest = __import__("hashlib").sha256(rawf.read_bytes()).hexdigest()
    im = assets.save_image(rawf, out, (1920, 1080))
    rawf.unlink(missing_ok=True)
    flow.log(kind="image", project="son-thuy", out=str(out), credits=0, account=1, chat=url, model="Nano Banana 3", sha=digest)
    print(json.dumps({"out": str(out), **assets.check(out), "source": g["label"], "chat": url, "mode": im.mode, "sha": digest[:12]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
