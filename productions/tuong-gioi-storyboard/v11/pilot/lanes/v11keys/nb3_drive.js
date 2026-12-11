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
  let quotaHandled = false;
  let quotaModel = null;
  let quotaTime = 0;
  let quotaAttempt = 0;
  let baselineTiles = -1;
  let baselineLen = 0;
  const costRes = [
    /cost(?:ing)?(?:\s+is)?\s*[:\-]?\s*([0-9][0-9,]*)\s*credits/i,
    /charg\w*\s+([0-9][0-9,]*)\s*credits/i,
    /deduct\w*\s+([0-9][0-9,]*)\s*credits/i,
    /([0-9][0-9,]*)\s*credits?\s*(?:to generate|will be deducted|per generation|for this (?:image|edit|generation))/i,
  ];
  const found = await waitFor(async () => {
    const t = await bodyText();
    if (baselineTiles < 0) {
      baselineTiles = await page.getByRole("button", { name: "Open image in editor" }).count().catch(() => 0);
      baselineLen = t.length;
    }
    if (/Free\s*(?:\(|\/)?\s*,?\s*0\s*credits/i.test(t)) freeSeen = true;
    if (!quotaHandled && Date.now() - quotaAttempt > 15000) {
      quotaAttempt = Date.now();
      try {
        const lab = job.quotaModel || "Nano Banana 2.1";
        const r = page.getByRole("radio", { name: new RegExp(lab.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")) }).first();
        if (await r.isVisible().catch(() => false)) {
          if (await r.isChecked().catch(() => false)) { quotaHandled = true; quotaModel = lab; if (!quotaTime) quotaTime = Date.now(); return null; }
          try { await r.scrollIntoViewIfNeeded({ timeout: 5000 }); } catch (e) { /* ignore */ }
          await r.click({ timeout: 10000 });
          quotaHandled = true;
          quotaModel = lab;
          quotaTime = Date.now();
          console.log("quota radio clicked: " + lab);
          await page.waitForTimeout(4000);
          return null;
        }
      } catch (e) { console.log("quota radio click failed (will retry): " + e); }
    }
    if (quotaModel && quotaTime && Date.now() - quotaTime > 75000) {
      const stopNow = await page.getByRole("button", { name: "Stop" }).first().isVisible().catch(() => false);
      if (!stopNow) return { quotaOnly: true, quotaModel, snippet: t.slice(-1200) };
    }
    const readyAt = t.slice(baselineLen).search(/Your (edited )?image is ready|generated the (edited )?image|created the image|I've generated|generated your image|created your image|image is complete|image has been generated with/i);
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
      const tileNow = await ob.count().catch(() => 0);
      if (tileNow > baselineTiles && (await ob.first().isVisible().catch(() => false)) && !stopVis2) {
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
  if (found.quotaOnly) return { step, quotaOnly: true, quotaModel: found.quotaModel, freeSeen, snippet: found.snippet, url: page.url(), title: await page.title() };
  if (found.failed) return { step, failed: true, freeSeen, snippet: found.snippet, url: page.url() };
  // if radios appeared but agent said free? still require explicit approval click policy for images:
  // NB3 free edits in v5nb3 generated with NO approve click. If radios are showing, handled above as reject.
  return { step, ready: true, freeSeen, quotaModel, snippet: found.snippet, url: page.url(), title: await page.title() };
}

if (step === "download_gen") {
  if (job.projectUrl) { await page.goto(job.projectUrl, { timeout: 90000 }); await page.waitForTimeout(4000); }
  await page.waitForTimeout(2000);
  let tileInfo = "";
  let clickedTile = false;
  try {
    const ob = page.getByRole("button", { name: "Open image in editor" });
    let idx = job.tileIndex || 0;
    const tileCount = await ob.count().catch(() => 0);
    if (idx < 0) idx = tileCount + idx;
    if (idx < 0) idx = 0;
    console.log("tiles=" + tileCount + " chosen idx=" + idx);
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
      const it = page.getByRole("menuitem", { name: /Original size|Upscaled/ });
      return (await it.first().isVisible().catch(() => false)) ? true : null;
    }, 30000, 1500);
  } catch (e) { console.log("download menu wait failed: " + e); }
  await page.waitForTimeout(1000);
  let chosen = null;
  for (const lab of ["2K Original size (2K)", "2K Original size", "2K Upscaled", "1K Original size (1K)", "1K Original size"]) {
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

// goto_home: navigate to /u/1 home (for balance reads)
if (step === "goto_home") {
  await page.goto("https://flow.google.com/u/1/", { timeout: 60000 });
  await page.waitForTimeout(4000);
  return { step, url: page.url(), title: await page.title() };
}

// followup: same-chat edit. Optionally reopen job.projectUrl, fill prompt, Enter. No new project, no new inputs.
if (step === "followup") {
  if (job.projectUrl) {
    await page.goto(job.projectUrl, { timeout: 60000 });
    await page.waitForTimeout(4000);
  }
  await waitFor(async () => {
    const loc = page.getByRole("textbox", { name: "What do you want to create?" });
    return (await loc.first().isVisible().catch(() => false)) ? true : null;
  }, 60000, 2000);
  const box = page.getByRole("textbox", { name: "What do you want to create?" });
  await box.first().fill(job.promptText, { timeout: 20000 });
  await page.keyboard.press("Enter");
  await page.waitForTimeout(3000);
  return { step, url: page.url(), title: await page.title(), snippet: (await bodyText()).slice(0, 1500) };
}

// probe_attach: NEW project (or job.projectUrl if set), upload job.inputs, attach them one by one in order. Never fills a prompt, never submits (no generation).
if (step === "probe_attach") {
  if (job.projectUrl) {
    await page.goto(job.projectUrl, { timeout: 60000 });
    await page.waitForTimeout(4000);
  } else {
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
  for (const nm of ["New project", "+"]) {
    try {
      const loc = page.getByRole("button", { name: nm });
      if (await loc.first().isVisible()) { await loc.first().click({ timeout: 10000 }); started = true; break; }
    } catch (e) { /* try next */ }
  }
  if (!started) throw new Error("could not start new project");
  }
  await waitFor(async () => {
    const loc = page.getByRole("textbox", { name: "What do you want to create?" });
    return (await loc.first().isVisible().catch(() => false)) ? true : null;
  }, 60000, 2000);
  const paths = job.inputs || [];
  const results = [];
  let count = await ingredientCount();
  if (paths.length) {
    console.log("add ingredients via: " + await clickSmart("Add ingredients to the prompt box"));
    await page.waitForTimeout(1500);
    try {
      await page.getByRole("button", { name: "Upload media" }).first().setInputFiles(paths, { timeout: 60000 });
    } catch (e1) {
      console.log("setInputFiles on Upload media button failed: " + String(e1).slice(0, 200));
      await page.locator('input[type="file"]').first().setInputFiles(paths, { timeout: 60000 });
    }
    try {
      const agree = page.getByRole("button", { name: "I agree" });
      if (await agree.first().isVisible()) await agree.first().click({ timeout: 8000 });
    } catch (e) { /* no dialog */ }
    await waitFor(async () => {
      const t = await bodyText();
      return paths.every((p) => t.includes(base(p))) && !t.includes("Uploading") ? true : null;
    }, 120000, 3000);
    await page.keyboard.press("Escape");
    await page.waitForTimeout(1000);
    count = await ingredientCount();
    results.push({ target: "(upload batch done)", before: 0, after: count, status: "uploaded" });
    let failed = false;
    for (const target of paths) {
      if (failed) break;
      const name = base(target);
      const before = count;
      let status = "not_tried", detail = "";
      for (let attempt = 0; attempt < 3 && status !== "attached"; attempt++) {
        try {
          const up = page.getByRole("button", { name: "Upload media" });
          if (!(await up.first().isVisible().catch(() => false))) {
            await clickSmart("Add ingredients to the prompt box");
            await page.waitForTimeout(1500);
          }
        } catch (e) { /* picker may already be open */ }
        try {
          const opt = page.getByRole("option", { name });
          await opt.first().click({ timeout: 12000 });
          status = "clicked_option";
        } catch (e) { detail = String(e).slice(0, 300); status = "option_click_failed"; break; }
        await page.waitForTimeout(1500);
        try {
          const addBtn = page.getByRole("button", { name: "Add to prompt" });
          if (await addBtn.first().isVisible().catch(() => false)) {
            await addBtn.first().click({ timeout: 10000 });
            await page.waitForTimeout(2000);
          }
        } catch (e) { /* already attached */ }
        count = await ingredientCount();
        if (count > before) status = "attached";
      }
      const body = await bodyText();
      const mm = body.match(/maximum[^.\n]{0,160}|too many[^.\n]{0,160}|limit[^.\n]{0,120}/i);
      results.push({ target: name, before, after: count, status, detail, maxSnippet: mm ? mm[0].slice(0, 250) : null });
      if (status !== "attached") failed = true;
    }
    await page.keyboard.press("Escape");
    await page.waitForTimeout(1000);
  }
  return { step, results, ingredientCount: await ingredientCount(), url: page.url(), title: await page.title(), snap: (await snapText()).slice(0, 5000), snippet: (await bodyText()).slice(0, 2500) };
}

// editor_info: open a tile (default latest, tileIndex -1) in the editor and report upscale/download/credit affordances. Clicks nothing else.
if (step === "editor_info") {
  if (job.projectUrl) {
    await page.goto(job.projectUrl, { timeout: 60000 });
    await page.waitForTimeout(4000);
  }
  const ob = page.getByRole("button", { name: "Open image in editor" });
  let idx = (job.tileIndex === undefined ? -1 : job.tileIndex);
  const tileCount = await ob.count().catch(() => 0);
  if (idx < 0) idx = tileCount + idx;
  if (idx < 0) idx = 0;
  await ob.nth(idx).click({ timeout: 15000 });
  await waitFor(async () => page.url().includes("/edit/") ? page.url() : null, 60000, 2000);
  await page.waitForTimeout(3000);
  const buttons = await page.evaluate(() => Array.from(document.querySelectorAll("button")).map((b) => ((b.getAttribute("aria-label") || "") + " " + (b.innerText || "")).trim()).filter((x) => x).slice(0, 120));
  const body = await bodyText();
  const hits = body.split("\n").map((s) => s.trim()).filter((s) => /upscale|4k|2k|4×|2×|download|credit|free/i.test(s)).slice(0, 60);
  return { step, tileCount, idx, url: page.url(), buttons, hits, snippet: body.slice(0, 2500) };
}

// download_menu_info: open editor tile, click Download media, list menu items. Clicks no size.
if (step === "download_menu_info") {
  if (job.projectUrl) {
    await page.goto(job.projectUrl, { timeout: 60000 });
    await page.waitForTimeout(4000);
  }
  const ob = page.getByRole("button", { name: "Open image in editor" });
  let idx = (job.tileIndex === undefined ? -1 : job.tileIndex);
  const tileCount = await ob.count().catch(() => 0);
  if (idx < 0) idx = tileCount + idx;
  if (idx < 0) idx = 0;
  await ob.nth(idx).click({ timeout: 15000 });
  await waitFor(async () => page.url().includes("/edit/") ? page.url() : null, 60000, 2000);
  await page.waitForTimeout(2500);
  await page.getByRole("button", { name: "Download media" }).first().click({ timeout: 15000 });
  await page.waitForTimeout(2500);
  const items = await page.evaluate(() => Array.from(document.querySelectorAll("button,[role=menuitem],[role=option]")).map((b) => ((b.getAttribute("aria-label") || "") + " " + (b.innerText || "")).trim()).filter((x) => x).slice(0, 120));
  const body = await bodyText();
  const hits = body.split("\n").map((s) => s.trim()).filter((s) => /upscale|4k|2k|original size|download/i.test(s) && s.length < 200).slice(0, 40);
  return { step, tileCount, idx, url: page.url(), items, hits };
}

// edit_menu_info: open editor tile, click the Edit tool button, list resulting buttons. Clicks no tool action.
if (step === "edit_menu_info") {
  if (job.projectUrl) {
    await page.goto(job.projectUrl, { timeout: 60000 });
    await page.waitForTimeout(4000);
  }
  const ob = page.getByRole("button", { name: "Open image in editor" });
  let idx = (job.tileIndex === undefined ? -1 : job.tileIndex);
  const tileCount = await ob.count().catch(() => 0);
  if (idx < 0) idx = tileCount + idx;
  if (idx < 0) idx = 0;
  await ob.nth(idx).click({ timeout: 15000 });
  await waitFor(async () => page.url().includes("/edit/") ? page.url() : null, 60000, 2000);
  await page.waitForTimeout(2500);
  const clicked = await clickSmart("Edit");
  await page.waitForTimeout(3000);
  const buttons = await page.evaluate(() => Array.from(document.querySelectorAll("button")).map((b) => ((b.getAttribute("aria-label") || "") + " " + (b.innerText || "")).trim()).filter((x) => x).slice(0, 150));
  const body = await bodyText();
  const hits = body.split("\n").map((s) => s.trim()).filter((s) => /upscale|4k|2k|enhance|credit|free/i.test(s) && s.length < 200).slice(0, 40);
  return { step, clicked, tileCount, idx, url: page.url(), buttons, hits, snippet: body.slice(0, 1500) };
}

// download_4k: open editor tile, Download media -> click "4K Upscaled" menu item. If a cost/Approve dialog appears, click Reject and report. Does not resize (python side handles the downloaded file).
if (step === "download_4k") {
  if (job.projectUrl) {
    await page.goto(job.projectUrl, { timeout: 60000 });
    await page.waitForTimeout(4000);
  }
  const ob = page.getByRole("button", { name: "Open image in editor" });
  let idx = (job.tileIndex === undefined ? -1 : job.tileIndex);
  const tileCount = await ob.count().catch(() => 0);
  if (idx < 0) idx = tileCount + idx;
  if (idx < 0) idx = 0;
  await ob.nth(idx).click({ timeout: 15000 });
  await waitFor(async () => page.url().includes("/edit/") ? page.url() : null, 60000, 2000);
  await page.waitForTimeout(2500);
  await page.getByRole("button", { name: "Download media" }).first().click({ timeout: 15000 });
  await page.waitForTimeout(2500);
  let clickedItem = null;
  const menuOpen = async () => page.evaluate(() => {
    const els = Array.from(document.querySelectorAll("button,[role=menuitem],[role=option]"));
    return els.some((x) => /4K/.test(x.innerText || "") && x.offsetParent !== null);
  });
  const attempts = [];
  try { await page.getByRole("menuitem", { name: /4K/ }).first().click({ timeout: 8000, force: true }); attempts.push("menuitem_force"); } catch (e) { attempts.push("menuitem_fail"); }
  await page.waitForTimeout(3000);
  if (await menuOpen()) {
    try { await page.getByRole("button", { name: /4K/ }).first().click({ timeout: 8000, force: true }); attempts.push("button_force"); } catch (e) { attempts.push("button_fail"); }
    await page.waitForTimeout(3000);
  }
  if (await menuOpen()) {
    try {
      const str = await snapText();
      const m = str.match(/4K[^-\n]{0,60}?\[ref=(e[0-9]+)/);
      if (m) { await ref(m[1]).click({ timeout: 8000 }); attempts.push("ref:" + m[1]); } else attempts.push("ref_nomatch");
    } catch (e) { attempts.push("ref_fail"); }
    await page.waitForTimeout(3000);
  }
  if (await menuOpen()) {
    try {
      const active = await page.evaluate(() => { const a = document.activeElement; return a ? ((a.getAttribute("aria-label") || "") + " " + (a.innerText || "")).slice(0, 120) : ""; }).catch(() => "");
      attempts.push("active:" + String(active).slice(0, 60));
      if (/2K/.test(String(active)) && /4K/.test(String(active))) { await page.keyboard.press("ArrowDown"); await page.keyboard.press("ArrowDown"); }
      else if (/2K/.test(String(active))) { await page.keyboard.press("ArrowDown"); }
      else if (!/4K/.test(String(active))) { await page.keyboard.press("ArrowDown"); await page.keyboard.press("ArrowDown"); }
      await page.waitForTimeout(600);
      await page.keyboard.press("Enter");
      attempts.push("keyboard_enter");
    } catch (e) { attempts.push("keyboard_fail"); }
    await page.waitForTimeout(3000);
  }
  if (await menuOpen()) {
    const ok = await page.evaluate(() => {
      const els = Array.from(document.querySelectorAll("button,[role=menuitem],[role=option]"));
      const el = els.find((x) => /4K/.test(x.innerText || "") && x.offsetParent !== null);
      if (!el) return false;
      el.scrollIntoView({ block: "center" });
      for (const t of ["pointerdown", "mousedown", "pointerup", "mouseup", "click"]) {
        try { el.dispatchEvent(new MouseEvent(t, { bubbles: true, cancelable: true, view: window })); } catch (e) { /* next */ }
      }
      el.click();
      return true;
    });
    attempts.push(ok ? "evaluate_events" : "evaluate_none");
    await page.waitForTimeout(3000);
  }
  clickedItem = attempts.join(",") + (await menuOpen() ? " MENU_STILL_OPEN" : " menu_closed");
  await page.waitForTimeout(8000);
  const body = await bodyText();
  const hits = body.split("\n").map((s) => s.trim()).filter((s) => /credit|free|upscal|approve|reject|confirm/i.test(s) && s.length < 220).slice(0, 30);
  let rejected = null;
  const s = await snapText();
  if (/- radio "Approve"/.test(s) || (body.includes("Approve") && body.includes("Reject")) || /([1-9][0-9,]*)\s*credits/i.test(body)) {
    try { await page.getByRole("radio", { name: "Reject" }).first().click({ timeout: 8000 }); rejected = "role:radio"; }
    catch (e) { rejected = "NOT_CLICKED:" + String(e).slice(0, 200); }
    await page.waitForTimeout(2000);
  }
  const buttons = await page.evaluate(() => Array.from(document.querySelectorAll("button")).map((b) => ((b.getAttribute("aria-label") || "") + " " + (b.innerText || "")).trim()).filter((x) => x).slice(0, 80));
  return { step, clickedItem, rejected, tileCount, idx, url: page.url(), hits, buttons, snippet: body.slice(0, 2000) };
}

if (step === "quota_choose") {
  await page.goto(job.projectUrl, { timeout: 90000 });
  await page.waitForTimeout(7000);
  const lab = job.quotaModel || "Nano Banana 2.1";
  const r = page.getByRole("radio", { name: new RegExp(lab.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")) }).first();
  await r.click({ timeout: 15000 });
  await page.waitForTimeout(6000);
  const s = await snapText();
  const t = await bodyText();
  return { step, quotaModel: lab, url: page.url(), snapTail: s.slice(-2500), textTail: t.slice(-1800) };
}

if (step === "quota_snapshot") {
  await page.goto(job.projectUrl, { timeout: 90000 });
  await page.waitForTimeout(7000);
  const s = await snapText();
  const t = await bodyText();
  return { step, url: page.url(), title: await page.title(), snap: s.slice(0, 14000), text: t.slice(-3500) };
}

throw new Error("unknown step: " + step);
