// Renders tools/pot-screen.html to the phone-screen PNGs used in the storyboard sketches (2x, 808 x 1728).
//   node tools/render_screens.mjs
import { createRequire } from "module";
import path from "path";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const here = path.dirname(new URL(import.meta.url).pathname);
const out = path.join(here, "..", "project", "assets", "screen");
const shots = [["screen-sofa.png", "19:42"], ["screen-train.png", "17:58"], ["screen-wfh.png", "11:06"]];
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 404, height: 864 }, deviceScaleFactor: 2 });
for (const [name, time] of shots) {
  await page.goto("file://" + path.join(here, "pot-screen.html") + "?time=" + time);
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(150);
  await page.screenshot({ path: path.join(out, name) });
  console.log("wrote", name);
}
await browser.close();
