// Renders tools/app-screen.html to the phone-screen PNGs (2x, 808 x 1728) for the storyboard sketches of plate 4:
// "My Pots" with CREATE A POT pressed (the first tap) and the new Christmas Pot (after the taps).
//   node tools/render_screens.mjs        (Playwright is pre-installed; require resolves it globally)
import { createRequire } from "module";
import path from "path";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const here = path.dirname(new URL(import.meta.url).pathname);
const out = path.join(here, "..", "project", "assets", "screen");
const shots = [["screen-my-pots-pressed", "screen=mypots&pressed=1"], ["screen-my-pots", "screen=mypots"], ["screen-new-pot", "screen=newpot"]];
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 404, height: 864 }, deviceScaleFactor: 2 });
for (const [name, query] of shots) {
  await page.goto("file://" + path.join(here, "app-screen.html") + "?time=16:12&" + query);
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(150);
  await page.screenshot({ path: path.join(out, name + ".png") });
  console.log("wrote", name + ".png");
}
await browser.close();
