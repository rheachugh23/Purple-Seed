// Renders the approved look (theme=black-white) for the campaign folder.
const { chromium } = require('playwright');
const path = require('path');
const file = 'file:///home/user/Purple-Seed/collection-pot/assets/2026-12-advent-calendar-instagram/source/grid/grid.html';
const OUT = process.argv[2];
const ids = ["W1","W2","01","02","03","04","05","06","07","08","09","10","11","12","13"];
const closed = new Set(["01","02","03","05","06","07","08","11","12"]);
(async () => {
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: 1400, height: 2200 }, deviceScaleFactor: 1 });
  async function el(q, sel, name) {
    await page.goto(`${file}?theme=black-white&${q}`);
    await page.evaluate(() => document.fonts.ready); await page.waitForTimeout(250);
    await (await page.$(sel)).screenshot({ path: path.join(OUT, name) });
  }
  for (const id of ids) {
    await el(`view=tile&id=${id}&state=${closed.has(id) ? "closed" : "open"}`, '#singleTile', `tiles/${id}_cover_1080x1440.png`);
    if (closed.has(id)) await el(`view=tile&id=${id}&state=open`, '#singleTile', `tiles/${id}_inside-open_1080x1440.png`);
  }
  await el('view=story', '#storyWrap', 'tiles/W3_story_1080x1920.png');
  await b.close();
})();
