// Canva-safe PowerPoint of the Chip's Advent Pot concept deck.
// Images: JPG/PNG at their exact aspect ratio, no crop, no rotation, no effects.
// Text: explicit font face, size and hex colour on every box, so Canva keeps it editable.
const pptxgen = require("pptxgenjs");
const path = require("path");
const fs = require("fs");
const { applyTheme } = require(process.env.SKILL_DIR + "/scripts/apply_theme.js");

const SCR = path.resolve(__dirname, "..");
const IMG = (n) => path.join(SCR, "pptx-img", n);
const C = JSON.parse(fs.readFileSync(path.join(SCR, "deck_content.json"), "utf8"));
const OUT = process.argv[2] || path.join(__dirname, "Chips-Advent-Pot-concept-deck.pptx");

const RED = "B03D3D", WHITE = "FFFCF8", CREAM = "F4EEE6", BLACK = "2F2F32", SOFT = "55555A", LINE = "E2D8CC";
const FARO = "Faro Display Lucky", INTER = "Inter";
const W = 13.333, BOTTOM = 7.0;

const THEME = {
  name: "Chip's Advent Pot", headFontFace: FARO, bodyFontFace: INTER,
  colors: { dk1: BLACK, lt1: WHITE, dk2: SOFT, lt2: CREAM, accent1: RED, accent2: "F9B910", accent3: BLACK,
            accent4: "E87A6B", accent5: "8A8A8E", accent6: LINE, hlink: RED, folHlink: "8069B0" },
};

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.title = "Chip's Advent Pot: Instagram December 2026 concept deck";
pres.theme = { headFontFace: FARO, bodyFontFace: INTER };

// ---------- helpers ----------
function lineCount(text, pt, wIn, face) {
  const cw = (face === FARO ? 0.58 : 0.56) * pt / 72;
  const per = Math.max(1, Math.floor(wIn / cw));
  let n = 1, cur = 0;
  for (const word of String(text).split(/\s+/)) {
    const l = word.length + (cur ? 1 : 0);
    if (cur + l > per) { n++; cur = word.length; } else cur += l;
  }
  return n;
}
const hOf = (text, pt, wIn, face, lh = 1.2) => lineCount(text, pt, wIn, face) * pt * lh / 72;

function T(slide, text, o) {
  slide.addText(text, Object.assign({ isTextBox: true, margin: 0, valign: "top", fontFace: INTER, color: BLACK,
    fontSize: 14, lineSpacingMultiple: 1.15 }, o));
}
const eyebrow = (s, text, y = 0.6, color = RED, x = 0.6, w = 12.1) =>
  T(s, text, { x, y, w, h: 0.28, fontSize: 12, bold: true, charSpacing: 2, color });
const title = (s, text, y = 0.92, color = BLACK, x = 0.6, w = 12.1, size = 36) => {
  const h = hOf(text, size, w, FARO, 1.05) + 0.08;
  T(s, text, { x, y, w, h, fontFace: FARO, fontSize: size, color, lineSpacingMultiple: 1.0 });
  return y + h;
};
function shadow(s, x, y, w, h, t = 86) {
  s.addShape(pres.shapes.RECTANGLE, { x: x + 0.06, y: y + 0.09, w, h, fill: { color: "0A0A0A", transparency: t }, line: { type: "none" } });
}
function img(s, file, x, y, w, pw, ph, alt, shadowT) {
  const h = w * ph / pw;                       // exact aspect ratio: nothing can stretch
  if (shadowT) shadow(s, x, y, w, h, shadowT);
  s.addImage({ path: IMG(file), x, y, w, h, altText: alt });
  return h;
}
function card(s, x, y, w, h, fill) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.12, fill: { color: fill }, line: { type: "none" } });
}
const list = (items, numbered, extra = {}) => items.map((t, i) => ({
  text: t, options: Object.assign({ bullet: numbered ? { type: "number", indent: 20 } : { indent: 20 },
    breakLine: i < items.length - 1, paraSpaceAfter: 6 }, extra) }));

let section = "";
function slide(sec, bg) {
  if (sec !== section) { pres.addSection({ title: sec }); section = sec; }
  const s = pres.addSlide({ sectionTitle: sec });
  s.background = { color: bg };
  return s;
}
const S1 = "The grid", S2 = "The idea and the run", S3 = "The posts", S4 = "On brand and next steps";
const report = [];

// ---------- 1. Cover ----------
{
  const s = slide(S1, WHITE);
  s.addShape(pres.shapes.RECTANGLE, { x: 7.55, y: 0, w: W - 7.55, h: 7.5, fill: { color: RED }, line: { type: "none" } });
  img(s, "tile-01-cover.jpg", 8.0, 0.75, 2.7, 1080, 1440, "Door 01, closed: a Red Pot-shaped door on a White tile", 72);
  img(s, "tile-13-cover.jpg", 10.15, 2.85, 2.7, 1080, 1440, "Door 13, open: Chip celebrating New Year inside the Pot-shaped door", 72);
  img(s, "logo-black.png", 0.6, 0.6, 2.6, 1072, 92, "Collection Pot");
  eyebrow(s, "INSTAGRAM · DECEMBER 2026", 1.8, RED, 0.6, 6.4);
  const y = title(s, "Chip’s Advent Pot", 2.15, RED, 0.6, 6.5, 60);
  T(s, "An advent calendar on the Collection Pot grid: a new door every other day, from 7 December to New Year’s Eve.",
    { x: 0.6, y: y + 0.25, w: 6.3, h: 1.0, fontSize: 18, color: SOFT });
  T(s, "Concept proposal", { x: 0.6, y: 6.5, w: 4, h: 0.3, fontSize: 12, color: SOFT });
  s.addNotes("Chip’s Advent Pot: an Instagram advent calendar for December 2026. Each feed post is one door of the calendar, and together they turn the profile grid into the calendar itself.");
}

// ---------- 2. Grid ----------
{
  const s = slide(S1, WHITE);
  const ih = 2.79 * 2865 / 1290;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.6, y: 0.45, w: 3.03, h: ih + 0.24, rectRadius: 0.3, fill: { color: BLACK }, line: { type: "none" } });
  img(s, "grid-31dec.jpg", 0.72, 0.57, 2.79, 1290, 2865, "The Instagram profile on 31 December: 15 tiles in five rows, alternating Red and White, each a Pot-shaped advent door");
  eyebrow(s, "THE GRID", 0.6, RED, 4.3, 8.4);
  const y = title(s, "The profile becomes the calendar", 0.92, BLACK, 4.3, 8.4);
  const pts = ["15 feed posts make five full rows. On 31 Dec the calendar is complete at the top of the profile.",
    "Red and White alternate, so it’s a checkerboard on every day of the month.",
    "Reels and carousels show the door closed: you swipe or press play to open it. Statics show it open, with Chip inside.",
    "Fairy lights and a snowy ledge meet at every tile edge, so each row reads as one shelf."];
  T(s, list(pts, false), { x: 4.3, y: y + 0.3, w: 8.4, h: 3.2, fontSize: 16, paraSpaceAfter: 10 });
  T(s, "The newest post sits top-left, so the finished calendar counts down to New Year.", { x: 4.3, y: y + 3.75, w: 8.4, h: 0.4, fontSize: 13, color: SOFT });
  s.addNotes("This is the profile as it will look on 31 December. Thirteen doors plus two warm-up posts make 15 tiles, five full rows. Closed doors are Reels and carousels: the swipe or the first second of the Reel opens them. Open doors are statics and the two warm-ups. Red is Collection Pot’s secondary Red, used as the Christmas colour.");
}

// ---------- 3. Close-ups ----------
{
  const s = slide(S1, CREAM);
  eyebrow(s, "THE TILES");
  title(s, "Four versions of one door");
  const cards = [["tile-02-cover.jpg", "Closed, on Red · Door 02 (carousel)"], ["tile-10-cover.jpg", "Open, on Red · Door 10 (static)"],
                 ["tile-01-cover.jpg", "Closed, on White · Door 01 (Reel)"], ["tile-13-cover.jpg", "Open, on White · Door 13 (static)"]];
  cards.forEach(([f, cap], i) => {
    const x = 0.6 + i * 2.78;
    img(s, f, x, 1.75, 2.4, 1080, 1440, cap, 86);
    T(s, cap, { x, y: 5.05, w: 2.4, h: 0.5, fontSize: 12 });
  });
  T(s, "The Pot shape does the Christmas work: the doors, the snow and the fairy-light bulbs. Chip is always an official 3D render, always on White.",
    { x: 0.6, y: 5.9, w: 11.6, h: 0.6, fontSize: 14, color: SOFT });
  s.addNotes("Closed doors carry DOOR and the number in Faro Display Lucky, a bow, a knob and a perforated edge, like a cardboard advent calendar. Open doors become a recess with Chip inside, and the number moves to the background. Fairy-light bulbs are White on Red and Gold on White, so Gold, the brand’s hero colour, stays in the grid without ever sitting on Red.");
}

// ---------- 4. Build-up ----------
{
  const s = slide(S1, WHITE);
  eyebrow(s, "HOW IT FILLS UP");
  title(s, "It looks right on every day of December");
  img(s, "grid-buildup.jpg", 0.6, 1.75, 7.0, 2512, 1614, "Four snapshots of the profile grid on 3, 7, 19 and 31 December, filling up row by row");
  T(s, "Grey tiles are older posts.", { x: 8.0, y: 1.75, w: 4.7, h: 0.4, fontSize: 18, color: BLACK });
  T(s, "Every new post shifts the grid along by one. Because no picture is split across tiles, the checkerboard, the fairy lights and the snowy ledges still line up, from the first warm-up to the last door.",
    { x: 8.0, y: 2.35, w: 4.7, h: 2.2, fontSize: 14, color: SOFT });
  s.addNotes("Snapshots on Thu 3 Dec (first warm-up), Mon 7 Dec (Door 01), Sat 19 Dec (halfway) and Thu 31 Dec (complete, five full rows).");
}

// ---------- 5. Idea ----------
{
  const s = slide(S2, WHITE);
  eyebrow(s, "THE IDEA");
  const y = title(s, "Behind every door: one December headache, sorted.", 0.92, RED);
  T(s, "Each door pairs a real December pain point with one Pot feature that fixes it. By New Year, people have seen the whole product without being sold to every other day.",
    { x: 0.6, y: y + 0.2, w: 11.4, h: 0.8, fontSize: 16, color: SOFT });
  const pairs = [["The silent class chat", "One link or QR code, and no bank details in the chat."],
                 ["£200 of Secret Santa tat", "One team Pot for the person who kept the place running."],
                 ["Missed the last post", "Pots are digital: no stamps, no queues, no posting dates."]];
  pairs.forEach(([a, b], i) => {
    const x = 0.6 + i * 4.07, cy = 3.6;
    card(s, x, cy, 3.8, 1.75, CREAM);
    T(s, a, { x: x + 0.3, y: cy + 0.3, w: 3.2, h: 0.35, fontSize: 16, bold: true });
    T(s, b, { x: x + 0.3, y: cy + 0.75, w: 3.2, h: 0.8, fontSize: 14, color: SOFT });
  });
  s.addNotes("The series promise. Every door is a December pain point plus the Pot feature that solves it, so the campaign teaches the product as it entertains.");
}

// ---------- 6. Run ----------
{
  const s = slide(S2, CREAM);
  eyebrow(s, "THE RUN");
  title(s, "Three phases, 3 to 31 December");
  const cards = [["3–6 Dec", "Warm-up", "Two feed posts and a teaser Story. They catch the teacher-gift window early and own the late start."],
                 ["7–23 Dec", "Doors 01–09: easy to sort", "The organiser’s side: collecting, chasing, cards and last-minute gifts."],
                 ["25–31 Dec", "Doors 10–13: impossible to forget", "The receiving side: Christmas Day, reading the messages, spending the Pot, New Year."]];
  cards.forEach(([n, h, b], i) => {
    const x = 0.6 + i * 4.07, cy = 1.75;
    card(s, x, cy, 3.8, 2.75, WHITE);
    T(s, n, { x: x + 0.3, y: cy + 0.3, w: 3.2, h: 0.45, fontFace: FARO, fontSize: 24, color: RED, lineSpacingMultiple: 1.0 });
    T(s, h, { x: x + 0.3, y: cy + 0.85, w: 3.2, h: 0.65, fontSize: 16, bold: true });
    T(s, b, { x: x + 0.3, y: cy + 1.5, w: 3.2, h: 1.1, fontSize: 14, color: SOFT });
  });
  T(s, "A door every other day lands exactly on Christmas Day and New Year’s Eve. Doors open at 7:30am, before school and work.",
    { x: 0.6, y: 4.85, w: 11.6, h: 0.4, fontSize: 14, color: SOFT });
  s.addNotes("The two halves follow the brand promise: Easy to sort, then Impossible to forget. Most English schools break up on Fri 18 Dec, so teacher-gift content comes first. Posting time can move once Insights shows when the audience is most active.");
}

// ---------- 7. Schedule ----------
{
  const s = slide(S2, WHITE);
  eyebrow(s, "AT A GLANCE");
  title(s, "The calendar");
  const head = ["#", "Date", "Post", "Format"].map(t => ({ text: t, options: { bold: true, fill: { color: CREAM } } }));
  const tbl = (rs) => [head, ...rs.map(r => r.map(t => ({ text: t })))];
  const opts = (x) => ({ x, y: 1.75, w: 5.95, colW: [0.5, 1.35, 3.15, 0.95], fontFace: INTER, fontSize: 13, color: BLACK,
    border: { type: "solid", pt: 0.75, color: LINE }, rowH: 0.36, valign: "middle", margin: [0.04, 0.08, 0.04, 0.08] });
  s.addTable(tbl(C.rows.slice(0, 8)), opts(0.6));
  s.addTable(tbl(C.rows.slice(8)), opts(6.78));
  T(s, "15 feed posts plus one Story (W3). 5 Reels, 6 carousels, 4 statics: about four a week.", { x: 0.6, y: 5.35, w: 11.6, h: 0.4, fontSize: 14, color: SOFT });
  s.addNotes("W = warm-up post. The Sun 6 Dec teaser is a Story only, so the feed has exactly 15 posts and the grid completes as five full rows.");
}

// ---------- 8. Divider ----------
{
  const s = slide(S3, RED);
  eyebrow(s, "THE POSTS", 2.2, WHITE);
  const y = title(s, "The doors, one by one", 2.55, WHITE, 0.6, 12.1, 60);
  T(s, "Each slide shows the post’s cover as it sits in the grid. For Reels and carousels, the small tile shows what’s behind the door.",
    { x: 0.6, y: y + 0.25, w: 9.5, h: 0.9, fontSize: 18, color: WHITE });
  s.addNotes("Sixteen slides follow: two warm-up posts, the teaser Story, then Doors 01 to 13. Speaker notes on each slide carry the visual and production detail.");
}

// ---------- Post slides ----------
const FILES = { story: "story-w3.jpg" };
for (const p of C.posts) {
  const s = slide(S3, WHITE);
  // visual column
  if (p.story) {
    img(s, FILES.story, 0.6, 0.6, 3.0, 1080, 1920, "Story mock: closed Door 01 with a gift tag, a countdown sticker and Chip on the snow", 86);
    T(s, p.vlabel, { x: 0.6, y: 6.08, w: 3.0, h: 0.3, fontSize: 12, color: SOFT });
  } else {
    img(s, `tile-${p.img}-cover.jpg`, 0.6, 0.6, 3.45, 1080, 1440, `${p.title}: cover tile`, 86);
    if (p.inside) {
      shadow(s, 2.95, 3.55, 1.62, 2.12, 80);
      s.addShape(pres.shapes.RECTANGLE, { x: 2.95, y: 3.55, w: 1.62, h: 2.12, fill: { color: WHITE }, line: { type: "none" } });
      img(s, `tile-${p.img}-open.jpg`, 3.01, 3.61, 1.5, 1080, 1440, `${p.title}: the door opened, Chip inside`);
    }
    T(s, p.vlabel, { x: 0.6, y: 5.35, w: p.inside ? 2.2 : 3.45, h: 0.5, fontSize: 12, color: SOFT });
  }
  // copy column (line counts measured with the real fonts in measure.py)
  const L = p.L, LH = (n, pt, m = 1.15) => n * pt * 1.2 * m / 72;
  const x = 4.9, w = 7.83;
  let y = 0.6;
  eyebrow(s, p.eyebrow, y, RED, x, w); y += 0.36;
  const th = L.title * 36 * 1.05 / 72 + 0.1;
  T(s, p.title, { x, y, w, h: th, fontFace: FARO, fontSize: 36, color: BLACK, lineSpacingMultiple: 1.0 }); y += th + 0.12;
  const ih = LH(L.idea, 16) + 0.05;
  T(s, p.idea, { x, y, w, h: ih, fontSize: 16, color: SOFT }); y += ih + 0.22;
  T(s, p.label, { x, y, w, h: 0.22, fontSize: 11, bold: true, charSpacing: 1.5, color: RED }); y += 0.3;
  const lh = L.items.reduce((a, n) => a + LH(n, 14) + 6 / 72, 0) + 0.05;
  T(s, list(p.items, true), { x, y, w, h: lh, fontSize: 14 }); y += lh + 0.18;
  if (p.vo) {
    T(s, "VOICEOVER", { x, y, w, h: 0.22, fontSize: 11, bold: true, charSpacing: 1.5, color: RED }); y += 0.3;
    const vh = LH(L.vo, 14) + 0.05;
    T(s, p.vo, { x, y, w, h: vh, fontSize: 14, italic: true }); y += vh + 0.18;
  }
  s.addShape(pres.shapes.LINE, { x, y, w, h: 0, line: { color: LINE, width: 1 } }); y += 0.16;
  const cw = (w - 0.6) / 3;
  let mh = 0;
  p.meta.forEach(([a, b], i) => {
    const mx = x + i * (cw + 0.3);
    T(s, a, { x: mx, y, w: cw, h: 0.22, fontSize: 11, bold: true, charSpacing: 1.5, color: RED });
    const bh = LH(L.meta[i], 13) + 0.05;
    T(s, b, { x: mx, y: y + 0.28, w: cw, h: bh, fontSize: 13 });
    mh = Math.max(mh, 0.28 + bh);
  });
  y += mh;
  report.push(`${p.sid.padEnd(8)} copy bottom ${y.toFixed(2)}in${y > BOTTOM ? "  << OVER" : ""}`);
  s.addNotes(p.notes);
}

// ---------- On brand ----------
{
  const s = slide(S4, CREAM);
  eyebrow(s, "ON BRAND");
  title(s, "Built inside the Collection Pot guidelines");
  const ob = [["Chip, as he is", "Official 3D renders only: never AI-generated, redrawn or re-dressed. Always on White, inside the door."],
    ["One Christmas colour", "Red is the secondary colour for the occasion. Nothing Gold sits on Red; Gold stays on the White tiles and in Chip."],
    ["The Pot does the work", "Doors, snow and fairy-light bulbs are all the Pot shape. No generic Christmas clip art."],
    ["No faces", "Hands, objects, screens and point-of-view shots only, in filmed, stock and AI footage alike."],
    ["Claims we can stand behind", "“A few clicks”, 60+ gift cards, printed cards and Wishlists, all as the website describes them."],
    ["Gifting, done right", "Mugs and candles appear only as the pile-up of individual gifts that one Pot replaces."]];
  ob.forEach(([a, b], i) => {
    const x = 0.6 + (i % 3) * 4.07, cy = 1.75 + Math.floor(i / 3) * 2.3;
    card(s, x, cy, 3.8, 2.05, WHITE);
    T(s, a, { x: x + 0.3, y: cy + 0.28, w: 3.2, h: 0.35, fontSize: 16, bold: true });
    T(s, b, { x: x + 0.3, y: cy + 0.72, w: 3.2, h: 1.2, fontSize: 14, color: SOFT });
  });
  s.addNotes("Every look and copy decision was checked against the November 2026 brand guidelines: Chip rules, colour rules, the Pot device, tone of voice (capital P in Pot, no penguin puns).");
}

// ---------- Production rules ----------
{
  const s = slide(S4, WHITE);
  eyebrow(s, "KEEPING THE GRID INTACT");
  title(s, "Four production rules");
  const pr = [["01", "Exactly 15 feed posts", "From 3 to 31 Dec. Anything extra goes to Stories, or the pattern breaks."],
    ["02", "Unpin pinned posts", "From 3 Dec. Pinned posts sit top-left and push the calendar out of order."],
    ["03", "Reel covers are the closed door", "Upload the door tile as each Reel’s custom cover."],
    ["04", "Mind the crop", "Posts are 4:5 (1080×1350); the grid shows the 3:4 centre, so the door and title stay in the middle 1012 px."]];
  pr.forEach(([n, a, b], i) => {
    const x = 0.6 + (i % 2) * 6.1, cy = 1.75 + Math.floor(i / 2) * 2.25;
    card(s, x, cy, 5.85, 2.0, CREAM);
    T(s, n, { x: x + 0.3, y: cy + 0.25, w: 1, h: 0.42, fontFace: FARO, fontSize: 24, color: RED, lineSpacingMultiple: 1.0 });
    T(s, a, { x: x + 0.3, y: cy + 0.78, w: 5.25, h: 0.35, fontSize: 16, bold: true });
    T(s, b, { x: x + 0.3, y: cy + 1.2, w: 5.25, h: 0.7, fontSize: 14, color: SOFT });
  });
  s.addNotes("These keep the calendar whole on the profile for the full month. Reels 1080×1920: keep the tile inside the centre 1080×1440 for the grid thumbnail.");
}

// ---------- Next steps ----------
{
  const s = slide(S4, RED);
  eyebrow(s, "NEXT STEPS", 0.6, WHITE);
  title(s, "What we need, and what comes next", 0.92, WHITE);
  const cols = [["FROM YOU", ["Sign-off on the concept and the grid. Warm-up 1 goes live on Thu 3 Dec.", "An OK on “Dave from Sales” as the running character.", "The footage route for Reels 05, 07 and 12: filmed, stock or AI."]],
                ["FROM US", ["The Stories calendar.", "Captions and hashtags for every post.", "Production: the door sting, tile templates, Reels and carousels."]]];
  cols.forEach(([lab, items], i) => {
    const x = 0.6 + i * 6.2;
    T(s, lab, { x, y: 1.9, w: 5.7, h: 0.28, fontSize: 12, bold: true, charSpacing: 2, color: WHITE });
    T(s, list(items, false), { x, y: 2.35, w: 5.7, h: 3.0, fontSize: 18, color: WHITE, paraSpaceAfter: 12 });
  });
  s.addNotes("Dates to confirm before publishing: Royal Mail’s 2026 last posting dates (Door 09) and local school term dates (warm-ups and Door 02).");
}

(async () => {
  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log(report.join("\n"));
  console.log("wrote", OUT);
})();
