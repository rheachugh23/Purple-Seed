// Renders the post in index.html to export/ at 1080x1350; with "b", option B (index-b.html, the new room).
// Usage: NODE_PATH=$(npm root -g) node render.js [b]
// If the licensed fonts aren't in assets/fonts/, the page falls back to stand-ins and the file is named _DRAFT.
const path = require('path');
const fs = require('fs');
const { chromium } = require('playwright');

const OPTION = process.argv[2] === 'b' ? '-b' : '';
const SLUG = 'shiro-christmas' + OPTION;
const REAL = ['DegularDisplay-Bold.otf', 'SofiaPro-SemiBold.otf'];

(async () => {
  const outDir = path.resolve(__dirname, '../export');
  fs.mkdirSync(outDir, { recursive: true });
  const missing = REAL.filter(f => !fs.existsSync(path.join(__dirname, 'assets/fonts', f)));
  const draft = missing.length ? '_DRAFT' : '';
  if (draft) console.warn('Licensed fonts missing, rendering with stand-ins:', missing.join(', '));

  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 1450 }, deviceScaleFactor: 1 });
  const standins = [];
  page.on('requestfinished', r => { if (r.url().includes('/fonts-standin/')) standins.push(r.url()); });
  await page.goto('file://' + path.join(__dirname, `index${OPTION}.html`));
  await page.evaluate(async () => {
    await Promise.all(['700 40px "Degular Display"', '600 40px "Sofia Pro"'].map(f => document.fonts.load(f)));
    await document.fonts.ready;
    await Promise.all([...document.images].map(i => i.decode()));
  });
  if (!draft && standins.length) { console.error('A stand-in font loaded:', standins.join(', ')); process.exit(1); }

  const post = await page.$('#post');
  const file = path.join(outDir, `${SLUG}_1080x1350${draft}.png`);
  await post.screenshot({ path: file });
  // The same photo with no type or logo, in case the post should be the picture alone.
  await page.evaluate(() => document.getElementById('post').classList.add('clean'));
  const clean = path.join(outDir, `${SLUG}_1080x1350_photo-only.jpg`);
  await post.screenshot({ path: clean, type: 'jpeg', quality: 95 });
  await browser.close();
  console.log('Wrote', path.relative(process.cwd(), file), 'and', path.relative(process.cwd(), clean));
})();
