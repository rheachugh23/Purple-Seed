// Right4Paws Instagram grid samples: one definition per post, shared by the
// local HTML preview (PNG exports) and the Design canvas artboards.
// Every style is inline so the same markup works in both places.

const C = {
  red: '#CF1E29', white: '#FFFFFF', ink: '#1A1A1A',
  pink: '#F8B7C9', yellow: '#FFCD67', blue: '#90D7EC', purple: '#7670B3', green: '#AFD46C',
};

// Brand-font substitutes (swap in the licensed fonts when available):
// Venice Blvd -> Barlow Semi Condensed, Degular -> Figtree, Sofia Pro -> Outfit.
const F = {
  head: "'Barlow Semi Condensed','Arial Narrow',sans-serif",
  social: "'Figtree','Helvetica Neue',sans-serif",
  body: "'Outfit','Helvetica Neue',sans-serif",
};
const FONT_LINK = 'https://fonts.googleapis.com/css2?family=Barlow+Semi+Condensed:wght@700;800&family=Figtree:wght@600;700;800&family=Outfit:wght@400;500;600;700&display=swap';

// image keys -> repo paths (relative to this source folder)
const IMAGES = {
  logoRed: '../../../brand/logos/r4p-logo-full_red.png',
  logoWhite: '../../../brand/logos/r4p-logo-full_white.png',
  logoTab: '../../../brand/logos/r4p-logo-special_red-tab.png',
  pawRed: '../../../brand/logos/r4p-paw-micro_red.png',
  pawWhite: '../../../brand/logos/r4p-paw-micro_white.png',
  toePad: '../../../brand/graphics/toes/toe-pad_white.png',
  toe1: '../../../brand/graphics/toes/toe-1_white.png',
  toe2: '../../../brand/graphics/toes/toe-2_white.png',
  toe3: '../../../brand/graphics/toes/toe-3_white.png',
  toe4: '../../../brand/graphics/toes/toe-4_white.png',
  icCare: '../../../brand/icons/care_red-circle.png',
  icDna: '../../../brand/icons/dna_red-circle.png',
  icTested: '../../../brand/icons/tested100_red-circle.png',
  icWell: '../../../brand/icons/wellbeing_red-circle.png',
  icBowl: '../../../brand/icons/bowl_red-circle.png',
  icDog: '../../../brand/icons/dog_red-circle.png',
  icPaws: '../../../brand/icons/paws_red-circle.png',
  icProtect: '../../../brand/icons/protection_red-circle.png',
  catBlue: 'images/gen_cat-ginger_blue.jpg',
  indiePink: 'images/gen_indie-dog_pink.jpg',
  ugcCat: 'images/gen_ugc-cat-window.jpg',
  ugcDog: 'images/gen_ugc-dog-bowl.jpg',
  fBowl: 'images/gen_founder-bowl-prep.jpg',
  fNotes: 'images/gen_founder-notes.jpg',
  fServe: 'images/gen_founder-serve.jpg',
  poodle: 'images/bb_poodle_yellow.jpg',
  bernese: 'images/bb_bernese_blue.jpg',
  pack: 'images/bb_pack-ultimate-diet.jpg',
};

function make(img) {
  const abs = 'position: absolute';
  const logo = (key, top = 64, right = 64, w = 200) =>
    `<img src="${img(key)}" alt="Right4Paws, Raw Made Right" style="${abs}; top: ${top}px; right: ${right}px; width: ${w}px; height: auto">`;
  const tab = (right = 72, w = 210) =>
    `<img src="${img('logoTab')}" alt="Right4Paws, Raw Made Right" style="${abs}; top: -8px; right: ${right}px; width: ${w}px; height: auto">`;
  const paw = (key, top = 56, right = 56, w = 92) =>
    `<img src="${img(key)}" alt="Right4Paws" style="${abs}; top: ${top}px; right: ${right}px; width: ${w}px; height: auto">`;
  // toes: brand rule = white at 50% opacity, cropped off the edges
  const toe = (key, s) =>
    `<img src="${img(key)}" alt="" aria-hidden="true" style="${abs}; ${s}; height: auto; opacity: 0.5">`;
  const photo = (key, pos = 'center') =>
    `<img src="${img(key)}" alt="" style="${abs}; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: ${pos}">`;
  const frame = (key, s, rot, pos = 'center', border = 22) =>
    `<div style="${abs}; ${s}; background: #FFFFFF; padding: ${border}px; transform: rotate(${rot}deg); box-shadow: 0 18px 40px rgba(0, 0, 0, 0.14)"><img src="${img(key)}" alt="" style="display: block; width: 100%; height: 100%; object-fit: cover; object-position: ${pos}"></div>`;
  const play = (s) =>
    `<div style="${abs}; ${s}; width: 150px; height: 150px; border-radius: 50%; background: #FFFFFF; display: flex; align-items: center; justify-content: center; box-shadow: 0 10px 30px rgba(0, 0, 0, 0.18)"><svg width="60" height="64" viewBox="0 0 60 64" aria-hidden="true"><path d="M8 4 L56 32 L8 60 Z" fill="${C.red}" stroke="${C.red}" stroke-width="6" stroke-linejoin="round"></path></svg></div>`;
  const pill = (text, bg, fg, s, size = 30) =>
    `<div style="${abs}; ${s}; background: ${bg}; color: ${fg}; font-family: ${F.social}; font-weight: 700; font-size: ${size}px; line-height: 1; padding: 16px 28px 17px; border-radius: 999px; white-space: nowrap">${text}</div>`;
  // headline pairing from the brand book: one solid line, one outline line
  const caps = (solid, outline, col, size, s, outCol = col, stroke = 3) =>
    `<div style="${abs}; ${s}; font-family: ${F.head}; font-weight: 800; text-transform: uppercase; font-size: ${size}px; line-height: 0.9; letter-spacing: 0"><div style="color: ${col}">${solid}</div><div style="color: transparent; -webkit-text-stroke: ${stroke}px ${outCol}">${outline}</div></div>`;
  const lower = (solid, outline, col, size, s, outCol = col, stroke = 3) =>
    `<div style="${abs}; ${s}; font-family: ${F.social}; font-weight: 800; font-size: ${size}px; line-height: 0.98; letter-spacing: -0.02em"><div style="color: ${col}">${solid}</div><div style="color: transparent; -webkit-text-stroke: ${stroke}px ${outCol}">${outline}</div></div>`;
  const body = (text, col, size, s, weight = 500) =>
    `<p style="${abs}; ${s}; margin: 0; font-family: ${F.body}; font-weight: ${weight}; font-size: ${size}px; line-height: 1.25; color: ${col}">${text}</p>`;
  const root = (w, h, bg, inner) =>
    `<div style="position: relative; width: ${w}px; height: ${h}px; overflow: hidden; background: ${bg}; font-family: ${F.body}">${inner}</div>`;
  const iconRow = (key, title, text, top) =>
    `<div style="${abs}; left: 72px; right: 72px; top: ${top}px; display: flex; align-items: center; gap: 40px"><img src="${img(key)}" alt="" style="width: 150px; height: 150px; flex: none"><div style="display: flex; flex-direction: column; gap: 10px"><div style="font-family: ${F.head}; font-weight: 800; font-size: 54px; line-height: 0.95; text-transform: uppercase; color: ${C.red}">${title}</div><div style="font-family: ${F.body}; font-weight: 400; font-size: 32px; line-height: 1.3; color: ${C.ink}">${text}</div></div></div>`;
  const nameCard = (title, text, s) =>
    `<div style="${abs}; ${s}; background: #FFFFFF; border-radius: 32px; padding: 34px 40px 36px; display: flex; flex-direction: column; gap: 12px; box-shadow: 0 14px 36px rgba(0, 0, 0, 0.16)"><div style="font-family: ${F.social}; font-weight: 800; font-size: 60px; line-height: 1; letter-spacing: -0.02em; color: ${C.red}">${title}</div><div style="font-family: ${F.body}; font-weight: 500; font-size: 30px; line-height: 1.3; color: ${C.ink}">${text}</div></div>`;

  // Grid order (newest first, as on the profile). Pillars:
  // pet = pets with typography, reel = founder video, graphic = graphic static, real = real dogs/cats
  return [
    {
      id: 'P01', slug: 'cats-arent-small-dogs', pillar: 'pet', w: 1080, h: 1350, bg: C.blue,
      title: 'Cats aren’t small dogs',
      html: root(1080, 1350, C.blue, [
        photo('catBlue'),
        toe('toePad', 'left: -210px; bottom: -170px; width: 470px; transform: rotate(-12deg)'),
        toe('toe3', 'right: -70px; top: 560px; width: 210px; transform: rotate(18deg)'),
        logo('logoRed'),
        caps('Cats aren’t', 'small dogs.', C.purple, 112, 'left: 72px; top: 76px'),
        body('So why feed them like one? Food made for their species, not someone else’s.', C.purple, 36, 'left: 72px; top: 300px; width: 560px', 600),
      ].join('')),
    },
    {
      id: 'P02', slug: 'founder-diaries-01', pillar: 'reel', w: 1080, h: 1920, bg: C.red,
      title: 'Founder diaries, ep. 01 (Reel cover)',
      html: root(1080, 1920, C.red, [
        toe('toePad', 'left: -230px; bottom: -290px; width: 560px; transform: rotate(10deg)'),
        toe('toe4', 'right: -80px; top: 1130px; width: 240px; transform: rotate(-20deg)'),
        toe('toe2', 'left: -60px; top: 110px; width: 170px; transform: rotate(-25deg)'),
        logo('logoWhite', 1530, 72, 160),
        pill('founder diaries · ep. 01', '#FFFFFF', C.red, 'left: 72px; top: 300px'),
        frame('fBowl', 'left: 110px; top: 420px; width: 860px; height: 850px', -2, 'center 55%'),
        play('left: 465px; top: 770px'),
        lower('we were fed up', 'with pet food.', '#FFFFFF', 108, 'left: 72px; top: 1305px'),
        body('How a founder’s passion became a team’s mission.', '#FFFFFF', 34, 'left: 72px; top: 1550px; width: 700px', 500),
      ].join('')),
    },
    {
      id: 'P03', slug: 'what-made-right-means', pillar: 'graphic', w: 1080, h: 1350, bg: C.white,
      title: 'What “made right” means',
      html: root(1080, 1350, C.white, [
        tab(),
        caps('What<br>“made right”', 'really means.', C.red, 104, 'left: 72px; top: 84px'),
        iconRow('icCare', 'Pet parents first', 'We made it for our own furballs before we made it for yours.', 450),
        iconRow('icDna', 'Species-specific', 'Food that suits their digestive system, not ours.', 650),
        iconRow('icTested', 'Tested expertise', 'Years of research and testing behind every recipe.', 850),
        iconRow('icWell', 'More years together', 'Food that does right by their health and happiness.', 1050),
      ].join('')),
    },
    {
      id: 'P04', slug: 'r4pfam-bowl-licked-clean', pillar: 'real', w: 1080, h: 1350, bg: C.green,
      title: '#R4PFam: bowl licked clean',
      html: root(1080, 1350, C.green, [
        toe('toePad', 'right: -230px; top: 640px; width: 460px; transform: rotate(14deg)'),
        toe('toe1', 'left: -60px; top: 420px; width: 170px; transform: rotate(-16deg)'),
        logo('logoRed'),
        pill('#R4PFam', C.red, '#FFFFFF', 'left: 72px; top: 96px'),
        frame('ugcDog', 'left: 150px; top: 250px; width: 780px; height: 830px', 2.5, 'center 40%'),
        `<div style="position: absolute; left: 72px; top: 1130px; font-family: ${F.social}; font-weight: 800; font-size: 92px; line-height: 1; letter-spacing: -0.02em; color: #FFFFFF">bowl: licked clean.</div>`,
        pill('Kaalu, 4 · shared by his pawrent', '#FFFFFF', C.red, 'left: 72px; top: 1240px', 28),
      ].join('')),
    },
    {
      id: 'P05', slug: 'picky-eater', pillar: 'pet', w: 1080, h: 1350, bg: C.yellow,
      title: 'Picky eater?',
      html: root(1080, 1350, C.yellow, [
        photo('poodle'),
        toe('toe3', 'left: -80px; bottom: -40px; width: 230px; transform: rotate(-20deg)'),
        toe('toe2', 'right: -60px; top: 330px; width: 200px; transform: rotate(24deg)'),
        logo('logoRed'),
        caps('Picky', 'eater?', C.red, 170, 'left: 72px; top: 70px'),
        body('Or just picky about what goes in the bowl? Raw food that earns the Paw of Approval.', C.red, 36, 'left: 72px; top: 400px; width: 560px', 600),
      ].join('')),
    },
    {
      id: 'P06', slug: 'ask-the-founder-02', pillar: 'reel', w: 1080, h: 1920, bg: C.purple,
      title: 'Ask the founder, ep. 02 (Reel cover)',
      html: root(1080, 1920, C.purple, [
        toe('toePad', 'left: -250px; bottom: -280px; width: 560px; transform: rotate(-8deg)'),
        toe('toe1', 'left: -60px; top: 900px; width: 190px; transform: rotate(14deg)'),
        logo('logoWhite', 1530, 72, 160),
        pill('ask the founder · ep. 02', C.yellow, C.purple, 'left: 72px; top: 300px'),
        frame('fNotes', 'left: 110px; top: 420px; width: 860px; height: 850px', 2, 'center 45%'),
        play('left: 465px; top: 770px'),
        lower('is raw food', 'actually safe?', C.yellow, 108, 'left: 72px; top: 1305px', '#FFFFFF'),
        body('How we made raw safer, better and easy to serve.', '#FFFFFF', 34, 'left: 72px; top: 1550px; width: 700px', 500),
      ].join('')),
    },
    {
      id: 'P07', slug: 'myth-vs-fact', pillar: 'graphic', w: 1080, h: 1350, bg: C.red,
      title: 'Myth vs fact: raw is a hassle',
      html: root(1080, 1350, C.red, [
        toe('toePad', 'left: -200px; bottom: -330px; width: 560px; transform: rotate(-10deg)'),
        toe('toe2', 'right: -70px; top: 470px; width: 220px; transform: rotate(20deg)'),
        toe('toe4', 'right: 140px; bottom: -110px; width: 200px; transform: rotate(-30deg)'),
        logo('logoWhite'),
        `<div style="position: absolute; left: 72px; top: 92px; font-family: ${F.social}; font-weight: 800; font-size: 56px; line-height: 1; letter-spacing: -0.02em; color: #FFFFFF">myth vs fact</div>`,
        `<div style="position: absolute; left: 72px; top: 300px; border: 3px solid #FFFFFF; color: #FFFFFF; font-family: ${F.head}; font-weight: 800; font-size: 40px; line-height: 1; text-transform: uppercase; padding: 12px 26px 10px; border-radius: 999px">Myth</div>`,
        `<div style="position: absolute; left: 72px; top: 380px; width: 900px; font-family: ${F.head}; font-weight: 800; font-size: 104px; line-height: 0.92; text-transform: uppercase; color: transparent; -webkit-text-stroke: 3px #FFFFFF">Raw food is a hassle to serve.</div>`,
        `<div style="position: absolute; left: 72px; top: 650px; background: #FFFFFF; color: ${C.red}; font-family: ${F.head}; font-weight: 800; font-size: 40px; line-height: 1; text-transform: uppercase; padding: 15px 29px 13px; border-radius: 999px">Fact</div>`,
        `<div style="position: absolute; left: 72px; top: 730px; width: 900px; font-family: ${F.head}; font-weight: 800; font-size: 90px; line-height: 0.92; text-transform: uppercase; color: #FFFFFF">We made raw safer, better and easy to serve.</div>`,
        body('With all its nutrition and wholesomeness intact.', '#FFFFFF', 36, 'left: 72px; top: 1030px; width: 800px', 500),
      ].join('')),
    },
    {
      id: 'P08', slug: 'r4pfam-windowsill', pillar: 'real', w: 1080, h: 1350, bg: '#C9B79C',
      title: '#R4PFam: windowsill duty',
      html: root(1080, 1350, '#C9B79C', [
        photo('ugcCat', 'center 40%'),
        paw('pawRed', 56, 56, 96),
        nameCard('sunday windowsill duty.', 'Mishti, 2 · shared by her pawrent · #R4PFam', 'left: 56px; bottom: 56px'),
      ].join('')),
    },
    {
      id: 'P09', slug: 'indie-by-birth', pillar: 'pet', w: 1080, h: 1350, bg: C.pink,
      title: 'Indie by birth, raw by choice',
      html: root(1080, 1350, C.pink, [
        photo('indiePink'),
        toe('toe1', 'right: -50px; top: 500px; width: 190px; transform: rotate(20deg)'),
        toe('toePad', 'right: -180px; bottom: -200px; width: 460px; transform: rotate(-16deg)'),
        logo('logoRed'),
        caps('Indie by birth.', 'Raw by choice.', C.red, 104, 'left: 72px; top: 76px'),
        body('Every dog deserves food that does right by them.', C.red, 36, 'left: 72px; top: 300px; width: 520px', 600),
      ].join('')),
    },
    {
      id: 'P10', slug: 'founder-diaries-03', pillar: 'reel', w: 1080, h: 1920, bg: C.white,
      title: 'Founder diaries, ep. 03 (Reel cover)',
      html: root(1080, 1920, C.white, [
        logo('logoRed', 1530, 72, 160),
        pill('founder diaries · ep. 03', C.red, '#FFFFFF', 'left: 72px; top: 300px'),
        `<div style="position: absolute; left: 160px; top: 400px; width: 760px; height: 880px; border-radius: 40px; overflow: hidden"><img src="${img('fServe')}" alt="" style="display: block; width: 100%; height: 100%; object-fit: cover; object-position: center 28%"></div>`,
        play('left: 465px; top: 765px'),
        lower('first read,', 'then serve.', C.red, 108, 'left: 72px; top: 1305px'),
        body('Our founder on switching your dog to raw, one bowl at a time.', C.ink, 34, 'left: 72px; top: 1550px; width: 700px', 400),
      ].join('')),
    },
    {
      id: 'P11', slug: 'meet-the-range', pillar: 'graphic', w: 1080, h: 1350, bg: C.pink,
      title: 'Meet the Ultimate Diet',
      html: root(1080, 1350, C.pink, [
        toe('toePad', 'right: -230px; bottom: -250px; width: 540px; transform: rotate(8deg)'),
        toe('toe2', 'right: -50px; top: 280px; width: 170px; transform: rotate(-18deg)'),
        logo('logoRed'),
        caps('Meet the', 'Ultimate Diet.', C.red, 100, 'left: 72px; top: 80px'),
        frame('pack', 'left: 100px; top: 360px; width: 500px; height: 640px', -3, 'center'),
        `<div style="position: absolute; left: 650px; top: 470px; width: 380px; display: flex; flex-direction: column; gap: 18px">
          <div style="font-family: ${F.body}; font-weight: 600; font-size: 32px; line-height: 1.25; color: ${C.red}">Part of a range of three:</div>
          <div style="background: #EE3942; color: #FFFFFF; font-family: ${F.social}; font-weight: 800; font-size: 31px; line-height: 1.05; padding: 20px 24px; border-radius: 24px">Ultimate Diet</div>
          <div style="background: #84589B; color: #FFFFFF; font-family: ${F.social}; font-weight: 800; font-size: 31px; line-height: 1.05; padding: 20px 24px; border-radius: 24px">Ultimate Diet Energy+</div>
          <div style="background: #F37021; color: #FFFFFF; font-family: ${F.social}; font-weight: 800; font-size: 31px; line-height: 1.05; padding: 20px 24px; border-radius: 24px">Ultimate Nutri-Mix</div>
        </div>`,
        body('Pick the bowl that fits your dog. Tap the link in bio to compare.', C.red, 34, 'left: 72px; top: 1110px; width: 760px', 600),
      ].join('')),
    },
    {
      id: 'P12', slug: 'meet-the-pack-bodhi', pillar: 'real', w: 1080, h: 1350, bg: C.blue,
      title: 'Meet the pack: Bodhi',
      html: root(1080, 1350, C.blue, [
        photo('bernese'),
        paw('pawWhite', 56, 56, 96),
        nameCard('meet bodhi, 6.', 'Professional floor-warmer. Raw dinners: non‑negotiable. #MeetThePack', 'left: 56px; right: 200px; bottom: 56px'),
      ].join('')),
    },
  ];
}

module.exports = { C, F, FONT_LINK, IMAGES, make };
