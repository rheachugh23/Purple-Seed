// Renders every Story frame from stories.html, plus a posting guide per day and a contact sheet.
// Usage: node render-stories.js [--only 12-17] [--no-guides]
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const FILE = 'file://' + path.join(__dirname, 'stories.html');
const OUT = path.resolve(__dirname, '../production/stories');
const arg = k => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : null; };
(async () => {
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: 1500, height: 2400 }, deviceScaleFactor: 1 });
  const go = async (q) => { await page.goto(`${FILE}?${q}`); await page.waitForFunction(() => window.READY === true); await page.waitForTimeout(100); };
  const shot = async (q, file) => { await go(q); fs.mkdirSync(path.dirname(file), { recursive: true }); await (await page.$('#shot')).screenshot({ path: file }); };
  await go('sheet=1');
  const M = await page.evaluate(() => window.MANIFEST);
  const only = arg('--only');
  for (const d of M) {
    if (only && d.key !== only) continue;
    const dir = path.join(OUT, `2026-${d.key}_${d.slug}`);
    for (const f of d.frames) await shot(`day=${d.key}&f=${f.n}`, path.join(dir, f.file));
    if (!process.argv.includes('--no-guides')) {
      const gp = await b.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 2 });
      await gp.goto(`${FILE}?guide=${d.key}`); await gp.waitForFunction(() => window.READY === true); await gp.waitForTimeout(100);
      await (await gp.$('#shot')).screenshot({ path: path.join(dir, `2026-${d.key}_${d.slug}_posting-guide.png`) });
      await gp.close();
    }
  }
  if (!only) {
    const sp = await b.newPage({ viewport: { width: 1500, height: 900 }, deviceScaleFactor: 1.5 });
    await sp.goto(`${FILE}?sheet=1`); await sp.waitForFunction(() => window.READY === true); await sp.waitForTimeout(200);
    await (await sp.$('#shot')).screenshot({ path: path.join(OUT, '_stories-contact-sheet.png') });
  }
  await b.close();
})();
