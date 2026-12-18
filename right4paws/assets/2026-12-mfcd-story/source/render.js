// Renders the two Story frames of index.html to export/ at 1080x1920, plus a review sheet with the Story UI
// zones marked. Set B (Pink, then Blue) is the one picked on 18 Dec 2026; --both adds set A (Yellow, then Green).
// Usage: node render.js [--both]
// If the licensed fonts aren't in assets/fonts/, the page falls back to stand-ins and every file is named _DRAFT.
const path = require('path');
const fs = require('fs');
const { chromium } = require('playwright');

const SLUG = 'mfcd-story';
const REAL = ['DegularDisplay-Bold.otf', 'SofiaPro-Regular.otf', 'SofiaPro-SemiBold.otf', 'SofiaPro-Bold.otf'];

(async () => {
  const outDir = path.resolve(__dirname, '../export');
  fs.mkdirSync(outDir, { recursive: true });
  const missing = REAL.filter(f => !fs.existsSync(path.join(__dirname, 'assets/fonts', f)));
  const draft = missing.length ? '_DRAFT' : '';
  if (draft) console.warn('Licensed fonts missing, rendering with stand-ins:', missing.join(', '));
  const sets = process.argv.includes('--both') ? ['a', 'b'] : ['b'];

  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 2300, height: 2000 }, deviceScaleFactor: 1 });
  // With the licensed fonts in place, a stand-in must never load: stop if one does.
  const standins = [];
  page.on('requestfinished', r => { if (r.url().includes('/fonts-standin/')) standins.push(r.url()); });
  const files = [];
  for (const set of sets) {
    for (const guides of [false, true]) {
      await page.goto('file://' + path.join(__dirname, 'index.html') + `?set=${set}` + (guides ? '&guides=1' : ''));
      await page.evaluate(async () => {
        await Promise.all(['700 40px "Degular Display"', '400 40px "Sofia Pro"', '600 40px "Sofia Pro"', '700 40px "Sofia Pro"'].map(f => document.fonts.load(f)));
        await document.fonts.ready;
        await Promise.all([...document.images].map(i => i.decode()));
      });
      if (!draft && standins.length) { console.error('A stand-in font loaded:', standins.join(', ')); process.exit(1); }
      const frames = await page.$$('.frame');
      for (let i = 0; i < frames.length; i++) {
        const name = guides ? `${SLUG}_${set}_0${i + 1}_guides${draft}.png` : `${SLUG}_${set}_1080x1920_0${i + 1}${draft}.png`;
        const file = path.join(guides ? path.join(outDir, 'review') : outDir, name);
        fs.mkdirSync(path.dirname(file), { recursive: true });
        await frames[i].screenshot({ path: file });
        if (!guides) files.push(file);
        console.log(file);
      }
    }
  }
  // Review sheet: each set's two frames side by side at a third of the size, with the UI zones marked.
  const review = sets.map(s => [1, 2].map(n => path.join(outDir, 'review', `${SLUG}_${s}_0${n}_guides${draft}.png`)));
  const W = 360, H = 640, G = 24;
  await page.setContent(`<body style="margin:0;background:#2b2b2b;padding:${G}px;display:flex;gap:${G * 2}px;font:600 20px sans-serif;color:#ddd">${
    review.map((pair, k) => `<div><div style="margin-bottom:10px">Set ${sets[k].toUpperCase()}</div><div style="display:flex;gap:${G}px">${
      pair.map(f => `<img style="width:${W}px;height:${H}px" src="file://${f}">`).join('')}</div></div>`).join('')}</body>`);
  await page.setViewportSize({ width: G * 2 + sets.length * (W * 2 + G) + (sets.length - 1) * G * 2, height: H + G * 2 + 32 });
  await page.waitForTimeout(300);
  const sheet = path.join(outDir, `${SLUG}_review-sheet${draft}.png`);
  await page.screenshot({ path: sheet });
  console.log(sheet);
  await browser.close();
})();
