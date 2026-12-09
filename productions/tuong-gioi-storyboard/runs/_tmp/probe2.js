const text = "Make ONE video with Omni 1.2 Flash, 4 seconds, 360p, 16:9, Frames to Video: first frame flow_f05_start.png, last frame flow_f05_end.png (4 credits). Linh pushes up off her desk and rises from her lean to standing straighter, her hand lifting off the desktop. Locked camera unless stated. No new objects, no impact effects, keep the exact black-and-white ink-wash style.";
await ref("e44").fill(text);
await page.waitForTimeout(800);
await page.keyboard.press("Enter");
await page.waitForTimeout(6000);
return await page.evaluate(() => document.body.innerText.slice(-3000));
