
await page.waitForTimeout(6000);
const text = await page.locator("body").innerText().catch(()=> "");
const imgs = await page.evaluate(() => [...document.querySelectorAll("img")].map((el,i)=>{ const r=el.getBoundingClientRect(); return {i, alt:(el.alt||"").slice(0,80), src:(el.currentSrc||el.src||"").slice(0,160), w:Math.round(r.width), h:Math.round(r.height), x:Math.round(r.x), y:Math.round(r.y)}; }));
const btns = await page.evaluate(() => [...document.querySelectorAll("button")].map(b=>(b.getAttribute("aria-label")||b.innerText||"").trim().replace(/\s+/g," ").slice(0,120)).filter(Boolean));
return { url: page.url(), tail: text.slice(-3500), imgs, btns: btns.slice(0,120) };
