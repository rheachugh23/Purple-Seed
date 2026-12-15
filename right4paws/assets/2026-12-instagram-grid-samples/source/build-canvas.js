// Writes the Design canvas files (project/canvas.json + one .dc.html per artboard)
// from the same post definitions the PNG exports use. Images point at the canvas's
// uploaded blobs (canvas-blobs.json). Three pages, laid out the same way: v1 "Pastel studio,
// cherry pop" (P01-P12), v2 "Clean studio" (C01-C12) and v3 "Studio type" (T01-T12).
// node build-canvas.js <outRoot>   -> <outRoot>/project/...
const fs = require('fs');
const path = require('path');
const { FONT_LINK, make } = require('./posts');
const clean = require('./posts-clean');
const typeSet = require('./posts-type');
const boards = require('./boards');
const { blobs } = require('./canvas-blobs.json');

const root = process.argv[2];
if (!root) throw new Error('usage: node build-canvas.js <outRoot>');
const PROJ = path.join(root, 'project');
fs.mkdirSync(PROJ, { recursive: true });

const img = (k) => {
  if (!blobs[k]) throw new Error('no blob for ' + k);
  return blobs[k];
};
const dc = (title, w, h, inner, fontLink = FONT_LINK) => `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>${title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="${fontLink.replace(/&/g, '&amp;')}">
<style>
body{margin:0}
</style>
</helmet>
${inner}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":${w},"height":${h}}}'>
class Component extends DCLogic {
renderVals() {
return {};
}
}
</script>
</body>
</html>
`;

const PILLAR = { pet: 'Pets with type', reel: 'Founder video (Reel cover)', graphic: 'Graphic static', real: 'Real dogs and cats' };
const files = [];
const write = (name, text) => { fs.writeFileSync(path.join(PROJ, name), text); files.push(name); };

// grid tiles mount the live post artboards, scaled into a 3:4 crop like the profile grid
const tile = (p, w, h) => {
  const s = Math.max(w / p.w, h / p.h);
  const left = ((w - p.w * s) / 2).toFixed(1), top = ((h - p.h * s) / 2).toFixed(1);
  return `<div style="position: absolute; left: ${left}px; top: ${top}px; width: ${p.w}px; height: ${p.h}px; transform: scale(${s.toFixed(5)}); transform-origin: 0 0"><dc-import name="${p.id}" hint-size="${p.w}px,${p.h}px"></dc-import></div>`;
};

const boardsOut = {}, order = [], notes = {};
// one page: profile grid + style tile on the left, the posts in grid order on the right
function buildPage({ page, prefix, posts, grid, style, styleTitle, sticky, fontLink }) {
  for (const p of posts) write(`${p.id}.dc.html`, dc(`${p.id} ${p.title}`, p.w, p.h, p.html, fontLink));
  write(`${prefix}Main.dc.html`, dc('Profile grid view', grid.w, grid.h, grid.html, fontLink));
  write(`${prefix}Style.dc.html`, dc('Grid aesthetic style tile', style.w, style.h, style.html, fontLink));
  boardsOut[`${prefix}Main.dc.html`] = { x: 0, y: 0, w: grid.w, h: grid.h, title: 'Profile grid view (3:4 crop)', page };
  boardsOut[`${prefix}Style.dc.html`] = { x: grid.w + 80, y: 0, w: style.w, h: style.h, title: styleTitle, page };
  const px = grid.w + 80 + style.w + 200;
  let y = 0;
  for (let r = 0; r < posts.length / 3; r++) {
    const row = posts.slice(r * 3, r * 3 + 3);
    row.forEach((p, i) => {
      boardsOut[`${p.id}.dc.html`] = { x: px + i * (1080 + 80), y, w: p.w, h: p.h, title: `${p.id} · ${PILLAR[p.pillar]} · ${p.title.replace(/ \(Reel cover\)$/, '')}`, page };
    });
    y += Math.max(...row.map((p) => p.h)) + 120;
  }
  order.push(`${prefix}Main.dc.html`, `${prefix}Style.dc.html`, ...posts.map((p) => `${p.id}.dc.html`));
  const k = prefix ? prefix.toLowerCase() : '';
  notes[`${k}overview`] = { x: 0, y: -330, text: 'Profile grid and aesthetic', kind: 'title1', maxW: grid.w + 80 + style.w, page };
  notes[`${k}posts`] = { x: px, y: -330, text: 'The 12 posts, in grid order', kind: 'title1', maxW: 3 * 1080 + 160, page };
  notes[`${k}standins`] = { x: grid.w + 80, y: style.h + 120, w: 720, fill: 'orange', text: sticky, page };
}

// v1
const v1 = make(img);
buildPage({
  page: 'v1', prefix: '', posts: v1,
  grid: boards.profile(img, v1, tile), style: boards.style(img, v1),
  styleTitle: 'Grid aesthetic: pastel studio, cherry pop',
  sticky: 'Samples for review. Fonts are Google stand-ins for Venice Blvd (Barlow Semi Condensed), Degular (Figtree) and Sofia Pro (Outfit). The founder plates (P02, P06, P10) and the community photos (P04, P08) are AI stand-ins with hands only, no faces; swap in real footage and real #R4PFam photos. Pet names are samples. Poodle, Bernese and pack photos come from the brand book.',
});
// v2
const v2 = clean.make(img);
buildPage({
  page: 'v2', prefix: 'Clean', posts: v2,
  grid: boards.profile(img, v2, tile, { highlights: clean.HIGHLIGHTS }), style: clean.style(img, v2),
  styleTitle: 'Grid aesthetic: clean studio',
  sticky: 'Samples for review. Degular is stood in by Figtree and Sofia Pro by Outfit (Google fonts). The founder Reel plates (C02, C07, C12) and the community photos (C04, C08) are AI stand-ins with hands only, no faces; swap in real footage and real #R4PFam photos. Series names, episode numbers and pet names now live in the captions (see the README). Poodle, Bernese and pack photos come from the brand book.',
});

// v3
const v3 = typeSet.make(img);
buildPage({
  page: 'v3', prefix: 'Type', posts: v3, fontLink: typeSet.FONT_LINK,
  grid: boards.profile(img, v3, tile, { highlights: typeSet.HIGHLIGHTS }), style: typeSet.style(img, v3),
  styleTitle: 'Grid aesthetic: studio type',
  sticky: 'Samples for review. Sofia Pro is stood in by Outfit and Degular by Figtree (Google fonts); with the licensed Sofia Pro the outline words can be plain stroked text. The founder Reel plates (T02, T07, T12) and the community photos (T04, T08) are AI stand-ins with hands only, no faces; swap in real footage and real #R4PFam photos. Series names, episode numbers and pet names live in the captions (see the README). Poodle, Bernese and pack photos come from the brand book.',
});

const index = {
  v: 3,
  createdOnFiles: { v: 1, at: new Date().toISOString().replace(/\.\d+Z$/, 'Z') },
  title: 'Right4Paws Instagram grid',
  launch: { view: 'canvas', page: 'v3' },
  pages: [{ id: 'v1', name: 'v1 Pastel studio, cherry pop' }, { id: 'v2', name: 'v2 Clean studio' }, { id: 'v3', name: 'v3 Studio type' }],
  boards: boardsOut,
  order,
  notes,
  designSystems: [],
};
fs.writeFileSync(path.join(PROJ, 'canvas.json'), JSON.stringify(index, null, 2));
console.log(JSON.stringify({ root, files: ['canvas.json', ...files] }));
