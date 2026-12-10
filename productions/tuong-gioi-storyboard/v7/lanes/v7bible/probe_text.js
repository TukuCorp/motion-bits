const t = await page.locator("body").innerText();
const i = t.lastIndexOf("Both frames are now attached");
const j = t.lastIndexOf("I can't start this generation");
const k = Math.max(i, j);
return { idx: k, text: k >= 0 ? t.slice(k, k + 1800) : t.slice(-1800), hasApprove: t.includes("Approve"), hasReject: t.includes("Reject"), url: page.url() };
