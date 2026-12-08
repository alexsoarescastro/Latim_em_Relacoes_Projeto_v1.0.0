/* Optional real-browser regression suite. See docs/VALIDATION.md for run status. */
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { pathToFileURL } = require("node:url");
const { chromium } = require("playwright");

(async () => {
  const root = path.resolve(__dirname, "..");
  const browser = await chromium.launch({ headless: true });
  const errors = [], remoteRequests = [];
  const context = await browser.newContext({ viewport: { width: 1440, height: 1000 } });
  await context.route(/^https?:/, (route) => { remoteRequests.push(route.request().url()); return route.abort(); });
  const page = await context.newPage();
  page.on("pageerror", (error) => errors.push(error.message));
  const file = pathToFileURL(path.join(root, "index.html")).href;
  try {
    await page.goto(file);
    assert.equal(await page.locator(".topic").count(), 12);
    assert.equal(await page.locator("table").count(), 28);
    await page.keyboard.press("Tab");
    assert.equal(await page.locator(":focus").getAttribute("class"), "skip");
    await page.locator("#search").fill("DEITICOS");
    assert.equal(await page.locator("#t7").isVisible(), true);
    assert.equal(await page.locator("#t1").isVisible(), false);
    await page.locator("#search").fill("zzzznothingmatches");
    assert.equal(await page.locator("#empty").isVisible(), true);
    await page.locator('nav a[href="#pratica"]').click();
    assert.equal(await page.locator("#search").inputValue(), "");
    await page.locator("#q0 .check").click();
    assert.match(await page.locator("#q0 .feedback").innerText(), /Escolha/);
    const questions = JSON.parse(fs.readFileSync(path.join(root, "content/questions.json"), "utf8"));
    for (const q of questions) {
      await page.locator(`#${q.id} input[value="${q.answer}"]`).check();
      await page.locator(`#${q.id} .check`).click();
    }
    assert.equal(await page.locator("#score").innerText(), "16 de 16 corretas · 16 respondidas");
    await page.locator('#q0 input[value="0"]').check();
    assert.equal(await page.locator("#score").innerText(), "15 de 16 corretas · 15 respondidas");
    await page.locator("#q0 .check").click();
    assert.match(await page.locator("#q0 .feedback").innerText(), /Reveja/);
    await page.locator("#reset").click();
    assert.equal(await page.locator(".question input:checked").count(), 0);
    assert.equal(await page.locator("#score").innerText(), "0 de 16 corretas");
    await page.locator("#expand").click();
    assert.equal(await page.locator("details:not([open])").count(), 0);
    await page.locator("#expand").click();
    await page.locator("#search").fill("reddetis");
    const before = await page.locator(".topic").evaluateAll((els) => els.map((el) => el.hidden));
    await page.evaluate(() => window.dispatchEvent(new Event("beforeprint")));
    assert.equal(await page.locator(".topic[hidden]").count(), 0);
    assert.equal(await page.locator("details:not([open])").count(), 0);
    await page.evaluate(() => window.dispatchEvent(new Event("afterprint")));
    assert.deepEqual(await page.locator(".topic").evaluateAll((els) => els.map((el) => el.hidden)), before);
    await page.locator("#search").fill("");
    for (const width of [390, 1440]) {
      await page.setViewportSize({ width, height: 900 });
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true, `overflow at ${width}px`);
    }
    const plain = await browser.newContext({ javaScriptEnabled: false });
    const plainPage = await plain.newPage();
    await plainPage.goto(file);
    assert.equal(await plainPage.locator("#t6").isVisible(), true);
    await plainPage.locator("#q0 summary").click();
    assert.equal(await plainPage.locator("#q0 details").getAttribute("open"), "");
    await plain.close();
    assert.deepEqual(errors, []);
    assert.deepEqual(remoteRequests, []);
    console.log(`PASS: browser scenarios in Chromium ${browser.version()}`);
  } finally {
    await browser.close();
  }
})().catch((error) => { console.error(error); process.exitCode = 1; });
