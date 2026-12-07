// Renders every production post from posts.html. Usage: node render-posts.js [--sheet-only]
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const FILE = 'file://' + path.join(__dirname, 'posts.html');
const OUT = path.resolve(__dirname, '../production');
(async () => {
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: 1500, height: 2400 }, deviceScaleFactor: 1 });
  const go = async (q) => { await page.goto(`${FILE}?${q}`); await page.evaluate(() => document.fonts.ready); await page.waitForTimeout(200); };
  // contact sheet for review
  const sp = await b.newPage({ viewport: { width: 1420, height: 900 }, deviceScaleFactor: 1.5 });
  await sp.goto(FILE); await sp.evaluate(() => document.fonts.ready); await sp.waitForTimeout(400);
  fs.mkdirSync(OUT, { recursive: true });
  await sp.screenshot({ path: path.join(OUT, '_contact-sheet.png'), fullPage: true });
  if (process.argv.includes('--sheet-only')) { await b.close(); return; }
  await go('post=02&slide=1');
  const M = await page.evaluate(() => window.MANIFEST);
  const shot = async (q, file) => { await go(q); fs.mkdirSync(path.dirname(file), { recursive: true }); await (await page.$('#shot')).screenshot({ path: file }); };
  const name = id => id === 'W2' ? 'bonus-2' : id === 'W1' ? 'bonus-1' : `door-${id}`;
  for (const [id, n] of Object.entries(M.CAROUSELS))
    for (let k = 1; k <= n; k++) await shot(`post=${id}&slide=${k}`, path.join(OUT, 'carousels', `${name(id)}_carousel`, `${name(id)}_slide-${k}-of-${n}_1080x1350.png`));
  for (const id of M.STATICS) await shot(`post=${id}`, path.join(OUT, 'statics', `${name(id)}_static_1080x1350.png`));
  for (const id of M.REELS) await shot(`reel=${id}`, path.join(OUT, 'reel-covers', `${name(id)}_reel-cover_1080x1920.png`));
  await shot('story=launch', path.join(OUT, 'stories', 'launch-day_story_1080x1920.png'));
  await b.close();
})();
