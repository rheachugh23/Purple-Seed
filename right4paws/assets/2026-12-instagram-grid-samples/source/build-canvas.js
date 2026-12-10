// Writes the Design canvas files (project/canvas.json + one .dc.html per artboard)
// from the same post definitions the PNG exports use. Images point at the canvas's
// uploaded blobs (canvas-blobs.json).
// node build-canvas.js <outRoot>   -> <outRoot>/project/...
const fs = require('fs');
const path = require('path');
const { FONT_LINK, make } = require('./posts');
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
const dc = (title, w, h, inner) => `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>${title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="${FONT_LINK.replace(/&/g, '&amp;')}">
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
const posts = make(img);
const files = [];
const write = (name, text) => { fs.writeFileSync(path.join(PROJ, name), text); files.push(name); };

for (const p of posts) write(`${p.id}.dc.html`, dc(`${p.id} ${p.title}`, p.w, p.h, p.html));

// grid tiles mount the live post artboards, scaled into a 3:4 crop like the profile grid
const tile = (p, w, h) => {
  const s = Math.max(w / p.w, h / p.h);
  const left = ((w - p.w * s) / 2).toFixed(1), top = ((h - p.h * s) / 2).toFixed(1);
  return `<div style="position: absolute; left: ${left}px; top: ${top}px; width: ${p.w}px; height: ${p.h}px; transform: scale(${s.toFixed(5)}); transform-origin: 0 0"><dc-import name="${p.id}" hint-size="${p.w}px,${p.h}px"></dc-import></div>`;
};
const g = boards.profile(img, posts, tile);
write('Main.dc.html', dc('Profile grid view', g.w, g.h, g.html));
const st = boards.style(img, posts);
write('Style.dc.html', dc('Grid aesthetic style tile', st.w, st.h, st.html));

// canvas layout: profile grid + style tile on the left, the posts in grid order on the right
const b = {
  'Main.dc.html': { x: 0, y: 0, w: g.w, h: g.h, title: 'Profile grid view (3:4 crop)' },
  'Style.dc.html': { x: g.w + 80, y: 0, w: st.w, h: st.h, title: 'Grid aesthetic: pastel studio, cherry pop' },
};
const px = g.w + 80 + st.w + 200;
let y = 0;
for (let r = 0; r < posts.length / 3; r++) {
  const row = posts.slice(r * 3, r * 3 + 3);
  row.forEach((p, i) => {
    b[`${p.id}.dc.html`] = { x: px + i * (1080 + 80), y, w: p.w, h: p.h, title: `${p.id} · ${PILLAR[p.pillar]} · ${p.title.replace(/ \(Reel cover\)$/, '')}` };
  });
  y += Math.max(...row.map((p) => p.h)) + 120;
}
const index = {
  v: 3,
  createdOnFiles: { v: 1, at: new Date().toISOString().replace(/\.\d+Z$/, 'Z') },
  title: 'Right4Paws Instagram grid',
  launch: { view: 'canvas' },
  pages: [],
  boards: b,
  order: ['Main.dc.html', 'Style.dc.html', ...posts.map((p) => `${p.id}.dc.html`)],
  notes: {
    overview: { x: 0, y: -330, text: 'Profile grid and aesthetic', kind: 'title1', maxW: g.w + 80 + st.w },
    posts: { x: px, y: -330, text: 'The 12 posts, in grid order', kind: 'title1', maxW: 3 * 1080 + 160 },
    standins: {
      x: g.w + 80, y: st.h + 120, w: 720, fill: 'orange',
      text: 'Samples for review. Fonts are Google stand-ins for Venice Blvd (Barlow Semi Condensed), Degular (Figtree) and Sofia Pro (Outfit). The founder plates (P02, P06, P10) and the community photos (P04, P08) are AI stand-ins with hands only, no faces; swap in real footage and real #R4PFam photos. Pet names are samples. Poodle, Bernese and pack photos come from the brand book.',
    },
  },
  designSystems: [],
};
fs.writeFileSync(path.join(PROJ, 'canvas.json'), JSON.stringify(index, null, 2));
console.log(JSON.stringify({ root, files: ['canvas.json', ...files] }));
