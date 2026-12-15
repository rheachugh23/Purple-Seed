// The two overview boards: the profile grid view and the aesthetic style tile.
// tileFn(post, w, h) returns markup that fills a w x h tile with the post (3:4 crop).
const { C, F } = require('./posts');

const PILLARS = {
  reel: { name: 'Founder videos', short: 'Reel', note: 'Framed founder plate, pill label, lowercase headline. Logo bottom-right, clear of the Reel icon.' },
  graphic: { name: 'Graphic statics', short: 'Graphic', note: 'Values, myth vs fact and the range, built from brand icons and toes.' },
  real: { name: 'Real dogs and cats', short: 'Real', note: 'Community photos, framed or full-bleed, with a name card and the micro paw.' },
  pet: { name: 'Pets with type', short: 'Type', note: 'Pastel studio portrait under a caps headline: one solid line, one outline.' },
};

function profile(img, posts, tileFn, opts = {}) {
  const W = 1080, gap = 3, tw = Math.floor((W - 2 * gap) / 3), th = Math.round(tw * 4 / 3);
  const rows = Math.ceil(posts.length / 3);
  const head = 800, H = head + rows * th + (rows - 1) * gap;
  const reelMark = `<svg width="44" height="44" viewBox="0 0 24 24" aria-hidden="true" style="position: absolute; top: 14px; right: 14px"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="#FFFFFF" stroke-width="2"></rect><path d="M10 8.5 L15.5 12 L10 15.5 Z" fill="#FFFFFF"></path></svg>`;
  const tiles = posts.map((p) => `<div style="position: relative; width: ${tw}px; height: ${th}px; overflow: hidden; background: ${p.bg}">${tileFn(p, tw, th)}${p.pillar === 'reel' ? reelMark : ''}</div>`).join('');
  const hl = (opts.highlights || [
    ['icPaws', 'Founder diaries', C.pink], ['icTested', 'Ask the founder', C.yellow], ['icDog', '#R4PFam', C.blue],
    ['icProtect', 'Myth vs fact', C.green], ['icBowl', 'The range', C.purple],
  ]).map(([k, t, ring]) => `<div style="display: flex; flex-direction: column; align-items: center; gap: 14px; width: 170px"><div style="width: 150px; height: 150px; border-radius: 50%; border: 6px solid ${ring}; padding: 8px; box-sizing: border-box"><img src="${img(k)}" alt="" style="display: block; width: 100%; height: 100%"></div><div style="font-family: ${F.body}; font-weight: 500; font-size: 26px; color: ${C.ink}; white-space: nowrap">${t}</div></div>`).join('');
  const html = `<div style="width: ${W}px; height: ${H}px; background: #FFFFFF; font-family: ${F.body}; color: ${C.ink}">
  <div style="height: ${head}px; box-sizing: border-box; padding: 48px 48px 0; display: flex; flex-direction: column; gap: 34px">
    <div style="font-family: ${F.body}; font-weight: 700; font-size: 44px; line-height: 1">right4paws</div>
    <div style="display: flex; align-items: center; gap: 44px">
      <div style="width: 200px; height: 200px; border-radius: 50%; background: ${C.red}; display: flex; align-items: center; justify-content: center; flex: none"><img src="${img('pawWhite')}" alt="Right4Paws" style="width: 104px; height: auto"></div>
      <div style="display: flex; flex-direction: column; gap: 8px">
        <div style="font-weight: 600; font-size: 34px">Right4Paws</div>
        <div style="font-size: 28px; color: #6B6B6B">Pet food</div>
        <div style="font-size: 30px; line-height: 1.35">Raw Made Right. Raw food for pets, made by pet parents who got fed up with what passes for pet food.</div>
        <div style="font-size: 30px; color: #6B6B6B">Indiranagar, Bengaluru</div>
      </div>
    </div>
    <div style="display: flex; gap: 16px">
      <button type="button" style="flex: 1; border: 0; background: ${C.red}; color: #FFFFFF; border-radius: 18px; font-family: ${F.body}; font-weight: 600; font-size: 30px; text-align: center; padding: 20px 0">Follow</button>
      <button type="button" style="flex: 1; border: 0; background: #EFEFEF; color: ${C.ink}; border-radius: 18px; font-family: ${F.body}; font-weight: 600; font-size: 30px; text-align: center; padding: 20px 0">Shop the range</button>
    </div>
    <div style="display: flex; justify-content: ${opts.highlights ? 'flex-start; gap: 40px' : 'space-between'}">${hl}</div>
    <div style="display: flex; margin: auto -48px 0; border-top: 1px solid #DBDBDB">
      <div style="flex: 1; text-align: center; font-weight: 600; font-size: 28px; padding: 22px 0; border-top: 3px solid ${C.ink}; margin-top: -2px">Posts</div>
      <div style="flex: 1; text-align: center; font-size: 28px; padding: 22px 0; color: #8E8E8E">Reels</div>
      <div style="flex: 1; text-align: center; font-size: 28px; padding: 22px 0; color: #8E8E8E">Tagged</div>
    </div>
  </div>
  <div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: ${gap}px; width: ${W}px">${tiles}</div>
</div>`;
  return { w: W, h: H, html };
}

function style(img, posts) {
  const W = 1920, H = 1200;
  const sw = (hex, name, role, border) => `<div style="display: flex; gap: 20px; align-items: center"><div style="width: 76px; height: 76px; border-radius: 18px; background: ${hex}; flex: none; ${border ? 'box-shadow: inset 0 0 0 2px #E2E2E2' : ''}"></div><div><div style="font-weight: 600; font-size: 26px">${name} <span style="font-weight: 400; color: #6B6B6B">${hex}</span></div><div style="font-size: 23px; color: #4A4A4A; line-height: 1.3">${role}</div></div></div>`;
  const pastels = [C.pink, C.yellow, C.blue, C.purple, C.green].map((c) => `<div style="flex: 1; height: 76px; border-radius: 18px; background: ${c}"></div>`).join('');
  const label = (t) => `<div style="font-family: ${F.head}; font-weight: 800; font-size: 34px; text-transform: uppercase; color: ${C.red}; line-height: 1">${t}</div>`;
  const cap = (t) => `<div style="font-size: 22px; color: #5A5A5A; line-height: 1.35">${t}</div>`;
  const chips = posts.map((p) => `<div style="height: 112px; border-radius: 12px; background: ${p.bg}; ${p.bg === C.white ? 'box-shadow: inset 0 0 0 2px #E2E2E2;' : ''} display: flex; align-items: flex-end; padding: 10px; box-sizing: border-box"><div style="background: #FFFFFF; border-radius: 999px; padding: 5px 12px; font-family: ${F.social}; font-weight: 700; font-size: 19px; color: ${C.ink}">${PILLARS[p.pillar].short}</div></div>`).join('');
  const counts = {};
  posts.forEach((p) => { counts[p.pillar] = (counts[p.pillar] || 0) + 1; });
  const pillarCards = Object.entries(PILLARS).map(([k, v]) => `<div style="display: flex; flex-direction: column; gap: 8px"><div style="font-family: ${F.social}; font-weight: 800; font-size: 34px; letter-spacing: -0.02em; line-height: 1.05; color: ${C.red}; white-space: nowrap">${v.name.toLowerCase()}</div><div style="font-size: 21px; color: #5E4950">${counts[k] || 0} of ${posts.length}, marked “${v.short}”</div><div style="font-size: 23px; line-height: 1.36; color: #2A2A2A">${v.note}</div></div>`).join('');
  const html = `<div style="position: relative; width: ${W}px; height: ${H}px; overflow: hidden; background: #FFFFFF; font-family: ${F.body}; color: ${C.ink}">
  <img src="${img('logoTab')}" alt="Right4Paws, Raw Made Right" style="position: absolute; top: -8px; right: 80px; width: 170px; height: auto">
  <div style="position: absolute; left: 80px; top: 70px; font-family: ${F.head}; font-weight: 800; text-transform: uppercase; font-size: 112px; line-height: 0.9"><div style="color: ${C.red}">Pastel studio,</div><div style="color: transparent; -webkit-text-stroke: 3px ${C.red}">cherry pop.</div></div>
  <p style="position: absolute; left: 860px; top: 92px; width: 760px; margin: 0; font-size: 28px; line-height: 1.42; color: #2A2A2A">Pastel studio portraits of real dogs and cats, broken up by Cherry Red and Snow White graphic tiles. Every tile carries the logo and the toe shapes at 50% white, so the feed reads as one brand from afar and as stories up close.</p>
  <div style="position: absolute; left: 80px; top: 330px; width: 1760px; display: grid; grid-template-columns: 420px 430px 430px 360px; column-gap: 40px">
    <div style="display: flex; flex-direction: column; gap: 22px">
      ${label('Colour')}
      ${sw(C.red, 'Cherry Red', 'Graphic tiles, headlines, icons', false)}
      ${sw('#FFFFFF', 'Snow White', 'Breathing tiles, photo frames', true)}
      <div style="display: flex; gap: 10px">${pastels}</div>
      ${cap('Secondary pastels as studio backdrops. Pairings from the book: purple on blue, red on yellow, red or white on pink, yellow and white on purple, white on green.')}
    </div>
    <div style="display: flex; flex-direction: column; gap: 22px">
      ${label('Type')}
      <div style="font-family: ${F.head}; font-weight: 800; text-transform: uppercase; font-size: 66px; line-height: 0.9"><span style="color: ${C.red}">Solid </span><span style="color: transparent; -webkit-text-stroke: 2px ${C.red}">+ outline</span></div>
      ${cap('Venice Blvd, caps, for headlines. Stand-in here: Barlow Semi Condensed.')}
      <div style="font-family: ${F.social}; font-weight: 800; font-size: 48px; letter-spacing: -0.02em; line-height: 1; color: ${C.ink}">lowercase social lines</div>
      ${cap('Degular, social only, for Reel titles and name cards. Stand-in: Figtree.')}
      <div style="font-size: 28px; line-height: 1.3">Body copy stays short and warm.</div>
      ${cap('Sofia Pro for body. Stand-in: Outfit.')}
    </div>
    <div style="display: flex; flex-direction: column; gap: 18px">
      ${label('Devices')}
      <div style="display: flex; gap: 18px; align-items: center">
        <div style="position: relative; width: 150px; height: 150px; border-radius: 14px; overflow: hidden; background: ${C.red}; flex: none"><img src="${img('toePad')}" alt="" style="position: absolute; left: -50px; bottom: -40px; width: 130px; height: auto; opacity: 0.5"><img src="${img('toe2')}" alt="" style="position: absolute; right: -14px; top: 26px; width: 52px; height: auto; opacity: 0.5"><img src="${img('logoWhite')}" alt="" style="position: absolute; right: 12px; top: 12px; width: 44px; height: auto"></div>
        ${cap('Toes at 50% white, cropped off the edges. Logo top-right; bottom-right on Reel covers.')}
      </div>
      <div style="display: flex; gap: 18px; align-items: center">
        <div style="position: relative; width: 150px; height: 150px; border-radius: 14px; background: ${C.purple}; flex: none"><div style="position: absolute; left: 30px; top: 22px; width: 90px; height: 106px; background: #FFFFFF; padding: 6px; box-sizing: border-box; transform: rotate(3deg)"><img src="${img('fNotes')}" alt="" style="display: block; width: 100%; height: 100%; object-fit: cover"></div></div>
        ${cap('White photo frame for founder plates and community photos.')}
      </div>
      <div style="display: flex; gap: 18px; align-items: center">
        <div style="display: grid; grid-template-columns: repeat(2, 66px); gap: 18px; width: 150px; flex: none"><img src="${img('icCare')}" alt="" style="width: 66px; height: 66px"><img src="${img('icDna')}" alt="" style="width: 66px; height: 66px"><img src="${img('icTested')}" alt="" style="width: 66px; height: 66px"><img src="${img('icWell')}" alt="" style="width: 66px; height: 66px"></div>
        ${cap('Brand icons in Cherry Red circles carry facts and values.')}
      </div>
    </div>
    <div style="display: flex; flex-direction: column; gap: 18px">
      ${label('Rhythm')}
      <div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px">${chips}</div>
      ${cap('Each row holds three different pillars, and no two neighbours share a backdrop.')}
    </div>
  </div>
  <div style="position: absolute; left: 0; right: 0; bottom: 0; height: 250px; background: ${C.pink}; overflow: hidden">
    <img src="${img('toePad')}" alt="" style="position: absolute; right: -120px; top: -60px; width: 330px; height: auto; opacity: 0.5">
    <div style="position: absolute; left: 80px; top: 34px; width: 1700px; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); column-gap: 56px">${pillarCards}</div>
  </div>
</div>`;
  return { w: W, h: H, html };
}

module.exports = { profile, style, PILLARS };
