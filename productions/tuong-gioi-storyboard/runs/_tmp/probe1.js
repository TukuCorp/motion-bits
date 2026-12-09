await page.waitForTimeout(4000);
const s = await snapshot();
const t = typeof s === "string" ? s : JSON.stringify(s, null, 1);
console.log("SNAP>>>" + t.slice(0, 6000));
try { console.log("BODY>>>" + (await page.locator("body").innerText()).slice(0, 3000)); } catch (e) { console.log("body err " + e); }
return { url: page.url(), title: await page.title(), snapType: typeof s };
