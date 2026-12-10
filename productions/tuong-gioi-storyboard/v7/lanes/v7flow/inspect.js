let t = "";
try { t = await page.locator("body").innerText(); } catch (e) { t = "ERR " + e; }
let btns = [];
try {
  btns = await page.evaluate(() => Array.from(document.querySelectorAll("button")).map(b => ((b.getAttribute("aria-label")||"") + " | " + (b.innerText||"")).trim()).filter(x => x.length > 1).slice(0, 80));
} catch (e) { btns = ["evalerr " + e]; }
return { url: page.url(), title: await page.title(), textTail: t.slice(-3000), buttons: btns };
