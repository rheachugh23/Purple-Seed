# SPEC: Teacher gift reel (Christmas 2026)

GOAL:    a class rep, tired of the chasing, sees that this year she can sort a gift the teacher will actually love, from her sofa, and taps CREATE A POT.
OUTPUT:  HyperFrames, 1080 x 1920, 30 fps. Script: ../../script.md (v3.2). VO: ../vo/vo_florence_take2.mp3 (take 2, chosen), copied to assets/vo/vo.mp3.
TIME:    29.5 s x 30 = 885 frames. Music ~100 BPM = 18 frames per beat.

LOOK
- Grounds: Wedding White #FFFCF8 for the old way (0:00–0:12.5), the Gift Card beat and the left of the split.
  Pot of Gold #F9B910 for the new way (the turn, the Pot set-up, the right of the split, the CTA).
  Flat colour, no gradients, no texture, no vignette.
- Ink: Work Bash Black #2F2F32 for every word and the phone.
- Christmas accents: Red Dark #B03D3D and Green Dark #37B051, only on White. Never on Gold.
- Pot-snow: on White, Blue Tint #A3DEF5 (70% filled Pots, 30% outlined at 3 px); on Gold, Wedding White.
  28 Pots per scene, 14–44 px tall, falling 90–160 px/s with 20–60°/s spin, positions from a seeded random.
- Display: Faro Display Lucky, sentence case, 128 px (6.7% of height), tracking -1%, leading 1.0, max 5 words a line.
  Standfirst: Faro uppercase 44 px, tracking +2%. Labels and button: Inter 600 uppercase 40 px, tracking +2.5%.
  Chat bubbles: Inter 400 38 px in White bubbles on the Pot window, radius 28 px, tail on the left.
- Medium: flat brand graphics (Pot shapes from logos/collection-pot-logo-pot-icon.svg, outer contour) + clay 3D.
  Clay footage (Higgs) is only ever seen through a Pot-shaped window (clip-path, no border).
  Pots lean at the brand angles only: 0°, ±10° or ±27°.
- Chip: 3D only. Master renders (head scratch, unhappy headshot, wink headshot) and the two emailer images
  (sofa, Santa hat with Gift Cards). Contact shadow #0A0A0A at 18%, blur 24 px, y +10 px. Never stretched or recoloured.
- Safe zone: every word inside y 288–1248, x 120–888 (780 wide below y 840). Chip and footage may extend below.

OBJECTS
- The Pot: the brand's Pot silhouette (flat top with rounded corners, sloping sides, round belly). It is the window,
  the wipe, the divider, the snow, the money going in and the tag on the gift.
- The group chat: three left-aligned White bubbles with an @You mention in Gold-on-Black.
- The mug: Mug no. 20 gets a tag: a small Gold Pot with Inter 600 "No. 20".
- The phone: Black rounded phone (radius 72 px, 16 px bezel) showing the real Teacher Pot screen (assets/ui/teacher-pot-mobile.png).
- CREATE A POT: Black button, White Inter 600 uppercase, radius 16 px (brand button, not a pill).

MOTION
- Arrivals: expo.out 0.5 s. Pot wipes and colour floods: power2.inOut 0.6 s. Exits: power3.in, 40% shorter than entrances.
- Chip: pops in with back.out(1.6) 0.45 s (scale 0.85 → 1, y +40 → 0), then holds dead still apart from a 2° sway every 2 s.
  Mood changes only between shots. No stretch, no squash on Chip.
- Supers: "Max relaxing" (letters slide in 0.03 s apart, overshoot to a 3° lean, relax to 0°) for under 5 words;
  "Longer text" (line by line from below the baseline, 0.12 s apart) for the step list. Landed text is still.
- Logo: Pot bounces in, flips once, lands in the 'O'; letters reveal from behind it (guidelines p.23).

SHOTS (VO line in quotes, placed from the take's silences)
1. 0–135 (0:00–0:04.5) White. Pot window (kitchen table at night, HX1) at 10° lean, top-centre. Chat bubbles pop 0.35 s apart.
   Super lands at 2.0 s: "Class rep at Christmas? You know the drill." VO 0.3 s / 2.0 s. Out: the window shrinks into the first of three.
2. 135–270 (0:04.5–0:09) White. Three Pot windows cut 1.5 s each (HX2 coins, HX3 sticky note, HX4 shop window). Tally builds
   beside them. Chip head scratch bottom-right. VO 4.6 s. Out: the third window grows into the desk window.
3. 270–375 (0:09–0:12.5) White. Big Pot window: the desk piled with mugs (HX5). Gift drops, opens: mug. Tag "No. 20" pops.
   Chip unhappy headshot rises bottom-left. Music drops out at 10.9 s. VO 9.1 s / 11.2 s. Out: gold Pot rolls in from left.
4. 375–480 (0:12.5–0:16) Gold flood behind the rolling Pot (0.6 s). Sofa Chip (emailer hero) lands centre-low. White Pot-snow.
   Standfirst + headline "Sort your class gift from home". VO 12.9 s. Out: camera pushes into the phone in Chip's hands.
5a. 480–555 (0:16–0:18.5) Gold. The phone (real Teacher Pot screen). Small White Pots fly into a big Pot on screen.
   List builds: Set up a class Pot · Everyone chips in. VO 16.1 s / 17.4 s. Out: White Pot wipe.
5b. 555–645 (0:18.5–0:21.5) White. Santa Chip with the three Gift Cards pops in. "Over 100 Gift Cards" and the three card labels.
   VO 18.7 s. Out: a Gold Pot slides in from the right as a divider.
6. 645–750 (0:21.5–0:25) Split by a 27° Pot edge. Left White: Pot window of the clear desk with one card (HX7), message bubbles
   rise. Right Gold: sofa Chip again. "Thoughtful for her." / "Easy for you." VO 21.8 s / 23.0 s. Out: Gold floods the frame.
7. 750–885 (0:25–0:29.5) Gold. Logo animation, CREATE A POT button, Chip wink headshot rises from the bottom edge and winks.
   White Pot-snow. VO 25.4 s. Hold from 27.5 s.

BANNED
- Dark or Black grounds anywhere (3D Chip is never on Work Bash Black).
- Red, green, pink, blue or purple graphics on Gold.
- Glow, bloom, lens flares, sparkle particles added by us, gradients, glass cards.
- Pill-shaped buttons or chips; corner labels; frame borders; the logo docked in a corner.
- Everything fading and sliding up; titles that drift after landing; breathing loops on text.
- Any AI-generated or altered Chip; Chip stretched, recoloured, or on a background other than Gold or White.
- Higgs footage outside a Pot window; people, hands, faces or readable text in footage.

QA
- 0.0 s: the thumbnail reads without sound (window, first bubble, Pot-snow).
- 4.0 s, 8.5 s, 12.0 s, 15.5 s, 18.0 s, 21.0 s, 24.5 s, 29.0 s: each super fully landed and inside the safe zone.
- 12.6 s and 25.1 s: Gold floods are clean, with no White gap at the edges.
- Every Chip frame: on Gold or White only, shadow consistent.
