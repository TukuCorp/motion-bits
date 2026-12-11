// probe_editor.js - read-only inventory of the Flow image editor UI (no clicks that generate).
const info = await page.evaluate(() => {
  const btns = Array.from(document.querySelectorAll("button, [role=button], a")).map((b) => {
    const label = (b.getAttribute("aria-label") || b.innerText || b.title || "").trim().replace(/\s+/g, " ").slice(0, 120);
    return { tag: b.tagName, label, disabled: !!b.disabled };
  }).filter((b) => b.label);
  const texts = Array.from(document.querySelectorAll("h1,h2,h3,[role=heading]")).map((e) => (e.innerText || "").trim()).filter(Boolean);
  return { btns, texts };
});
let snap = "";
try { const s = await snapshot({ within: "body" }); snap = typeof s === "string" ? s : JSON.stringify(s); } catch (e) { snap = "snapshot failed: " + e; }
const body = await page.locator("body").innerText().catch(() => "");
return { url: page.url(), title: await page.title(), buttons: info.btns, headings: info.texts, snapHead: snap.slice(0, 6000), bodyHead: body.slice(0, 3000) };
