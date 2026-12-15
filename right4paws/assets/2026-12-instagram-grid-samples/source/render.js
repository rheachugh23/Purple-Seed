// Builds local HTML for every post and board, then screenshots them to ../export.
// Run from anywhere:
//   node right4paws/assets/2026-12-instagram-grid-samples/source/render.js [P01 P02 ... | boards]
//   node right4paws/assets/2026-12-instagram-grid-samples/source/render.js clean [C01 C02 ... | boards]
//   node right4paws/assets/2026-12-instagram-grid-samples/source/render.js type [T01 T02 ... | boards]
// v1 "Pastel studio, cherry pop" writes to html/ and ../export; v2 "Clean studio" to html/v2-clean and
// ../export/v2-clean; v3 "Studio type" to html/v3-type and ../export/v3-type.
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const boards = require('./boards');

const args = process.argv.slice(2);
const SETS = { clean: { mod: './posts-clean', sub: 'v2-clean' }, type: { mod: './posts-type', sub: 'v3-type' } };
const named = SETS[args[0]];
const only = named ? args.slice(1) : args;
const set = require(named ? named.mod : './posts');
const { FONT_LINK, IMAGES, make } = set;

const SRC = __dirname;
const sub = named ? named.sub : '';
const HTML = path.join(SRC, 'html', sub);
const OUT = path.join(SRC, '..', 'export', sub);
const up = named ? '../../' : '../'; // from the html folder back to source/
fs.mkdirSync(HTML, { recursive: true });
fs.mkdirSync(OUT, { recursive: true });

const img = (k) => {
  if (!IMAGES[k]) throw new Error('unknown image ' + k);
  return up + IMAGES[k];
};
const page = (title, w, inner) => `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>${title}</title>
<meta name="viewport" content="width=${w}">
<link rel="stylesheet" href="${FONT_LINK}">
<style>body{margin:0}</style></head><body>${inner}</body></html>`;

const posts = make(img);
const jobs = [];
for (const p of posts) {
  if (only.length && !only.includes(p.id)) continue;
  fs.writeFileSync(path.join(HTML, `${p.id}.html`), page(p.title, p.w, p.html));
  jobs.push({ file: `${p.id}.html`, w: p.w, h: p.h, out: `r4p-ig_${p.id.toLowerCase()}-${p.slug}_${p.w}x${p.h}.png`, scale: 1 });
}
// boards use the exported post PNGs as grid tiles
const tile = (p) => `${up}../export/${sub ? sub + '/' : ''}r4p-ig_${p.id.toLowerCase()}-${p.slug}_${p.w}x${p.h}.png`;
const tileImg = (p, w, h) => `<img src="${tile(p)}" alt="${p.title}" style="display: block; width: ${w}px; height: ${h}px; object-fit: cover; object-position: center">`;
if (!only.length || only.includes('boards')) {
  const g = boards.profile(img, posts, tileImg, named ? { highlights: set.HIGHLIGHTS } : {});
  fs.writeFileSync(path.join(HTML, 'grid.html'), page('Right4Paws profile grid', g.w, g.html));
  jobs.push({ file: 'grid.html', w: g.w, h: g.h, out: `r4p-ig_grid-profile-view_${g.w}x${g.h}.png`, scale: 2 });
  const s = named ? set.style(img, posts) : boards.style(img, posts);
  fs.writeFileSync(path.join(HTML, 'style.html'), page('Right4Paws grid aesthetic', s.w, s.html));
  jobs.push({ file: 'style.html', w: s.w, h: s.h, out: `r4p-ig_grid-aesthetic-style-tile_${s.w}x${s.h}.png`, scale: 1 });
}

(async () => {
  const b = await chromium.launch();
  for (const j of jobs) {
    const pg = await b.newPage({ viewport: { width: j.w, height: j.h }, deviceScaleFactor: j.scale });
    await pg.goto('file://' + path.join(HTML, j.file));
    await pg.evaluate(() => document.fonts.ready);
    await pg.waitForLoadState('networkidle');
    await pg.waitForTimeout(300);
    await pg.screenshot({ path: path.join(OUT, j.out), clip: { x: 0, y: 0, width: j.w, height: j.h } });
    await pg.close();
    console.log('wrote', j.out);
  }
  await b.close();
})();
