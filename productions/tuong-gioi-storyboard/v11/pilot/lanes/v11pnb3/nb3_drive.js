// nb3_drive.js - v7bible lane driver (adapted from runs/tools/flow_drive.js patterns)
// Steps via flow_job.json in Temp: prepare | wait_gen | download_gen | balance | probe_prep
const job = JSON.parse(await files.read("flow_job.json", "utf8"));
const step = job.step || "balance";

async function bodyText() {
  try { return await page.locator("body").innerText(); } catch (e) { return ""; }
}
async function snapText() {
  try {
    const s = await snapshot({ within: "body" });
    return typeof s === "string" ? s : JSON.stringify(s);
  } catch (e) {
    try {
      const s2 = await snapshot();
      return typeof s2 === "string" ? s2 : JSON.stringify(s2);
    } catch (e2) { return ""; }
  }
}
async function ingredientCount() {
  const t = await snapText();
  const m = t.match(/button "Ingredient"|button "Image ingredient"/g);
  return m ? m.length : 0;
}
async function waitFor(fn, timeoutMs, intervalMs) {
  const t0 = Date.now();
  let last;
  while (Date.now() - t0 < timeoutMs) {
    try { const v = await fn(); if (v) return v; last = v; } catch (e) { if (String(e).includes("FLOW_DELETED")) throw e; last = e; }
    await page.waitForTimeout(intervalMs || 2000);
  }
  throw new Error("waitFor timeout after " + timeoutMs + "ms; last=" + String(last).slice(0, 300));
}
async function clickSmart(name) {
  try {
    await page.getByRole("button", { name }).first().click({ timeout: 10000 });
    return "role";
  } catch (e1) { console.log("role click failed for " + name + ": " + String(e1).slice(0, 200)); }
  try {
    const str = await snapText();
    const m = str.match(new RegExp(name.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + '"[^\\n]{0,40}\\[ref=(e\\d+)'));
    if (m) { await ref(m[1]).click({ timeout: 10000 }); return "ref:" + m[1]; }
  } catch (e2) { console.log("ref click failed for " + name + ": " + String(e2).slice(0, 200)); }
  const ok = await page.evaluate((n) => {
    const els = Array.from(document.querySelectorAll("button"));
    const el = els.find((b) => ((b.getAttribute("aria-label") || "") + " " + (b.innerText || "")).includes(n));
    if (!el) return false;
    el.scrollIntoView({ block: "center" });
    el.click();
    return true;
  }, name);
  if (!ok) throw new Error("clickSmart could not click: " + name);
  return "evaluate";
}
const base = (p) => p.split("/").pop().split("\\").pop();

if (step === "balance") {
  await page.keyboard.press("Escape");
  await page.waitForTimeout(800);
  let openedVia = null;
  try {
    await page.getByRole("button", { name: "Account details" }).first().click({ timeout: 6000 });
    openedVia = "Account details button";
  } catch (e1) {
    console.log("no Account details button; clicking header avatar");
    await page.locator(".header-user-button").first().click({ timeout: 15000 });
    openedVia = "header avatar";
  }
  await page.waitForTimeout(2000);
  const text = await bodyText();
  const m = text.match(/([0-9][0-9,]*)\s*(?:Google Flow credits|AI credits)/);
  const balance = m ? parseInt(m[1].replace(/,/g, ""), 10) : null;
  try {
    await page.getByRole("button", { name: "Close account panel" }).first().click({ timeout: 8000 });
    await page.waitForTimeout(1000);
  } catch (e) { await page.keyboard.press("Escape"); }
  return { step, balance, openedVia, snippet: balance == null ? text.slice(0, 800) : text.slice(Math.max(0, m.index - 60), m.index + 80), url: page.url(), title: await page.title() };
}

// prepare: new project (unless job.inProject), set x1, upload+attach job.inputs, fill+Enter prompt
if (step === "prepare") {
  if (!job.inProject) {
    // go to account home first (on /edit/ pages there is no New project button)
    try {
      const hasNew = await page.getByRole("button", { name: "New project" }).first().isVisible().catch(() => false);
      if (!hasNew) {
        await page.goto("https://flow.google.com/u/1/", { timeout: 60000 }).catch(() => {});
        await page.waitForTimeout(3000);
      }
    } catch (e) { console.log("home nav failed: " + e); }
    try {
      const home = page.getByRole("button", { name: "Home" });
      if (await home.first().isVisible().catch(() => false)) {
        await home.first().click({ timeout: 10000 });
        await page.waitForTimeout(3000);
      }
    } catch (e) { console.log("home click failed: " + e); }
    let started = false;
    for (const name of ["New project", "+"]) {
      try {
        const loc = page.getByRole("button", { name });
        if (await loc.first().isVisible()) { await loc.first().click({ timeout: 10000 }); started = true; break; }
      } catch (e) { /* try next */ }
    }
    console.log("new project clicked: " + started);
    if (!started) throw new Error("could not start new project");
  }
  await waitFor(async () => {
    const loc = page.getByRole("textbox", { name: "What do you want to create?" });
    return (await loc.first().isVisible().catch(() => false)) ? true : null;
  }, 60000, 2000);

  // set x1 output (measured 2026-12-10: Agent settings -> Image defaults -> radio x1 -> Back x2)
  let x1set = false;
  try {
    await page.getByRole("button", { name: "Agent settings" }).first().click({ timeout: 10000 });
    await page.waitForTimeout(1500);
    await page.getByRole("button", { name: /Image defaults/ }).first().click({ timeout: 10000 });
    await page.waitForTimeout(1500);
    await page.getByRole("radio", { name: "x1" }).first().click({ timeout: 10000 });
    await page.waitForTimeout(800);
    x1set = true;
    await page.getByRole("button", { name: "Back" }).first().click({ timeout: 10000 });
    await page.waitForTimeout(800);
    await page.getByRole("button", { name: "Back" }).first().click({ timeout: 10000 });
    await page.waitForTimeout(1000);
  } catch (e) { console.log("x1 setting failed (continuing): " + e); x1set = false; }

  const paths = job.inputs || [];
  let uploaded = false;
  if (paths.length) {
    console.log("add ingredients via: " + await clickSmart("Add ingredients to the prompt box"));
    await page.waitForTimeout(1500);
    try {
      await page.getByRole("button", { name: "Upload media" }).first().setInputFiles(paths, { timeout: 30000 });
      uploaded = true;
    } catch (e1) {
      console.log("setInputFiles on Upload media button failed: " + e1 + "; trying file input");
      await page.locator('input[type="file"]').first().setInputFiles(paths, { timeout: 30000 });
      uploaded = true;
    }
    try {
      const agree = page.getByRole("button", { name: "I agree" });
      if (await agree.first().isVisible()) { await agree.first().click({ timeout: 8000 }); console.log("clicked I agree"); }
    } catch (e) { /* no dialog */ }
    await waitFor(async () => {
      const t = await bodyText();
      return paths.every((p) => t.includes(base(p))) && !t.includes("Uploading") ? true : null;
    }, 90000, 3000);
    const t0 = Date.now();
    if (paths.length && Date.now() - t0 < 8000) await page.waitForTimeout(4000);
    await page.keyboard.press("Escape");
    await page.waitForTimeout(1000);

    let count = await ingredientCount();
    for (const target of paths) {
      if (count >= paths.length) break;
      for (let attempt = 0; attempt < 3 && count < paths.length; attempt++) {
        try {
          const up = page.getByRole("button", { name: "Upload media" });
          if (!(await up.first().isVisible().catch(() => false))) {
            await clickSmart("Add ingredients to the prompt box");
            await page.waitForTimeout(1500);
          }
        } catch (e) { /* picker may already be open */ }
        const opt = page.getByRole("option", { name: base(target) });
        await opt.first().click({ timeout: 15000 });
        await page.waitForTimeout(1500);
        try {
          const addBtn = page.getByRole("button", { name: "Add to prompt" });
          if (await addBtn.first().isVisible().catch(() => false)) {
            await addBtn.first().click({ timeout: 10000 });
            await page.waitForTimeout(2000);
          }
        } catch (e) { /* already attached */ }
        const before = count;
        count = await ingredientCount();
        console.log("attach " + base(target) + " attempt " + attempt + ": " + before + " -> " + count);
        if (count > before) break;
      }
      count = await ingredientCount();
    }
    await page.keyboard.press("Escape");
    await page.waitForTimeout(1000);
  }
  const ingredientCountFinal = await ingredientCount();
  const box = page.getByRole("textbox", { name: "What do you want to create?" });
  await box.first().fill(job.promptText, { timeout: 20000 });
  await page.keyboard.press("Enter");
  await page.waitForTimeout(3000);
  return { step, uploaded, x1set, ingredientCount: ingredientCountFinal, url: page.url(), title: await page.title(), snippet: (await bodyText()).slice(0, 1500) };
}

if (step === "wait_gen") {
  let freeSeen = false;
  const costRes = [
    /cost(?:ing)?(?:\s+is)?\s*[:\-]?\s*([0-9][0-9,]*)\s*credits/i,
    /charg\w*\s+([0-9][0-9,]*)\s*credits/i,
    /deduct\w*\s+([0-9][0-9,]*)\s*credits/i,
    /([0-9][0-9,]*)\s*credits?\s*(?:to generate|will be deducted|per generation|for this (?:image|edit|generation))/i,
  ];
  const found = await waitFor(async () => {
    const t = await bodyText();
    if (/Free\s*(?:\(|\/)\s*0\s*credits/i.test(t)) freeSeen = true;
    const readyAt = t.search(/Your (edited )?image is ready|generated the (edited )?image|created the image|I've generated|generated your image|created your image|image is complete/i);
    if (readyAt >= 0) {
      const stopVis = await page.getByRole("button", { name: "Stop" }).first().isVisible().catch(() => false);
      if (!stopVis) return { ready: true, snippet: t.slice(Math.max(0, readyAt - 600), readyAt + 300) };
    }
    for (const re of costRes) {
      const m = t.match(re);
      if (m) {
        const v = parseInt(m[1].replace(/,/g, ""), 10);
        if (v === 0) { freeSeen = true; continue; }
        const i = t.indexOf(m[0]);
        return { creditCost: v, snippet: t.slice(Math.max(0, i - 300), i + 400) };
      }
    }
    if (/has been deleted|unable to generate|cannot generate|can'?t generate|generation failed/i.test(t)) {
      return { failed: true, snippet: t.slice(0, 1500) };
    }
    const s = await snapText();
    // Visible-button check only: snapshot text contains hidden placeholder nodes
    // (false-ready measured 2026-12-10 while agent still generating).
    try {
      const ob = page.getByRole("button", { name: "Open image in editor" });
      const stopVis2 = await page.getByRole("button", { name: "Stop" }).first().isVisible().catch(() => false);
      if ((await ob.first().isVisible().catch(() => false)) && !stopVis2) {
        return { ready: true, snippet: t.slice(-1200) };
      }
    } catch (e) { /* fall through */ }
    if (/- radio "Approve"/.test(s) || (t.includes("Approve") && t.includes("Reject"))) {
      const i = t.indexOf("Approve");
      return { radios: true, snippet: t.slice(Math.max(0, i - 300), i + 800) };
    }
    return null;
  }, job.waitTimeoutMs || 300000, 3000);

  if (found.creditCost || found.radios) {
    let clicked = null;
    try {
      const str = await snapText();
      const idxR = str.indexOf('Reject"');
      const m = idxR >= 0 ? str.slice(idxR, idxR + 80).match(/ref=(e[0-9]+)/) : null;
      if (m) { await ref(m[1]).click({ timeout: 10000 }); clicked = "ref:" + m[1]; }
    } catch (e) { console.log("Reject ref click failed: " + e); }
    if (!clicked) {
      try { await page.getByRole("radio", { name: "Reject" }).first().click({ timeout: 10000 }); clicked = "role:radio"; }
      catch (e) { console.log("Reject role click failed: " + e); }
    }
    await page.waitForTimeout(2500);
    return { step, creditCost: found.creditCost || "radios-present", clickedReject: clicked, freeSeen, confirmation: found.snippet, url: page.url(), title: await page.title(), snippet: (await bodyText()).slice(0, 1000) };
  }
  if (found.failed) return { step, failed: true, freeSeen, snippet: found.snippet, url: page.url() };
  // if radios appeared but agent said free? still require explicit approval click policy for images:
  // NB3 free edits in v5nb3 generated with NO approve click. If radios are showing, handled above as reject.
  return { step, ready: true, freeSeen, snippet: found.snippet, url: page.url(), title: await page.title() };
}

if (step === "download_gen") {
  await page.waitForTimeout(2000);
  let tileInfo = "";
  let clickedTile = false;
  try {
    const ob = page.getByRole("button", { name: "Open image in editor" });
    const idx = job.tileIndex || 0;
    if (await ob.nth(idx).isVisible().catch(() => false)) {
      await ob.nth(idx).click({ timeout: 15000 });
      clickedTile = true;
      tileInfo = "button Open image in editor nth=" + idx;
    }
  } catch (e) { console.log("Open image in editor click failed: " + e); }
  for (const sel of clickedTile ? [] : ["main img", "img"]) {
    try {
      const loc = page.locator(sel);
      const n = await loc.count();
      let best = -1, bestArea = 0;
      for (let i = 0; i < n; i++) {
        const el = loc.nth(i);
        if (!(await el.isVisible().catch(() => false))) continue;
        const bb = await el.boundingBox().catch(() => null);
        if (!bb || bb.width < 180 || bb.height < 100) continue;
        const area = bb.width * bb.height;
        if (area > bestArea) { bestArea = area; best = i; }
      }
      if (best >= 0) {
        tileInfo = sel + " #" + best + " of " + n + " area=" + Math.round(bestArea);
        await loc.nth(best).click({ timeout: 15000 });
        clickedTile = true;
        break;
      }
    } catch (e) { console.log("tile click via " + sel + " failed: " + e); }
  }
  console.log("tile clicked=" + clickedTile + " " + tileInfo);
  await waitFor(async () => page.url().includes("/edit/") ? page.url() : null, 60000, 2000);
  await page.waitForTimeout(2500);
  let dlClicked = false;
  try {
    await waitFor(async () => {
      const b = page.getByRole("button", { name: "Download media" }).first();
      return ((await b.isVisible().catch(() => false)) && (await b.isEnabled().catch(() => false))) ? true : null;
    }, 120000, 2000);
    await page.getByRole("button", { name: "Download media" }).first().click({ timeout: 15000 });
    dlClicked = true;
  } catch (e) { console.log("Download media wait/click failed: " + e); }
  if (!dlClicked) {
    const ok = await page.evaluate(() => {
      const els = Array.from(document.querySelectorAll("button")).filter((x) => !x.disabled);
      const el = els.find((x) => /download/i.test((x.getAttribute("aria-label") || "") + " " + (x.innerText || "")));
      if (!el) return false;
      el.scrollIntoView({ block: "center" });
      el.click();
      return true;
    });
    dlClicked = ok;
  }
  if (!dlClicked) throw new Error("no enabled Download button found; snapshot=" + (await snapText()).slice(0, 1200));
  try {
    await waitFor(async () => {
      const it = page.getByRole("menuitem", { name: /2K Original size/ });
      return (await it.first().isVisible().catch(() => false)) ? true : null;
    }, 30000, 1500);
  } catch (e) { console.log("download menu wait failed: " + e); }
  await page.waitForTimeout(1000);
  let chosen = null;
  for (const lab of ["2K Original size (2K)", "2K Original size"]) {
    try {
      const item = page.getByRole("menuitem", { name: lab });
      if (await item.first().isVisible()) { await item.first().click({ timeout: 10000 }); chosen = lab; break; }
    } catch (e) { /* try next */ }
    try {
      const item = page.getByRole("menuitem", { name: /2K Original size/ });
      if (await item.first().isVisible()) { await item.first().click({ timeout: 10000 }); chosen = "2K Original size (regex)"; break; }
    } catch (e) { /* try next */ }
  }
  if (!chosen) throw new Error("no download menu item visible; snapshot=" + (await snapText()).slice(0, 1500));
  await page.waitForTimeout(5000);
  return { step, downloadLabel: chosen, tileInfo, clickedTile, url: page.url(), title: await page.title(), snippet: (await bodyText()).slice(0, 800) };
}

// probe_prep: in current project, open prompt, attach job.inputs, fill job.promptText, Enter (video probe)
// NOTE: ingredientCount() also counts history-turn ingredient buttons, so attach
// targets are baseline-relative (measured 2026-12-10 probe: history b12 ingredient
// made the naive count reach 2 with only 1 frame attached).
if (step === "probe_prep") {
  const baselineCount = await ingredientCount();
  console.log("baseline ingredientCount (incl. history): " + baselineCount);
  const paths = job.inputs || [];
  if (paths.length) {
    console.log("add ingredients via: " + await clickSmart("Add ingredients to the prompt box"));
    await page.waitForTimeout(1500);
    try {
      await page.getByRole("button", { name: "Upload media" }).first().setInputFiles(paths, { timeout: 30000 });
    } catch (e1) {
      await page.locator('input[type="file"]').first().setInputFiles(paths, { timeout: 30000 });
    }
    try {
      const agree = page.getByRole("button", { name: "I agree" });
      if (await agree.first().isVisible()) await agree.first().click({ timeout: 8000 });
    } catch (e) { /* no dialog */ }
    await waitFor(async () => {
      const t = await bodyText();
      return paths.every((p) => t.includes(base(p))) && !t.includes("Uploading") ? true : null;
    }, 90000, 3000);
    await page.keyboard.press("Escape");
    await page.waitForTimeout(1000);
    let count = await ingredientCount();
    const wantCount = baselineCount + paths.length;
    for (const target of paths) {
      if (count >= wantCount) break;
      for (let attempt = 0; attempt < 3 && count < wantCount; attempt++) {
        try {
          const up = page.getByRole("button", { name: "Upload media" });
          if (!(await up.first().isVisible().catch(() => false))) {
            await clickSmart("Add ingredients to the prompt box");
            await page.waitForTimeout(1500);
          }
        } catch (e) { /* open */ }
        const opt = page.getByRole("option", { name: base(target) });
        await opt.first().click({ timeout: 15000 });
        await page.waitForTimeout(1500);
        try {
          const addBtn = page.getByRole("button", { name: "Add to prompt" });
          if (await addBtn.first().isVisible().catch(() => false)) {
            await addBtn.first().click({ timeout: 10000 });
            await page.waitForTimeout(2000);
          }
        } catch (e) { /* attached */ }
        const before = count;
        count = await ingredientCount();
        if (count > before) break;
      }
    }
    await page.keyboard.press("Escape");
    await page.waitForTimeout(1000);
  }
  const ingredientCountFinal = await ingredientCount();
  const box = page.getByRole("textbox", { name: "What do you want to create?" });
  await box.first().fill(job.promptText, { timeout: 20000 });
  await page.keyboard.press("Enter");
  await page.waitForTimeout(3000);
  return { step, ingredientCount: ingredientCountFinal, url: page.url(), snippet: (await bodyText()).slice(0, 2000), snap: (await snapText()).slice(0, 3000) };
}

throw new Error("unknown step: " + step);
