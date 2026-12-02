// Renders grid.html to PNGs in ../../export. Usage: node render.js
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const browser = await chromium.launch();
  const file = 'file://' + path.resolve(__dirname, 'grid.html');
  const out = path.resolve(__dirname, '../../export');
  const shots = [
    { q: 'view=compare',              w: 1420, name: 'advent-grid_options-compare.png' },
    { q: 'view=closeup&theme=red',    w: 1500, name: 'advent-grid_closeups-red-white.png' },
    { q: 'view=closeup&theme=blue',   w: 1500, name: 'advent-grid_closeups-blue-white.png' },
    { q: 'view=annotated&theme=red',  w: 1360, name: 'advent-grid_annotated-red-white.png' },
    { q: 'view=buildup&theme=red',    w: 1360, name: 'advent-grid_build-up-red-white.png' },
  ];
  for (const { q, w, name } of shots) {
    const page = await browser.newPage({ viewport: { width: w, height: 900 }, deviceScaleFactor: 2 });
    await page.goto(`${file}?${q}`);
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(400);
    await page.screenshot({ path: path.join(out, name), fullPage: true });
    await page.close();
  }
  await browser.close();
})();
