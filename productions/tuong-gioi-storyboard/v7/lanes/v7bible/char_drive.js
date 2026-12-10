// char_drive.js steps: upload | describe_snapshot | add_from_project_snapshot
const job = JSON.parse(await files.read("flow_job.json", "utf8"));
async function bodyText() { try { return await page.locator("body").innerText(); } catch (e) { return ""; } }
async function snapText() {
  try { const s = await snapshot({ within: "body" }); return typeof s === "string" ? s : JSON.stringify(s); }
  catch (e) { return ""; }
}
async function waitFor(fn, timeoutMs, intervalMs) {
  const t0 = Date.now(); let last;
  while (Date.now() - t0 < timeoutMs) {
    try { const v = await fn(); if (v) return v; last = v; } catch (e) { last = e; }
    await page.waitForTimeout(intervalMs || 2000);
  }
  throw new Error("waitFor timeout; last=" + String(last).slice(0, 300));
}

if (job.step === "upload_char") {
  const paths = job.inputs || [];
  let via = "";
  try {
    await page.getByRole("button", { name: "Upload" }).first().setInputFiles(paths, { timeout: 30000 });
    via = "Upload button setInputFiles";
  } catch (e1) {
    console.log("upload button failed: " + e1);
    await page.locator('input[type="file"]').first().setInputFiles(paths, { timeout: 30000 });
    via = "file input";
  }
  await page.waitForTimeout(4000);
  try {
    const agree = page.getByRole("button", { name: "I agree" });
    if (await agree.first().isVisible()) { await agree.first().click({ timeout: 8000 }); via += " +Iagree"; }
  } catch (e) { /* no dialog */ }
  await page.waitForTimeout(3000);
  return { step: job.step, via, url: page.url(), text: (await bodyText()).slice(0, 2500), snap: (await snapText()).slice(0, 4000) };
}

if (job.step === "char_fill") {
  // fill describe box, snapshot (do NOT click Start generation here)
  const box = page.getByRole("textbox", { name: /Describe your character/ });
  await box.first().fill(job.text, { timeout: 20000 });
  await page.waitForTimeout(1500);
  return { step: job.step, text: (await bodyText()).slice(0, 2500), snap: (await snapText()).slice(0, 4000) };
}

if (job.step === "char_start_snapshot") {
  // click Start generation ONLY if job.confirmStart true; else snapshot
  if (job.confirmStart) {
    await page.getByRole("button", { name: "Start generation" }).first().click({ timeout: 15000 });
    await page.waitForTimeout(5000);
  }
  return { step: job.step, url: page.url(), text: (await bodyText()).slice(0, 3000), snap: (await snapText()).slice(0, 5000) };
}

throw new Error("unknown step " + job.step);
