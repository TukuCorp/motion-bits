// probe_extract.js - click Extract on the selected Person segment; reject any cost/approve UI; inventory result.
let clickedReject = null;
await page.getByRole("button", { name: "Extract" }).first().click({ timeout: 10000 });
for (let i = 0; i < 12; i++) {
  await page.waitForTimeout(1500);
  const t = await page.locator("body").innerText().catch(() => "");
  const cost = t.match(/([0-9][0-9,]*)\s*credits?\s*(?:to generate|will be deducted|per generation|for this)/i);
  if ((t.includes("Approve") && t.includes("Reject")) || (cost && parseInt(cost[1].replace(/,/g, ""), 10) > 0)) {
    try { await page.getByRole("radio", { name: "Reject" }).first().click({ timeout: 8000 }); clickedReject = "role:radio"; }
    catch (e) { clickedReject = "failed:" + String(e).slice(0, 200); }
    break;
  }
  if (/extracted|layer ready|new image|added to/i.test(t)) break;
}
await page.waitForTimeout(3000);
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
return { url: page.url(), clickedReject, buttons: info.btns, snapHead: snap.slice(0, 7000), bodyHead: body.slice(0, 3500) };
