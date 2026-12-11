// flow_drive.js - in-page steps for the Flow driver (runs/tools/flow_run.py).
// Executed stepwise via: browse execute --tab <id> --file flow_drive.js --timeoutMs <n>
// Each run reads the job (+ step params) from flow_job.json in the browse file
// root (C:/Users/tukum/AppData/Local/Temp) and returns a JSON-ish result object.
// Steps: "balance" | "prepare" | "confirm" | "download".
// Facts (measured 2026-12-09, brief v5pool + dry-run probe): in a project the
// "Account details" header button opens an "Account settings" dialog showing
// "<n> AI credits" (not "Google Flow credits"); on the account home the same
// dialog opens from the header avatar (.header-user-button). "Close account
// panel" dismisses the overlay that blocks other clicks. "Add ingredients to
// the prompt box" then setInputFiles on "Upload media" with both PNGs ("I
// agree" rights dialog possible); uploads list as options "<name> Image" and
// attach via option click (+ "Add to prompt" button when previewed) - they do
// not auto-attach as two button "Ingredient" entries in this UI. Prompt
// textbox "What do you want to create?" + Enter makes
// the agent reply with radios "Approve" / "Always approve in project" /
// "Reject"; done shows button "Open video in editor", then "Download media"
// with menu items "360p Original size" / "720p Upscaled" / "270p Animated GIF".
// Never click "Always approve in project".

const job = JSON.parse(await files.read("flow_job.json", "utf8"));
const step = job.step || "balance";

async function bodyText() {
  try { return await page.locator("body").innerText(); } catch (e) { return ""; }
}
async function snapText() {
  // within:"body": the default snapshot auto-scopes to <main> or the open
  // modal (the asset picker), which hides the prompt-box Ingredient buttons
  // and the radios. Measured 2026-12-09 in the dry-run probe.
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
  // "- button \"Ingredient\"" (prompt box) / "Image ingredient" (after submit).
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
async function clickButton(name, timeoutMs) {
  const loc = page.getByRole("button", { name });
  await loc.first().click({ timeout: timeoutMs || 15000 });
}
// Role-click can fail when the element's click point is covered (e.g. the
// "Add ingredients" button sits under the virtual-scroll container at the
// window edge; measured 2026-12-09). Fall back to the snapshot-ref click
// (which worked via the CLI), then to an in-page click after scrolling the
// button into view.
async function clickSmart(name) {
  try {
    await page.getByRole("button", { name }).first().click({ timeout: 10000 });
    return "role";
  } catch (e1) {
    console.log("role click failed for " + name + ": " + String(e1).slice(0, 200));
  }
  try {
    const str = await snapText();
    const m = str.match(new RegExp(name.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + '"[^\\n]{0,40}\\[ref=(e\\d+)'));
    if (m) { await ref(m[1]).click({ timeout: 10000 }); return "ref:" + m[1]; }
  } catch (e2) {
    console.log("ref click failed for " + name + ": " + String(e2).slice(0, 200));
  }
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

// ---- step: balance -------------------------------------------------------
// Measured 2026-12-09 (dry-run probe): there is no "Account details" button on
// the account home. The header avatar (.header-user-button, wrapping the
// "Google Account: ..." button) opens an "Account settings" dialog whose
// credit link reads "<n> AI credits" (e.g. "36 AI credits"), with a
// "Close account panel" button. The brief's morning facts described an older
// label ("<n> Google Flow credits"); handle both, trying "Account details"
// first in case that UI returns.
if (step === "balance") {
  // Dismiss any open overlay first (asset picker / menus cover the header
  // buttons in a project page; measured 2026-12-09).
  await page.keyboard.press("Escape");
  await page.waitForTimeout(800);
  let openedVia = null;
  try {
    await page.getByRole("button", { name: "Account details" }).first().click({ timeout: 6000 });
    openedVia = "Account details button";
  } catch (e1) {
    console.log("no Account details button (" + e1 + "); clicking header avatar");
    await page.locator(".header-user-button").first().click({ timeout: 15000 });
    openedVia = "header avatar";
  }
  await page.waitForTimeout(2000);
  const text = await bodyText();
  const m = text.match(/([0-9][0-9,]*)\s*(?:Google Flow credits|AI credits)/);
  const balance = m ? parseInt(m[1].replace(/,/g, ""), 10) : null;
  let closed = false;
  try {
    await page.getByRole("button", { name: "Close account panel" }).first().click({ timeout: 8000 });
    closed = true;
    await page.waitForTimeout(1000);
  } catch (e) {
    console.log("Close account panel not clickable: " + e);
    await page.keyboard.press("Escape");
  }
  return {
    step, balance, closed, openedVia,
    snippet: balance == null ? text.slice(0, 800) : text.slice(Math.max(0, m.index - 60), m.index + 80),
    url: page.url(), title: await page.title(),
  };
}

// ---- step: caps_probe (v10pveo: read-only UI capability dump) --------
// Returns visible body text, snapshot (body scope), and all button/menu/
// option/combobox labels. Spends nothing; never clicks submit/approve.
if (step === "caps_probe") {
  await page.waitForTimeout(1500);
  const text = await bodyText();
  const snap = await snapText();
  const controls = await page.evaluate(() => {
    const out = [];
    const els = Array.from(document.querySelectorAll("button, [role=button], [role=menuitem], [role=option], [role=combobox], [role=radio], select, a"));
    for (const el of els) {
      const label = ((el.getAttribute("aria-label") || "") + " | " + (el.innerText || el.textContent || "")).trim().replace(/\s+/g, " ").slice(0, 300);
      if (!label || label === "|") continue;
      const r = el.getBoundingClientRect();
      out.push({ tag: el.tagName, role: el.getAttribute("role") || "", label, visible: r.width > 0 && r.height > 0, x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height) });
    }
    return out.slice(0, 400);
  });
  return {
    step, url: page.url(), title: await page.title(),
    bodyText: text.slice(0, 12000),
    snapshot: snap.slice(0, 16000),
    controls,
  };
}

// ---- step: prepare (new project, upload both frames, fill prompt) -----
if (step === "prepare") {
  // New project: the "+" / "New project" button on the account home.
  let started = false;
  for (const name of ["New project", "+"]) {
    try {
      const loc = page.getByRole("button", { name });
      if (await loc.first().isVisible()) { await loc.first().click({ timeout: 10000 }); started = true; break; }
    } catch (e) { /* try next */ }
  }
  console.log("new project clicked: " + started);
  // Wait for the project page prompt box (navigation takes a few seconds).
  await waitFor(async () => {
    const loc = page.getByRole("textbox", { name: "What do you want to create?" });
    return (await loc.first().isVisible().catch(() => false)) ? true : null;
  }, 60000, 2000);

  // v10pveo: select model in Agent settings -> Video defaults (Flow model
  // selector). Measured 2026-12-11 on /u/0: radiogroup "Model" offers
  // "Omni 1.2 Flash" + "Veo 3.1 - Lite" (no Fast on Work). The hidden radio
  // input needs a click on its <label class=radio-option> text chain.
  // If job.modelName's label is absent, return NOT_OFFERED without submitting.
  let modelSelected = null;
  let modelLabels = [];
  if (job.modelName) {
    try {
      await page.getByRole("button", { name: "Agent settings" }).first().click({ timeout: 15000 });
      await page.waitForTimeout(1500);
      await page.getByRole("button", { name: /Video defaults/ }).first().click({ timeout: 15000 });
      await page.waitForTimeout(1500);
      const sel = await page.evaluate((model) => {
        const labels = Array.from(document.querySelectorAll("label.radio-option, .radio-option"));
        const texts = labels.map((e) => (e.innerText || "").trim());
        const target = labels.find((e) => {
          const tt = (e.innerText || "").trim();
          return tt.includes("Veo 3.1") && tt.toLowerCase().includes(model.toLowerCase());
        });
        if (!target) return { found: false, texts };
        const inner = target.querySelector(".radio-option-label") || target;
        inner.click();
        target.click();
        const input = target.querySelector("input[type=radio]");
        return { found: true, texts, checkedAfterClick: input ? !!input.checked : null };
      }, job.modelName);
      modelLabels = sel.texts || [];
      console.log("video defaults labels: " + JSON.stringify(modelLabels) + " found=" + sel.found);
      if (!sel.found) {
        // v10pveo measured 2026-12-11: Video defaults radiogroup on BOTH
        // /u/0 and /u/1 offers only Omni 1.2 Flash + Veo 3.1 - Lite (no Fast).
        // Agent settings text says the agent can be asked for other options;
        // continue via prompt and let confirm_probe gate on the live quote.
        modelSelected = "NOT_OFFERED_IN_SELECTOR_CONTINUE_VIA_PROMPT";
        for (let bi = 0; bi < 3; bi++) {
          const bx = page.getByRole("textbox", { name: "What do you want to create?" });
          if (await bx.first().isVisible().catch(() => false)) break;
          await page.getByRole("button", { name: "Back" }).first().click({ timeout: 10000 }).catch(() => {});
          await page.waitForTimeout(1200);
        }
      } else {
      await page.waitForTimeout(1000);
      const snapAfter = await snapText();
      const checkRe = new RegExp('radio "Veo 3\\.1[^"]*' + job.modelName + '"[^\\n]*checked');
      modelSelected = checkRe.test(snapAfter) ? ("Veo 3.1 - " + job.modelName) : "CLICKED_UNVERIFIED";
      // Video defaults -> Back -> Agent settings -> Back -> session prompt box.
      for (let bi = 0; bi < 3; bi++) {
        const bx = page.getByRole("textbox", { name: "What do you want to create?" });
        if (await bx.first().isVisible().catch(() => false)) break;
        await page.getByRole("button", { name: "Back" }).first().click({ timeout: 10000 }).catch(() => {});
        await page.waitForTimeout(1200);
      }
      }
    } catch (e) {
      modelSelected = "SELECT_ERROR:" + String(e).slice(0, 200);
      console.log("model select failed: " + String(e).slice(0, 300));
      await page.keyboard.press("Escape").catch(() => {});
    }
    await waitFor(async () => {
      const loc = page.getByRole("textbox", { name: "What do you want to create?" });
      return (await loc.first().isVisible().catch(() => false)) ? true : null;
    }, 60000, 2000);
  }

  console.log("add ingredients via: " + await clickSmart("Add ingredients to the prompt box"));
  await page.waitForTimeout(1500);

  // v5ab --no-end: start frame only (one ingredient, no end frame).
  const paths = job.noEnd ? [job.startTemp] : [job.startTemp, job.endTemp];
  const want = paths.length;
  let uploaded = false;
  try {
    await page.getByRole("button", { name: "Upload media" }).first().setInputFiles(paths, { timeout: 30000 });
    uploaded = true;
  } catch (e1) {
    console.log("setInputFiles on Upload media button failed: " + e1 + "; trying file input");
    await page.locator('input[type="file"]').first().setInputFiles(paths, { timeout: 30000 });
    uploaded = true;
  }

  // Rights dialog, if it shows.
  try {
    const agree = page.getByRole("button", { name: "I agree" });
    if (await agree.first().isVisible()) {
      await agree.first().click({ timeout: 8000 });
      console.log("clicked I agree");
    }
  } catch (e) { /* no dialog */ }

  // Wait for uploads to finish (asset list shows both basenames, no
  // "Uploading" rows), then attach them one by one. Measured 2026-12-09:
  // uploads do NOT auto-attach in this UI - each asset is a listbox
  // option "<basename> Image"; clicking the option previews it (first
  // file) or attaches immediately (second file), and a button
  // "Add to prompt" confirms a previewed selection. Attach start first,
  // then end, verifying the prompt-box Ingredient count after each.
  const base = (p) => p.split("/").pop().split("\\").pop();
  await waitFor(async () => {
    const t = await bodyText();
    return (t.includes(base(job.startTemp)) &&
            (job.noEnd || t.includes(base(job.endTemp))) &&
            !t.includes("Uploading")) ? true : null;
  }, 90000, 3000);

  let count = await ingredientCount();
  for (const target of paths) {
    if (count >= want) break;
    for (let attempt = 0; attempt < 3 && count < want; attempt++) {
      // (Re)open the asset picker if it closed after the previous attach.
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
      // If a preview selection needs confirming, click "Add to prompt".
      try {
        const addBtn = page.getByRole("button", { name: "Add to prompt" });
        if (await addBtn.first().isVisible().catch(() => false)) {
          await addBtn.first().click({ timeout: 10000 });
          await page.waitForTimeout(2000);
        }
      } catch (e) { /* already attached by the option click */ }
      const before = count;
      count = await ingredientCount();
      console.log("attach " + base(target) + " attempt " + attempt +
                  ": ingredients " + before + " -> " + count);
      if (count > before) break;
    }
    count = await ingredientCount();
  }
  await page.keyboard.press("Escape");
  await page.waitForTimeout(1000);
  const ingredientCountFinal = await ingredientCount();

  const box = page.getByRole("textbox", { name: "What do you want to create?" });
  await box.first().fill(job.promptText, { timeout: 20000 });
  await page.keyboard.press("Enter");
  await page.waitForTimeout(3000);
  return {
    step, uploaded, modelSelected, modelLabels, ingredientCount: ingredientCountFinal,
    url: page.url(), title: await page.title(),
    snippet: (await bodyText()).slice(0, 1200),
  };
}

// ---- step: confirm (Approve for real runs, Reject for --dry-run) -------
if (step === "confirm") {
  const label = job.dryRun ? "Reject" : "Approve";
  if (label === "Always approve in project") throw new Error("refusing Always approve");
  // Wait for the agent's confirmation offering the radios to appear.
  const text = await waitFor(async () => {
    const t = await bodyText();
    return (t.includes("Approve") && t.includes("Reject")) ? t : null;
  }, job.confirmTimeoutMs || 120000, 3000);
  const idx = text.indexOf("Approve");
  const confirmation = text.slice(Math.max(0, idx - 200), idx + 600);

  // Click the radio by its ref from a fresh snapshot when possible.
  // Snapshot lines look like: - radio "Reject" [ref=e106 unchecked]
  let clicked = null;
  try {
    const str = await snapText();
    const m = str.match(new RegExp(label + '"[^\\n]{0,40}\\[ref=(e\\d+)'));
    if (m) { await ref(m[1]).click({ timeout: 10000 }); clicked = "ref:" + m[1]; }
  } catch (e) { console.log("ref click failed: " + e); }
  if (!clicked) {
    await page.getByRole("radio", { name: label }).first().click({ timeout: 15000 });
    clicked = "role:radio";
  }
  await page.waitForTimeout(2500);
  return {
    step, clickedRadio: label, via: clicked, confirmation,
    url: page.url(), title: await page.title(),
    snippet: (await bodyText()).slice(0, 800),
  };
}

// ---- step: confirm_probe (v7flow: wait for radios, do NOT click) ------
if (step === "confirm_probe") {
  const text = await waitFor(async () => {
    const t = await bodyText();
    return (t.includes("Approve") && t.includes("Reject")) ? t : null;
  }, job.confirmTimeoutMs || 180000, 3000);
  const idx = text.indexOf("Approve");
  const confirmation = text.slice(Math.max(0, idx - 600), idx + 800);
  const credIdx = text.lastIndexOf("credits");
  return {
    step, confirmation,
    creditSnippet: credIdx >= 0 ? text.slice(Math.max(0, credIdx - 300), credIdx + 120) : "",
    tail: text.slice(-2500),
    url: page.url(), title: await page.title(),
  };
}

// ---- step: confirm_decide (v7flow: click Approve/Reject chosen by caller)
if (step === "confirm_decide") {
  const label = job.decision;
  if (label !== "Approve" && label !== "Reject") throw new Error("refusing decision: " + label);
  let clicked = null;
  try {
    const str = await snapText();
    const m = str.match(new RegExp(label + '"[^\\n]{0,40}\\[ref=(e\\d+)'));
    if (m) { await ref(m[1]).click({ timeout: 10000 }); clicked = "ref:" + m[1]; }
  } catch (e) { console.log("ref click failed: " + e); }
  if (!clicked) {
    await page.getByRole("radio", { name: label }).first().click({ timeout: 15000 });
    clicked = "role:radio";
  }
  await page.waitForTimeout(2500);
  return {
    step, clickedRadio: label, via: clicked,
    url: page.url(), title: await page.title(),
    snippet: (await bodyText()).slice(0, 800),
  };
}

// ---- step: download (wait for editor button, pick menu item) -----------
// Fast FLOW_DELETED detection (v5flowday fix, 2026-12-09): the "Video has
// been deleted" warning lives on the PROJECT page chat, not on the /edit/
// page the driver lands on. Deleted clips (b03 classroom rows) reached the
// editor with "Download media" disabled and no <video>, so the enabled-wait
// burned the full 300 s timeout and the old check never saw the warning.
// Fix: also check snapshot text, and while stuck on a not-ready /edit/ page
// periodically peek at the project page (every ~30 s), then return.
async function isDeleted() {
  // Visible text only: snapText() (accessibility tree) contains hidden
  // placeholder nodes matching this phrase while a clip is still rendering,
  // which false-flagged ready clips as FLOW_DELETED (v5flowday, f15 proof:
  // project page innerText had no warning and the clip sat ready at 100%).
  return /Video has been deleted/.test(await bodyText());
}
if (step === "download") {
  // Persistence guard (f23 proof, 2026-12-09): the deleted warning can flash
  // in visible text while a clip is still rendering (f23 peeked "deleted" at
  // ~30 s, then rendered fine to 100%). Real deletions (b03 rows) show the
  // warning permanently. Require 3 consecutive sightings (~15 s of polls)
  // in wait 1 and 2 consecutive peeks (~60 s apart) in wait 2.
  let delStreak1 = 0;
  await waitFor(async () => {
    if (await isDeleted()) {
      delStreak1++;
      if (delStreak1 >= 3) throw new Error("FLOW_DELETED: Video has been deleted (filter); credits refunded");
    } else delStreak1 = 0;
    const loc = page.getByRole("button", { name: "Open video in editor" });
    return (await loc.first().isVisible().catch(() => false)) ? true : null;
  }, job.downloadTimeoutMs || 240000, 5000);
  await page.getByRole("button", { name: "Open video in editor" }).first().click({ timeout: 20000 });
  await page.waitForTimeout(3000);
  // "Open video in editor" shows while the clip is still rendering; "Download
  // media" stays disabled until it finishes (measured 2026-12-09 pilot f20).
  // For filter-deleted clips it stays disabled forever: peek at the project
  // page every ~30 s so FLOW_DELETED fires in ~1 min, not 300 s.
  let lastProjCheck = 0;
  let delPeeks = 0;
  await waitFor(async () => {
    const b = page.getByRole("button", { name: "Download media" }).first();
    if ((await b.isVisible().catch(() => false)) && (await b.isEnabled().catch(() => false))) return true;
    if (page.url().includes("/edit/") && Date.now() - lastProjCheck > 30000) {
      lastProjCheck = Date.now();
      const editUrl = page.url();
      const projUrl = editUrl.split("/edit/")[0];
      await page.goto(projUrl, { timeout: 60000 }).catch(() => {});
      await page.waitForTimeout(3000);
      const del = await isDeleted();
      await page.goto(editUrl, { timeout: 60000 }).catch(() => {});
      await page.waitForTimeout(3000);
      delPeeks = del ? delPeeks + 1 : 0;
      if (delPeeks >= 2) throw new Error("FLOW_DELETED: Video has been deleted (filter); credits refunded");
    } else if (await isDeleted()) {
      // On the project page (not /edit/): single sightings are not proof.
      if (++delPeeks >= 6) throw new Error("FLOW_DELETED: Video has been deleted (filter); credits refunded");
    }
    return null;
  }, job.downloadTimeoutMs || 240000, 5000);
  await clickButton("Download media", 20000);
  await page.waitForTimeout(2500);

  const labels = job.downloadLabels || ["360p Original size"];
  let chosen = null;
  for (const lab of labels) {
    try {
      const item = page.getByRole("menuitem", { name: lab });
      if (await item.first().isVisible()) { await item.first().click({ timeout: 10000 }); chosen = lab; break; }
    } catch (e) { /* try next */ }
    try {
      const t = page.getByText(lab, { exact: true });
      if (await t.first().isVisible()) { await t.first().click({ timeout: 10000 }); chosen = lab; break; }
    } catch (e) { /* try next */ }
  }
  if (!chosen) {
    throw new Error("no download menu item visible; labels=" + labels.join("|") +
      "; snapshot=" + (await snapText()).slice(0, 1000));
  }
  await page.waitForTimeout(5000);
  return {
    step, downloadLabel: chosen,
    url: page.url(), title: await page.title(),
    snippet: (await bodyText()).slice(0, 800),
  };
}

// ---- step: edit_prepare (v5nb3: NB3 image edit, ONE ingredient) --------
// Measured 2026-12-09 (brief v5nb3): New project -> "Add ingredients" ->
// setInputFiles on "Upload media" (single panels/ink/<beat>.png copy named
// flow_<beat>.png) -> optional "I agree" -> wait ~12 s -> Escape; upload does
// NOT auto-attach: reopen picker, click option "<name> Image", then
// "Add to prompt" if present; one button "Ingredient" in the prompt box.
if (step === "edit_prepare") {
  let started = false;
  for (const name of ["New project", "+"]) {
    try {
      const loc = page.getByRole("button", { name });
      if (await loc.first().isVisible()) { await loc.first().click({ timeout: 10000 }); started = true; break; }
    } catch (e) { /* try next */ }
  }
  console.log("new project clicked: " + started);
  await waitFor(async () => {
    const loc = page.getByRole("textbox", { name: "What do you want to create?" });
    return (await loc.first().isVisible().catch(() => false)) ? true : null;
  }, 60000, 2000);

  console.log("add ingredients via: " + await clickSmart("Add ingredients to the prompt box"));
  await page.waitForTimeout(1500);
  let uploaded = false;
  try {
    await page.getByRole("button", { name: "Upload media" }).first().setInputFiles([job.sourceTemp], { timeout: 30000 });
    uploaded = true;
  } catch (e1) {
    console.log("setInputFiles on Upload media button failed: " + e1 + "; trying file input");
    await page.locator('input[type="file"]').first().setInputFiles([job.sourceTemp], { timeout: 30000 });
    uploaded = true;
  }
  try {
    const agree = page.getByRole("button", { name: "I agree" });
    if (await agree.first().isVisible()) {
      await agree.first().click({ timeout: 8000 });
      console.log("clicked I agree");
    }
  } catch (e) { /* no dialog */ }

  const base = (p) => p.split("/").pop().split("\\").pop();
  const t0 = Date.now();
  await waitFor(async () => {
    const t = await bodyText();
    return (t.includes(base(job.sourceTemp)) && !t.includes("Uploading")) ? true : null;
  }, 90000, 3000);
  const waitedMs = Date.now() - t0;
  if (waitedMs < 12000) await page.waitForTimeout(12000 - waitedMs);
  await page.keyboard.press("Escape");
  await page.waitForTimeout(1000);

  let count = await ingredientCount();
  for (let attempt = 0; attempt < 3 && count < 1; attempt++) {
    try {
      const up = page.getByRole("button", { name: "Upload media" });
      if (!(await up.first().isVisible().catch(() => false))) {
        await clickSmart("Add ingredients to the prompt box");
        await page.waitForTimeout(1500);
      }
    } catch (e) { /* picker may already be open */ }
    const opt = page.getByRole("option", { name: base(job.sourceTemp) });
    await opt.first().click({ timeout: 15000 });
    await page.waitForTimeout(1500);
    try {
      const addBtn = page.getByRole("button", { name: "Add to prompt" });
      if (await addBtn.first().isVisible().catch(() => false)) {
        await addBtn.first().click({ timeout: 10000 });
        await page.waitForTimeout(2000);
      }
    } catch (e) { /* already attached by the option click */ }
    const before = count;
    count = await ingredientCount();
    console.log("attach " + base(job.sourceTemp) + " attempt " + attempt +
                ": ingredients " + before + " -> " + count);
  }
  await page.keyboard.press("Escape");
  await page.waitForTimeout(1000);
  const ingredientCountFinal = await ingredientCount();

  const box = page.getByRole("textbox", { name: "What do you want to create?" });
  await box.first().fill(job.promptText, { timeout: 20000 });
  await page.keyboard.press("Enter");
  await page.waitForTimeout(3000);
  return {
    step, uploaded, ingredientCount: ingredientCountFinal,
    url: page.url(), title: await page.title(),
    snippet: (await bodyText()).slice(0, 2000),
  };
}

// ---- step: edit_wait (v5nb3: free check, then wait for ready) ----------
// Reply must say "Free (0 credits)"; free edits generate with NO approve
// click. Any positive credit cost, or Approve/Reject radios (the cost path),
// means: click Reject and report creditCost so the caller stops the run.
if (step === "edit_wait") {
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
    // Ready wordings measured 2026-12-09 (v5nb3 pilot f02 project
    // 750c2180): "I've generated the edited image with ..." (not the
    // briefed "Your edited image is ready."), plus a button
    // "Open image in editor" in the "Media options gallery" group.
    const readyAt = t.search(/Your edited image is ready|generated the edited image/i);
    if (readyAt >= 0) {
      return { ready: true, snippet: t.slice(Math.max(0, readyAt - 600), readyAt + 200) };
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
      return { failed: true, snippet: t.slice(0, 1200) };
    }
    const s = await snapText();
    if (s.includes('"Open image in editor"')) {
      const i = t.indexOf("generated the edited image");
      return { ready: true, snippet: i >= 0 ? t.slice(Math.max(0, i - 600), i + 200) : t.slice(-800) };
    }
    if (/- radio "Approve"/.test(s) ||
        (t.includes("Approve") && t.includes("Reject") && t.includes("Always approve"))) {
      const i = t.indexOf("Approve");
      return { radios: true, snippet: t.slice(Math.max(0, i - 300), i + 600) };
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
      try {
        await page.getByRole("radio", { name: "Reject" }).first().click({ timeout: 10000 });
        clicked = "role:radio";
      } catch (e) { console.log("Reject role click failed: " + e); }
    }
    await page.waitForTimeout(2500);
    return {
      step, creditCost: found.creditCost || "radios-present", clickedReject: clicked,
      freeSeen, confirmation: found.snippet,
      url: page.url(), title: await page.title(),
      snippet: (await bodyText()).slice(0, 1000),
    };
  }
  if (found.failed) {
    return { step, failed: true, freeSeen, snippet: found.snippet, url: page.url() };
  }
  return {
    step, ready: true, freeSeen, snippet: found.snippet,
    url: page.url(), title: await page.title(),
  };
}

// ---- step: edit_download (v5nb3: tile -> /edit/ -> Download -> 2K) -----
if (step === "edit_download") {
  await page.waitForTimeout(2000);
  let tileInfo = "";
  let clickedTile = false;
  // Measured 2026-12-09 (f02 pilot): the edited tile is a button
  // "Open image in editor" in group "Media options gallery".
  try {
    const ob = page.getByRole("button", { name: "Open image in editor" });
    if (await ob.first().isVisible().catch(() => false)) {
      await ob.first().click({ timeout: 15000 });
      clickedTile = true;
      tileInfo = "button Open image in editor";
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

  // v5nb3 loop fix: on /edit/ the "Download media" button starts DISABLED
  // while the editor stage loads (12/13 rows in the first loop; f29/f02
  // succeeded only when it enabled within the old 15 s click timeout).
  // Wait for it to become enabled (up to 120 s) before clicking.
  let dlClicked = false;
  try {
    await waitFor(async () => {
      const b = page.getByRole("button", { name: "Download media" }).first();
      return ((await b.isVisible().catch(() => false)) &&
              (await b.isEnabled().catch(() => false))) ? true : null;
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
  // Wait for the size menu to actually appear before hunting items.
  try {
    await waitFor(async () => {
      const it = page.getByRole("menuitem", { name: /2K Original size/ });
      return (await it.first().isVisible().catch(() => false)) ? true : null;
    }, 30000, 1500);
  } catch (e) { console.log("download menu wait failed: " + e); }
  await page.waitForTimeout(1000);

  const labels = job.downloadLabels || ["2K Original size (2K)"];
  let chosen = null;
  for (const lab of labels) {
    try {
      const item = page.getByRole("menuitem", { name: lab });
      if (await item.first().isVisible()) { await item.first().click({ timeout: 10000 }); chosen = lab; break; }
    } catch (e) { /* try next */ }
    try {
      const item = page.getByRole("menuitem", { name: /2K Original size/ });
      if (await item.first().isVisible()) { await item.first().click({ timeout: 10000 }); chosen = "2K Original size (regex)"; break; }
    } catch (e) { /* try next */ }
    try {
      const t = page.getByText(lab, { exact: true });
      if (await t.first().isVisible()) { await t.first().click({ timeout: 10000 }); chosen = lab; break; }
    } catch (e) { /* try next */ }
  }
  if (!chosen) {
    throw new Error("no download menu item visible; labels=" + labels.join("|") +
      "; snapshot=" + (await snapText()).slice(0, 1500));
  }
  await page.waitForTimeout(5000);
  return {
    step, downloadLabel: chosen, tileInfo, clickedTile,
    url: page.url(), title: await page.title(),
    snippet: (await bodyText()).slice(0, 800),
  };
}

throw new Error("unknown step: " + step);
