await page.waitForTimeout(3000);
const t = await page.locator("body").innerText().catch(() => "");
return { url: page.url(), title: await page.title(), hasOpenEditor: t.includes("Open video in editor"), hasDeleted: t.includes("Video has been deleted"), tail: t.slice(-1800) };
