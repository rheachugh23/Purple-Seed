// v2 "Clean studio": the same four pillars, stripped back.
// Rules: one idea per tile; full-bleed photos; one headline style (Degular stand-in,
// lowercase, 92 px, top-left, a few words); micro paw top-right on typed tiles;
// no toe shapes on the grid; founder Reels = photo above a Cherry Red band. Everything else
// (series names, pet names, the range, sub-lines) moves into the caption.
const { C, F, FONT_LINK, IMAGES: BASE } = require('./posts');

const IMAGES = {
  ...BASE,
  fServeC: 'images/gen_founder-serve-centre.jpg',
  packWide: 'images/bb_pack-ultimate-diet_wide.jpg',
};
const PACK_LIMBO = '#EAEAEA'; // top edge of the pack photo's limbo background

function make(img) {
  const abs = 'position: absolute';
  const root = (w, h, bg, inner) =>
    `<div style="position: relative; width: ${w}px; height: ${h}px; overflow: hidden; background: ${bg}; font-family: ${F.body}">${inner}</div>`;
  const photo = (key, pos = 'center', s = 'inset: 0; width: 100%; height: 100%') =>
    `<img src="${img(key)}" alt="" style="${abs}; ${s}; object-fit: cover; object-position: ${pos}">`;
  const paw = (key, top = 72) =>
    `<img src="${img(key)}" alt="Right4Paws" style="${abs}; top: ${top}px; right: 72px; width: 76px; height: auto">`;
  const head = (html, col, s = 'left: 72px; top: 72px', extra = '') =>
    `<div style="${abs}; ${s}; max-width: 780px; font-family: ${F.social}; font-weight: 800; font-size: 92px; line-height: 1; letter-spacing: -0.025em; color: ${col}${extra}">${html}</div>`;
  // founder Reel cover: photo above, Cherry Red band below; the band sits inside the 3:4 grid crop (y 240-1680)
  const reel = (key, pos, html) => root(1080, 1920, C.red, [
    photo(key, pos, 'left: 0; top: 0; width: 1080px; height: 1200px'),
    `<div style="${abs}; left: 72px; top: 1262px; font-family: ${F.body}; font-weight: 500; font-size: 32px; line-height: 1; color: #FFFFFF">founder diaries</div>`,
    head(html, '#FFFFFF', 'left: 72px; top: 1318px'),
    paw('pawWhite', 1560),
  ].join(''));

  // grid order, newest first
  return [
    {
      id: 'C01', slug: 'cats-arent-small-dogs', pillar: 'pet', w: 1080, h: 1350, bg: C.blue, title: 'Cats aren’t small dogs',
      html: root(1080, 1350, C.blue, [photo('catBlue'), head('cats aren’t<br>small dogs.', C.purple), paw('pawRed')].join('')),
    },
    {
      id: 'C02', slug: 'founder-diaries-03', pillar: 'reel', w: 1080, h: 1920, bg: C.red, title: 'Founder diaries 03: first read, then serve',
      html: reel('fServeC', 'center 50%', 'first read,<br>then serve.'),
    },
    {
      id: 'C03', slug: 'what-made-right-means', pillar: 'graphic', w: 1080, h: 1350, bg: C.white, title: 'What “made right” means (carousel cover)',
      html: root(1080, 1350, C.white, [
        head('what “made right”<br>means to us.', C.red),
        `<div style="${abs}; left: 72px; right: 72px; top: 900px; display: flex; justify-content: space-between">${['icCare', 'icDna', 'icTested', 'icWell'].map((k) => `<img src="${img(k)}" alt="" style="width: 200px; height: 200px">`).join('')}</div>`,
        paw('pawRed'),
      ].join('')),
    },
    {
      id: 'C04', slug: 'r4pfam-bowl-licked-clean', pillar: 'real', w: 1080, h: 1350, bg: '#B8A58C', title: '#R4PFam: bowl licked clean',
      html: root(1080, 1350, '#B8A58C', photo('ugcDog', 'center 40%')),
    },
    {
      id: 'C05', slug: 'picky-eater', pillar: 'pet', w: 1080, h: 1350, bg: C.yellow, title: 'Picky eater?',
      html: root(1080, 1350, C.yellow, [photo('poodle'), head('picky eater?', C.red), paw('pawRed')].join('')),
    },
    {
      id: 'C06', slug: 'myth-raw-is-a-hassle', pillar: 'graphic', w: 1080, h: 1350, bg: C.red, title: 'Myth: raw is a hassle (carousel cover)',
      html: root(1080, 1350, C.red, [
        head(`<span style="color: ${C.pink}">myth:</span><br>raw food is<br>a hassle<br>to serve.`, '#FFFFFF'),
        paw('pawWhite'),
      ].join('')),
    },
    {
      id: 'C07', slug: 'founder-diaries-02', pillar: 'reel', w: 1080, h: 1920, bg: C.red, title: 'Founder diaries 02: is raw food actually safe?',
      html: reel('fNotes', 'center 40%', 'is raw food<br>actually safe?'),
    },
    {
      id: 'C08', slug: 'r4pfam-windowsill', pillar: 'real', w: 1080, h: 1350, bg: '#C9B79C', title: '#R4PFam: windowsill duty',
      html: root(1080, 1350, '#C9B79C', photo('ugcCat', 'center 40%')),
    },
    {
      id: 'C09', slug: 'indie-by-birth', pillar: 'pet', w: 1080, h: 1350, bg: C.pink, title: 'Indie by birth, raw by choice',
      html: root(1080, 1350, C.pink, [photo('indiePink'), head('indie by birth,<br>raw by choice.', C.red), paw('pawRed')].join('')),
    },
    {
      id: 'C10', slug: 'meet-the-ultimate-diet', pillar: 'graphic', w: 1080, h: 1350, bg: PACK_LIMBO, title: 'Meet the Ultimate Diet',
      html: root(1080, 1350, PACK_LIMBO, [
        `<img src="${img('packWide')}" alt="Ultimate Diet pack, front and back" style="${abs}; left: -108px; bottom: 0; width: 1296px; height: 828px; -webkit-mask-image: linear-gradient(to bottom, transparent 0, #000 80px); mask-image: linear-gradient(to bottom, transparent 0, #000 80px)">`,
        head('meet the<br>ultimate diet.', C.red),
        paw('pawRed'),
      ].join('')),
    },
    {
      id: 'C11', slug: 'meet-the-pack-bodhi', pillar: 'real', w: 1080, h: 1350, bg: C.blue, title: 'Meet the pack: Bodhi',
      html: root(1080, 1350, C.blue, photo('bernese')),
    },
    {
      id: 'C12', slug: 'founder-diaries-01', pillar: 'reel', w: 1080, h: 1920, bg: C.red, title: 'Founder diaries 01: we were fed up with pet food',
      html: reel('fBowl', 'center 40%', 'we were fed up<br>with pet food.'),
    },
  ];
}

const PILLARS = {
  reel: { name: 'founder videos', short: 'Reel' },
  graphic: { name: 'graphic statics', short: 'Graphic' },
  real: { name: 'real dogs and cats', short: 'Real' },
  pet: { name: 'pets with type', short: 'Type' },
};

// style tile for v2
function style(img, posts) {
  const W = 1920, H = 1200;
  const label = (t) => `<div style="font-family: ${F.social}; font-weight: 800; font-size: 36px; letter-spacing: -0.02em; line-height: 1; color: ${C.red}">${t}</div>`;
  const cap = (t) => `<div style="font-size: 23px; line-height: 1.4; color: #4A4A4A">${t}</div>`;
  const sw = (bg, name, role, ring) => `<div style="display: flex; gap: 20px; align-items: center"><div style="width: 76px; height: 76px; border-radius: 18px; background: ${bg}; flex: none; ${ring ? 'box-shadow: inset 0 0 0 2px #E2E2E2' : ''}"></div><div><div style="font-weight: 600; font-size: 26px">${name}</div><div style="font-size: 23px; color: #4A4A4A; line-height: 1.3">${role}</div></div></div>`;
  const chip = (p) => {
    const lab = `<div style="position: absolute; left: 10px; bottom: 10px; background: ${p.bg === C.white ? '#EFEFEF' : '#FFFFFF'}; border-radius: 999px; padding: 5px 12px; font-family: ${F.social}; font-weight: 700; font-size: 19px; color: ${C.ink}">${PILLARS[p.pillar].short}</div>`;
    const bg = p.pillar === 'reel' ? `linear-gradient(to bottom, #CBBFAE 0 62%, ${C.red} 62% 100%)` : p.bg;
    return `<div style="position: relative; height: 112px; border-radius: 12px; background: ${bg}; ${p.bg === C.white ? 'box-shadow: inset 0 0 0 2px #E2E2E2;' : ''}">${lab}</div>`;
  };
  const html = `<div style="position: relative; width: ${W}px; height: ${H}px; overflow: hidden; background: #FFFFFF; font-family: ${F.body}; color: ${C.ink}">
  <img src="${img('logoTab')}" alt="Right4Paws, Raw Made Right" style="position: absolute; top: -8px; right: 80px; width: 170px; height: auto">
  <div style="position: absolute; left: 80px; top: 76px; font-family: ${F.social}; font-weight: 800; font-size: 120px; line-height: 1; letter-spacing: -0.03em; color: ${C.red}">clean studio.</div>
  <p style="position: absolute; left: 860px; top: 84px; width: 760px; margin: 0; font-size: 28px; line-height: 1.42; color: #2A2A2A">One idea per tile. Full-bleed photographs carry the feed, and the type is one short lowercase headline in the same corner every time. Cherry Red and Snow White hold the graphic posts; the pastels live only in the studio backdrops.</p>
  <div style="position: absolute; left: 80px; top: 330px; width: 1760px; display: grid; grid-template-columns: 400px 440px 460px 340px; column-gap: 40px">
    <div style="display: flex; flex-direction: column; gap: 22px">
      ${label('colour')}
      ${sw(C.red, 'Cherry Red #CF1E29', 'Graphic tiles, founder band', false)}
      ${sw('#FFFFFF', 'Snow White #FFFFFF', 'Graphic tiles', true)}
      <div style="display: flex; gap: 10px">${[C.pink, C.yellow, C.blue].map((c) => `<div style="flex: 1; height: 76px; border-radius: 18px; background: ${c}"></div>`).join('')}</div>
      ${cap('Pink, yellow and sky blue only as studio backdrops in photos. Purple and green sit this grid out.')}
    </div>
    <div style="display: flex; flex-direction: column; gap: 22px">
      ${label('type')}
      <div style="font-family: ${F.social}; font-weight: 800; font-size: 64px; letter-spacing: -0.025em; line-height: 1">one corner,<br>lowercase.</div>
      ${cap('Degular (stand-in: Figtree), 92 px on a 1080 px post, always top-left, a few words long. No outline words, no sub-lines, no pills.')}
    </div>
    <div style="display: flex; flex-direction: column; gap: 20px">
      ${label('brand marks')}
      <div style="display: flex; gap: 18px; align-items: center"><div style="width: 120px; height: 120px; border-radius: 14px; background: ${C.blue}; position: relative; flex: none"><img src="${img('pawRed')}" alt="" style="position: absolute; top: 14px; right: 14px; width: 30px; height: auto"></div>${cap('Micro paw top-right on every typed tile. None on community photos.')}</div>
      <div style="display: flex; gap: 18px; align-items: center"><div style="width: 120px; height: 120px; border-radius: 14px; overflow: hidden; position: relative; flex: none; background: ${C.red}"><img src="${img('fNotes')}" alt="" style="position: absolute; left: 0; top: 0; width: 120px; height: 76px; object-fit: cover"></div>${cap('Founder Reels: photo above a Cherry Red band, so the series reads at a glance.')}</div>
      <div style="display: flex; gap: 18px; align-items: center"><div style="width: 120px; height: 120px; border-radius: 14px; position: relative; flex: none; background: ${C.red}; box-sizing: border-box; padding: 14px; font-family: ${F.social}; font-weight: 800; font-size: 24px; line-height: 1; letter-spacing: -0.02em; color: #FFFFFF"><span style="color: ${C.pink}">myth:</span><br>raw is a<br>hassle.</div>${cap('Myth vs fact on Cherry Red: “myth:” in pink, the claim in white. No toe shapes on the grid; keep them for Stories.')}</div>
    </div>
    <div style="display: flex; flex-direction: column; gap: 18px">
      ${label('rhythm')}
      <div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px">${posts.map(chip).join('')}</div>
      ${cap('Every row mixes three pillars; no two neighbours share a colour.')}
    </div>
  </div>
  <div style="position: absolute; left: 0; right: 0; bottom: 0; height: 150px; background: ${C.pink}; display: flex; align-items: center; padding: 0 80px; box-sizing: border-box">
    <div style="font-size: 28px; line-height: 1.4; color: #2A2A2A"><span style="font-family: ${F.social}; font-weight: 800; color: ${C.red}">moved to the caption:</span> series names and episode numbers, pet names, the range, sub-lines and hashtags.</div>
  </div>
</div>`;
  return { w: W, h: H, html };
}

const HIGHLIGHTS = [['icPaws', 'Founder diaries', C.red], ['icDog', '#R4PFam', C.red], ['icProtect', 'Myth vs fact', C.red], ['icBowl', 'The range', C.red]];

module.exports = { C, F, FONT_LINK, IMAGES, make, style, HIGHLIGHTS };
