// Renders tools/pot-screen.html to the phone-screen PNGs (2x, 808 x 1858): for each plate, the page as it rests
// and with ADD TO THIS POT pressed, with the button under that plate's thumb (btn, css px from the top).
//   NODE_PATH=$(npm root -g) node tools/render_screens.mjs
import { createRequire } from "module";
import path from "path";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const here = path.dirname(new URL(import.meta.url).pathname);
const out = path.join(here, "..", "project", "assets", "screen");
const shots = [["screen-sofa", "19:42", 478], ["screen-train", "17:58", 516], ["screen-wfh", "11:06", 562]];
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 404, height: 929 }, deviceScaleFactor: 2 });
for (const [name, time, btn] of shots) {
  for (const pressed of [0, 1]) {
    await page.goto("file://" + path.join(here, "pot-screen.html") + `?time=${time}&h=929&btn=${btn}` + (pressed ? "&pressed=1" : ""));
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(150);
    const file = name + (pressed ? "-pressed" : "") + ".png";
    await page.screenshot({ path: path.join(out, file) });
    console.log("wrote", file);
  }
}
await browser.close();
