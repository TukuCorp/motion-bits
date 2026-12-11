// explore: click Veo 3.1 - Lite label in Video defaults
const info = await page.evaluate(() => {
  const els = Array.from(document.querySelectorAll("*"));
  const cand = els.filter((e) => (e.innerText || "").trim() === "Veo 3.1 - Lite");
  return cand.map((e) => ({ tag: e.tagName, cls: (e.className || "").toString().slice(0, 120), html: e.outerHTML.slice(0, 500), parent: e.parentElement ? e.parentElement.outerHTML.slice(0, 800) : "" }));
});
console.log("CANDIDATES " + JSON.stringify(info).slice(0, 4000));
const clicked = await page.evaluate(() => {
  const els = Array.from(document.querySelectorAll("*"));
  const cand = els.filter((e) => (e.innerText || "").trim() === "Veo 3.1 - Lite");
  if (!cand.length) return "none";
  let el = cand[cand.length - 1];
  // click closest clickable ancestor / label / radio container
  let cur = el;
  for (let i = 0; i < 6 && cur; i++) {
    const r = cur.getBoundingClientRect();
    console.log("try " + cur.tagName + " " + (cur.className || "") + " " + Math.round(r.width) + "x" + Math.round(r.height));
    cur.click();
    cur = cur.parentElement;
  }
  return "clicked chain";
});
await page.waitForTimeout(1500);
const snap = await snapshot({ within: "body" });
return { clicked, infoCount: info.length, snapshot: (typeof snap === "string" ? snap : JSON.stringify(snap)).slice(0, 4000) };
