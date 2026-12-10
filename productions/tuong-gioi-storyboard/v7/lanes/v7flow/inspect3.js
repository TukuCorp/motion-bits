let out = {};
try {
  const loc = page.getByRole("button", { name: "Open video in editor" });
  out.count = await loc.count();
  out.visible = await loc.first().isVisible().catch(e => "err " + e);
  out.enabled = await loc.first().isEnabled().catch(e => "err " + e);
  out.box = await loc.first().boundingBox().catch(e => "err " + e);
  out.text = await loc.first().innerText().catch(e => "err " + e);
} catch (e) { out.err = String(e); }
try {
  out.evalInfo = await page.evaluate(() => {
    const els = Array.from(document.querySelectorAll("button"));
    const el = els.find(b => ((b.getAttribute("aria-label")||"") + " " + (b.innerText||"")).includes("Open video"));
    if (!el) return "none";
    const r = el.getBoundingClientRect();
    return { label: el.getAttribute("aria-label"), text: el.innerText, rect: {x:r.x,y:r.y,w:r.width,h:r.height}, display: getComputedStyle(el).display, vis: getComputedStyle(el).visibility, opacity: getComputedStyle(el).opacity };
  });
} catch (e) { out.evalErr = String(e); }
return out;
