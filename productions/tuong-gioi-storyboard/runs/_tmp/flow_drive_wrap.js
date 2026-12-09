async function __main(page,snapshot,ref,state,files,browse,handoff,console,setTimeout,clearTimeout){// flow_drive.js - in-page steps for the Flow driver (runs/tools/flow_run.py).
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
    try { const v = await fn(); if (v) return v; last = v; } catch (e) { last = e; }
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

  console.log("add ingredients via: " + await clickSmart("Add ingredients to the prompt box"));
  await page.waitForTimeout(1500);

  const paths = [job.startTemp, job.endTemp];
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
    return (t.includes(base(job.startTemp)) && t.includes(base(job.endTemp)) &&
            !t.includes("Uploading")) ? true : null;
  }, 90000, 3000);

  let count = await ingredientCount();
  for (const target of [job.startTemp, job.endTemp]) {
    if (count >= 2) break;
    for (let attempt = 0; attempt < 3 && count < 2; attempt++) {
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
    step, uploaded, ingredientCount: ingredientCountFinal,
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

// ---- step: download (wait for editor button, pick menu item) -----------
if (step === "download") {
  await waitFor(async () => {
    const loc = page.getByRole("button", { name: "Open video in editor" });
    return (await loc.first().isVisible().catch(() => false)) ? true : null;
  }, job.downloadTimeoutMs || 240000, 5000);
  await page.getByRole("button", { name: "Open video in editor" }).first().click({ timeout: 20000 });
  await page.waitForTimeout(3000);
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

throw new Error("unknown step: " + step);
}