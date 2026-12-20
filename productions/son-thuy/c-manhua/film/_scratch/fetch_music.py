"""Download WAVs of a named track from the shared Flow Music session (new chat UI).

Usage: python -X utf8 film/_scratch/fetch_music.py "<exact title>" <out-prefix> [max_buttons] [probe_only|download]
Tries each 'More options for <title>' button (force-click; the player bar may cover the list),
opens Download -> WAV via the standard menu, and saves each distinct audio as <out-prefix>-N.wav.
"""
import hashlib
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, r"C:/Users/tukum/.claude/skills/banana/scripts")
import assets  # noqa: E402
import flow  # noqa: E402

URL = "https://www.flowmusic.app/session/326e9f6b-e905-4a11-8523-dda2c46a393e?t=true"

GET_JS = r"""
await page.keyboard.press("Escape");
await page.waitForTimeout(400);
const more = page.getByRole("button", { name: /More options for / });
await waitFor(async () => (await more.count()) > 0, 45000, 1500, "option buttons");
const total = await more.count();
const hit = [];
for (let i = 0; i < total; i++) {
  const lab = (await more.nth(i).getAttribute("aria-label").catch(() => "")) || "";
  if (lab.includes(job.title)) hit.push(i);
}
if (job.index >= hit.length) return { error: "only " + hit.length + " buttons for " + job.title, total };
const i = hit[job.index];
let opened = false;
for (let attempt = 0; attempt < 6 && !opened; attempt++) {
  await page.keyboard.press("Escape");
  await page.waitForTimeout(500);
  await more.nth(i).click({ force: true, timeout: 8000 }).catch(() => {});
  await page.waitForTimeout(1200);
  const c = await page.getByRole("menuitem").count().catch(() => 0);
  if (c > 0) opened = true;
}
const itemsBefore = [];
for (const it of await page.getByRole("menuitem").all()) {
  itemsBefore.push({ text: (await it.innerText().catch(() => "")).replace(/\s+/g, " ").trim().slice(0, 40), dis: await it.getAttribute("aria-disabled").catch(() => null) });
}
if (job.probeOnly) return { button: i, opened, itemsBefore };
let menuTrace = [];
let ok = false;
try {
  await waitFor(async () => {
    const d = page.getByRole("menuitem", { name: /^Download/ });
    if (!(await visible(d)) || (await d.first().getAttribute("aria-disabled")) === "true") return null;
    await d.first().hover().catch(() => {});
    await page.waitForTimeout(700);
    if (!(await visible(page.getByRole("menuitem", { name: /WAV/ })))) { await d.first().click({ timeout: 5000 }).catch(() => {}); await page.waitForTimeout(1000); }
    for (const it of await page.getByRole("menuitem").all()) menuTrace.push((await it.innerText().catch(() => "")).replace(/\s+/g, " ").trim().slice(0, 30));
    const w = page.getByRole("menuitem", { name: /WAV/ });
    if (await visible(w)) { await w.first().click({ timeout: 8000 }); ok = true; return true; }
    return null;
  }, 180000, 5000, "the WAV download");
} catch (e) {
  return { button: i, ok: false, error: String(e).slice(0, 160), itemsBefore, menuTrace: menuTrace.slice(-12) };
}
await page.waitForTimeout(5000);
return { button: i, ok, itemsBefore, menuTrace: menuTrace.slice(-12) };
"""
# Note: console.log inside page JS is harmless (no page access needed here).


def step(tab, timeout_s, **job):
    with tempfile.TemporaryDirectory(prefix="mfetch-") as d:
        f = Path(d) / "step.js"
        f.write_text("const job = " + json.dumps(job) + ";\n" + (flow.JS / "lib.js").read_text(encoding="utf-8") + GET_JS, encoding="utf-8")
        _, out = flow.browse("execute", "--tab", tab, "--file", f, "--timeoutMs", str(timeout_s * 1000), timeout=timeout_s + 120)
    body = out.split("\n", 1)[1] if out.startswith("tab:") else out
    res = flow.first_json(body) if body.lstrip().startswith("{") else None
    if res is None:
        raise RuntimeError("step failed: " + body.strip()[:900])
    return res


def main():
    title, prefix = sys.argv[1], Path(sys.argv[2])
    max_buttons = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    mode = sys.argv[4] if len(sys.argv) > 4 else "download"
    probe_only = mode == "probe"
    out_files, seen = [], set()
    with flow.one_tab(URL, wait_s=1800) as tab:
        for k in range(max_buttons):
            before = flow.listing(".wav")
            g = step(tab, 300, title=title, index=k, probeOnly=probe_only)
            print("STEP", json.dumps(g, ensure_ascii=False)[:600], flush=True)
            if g.get("error") or g.get("ok") is not True:
                break
            try:
                raw = flow.new_file(before, ".wav", timeout_s=90)
            except Exception as e:
                print("download wait failed:", e)
                continue
            digest = assets.audio_hash(raw)  # audio samples only (WAV tags differ per download)
            if digest in seen:
                raw.unlink(missing_ok=True)
                print(f"button {k}: duplicate audio, skipped")
                continue
            seen.add(digest)
            dest = prefix.parent / f"{prefix.stem}-{len(out_files) + 1}.wav"
            dest.parent.mkdir(parents=True, exist_ok=True)
            raw.replace(dest)
            out_files.append({"button": k, "title": title, "out": str(dest), "bytes": dest.stat().st_size, "sha": digest[:12]})
            flow.log(kind="music", project="son-thuy", out=str(dest), credits=0, title=title)
            print(json.dumps(out_files[-1]))
            # after pressing Escape the menu closes; next loop re-opens a fresh view
            await_ms = 0
    print(json.dumps({"files": out_files}))
    return 0 if out_files else 2


if __name__ == "__main__":
    sys.exit(main())
