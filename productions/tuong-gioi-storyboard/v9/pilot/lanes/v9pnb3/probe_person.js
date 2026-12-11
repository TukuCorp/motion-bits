// probe_person.js - click the "Person" segment chip in the editor, then re-inventory (no Edit submit).
await page.getByRole("button", { name: "Person" }).first().click({ timeout: 10000 });
await page.waitForTimeout(2500);
const info = await page.evaluate(() => {
  const btns = Array.from(document.querySelectorAll("button, [role=button], a")).map((b) => {
    const label = (b.getAttribute("aria-label") || b.innerText || b.title || "").trim().replace(/\s+/g, " ").slice(0, 140);
    return { tag: b.tagName, label, disabled: !!b.disabled };
  }).filter((b) => b.label);
  return { btns };
});
let snap = "";
try { const s = await snapshot({ within: "body" }); snap = typeof s === "string" ? s : JSON.stringify(s); } catch (e) { snap = "snapshot failed: " + e; }
const body = await page.locator("body").innerText().catch(() => "");
return { url: page.url(), buttons: info.btns, snapHead: snap.slice(0, 7000), bodyHead: body.slice(0, 3500) };
