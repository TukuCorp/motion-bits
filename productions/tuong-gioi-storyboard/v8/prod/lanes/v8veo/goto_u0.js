await page.goto("https://flow.google.com/u/0/", { timeout: 60000 }).catch(e => {});
await page.waitForTimeout(4000);
return { url: page.url(), title: await page.title() };
