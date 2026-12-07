const { chromium } = require('playwright');
const path = require('path');
const file = 'file:///home/user/Purple-Seed/collection-pot/assets/2026-12-advent-calendar-instagram/source/grid/grid.html';
const out = '/home/user/Purple-Seed/collection-pot/assets/2026-12-advent-calendar-instagram/export';
const shots = [
  { q: 'view=option&theme=black-white', w: 1480, name: 'advent-grid_option-A_grid-and-closeups.png' },
  { q: 'view=profile&theme=black-white', w: 430, name: 'advent-grid_option-A_profile.png' },
];
(async () => {
  const b = await chromium.launch();
  for (const { q, w, name } of shots) {
    const p = await b.newPage({ viewport: { width: w, height: 900 }, deviceScaleFactor: 2 });
    await p.goto(`${file}?${q}`); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
    await p.screenshot({ path: path.join(out, name), fullPage: true }); await p.close();
  }
  await b.close();
})();
