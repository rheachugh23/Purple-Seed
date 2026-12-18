// Shared drawing pieces for Chip's Advent Pot: colours, the Pot path, lights, snow, doors and tiles.
// Loaded by posts.html (feed posts) and stories.html (Instagram Stories). Units: 360 px wide; render at zoom 3.
const DEFS = `<svg width="0" height="0" style="position:absolute">
  <defs>
    <path id="pot" d="M33.8731 17.2032V17.1201C33.8452 16.3796 33.6414 15.6339 33.2862 14.9539L26.9623 2.90833C26.2116 1.46363 25.3495 0.268066 22.4183 0.268066H11.4635C8.53228 0.268066 7.67017 1.46363 6.91778 2.90833L0.593898 14.9539C0.240346 15.6339 0.0365742 16.3796 0.00696637 17.1201V17.2032C0 17.3935 0 17.5838 0 17.7759C0 23.3955 2.44352 28.4529 6.70704 31.652C7.23128 32.0465 7.80427 32.4219 8.40688 32.768C10.9601 34.2282 13.9087 34.9999 16.9392 34.9999H16.9409C19.9731 34.9999 22.9199 34.2282 25.4732 32.768C26.0775 32.4219 26.6505 32.0465 27.1748 31.652C31.4365 28.4529 33.8801 23.3955 33.8801 17.7759C33.8801 17.5838 33.8801 17.3935 33.8731 17.2032Z"/>
    <clipPath id="potClip" clipPathUnits="objectBoundingBox"><use href="#pot" transform="scale(0.029516 0.028571)"/></clipPath>
    <filter id="inset" x="-20%" y="-20%" width="140%" height="140%">
      <feOffset dx="2" dy="2.4" in="SourceAlpha" result="off"/><feGaussianBlur stdDeviation="1.5" in="off" result="blur"/>
      <feComposite operator="out" in="SourceAlpha" in2="blur" result="inv"/><feFlood flood-color="#0A0A0A" flood-opacity=".34"/>
      <feComposite operator="in" in2="inv"/>
    </filter>
    <filter id="raised" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx=".5" dy=".9" stdDeviation=".7" flood-color="#0A0A0A" flood-opacity=".3"/></filter>
    <filter id="soft" x="-20%" y="-50%" width="140%" height="200%"><feDropShadow dx="0" dy="1.4" stdDeviation="1.3" flood-color="#0A0A0A" flood-opacity=".16"/></filter>
    <filter id="glow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="2.4" in="SourceGraphic" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <filter id="paper" x="-10%" y="-10%" width="120%" height="120%"><feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="#000" flood-opacity=".35"/></filter>
  </defs>
</svg>`;
document.body.insertAdjacentHTML('afterbegin', DEFS);

const WHITE = "#FFFCF8", BLACK = "#2F2F32", GOLD = "#F9B910", SOFT = "#55555A";
const SEC = ["#F0ABD1", "#78DEC2", "#FC9E59", "#A3DEF5", "#CFB0F0", "#B5FA80"];  // secondary tints: lights and UI cards only, never on Gold
const KIND = {
  black: { bg: BLACK, door: GOLD, ink: BLACK, bow: BLACK, perf: "rgba(10,10,10,.28)", wire: WHITE, bulbs: [GOLD, ...SEC],
           snow: WHITE, snowEdge: "none", num: GOLD, rim: GOLD, shade: .08, head: GOLD, text: WHITE, body: "rgba(255,252,248,.86)", tag: GOLD },
  white: { bg: WHITE, door: GOLD, ink: BLACK, bow: BLACK, perf: "rgba(10,10,10,.28)", wire: BLACK, bulbs: [GOLD, ...SEC],
           snow: "#E3E8E8", snowEdge: "rgba(10,10,10,.10)", num: BLACK, rim: GOLD, shade: .13, head: BLACK, text: BLACK, body: SOFT, tag: BLACK },
  gold:  { bg: GOLD, wire: BLACK, bulbs: [WHITE], snow: WHITE, snowEdge: "none", head: BLACK, text: BLACK, body: BLACK, tag: BLACK, shade: .08 },
};
const CHIP = n => `chip/chip-${n}.webp`;

// Feed posts in posting order (oldest first): even = Black tile, odd = White tile.
const POSTS = [
  { id: "W1", fmt: "Reel", chip: "106", title: "The class chat" },
  { id: "W2", fmt: "Carousel", chip: "143", title: "“I don’t need anything”", wide: true },
  { id: "01", fmt: "Reel", chip: "107", title: "December has entered the chat" },
  { id: "02", fmt: "Carousel", chip: "85", title: "Do NOT swipe." },
  { id: "03", fmt: "Carousel", chip: "98", title: "Who’s got the office envelope?" },
  { id: "04", fmt: "Static", chip: "111", title: "Less ‘it was on offer’.<br>More ‘just what I wanted’." },
  { id: "05", fmt: "Reel", chip: "23", title: "Out of office, not out of the loop" },
  { id: "06", fmt: "Carousel", chip: "141", title: "What did Dave from Sales write?" },
  { id: "07", fmt: "Reel", chip: "67", title: "Peak December panic" },
  { id: "08", fmt: "Carousel", chip: "64", title: "The real Christmas schedule" },
  { id: "09", fmt: "Static", chip: "81", title: "Missed the last post? Pots don’t need it.", wide: true },
  { id: "10", fmt: "Static", chip: "57", title: "Merry Christmas from Chip and the whole crew.", wide: true },
  { id: "11", fmt: "Carousel", chip: "33", title: "Engaged over Christmas?" },
  { id: "12", fmt: "Reel", chip: "96", title: "Twixmas: open the Pot" },
  { id: "13", fmt: "Static", chip: "44", title: "Last door of the year" },
];
const isBonus = p => p.id.startsWith("W");
POSTS.forEach((p, i) => { p.i = i; p.kind = i % 2 === 0 ? "black" : "white"; p.open = isBonus(p) || p.fmt === "Static"; });
const byId = id => POSTS.find(p => p.id === id);
const tagOf = p => isBonus(p) ? "BONUS" : `DOOR ${p.id}`;

function rng(seed) { let s = seed * 9301 + 49297; return () => (s = (s * 9301 + 49297) % 233280) / 233280; }

// ---------- shared pieces ----------
function lights(K, seed) {
  const y0 = 30, ctrlY = 2 * 70 - y0;
  let s = `<path d="M-2 ${y0} Q180 ${ctrlY} 362 ${y0}" fill="none" stroke="${K.wire}" stroke-opacity=".9" stroke-width="1.6"/>`;
  [0.08, 0.25, 0.42, 0.58, 0.75, 0.92].forEach((t, j) => {
    const x = (1 - t) * (1 - t) * -2 + 2 * (1 - t) * t * 180 + t * t * 362;
    const y = (1 - t) * (1 - t) * y0 + 2 * (1 - t) * t * ctrlY + t * t * y0;
    const bulb = K.bulbs[(j + seed * 2) % K.bulbs.length];
    s += `<rect x="${x - 2.6}" y="${y - 1}" width="5.2" height="4.2" rx="1" fill="${BLACK}"/>
          <g filter="url(#glow)"><use href="#pot" fill="${bulb}" transform="translate(${x - 6.4} ${y + 2.6}) scale(.378)"/></g>`;
  });
  return s;
}
// accept(x, y) decides where flakes may fall
function snow(K, seed, H, accept, n = 16) {
  const r = rng(seed + 7); let s = "", k = 0, tries = 0;
  while (k < n && tries < 900) {
    tries++;
    const x = r() * 350 + 5, y = 54 + r() * (H - 100), size = 6 + r() * 11;
    if (!accept(x, y)) continue;
    const op = (0.6 + r() * 0.4).toFixed(2), rot = (r() * 40 - 20).toFixed(0);
    s += `<use href="#pot" fill="${K.snow}" fill-opacity="${op}" stroke="${K.snowEdge}" stroke-width="1.2" transform="translate(${x} ${y}) rotate(${rot}) scale(${(size / 34).toFixed(3)})"/>`;
    k++;
  }
  return s;
}
function snowcap(fx, fy) {
  const L = fx + 220 * 0.205, R = fx + 220 * 0.795, T = fy + 0.6, w = R - L;
  return `<g filter="url(#soft)"><path d="M${L - 3} ${T + 1.5}
     C${L - 4} ${T - 6} ${L + 6} ${T - 10} ${L + w * .18} ${T - 8}
     C${L + w * .28} ${T - 15} ${L + w * .46} ${T - 14} ${L + w * .55} ${T - 9}
     C${L + w * .66} ${T - 14} ${L + w * .86} ${T - 13} ${L + w * .9} ${T - 7}
     C${R + 4} ${T - 8} ${R + 9} ${T - 3} ${R + 7} ${T + 1.5}
     C${R + 3} ${T + 4} ${L} ${T + 4} ${L - 3} ${T + 1.5}Z" fill="${WHITE}"/></g>`;
}
function ledge(K, y, H) {
  const d = `M-2 ${y} C40 ${y - 12} 84 ${y - 10} 124 ${y - 4} C166 ${y + 2} 206 ${y - 16} 252 ${y - 10} C292 ${y - 5} 326 ${y + 3} 362 ${y}`;
  return `<path d="${d} L362 ${H + 2} L-2 ${H + 2}Z" fill="${WHITE}"/>
          <path d="${d}" fill="none" stroke="#0A0A0A" stroke-opacity="${K.shade}" stroke-width="3" transform="translate(0 3)"/>`;
}
const bow = c => `<g fill="${c}">
  <path d="M16.9 5.4 C14.6 2.8 11.2 2.6 11.3 4.8 C11.4 6.8 14.6 6.8 16.9 5.4Z"/><path d="M16.9 5.4 C19.2 2.8 22.6 2.6 22.5 4.8 C22.4 6.8 19.2 6.8 16.9 5.4Z"/>
  <path d="M16.4 5.6 L14.6 9.8 L15.9 9.4 L16.6 10.6 L17.2 5.8Z"/><path d="M17.4 5.6 L19.2 9.8 L17.9 9.4 L17.2 10.6 L16.6 5.8Z"/>
  <circle cx="16.9" cy="5.4" r="1.25"/></g>`;
function door(p, K, x, y, open) {
  if (open) return `<div class="frame" style="left:${x}px;top:${y}px">
      <div class="inside"><img class="${p.wide ? "wide" : ""}" src="${CHIP(p.chip)}" alt=""></div>
      <svg viewBox="0 0 33.88 35"><use href="#pot" fill="#fff" filter="url(#inset)"/><use href="#pot" fill="none" stroke="${K.rim}" stroke-width=".55"/></svg></div>`;
  const label = `<text x="16.94" y="15.2" text-anchor="middle" font-family="Inter" font-weight="600" font-size="2.2" letter-spacing=".42" fill="${K.ink}">DOOR</text>
                 <text x="16.94" y="28.6" text-anchor="middle" font-family="Faro Display Lucky" font-size="13.4" fill="${K.ink}">${p.id}</text>`;
  return `<div class="frame" style="left:${x}px;top:${y}px"><svg viewBox="0 0 33.88 35">
      <use href="#pot" fill="${K.door}" filter="url(#raised)"/><use href="#pot" fill="none" stroke="#0A0A0A" stroke-opacity=".3" stroke-width=".3"/>
      <use href="#pot" fill="none" stroke="${K.perf}" stroke-width=".22" stroke-dasharray=".55 .55" transform="translate(16.94 17.5) scale(.93) translate(-16.94 -17.5)"/>
      ${bow(K.bow)}${label}<circle cx="29.6" cy="20.4" r=".9" fill="${K.ink}"/></svg></div>`;
}
function number(p, K, top) {
  if (isBonus(p)) return `<div class="num" style="top:${top}px;color:${K.num}"><small>BONUS</small>
      <svg viewBox="0 0 33.88 35" style="width:44px;height:45.4px;margin-top:4px"><use href="#pot" fill="${GOLD}"/></svg></div>`;
  return `<div class="num" style="top:${top}px;color:${K.num}"><small>DOOR</small><b>${p.id}</b></div>`;
}

// ---------- the door tile (grid cover / static / door slides) ----------
// H = 450 for a 4:5 post, 480 for the 3:4 grid tile
function tile(p, open, H = 450, extra = "", avoid = () => false) {
  const K = KIND[p.kind];
  const G = H === 450 ? { fy: 108, ny: 84, ly: 372 } : { fy: 122, ny: 92, ly: 402 };
  const accept = (x, y) => !(x > 56 && x < 304 && y > G.fy - 18 && y < G.fy + 240) && !(open && x < 112 && y > G.ny - 10 && y < G.ny + 86) && y < G.ly - 20 && !avoid(x, y);
  return `<div class="canvas" style="height:${H}px;background:${K.bg}">
    <svg class="layer" style="height:${H}px" viewBox="0 0 360 ${H}">${snow(K, p.i, H, accept)}</svg>
    ${open ? number(p, K, G.ny) : ""}
    ${door(p, K, 70, G.fy, open)}
    <svg class="layer" style="height:${H}px" viewBox="0 0 360 ${H}">${snowcap(70, G.fy)}${lights(K, p.i)}${ledge(K, G.ly, H)}${extra}</svg>
    <div class="title">${p.title}</div>
  </div>`;
}

// Dave's scrawled handwriting (Door 06), as SVG strokes for a 236×176 card
function scrawlLines() {
  const r = rng(11);
  let lines = "";
  for (let k = 0; k < 9; k++) {
    const y0 = 26 + k * 17, x0 = 14 + r() * 10, len = 150 + r() * 60;
    let d = `M${x0} ${y0}`;
    for (let x = x0; x < x0 + len; x += 7 + r() * 4) d += ` q${2 + r() * 3} ${-6 - r() * 7} ${4 + r() * 3} ${r() * 2} t${3 + r() * 3} ${2 + r() * 4}`;
    lines += `<path d="${d}" fill="none" stroke="${k % 3 === 1 ? "#4278A1" : BLACK}" stroke-width="${1.1 + r() * .7}" stroke-linecap="round" transform="rotate(${-4 + r() * 8} ${x0} ${y0})"/>`;
  }
  return lines;
}

