// Renders grid.html to PNGs in ../../export. Usage: node render.js
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const browser = await chromium.launch();
  const file = 'file://' + path.resolve(__dirname, 'grid.html');
  const out = path.resolve(__dirname, '../../export');
  const views = [
    { v: 'profile',   w: 430,  name: 'advent-grid_profile-mock.png' },
    { v: 'annotated', w: 1360, name: 'advent-grid_annotated.png' },
    { v: 'buildup',   w: 1360, name: 'advent-grid_build-up.png' },
    { v: 'closeup',   w: 1460, name: 'advent-grid_tile-closeups.png' },
  ];
  for (const { v, w, name } of views) {
    const page = await browser.newPage({ viewport: { width: w, height: 900 }, deviceScaleFactor: 2 });
    await page.goto(`${file}?view=${v}`);
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(400);
    await page.screenshot({ path: path.join(out, name), fullPage: true });
    await page.close();
  }
  await browser.close();
})();
