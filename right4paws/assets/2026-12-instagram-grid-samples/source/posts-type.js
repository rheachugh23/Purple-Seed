// v3 "Studio type": v2's clean layout with the brand book's section-opener typography.
// Layout rules stay from v2: one idea per tile, full-bleed photos, the micro paw as the only mark,
// Cherry Red or white graphics, founder Reels = photo above a red band, details in the caption.
// The type is what changes: Sofia Pro Black (stand-in: Outfit 900), sentence case, big, in Cherry Red
// (white on red), and every typed tile uses ONE of the book's four moves:
//   sparks   little purple dash-and-dot marks where the pet meets a letter (Typography, Graphics openers)
//   outline  a solid line paired with an outline line (Brand book cover, Who we are)
//   toe-o    a toe shape stands in for one "o" (Iconography opener)
//   tilt     the line tilts up towards the pet's gaze (Photography opener)
const { C, F, IMAGES: BASE } = require('./posts');

const IMAGES = {
  ...BASE,
  fServeC: 'images/gen_founder-serve-centre.jpg',
  packWide: 'images/bb_pack-ultimate-diet_wide.jpg',
  toeRed: '../../../brand/graphics/toes/toe-3_red.png',
};
const FONT_LINK = 'https://fonts.googleapis.com/css2?family=Figtree:wght@600;700;800&family=Outfit:wght@400;500;600;700;800;900&display=swap';
const PACK_LIMBO = '#EAEAEA';
const SPARK = C.purple; // the book draws its sparks in the secondary purple

// Outline word (the book's "we are" / "book"): a stroked copy underneath and a copy in the
// background colour on top, so the web font's overlapping contours never show. Flat backgrounds only.
const outline = (t, col, bg, w = 0.05) =>
  `<span style="position: relative; display: inline-block; font-weight: 500"><span style="color: ${col}; -webkit-text-stroke: ${w}em ${col}">${t}</span><span aria-hidden="true" style="position: absolute; left: 0; top: 0; color: ${bg}">${t}</span></span>`;

function make(img) {
  const abs = 'position: absolute';
  const root = (w, h, bg, inner) =>
    `<div style="position: relative; width: ${w}px; height: ${h}px; overflow: hidden; background: ${bg}; font-family: ${F.body}">${inner}</div>`;
  const photo = (key, pos = 'center', s = 'inset: 0; width: 100%; height: 100%') =>
    `<img src="${img(key)}" alt="" style="${abs}; ${s}; object-fit: cover; object-position: ${pos}">`;
  const paw = (key, top = 72) =>
    `<img src="${img(key)}" alt="Right4Paws" style="${abs}; top: ${top}px; right: 72px; width: 76px; height: auto">`;
  // headline: Outfit 900 (Sofia Pro Black stand-in), sentence case
  const head = ({ html, size, col, top, left = 72, rot = 0, lh = 0.95 }) =>
    `<div style="${abs}; left: ${left}px; top: ${top}px; font-family: ${F.body}; font-weight: 900; font-size: ${size}px; line-height: ${lh}; letter-spacing: -0.02em; color: ${col}; white-space: nowrap; transform: rotate(${rot}deg); transform-origin: 0 100%">${html}</div>`;
  const out = (t, col, bg, w) => outline(t, col, bg, w);
  const toeO = (rot = -18) =>
    `<img src="${img('toeRed')}" alt="o" data-m="toe" style="display: inline-block; height: 0.56em; width: auto; margin: 0 0.04em 0 0.03em; vertical-align: -0.03em; transform: rotate(${rot}deg)">`;
  // sparks: [angle in degrees (0 = right, -90 = up), distance from (cx, cy)]
  const sparks = (cx, cy, list, col = SPARK, k = 1) => {
    const L = 40 * k, w = 11 * k, gap = 13 * k, dot = 6.5 * k;
    const g = list.map(([a, r]) => {
      const c = Math.cos((a * Math.PI) / 180), s = Math.sin((a * Math.PI) / 180);
      const x1 = cx + c * r, y1 = cy + s * r, x2 = cx + c * (r + L), y2 = cy + s * (r + L);
      const xd = cx + c * (r + L + gap + dot), yd = cy + s * (r + L + gap + dot);
      return `<line x1="${x1.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${x2.toFixed(1)}" y2="${y2.toFixed(1)}" stroke="${col}" stroke-width="${w}" stroke-linecap="round"></line><circle cx="${xd.toFixed(1)}" cy="${yd.toFixed(1)}" r="${dot}" fill="${col}"></circle>`;
    }).join('');
    return `<svg width="1080" height="1350" viewBox="0 0 1080 1350" aria-hidden="true" style="${abs}; left: 0; top: 0">${g}</svg>`;
  };
  // founder Reel cover: photo above, Cherry Red band below (inside the 3:4 grid crop, y 240-1680)
  const reel = (key, pos, solid, hollow) => root(1080, 1920, C.red, [
    photo(key, pos, 'left: 0; top: 0; width: 1080px; height: 1200px'),
    `<div style="${abs}; left: 72px; top: 1258px; font-family: ${F.body}; font-weight: 600; font-size: 32px; line-height: 1; color: #FFFFFF">Founder diaries</div>`,
    head({ html: `${solid}<br>${out(hollow, '#FFFFFF', C.red, 0.07)}`, size: 112, col: '#FFFFFF', top: 1316 }),
    paw('pawWhite', 1570),
  ].join(''));

  // grid order, newest first
  return [
    {
      id: 'T01', slug: 'cats-arent-small-dogs', pillar: 'pet', move: 'toe-o', w: 1080, h: 1350, bg: C.blue, title: 'Cats aren’t small dogs',
      html: root(1080, 1350, C.blue, [
        photo('catBlue', 'center', 'left: -96px; top: -60px; width: 1242px; height: 1552px'),
        head({ html: `Cats aren’t<br>small d${toeO(-16)}gs.`, size: 150, col: C.red, top: 150 }),
        paw('pawRed'),
      ].join('')),
    },
    {
      id: 'T02', slug: 'founder-diaries-03', pillar: 'reel', move: 'outline', w: 1080, h: 1920, bg: C.red, title: 'Founder diaries 03: first read, then serve',
      html: reel('fServeC', 'center 50%', 'First read,', 'then serve.'),
    },
    {
      id: 'T03', slug: 'made-right', pillar: 'graphic', move: 'outline', w: 1080, h: 1350, bg: C.white, title: 'Made right (carousel cover)',
      html: root(1080, 1350, C.white, [
        head({ html: `Made<br>${out('right.', C.red, C.white)}`, size: 270, col: C.red, top: 40, lh: 0.9 }),
        `<div style="${abs}; left: 72px; right: 72px; bottom: 96px; display: flex; justify-content: space-between">${['icCare', 'icDna', 'icTested', 'icWell'].map((k) => `<img src="${img(k)}" alt="" style="width: 200px; height: 200px">`).join('')}</div>`,
        paw('pawRed'),
      ].join('')),
    },
    {
      id: 'T04', slug: 'r4pfam-bowl-licked-clean', pillar: 'real', move: '', w: 1080, h: 1350, bg: '#B8A58C', title: '#R4PFam: bowl licked clean',
      html: root(1080, 1350, '#B8A58C', photo('ugcDog', 'center 40%')),
    },
    {
      id: 'T05', slug: 'picky-eater', pillar: 'pet', move: 'sparks', w: 1080, h: 1350, bg: C.yellow, title: 'Picky eater?',
      html: root(1080, 1350, C.yellow, [
        photo('poodle'),
        head({ html: 'Picky<br>eater?', size: 200, col: C.red, top: 180 }),
        sparks(800, 640, [[-100, 52], [-55, 60], [-12, 58]]),
        paw('pawRed'),
      ].join('')),
    },
    {
      id: 'T06', slug: 'myth-raw-is-a-hassle', pillar: 'graphic', move: 'outline', w: 1080, h: 1350, bg: C.red, title: 'Myth: raw is a hassle (carousel cover)',
      html: root(1080, 1350, C.red, [
        head({ html: `Myth:<br>${out('raw is a<br>hassle to<br>serve.', '#FFFFFF', C.red)}`, size: 170, col: '#FFFFFF', top: 60 }),
        paw('pawWhite'),
      ].join('')),
    },
    {
      id: 'T07', slug: 'founder-diaries-02', pillar: 'reel', move: 'outline', w: 1080, h: 1920, bg: C.red, title: 'Founder diaries 02: is raw food actually safe?',
      html: reel('fNotes', 'center 40%', 'Is raw food', 'actually safe?'),
    },
    {
      id: 'T08', slug: 'r4pfam-windowsill', pillar: 'real', move: '', w: 1080, h: 1350, bg: '#C9B79C', title: '#R4PFam: windowsill duty',
      html: root(1080, 1350, '#C9B79C', photo('ugcCat', 'center 40%')),
    },
    {
      id: 'T09', slug: 'indie-by-birth', pillar: 'pet', move: 'tilt', w: 1080, h: 1350, bg: C.pink, title: 'Indie by birth, raw by choice',
      html: root(1080, 1350, C.pink, [
        photo('indiePink'),
        head({ html: 'Indie by birth,<br>raw by choice.', size: 118, col: C.red, top: 230, rot: -6 }),
        sparks(726, 512, [[-85, 34], [-45, 38], [-5, 40]], SPARK, 0.85),
        paw('pawRed'),
      ].join('')),
    },
    {
      id: 'T10', slug: 'meet-the-ultimate-diet', pillar: 'graphic', move: 'outline', w: 1080, h: 1350, bg: PACK_LIMBO, title: 'Meet the Ultimate Diet',
      html: root(1080, 1350, PACK_LIMBO, [
        `<img src="${img('packWide')}" alt="Ultimate Diet pack, front and back" style="${abs}; left: -108px; bottom: 0; width: 1296px; height: 828px; -webkit-mask-image: linear-gradient(to bottom, transparent 0, #000 80px); mask-image: linear-gradient(to bottom, transparent 0, #000 80px)">`,
        head({ html: `${out('Meet the', C.red, PACK_LIMBO)}<br>Ultimate<br>Diet.`, size: 150, col: C.red, top: 56 }),
        paw('pawRed'),
      ].join('')),
    },
    {
      id: 'T11', slug: 'meet-the-pack-bodhi', pillar: 'real', move: '', w: 1080, h: 1350, bg: C.blue, title: 'Meet the pack: Bodhi',
      html: root(1080, 1350, C.blue, photo('bernese')),
    },
    {
      id: 'T12', slug: 'founder-diaries-01', pillar: 'reel', move: 'outline', w: 1080, h: 1920, bg: C.red, title: 'Founder diaries 01: we were fed up with pet food',
      html: reel('fBowl', 'center 40%', 'We were fed up', 'with pet food.'),
    },
  ];
}

const PILLARS = {
  reel: { short: 'Reel' },
  graphic: { short: 'Graphic' },
  real: { short: 'Real' },
  pet: { short: 'Type' },
};

// style tile for v3
function style(img, posts) {
  const W = 1920, H = 1200;
  const out = (t, bg = '#FFFFFF') => outline(t, C.red, bg);
  const label = (t) => `<div style="font-family: ${F.body}; font-weight: 900; font-size: 36px; letter-spacing: -0.02em; line-height: 1; color: ${C.red}">${t}</div>`;
  const cap = (t) => `<div style="font-size: 22px; line-height: 1.38; color: #4A4A4A">${t}</div>`;
  const sw = (bg, name, role, ring) => `<div style="display: flex; gap: 18px; align-items: center"><div style="width: 64px; height: 64px; border-radius: 16px; background: ${bg}; flex: none; ${ring ? 'box-shadow: inset 0 0 0 2px #E2E2E2' : ''}"></div><div><div style="font-weight: 600; font-size: 24px">${name}</div><div style="font-size: 21px; color: #4A4A4A; line-height: 1.3">${role}</div></div></div>`;
  const spark = (col) => `<svg width="64" height="40" viewBox="0 0 64 40" aria-hidden="true" style="flex: none"><line x1="6" y1="30" x2="26" y2="10" stroke="${col}" stroke-width="7" stroke-linecap="round"></line><circle cx="36" cy="5" r="4" fill="${col}"></circle><line x1="36" y1="34" x2="54" y2="28" stroke="${col}" stroke-width="7" stroke-linecap="round"></line><circle cx="61" cy="25" r="3.5" fill="${col}"></circle></svg>`;
  const move = (spec, name, note) => `<div style="display: flex; gap: 18px; align-items: center"><div style="width: 150px; height: 92px; border-radius: 14px; background: #F6F6F6; flex: none; display: flex; align-items: center; justify-content: center; font-family: ${F.body}; font-weight: 900; font-size: 40px; letter-spacing: -0.02em; color: ${C.red}; white-space: nowrap; overflow: hidden">${spec}</div><div><div style="font-weight: 600; font-size: 24px">${name}</div>${cap(note)}</div></div>`;
  const chip = (p) => {
    const lab = `<div style="position: absolute; left: 8px; bottom: 8px; background: ${p.bg === C.white ? '#EFEFEF' : '#FFFFFF'}; border-radius: 999px; padding: 4px 11px; font-family: ${F.social}; font-weight: 700; font-size: 18px; color: ${C.ink}">${PILLARS[p.pillar].short}</div>`;
    const bg = p.pillar === 'reel' ? `linear-gradient(to bottom, #CBBFAE 0 62%, ${C.red} 62% 100%)` : p.bg;
    return `<div style="position: relative; height: 104px; border-radius: 12px; background: ${bg}; ${p.bg === C.white ? 'box-shadow: inset 0 0 0 2px #E2E2E2;' : ''}">${lab}</div>`;
  };
  const html = `<div style="position: relative; width: ${W}px; height: ${H}px; overflow: hidden; background: #FFFFFF; font-family: ${F.body}; color: ${C.ink}">
  <img src="${img('logoTab')}" alt="Right4Paws, Raw Made Right" style="position: absolute; top: -8px; right: 80px; width: 170px; height: auto">
  <div style="position: absolute; left: 80px; top: 78px; font-family: ${F.body}; font-weight: 900; font-size: 124px; line-height: 1; letter-spacing: -0.02em; color: ${C.red}; white-space: nowrap">Studio ${out('type.')}</div>
  <p style="position: absolute; left: 900px; top: 76px; width: 700px; margin: 0; font-size: 26px; line-height: 1.42; color: #2A2A2A">As clean as v2: one idea per tile, full-bleed photos, one paw. The type does the talking, set the way the brand book sets its section openers: Sofia Pro Black, sentence case, big, and playing with the pet in the frame.</p>
  <div style="position: absolute; left: 80px; top: 320px; width: 1760px; display: grid; grid-template-columns: 340px 470px 560px 310px; column-gap: 40px">
    <div style="display: flex; flex-direction: column; gap: 20px">
      ${label('colour')}
      ${sw(C.red, 'Cherry Red', 'Every headline; white on red', false)}
      ${sw('#FFFFFF', 'Snow White', 'Graphic tiles', true)}
      ${sw(C.purple, 'Purple', 'The sparks only', false)}
      <div style="display: flex; gap: 10px">${[C.pink, C.yellow, C.blue].map((c) => `<div style="flex: 1; height: 64px; border-radius: 16px; background: ${c}"></div>`).join('')}</div>
      ${cap('Pink, yellow and sky blue stay as studio backdrops.')}
    </div>
    <div style="display: flex; flex-direction: column; gap: 20px">
      ${label('type')}
      <div style="font-family: ${F.body}; font-weight: 900; font-size: 70px; letter-spacing: -0.02em; line-height: 1; color: ${C.red}; white-space: nowrap">Big, bold,<br>${out('sentence case.')}</div>
      ${cap('Sofia Pro Black (stand-in: Outfit 900) for the solid line, Sofia Pro outlined for its partner. 110–270 px on a 1080 px post, left-aligned on the 72 px margin. Real-life photos carry no type.')}
    </div>
    <div style="display: flex; flex-direction: column; gap: 16px">
      ${label('one move per tile')}
      ${move(`<span>Who ${out('we', '#F6F6F6')}</span>`, 'Solid + outline', 'Graphics and founder Reels. The outline line can be the hollow claim (myth).')}
      ${move(`<span style="display: flex; align-items: center; gap: 6px">eat${spark(SPARK)}</span>`, 'Sparks', 'Purple marks where the pet’s nose meets a letter.')}
      ${move(`<span>d<img src="${img('toeRed')}" alt="o" style="display: inline-block; height: 0.56em; width: auto; vertical-align: -0.03em; transform: rotate(-16deg); margin: 0 0.04em">gs</span>`, 'Toe for an o', 'One toe shape, never more, sat above the pet.')}
      ${move(`<span style="display: inline-block; transform: rotate(-6deg)">raw by</span>`, 'Tilt', 'The line leans up towards the pet’s gaze, about 6°.')}
    </div>
    <div style="display: flex; flex-direction: column; gap: 16px">
      ${label('rhythm')}
      <div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px">${posts.map(chip).join('')}</div>
      ${cap('Every row mixes three pillars; no two neighbours share a colour.')}
    </div>
  </div>
  <div style="position: absolute; left: 0; right: 0; bottom: 0; height: 130px; background: ${C.pink}; display: flex; align-items: center; padding: 0 80px; box-sizing: border-box">
    <div style="font-size: 26px; line-height: 1.4; color: #2A2A2A"><span style="font-weight: 900; color: ${C.red}">from the brand book:</span> the Brand book cover and “Who we are” (solid + outline), and the Typography, Graphics, Photography and Iconography openers (sparks, tilt, toe for an o).</div>
  </div>
</div>`;
  return { w: W, h: H, html };
}

const HIGHLIGHTS = [['icPaws', 'Founder diaries', C.red], ['icDog', '#R4PFam', C.red], ['icProtect', 'Myth vs fact', C.red], ['icBowl', 'The range', C.red]];

module.exports = { C, F, FONT_LINK, IMAGES, make, style, HIGHLIGHTS };
