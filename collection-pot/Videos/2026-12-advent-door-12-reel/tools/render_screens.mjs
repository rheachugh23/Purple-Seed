// Renders tools/app-screen.html (404 css wide, ?h= css tall, at 2x).
//   node tools/render_screens.mjs stills <out-dir> 864 1.5,3.5,4.6        one PNG per moment (storyboard, checks)
//   node tools/render_screens.mjs video <out.mp4> 957 24 192             every frame on the plate's clock, via ffmpeg
// Adapted from Door 07's. Playwright is pre-installed; require resolves it globally.
import { createRequire } from "module";
import { execFileSync } from "child_process";
import fs from "fs";
import os from "os";
import path from "path";
const require = createRequire(import.meta.url);
const { chromium } = require("playwright");
const here = path.dirname(new URL(import.meta.url).pathname);
const [mode, out, h, a, b] = process.argv.slice(2);
const H = Number(h);
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 404, height: H }, deviceScaleFactor: 2 });
await page.goto("file://" + path.join(here, "app-screen.html") + "?h=" + H);
await page.evaluate(() => document.fonts.ready);
await page.waitForTimeout(400);
if (mode === "stills") {
  fs.mkdirSync(out, { recursive: true });
  for (const t of a.split(",").map(Number)) {
    await page.evaluate((t) => window.setT(t), t);
    await page.screenshot({ path: path.join(out, `screen-t${t.toFixed(2)}.png`) });
  }
} else {
  const fps = Number(a), frames = Number(b);
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "screen-"));
  for (let i = 0; i < frames; i++) {
    await page.evaluate((t) => window.setT(t), i / fps);
    await page.screenshot({ path: path.join(tmp, `f${String(i).padStart(4, "0")}.png`) });
  }
  execFileSync("ffmpeg", ["-v", "error", "-y", "-framerate", String(fps), "-i", path.join(tmp, "f%04d.png"),
    "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", out]);
  fs.rmSync(tmp, { recursive: true });
}
console.log("wrote", out);
await browser.close();
