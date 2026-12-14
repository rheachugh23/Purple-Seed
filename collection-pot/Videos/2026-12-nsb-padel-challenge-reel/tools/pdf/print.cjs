// Prints an HTML page to PDF with the preinstalled Chromium: node print.cjs <in.html> <out.pdf>
const { chromium } = require("playwright");
const path = require("node:path");
(async () => {
  const [, , input, output] = process.argv;
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto("file://" + path.resolve(input), { waitUntil: "networkidle" });
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: output, format: "A4", landscape: true, printBackground: true, preferCSSPageSize: true });
  await browser.close();
  console.log("wrote", output);
})();
