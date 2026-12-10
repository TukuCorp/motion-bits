let s = "";
try { const r = await snapshot({ within: "body" }); s = typeof r === "string" ? r : JSON.stringify(r); } catch (e) { s = "ERR " + e; }
let t = "";
try { t = await page.locator("body").innerText(); } catch (e) {}
const keys = ["Open video", "Download", "generat", "Genarat", "%", "deleted", "failed", "progress", "Creating", "render"];
let hits = {};
for (const k of keys) {
  let idxs = [];
  let i = s.indexOf(k);
  while (i >= 0 && idxs.length < 3) { idxs.push(s.slice(Math.max(0,i-120), i+200)); i = s.indexOf(k, i+1); }
  if (idxs.length) hits[k] = idxs;
}
return { url: page.url(), snapLen: s.length, hits, textTail: t.slice(-1500) };
