// Renders each slide of index.html to export/ at 1080×1350, plus a contact sheet for review.
// Usage: node render.js [outDir]   (default ../export)
const path = require('path');
const fs = require('fs');
const { chromium } = require('playwright');

(async () => {
  const outDir = path.resolve(__dirname, process.argv[2] || '../export');
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 1400 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'index.html'));
  await page.evaluate(() => document.fonts.ready);
  const missing = await page.evaluate(async () => {
    const faces = ['700 40px "Degular Display"', '400 40px "Sofia Pro"', '500 40px "Sofia Pro"', '600 40px "Sofia Pro"', '700 40px "Sofia Pro"'];
    await Promise.all(faces.map(f => document.fonts.load(f)));
    return faces.filter(f => !document.fonts.check(f));
  });
  if (missing.length) { console.error('Fonts not loaded:', missing.join(', ')); process.exit(1); }
  const slides = await page.$$('.slide');
  for (let i = 0; i < slides.length; i++) {
    const file = path.join(outDir, `kibble-vs-flakes-carousel_1080x1350_0${i + 1}.png`);
    await slides[i].screenshot({ path: file });
    console.log(file);
  }
  // Contact sheet: all five slides side by side, at a third of the size.
  await page.setContent(`<body style="margin:0;background:#2b2b2b;display:flex;gap:24px;padding:24px">${
    [1, 2, 3, 4, 5].map(n => `<img style="width:360px;height:450px" src="file://${outDir}/kibble-vs-flakes-carousel_1080x1350_0${n}.png">`).join('')}</body>`);
  await page.setViewportSize({ width: 24 * 6 + 360 * 5, height: 450 + 48 });
  await page.waitForTimeout(300);
  await page.screenshot({ path: path.join(outDir, 'kibble-vs-flakes-carousel_contact-sheet.png') });
  await browser.close();
})();
